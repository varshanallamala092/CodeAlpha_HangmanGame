import random

# List of words
words = ["python", "programming", "codealpha", "internship", "june"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Number of wrong attempts allowed
attempts = 6

print("Let's play DUDE")
print(" HANGMAN GAME  ")
print("LET'S GO")
print("INSTRUCTION!")
print(f"Guess a letter at a time...You have {attempts} Chances.\n")

while attempts > 0:

    display_word = ""

    # Display guessed letters and underscores
    for letter in word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if word is completely guessed
    if "_" not in display_word:
        print("\nYAHHH Huuuuu " \
        "UHH WON")
        print(f"You guessed the word '{word}' correctly!")
        break

    # Take user input
    guess = input("\nEnter a letter: ").lower()

    # Input validation
    if len(guess) != 1 or not guess.isalpha():
        print(" enter a letter at a time.")
        continue

    # Check if already guessed
    if guess in guessed_letters:
        print(" already guessed dude.")
        continue

    # Add guess to list
    guessed_letters.append(guess)

    # Check guess
    if guess in word:
        print("anna thop anna nuvvu correct guess!")
    else:
        attempts -= 1
        print("Ohh shuttt Wrong Guess!")
        print(f"Remaining Attempts: {attempts}")

# Game Over
if attempts == 0:
    print("\nGAME OVER!")
    print(f"The correct word was: {word}")

print("\nThank you for playing Hangman!"
      "Malli ra MAWA!")