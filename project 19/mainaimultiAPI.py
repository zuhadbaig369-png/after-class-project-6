import requests
import random

def get_random_joke():
    """Fetch a random joke from the Official Joke API."""
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        joke_data = response.json()
        return f"{joke_data.get('setup', 'No setup')} - {joke_data.get('punchline', 'No punchline')}"
    else:
        return f"Failed to fetch a joke. Status code: {response.status_code}"

def get_trivia_question():
    """Fetch a random trivia question with multiple-choice answers."""
    url = "https://opentdb.com/api.php?amount=1&type=multiple"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        trivia_data = response.json()["results"][0]
        question = trivia_data.get("question", "No question")
        correct = trivia_data.get("correct_answer", "Unknown")
        options = trivia_data.get("incorrect_answers", []) + [correct]
        random.shuffle(options)

        letters = ["A", "B", "C", "D"]
        option_map = {letters[i]: options[i] for i in range(len(options))}
        
        print(f"\n❓ {question}")
        for letter, option in option_map.items():
            print(f"{letter}. {option}")

        user_choice = input("Choose an option (A-D) or press Enter to skip: ").strip().upper()
        if user_choice in option_map:
            if option_map[user_choice] == correct:
                return f"✅ Correct! The answer is {correct}"
            else:
                return f"❌ Wrong. You chose {option_map[user_choice]}. The correct answer is {correct}"
        else:
            return f"Skipped. Correct answer: {correct}"
    else:
        return f"Failed to fetch trivia. Status code: {response.status_code}"

def get_cat_fact():
    """Fetch a random cat fact."""
    url = "https://catfact.ninja/fact"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        fact_data = response.json()
        return f"🐱 Cat Fact: {fact_data.get('fact', 'No fact available')}"
    else:
        return f"Failed to fetch cat fact. Status code: {response.status_code}"

def get_weather(city="Gilgit-Baltistan"):
    """Fetch weather info for Gilgit-Baltistan (requires API key)."""
    api_key = "YOUR_API_KEY"  # Replace with your OpenWeatherMap API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url, timeout=5)
    if response.status_code == 200:
        weather_data = response.json()
        temp = weather_data["main"]["temp"]
        desc = weather_data["weather"][0]["description"]
        return f"🌤 Weather in {city}: {temp}°C, {desc}"
    else:
        return f"Failed to fetch weather. Status code: {response.status_code}"

def run_api(api_func):
    """Run an API continuously until user quits."""
    while True:
        user_input = input("Press Enter to fetch or 'q' to quit: ").strip().lower()
        if user_input == "q":
            print("Returning to main menu...")
            break
        else:
            print(api_func())

def main():
    print("🎉 Welcome to the API Explorer! 🎉")
    while True:
        print("\nChoose an option:")
        print("A. Random Joke")
        print("B. Trivia Question")
        print("C. Cat Fact")
        print("D. Weather (Gilgit-Baltistan)")
        print("Q. Quit Program")

        choice = input("Enter your choice: ").strip().upper()
        if choice in ("Q", "EXIT"):
            print("Goodbye! 👋")
            break
        elif choice == "A":
            run_api(get_random_joke)
        elif choice == "B":
            run_api(get_trivia_question)
        elif choice == "C":
            run_api(get_cat_fact)
        elif choice == "D":
            run_api(get_weather)
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main() 