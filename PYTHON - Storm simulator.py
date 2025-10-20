import random
import time

def storm_simulator(duration_hours):
    """
    Simulates a storm's intensity over a specified duration using a random walk.

    Intensity is a value between 0 (calm) and 100 (severe).
    """
    # Initial state: Starting with a moderate intensity
    current_intensity = 50
    # List to store intensity values for later analysis
    intensity_log = []

    print("--- ⛈️ Storm Simulation Starting ---")
    print(f"Duration: {duration_hours} hours\n")

    for hour in range(1, duration_hours + 1):
        # 1. Intensity Fluctuation:
        # Randomly change the intensity by -5 to +5.
        change = random.randint(-5, 5)
        current_intensity += change

        # 2. Boundary Check:
        # Keep the intensity within the bounds of 0 and 100.
        current_intensity = max(0, min(100, current_intensity))

        # 3. Storm Phase Logic (Simple Text Output):
        if current_intensity >= 80:
            phase = "**PEAK INTENSITY** 🚨"
        elif current_intensity >= 60:
            phase = "Strong Storm 💨"
        elif current_intensity >= 30:
            phase = "Moderate Rainfall ☔"
        elif current_intensity > 0:
            phase = "Light Drizzle 💧"
        else:
            phase = "Calm/Passed ✨"

        # 4. Log and Display:
        intensity_log.append(current_intensity)
        print(f"Hour {hour:02d}: Intensity = {current_intensity:03d} | Phase: {phase}")

        # Pause for a moment to make the simulation readable
        time.sleep(0.1) # You can increase this for a slower simulation

    print("\n--- 🏁 Simulation Finished ---")
    
    # Return the log for potential plotting
    return intensity_log

# --- Run the simulation ---
if __name__ == "__main__":
    simulation_data = storm_simulator(duration_hours=10)
    
    # Optional: Display the final log
    # print(f"\nFinal Intensity Log: {simulation_data}")
