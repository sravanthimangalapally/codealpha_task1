import random

def play_hangman():
    # 1. Predefined list of 5 words
    words = ["python", "programming", "developer", "keyboard", "software"]
    
    # 2. Randomly select one word from the list
    word_to_guess = random.choice(words)
    
    # Keep track of guessed letters
    guessed_letters = []
    
    # Incorrect guesses limit
    remaining_attempts = 6
    
    print("Welcome to Hangman!")
    print("Try to guess the secret word. You have 6 attempts.")
    
    # Main game loop
    while remaining_attempts > 0:
        # 3. Display the word as underscores (_) and reveal letters as the user guesses correctly
        displayed_word = []
        for letter in word_to_guess:
            if letter in guessed_letters:
                displayed_word.append(letter)
            else:
                displayed_word.append("_")
        
        print("\nWord to guess: " + " ".join(displayed_word))
        
        # Check if the player has guessed all letters
        if "_" not in displayed_word:
            # 8. Display a winning message when the word is guessed correctly
            print("\nCongratulations! You guessed the word correctly: " + word_to_guess)
            break
            
        # 4. Allow the player to guess one letter at a time
        guess = input("Guess a letter: ").strip().lower()
        
        # Input validation
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input. Please guess a single letter.")
            continue
            
        # 7. Prevent duplicate letter guesses
        if guess in guessed_letters:
            print(f"You have already guessed the letter '{guess}'. Try another one.")
            continue
            
        # Add to guessed letters
        guessed_letters.append(guess)
        
        # Check if the guessed letter is in the word
        if guess in word_to_guess:
            print(f"Good job! '{guess}' is in the word.")
        else:
            # 5. Limit incorrect guesses to 6
            remaining_attempts -= 1
            # 6. Show the number of remaining attempts after each wrong guess
            print(f"Sorry, '{guess}' is not in the word.")
            print(f"Remaining attempts: {remaining_attempts}")
            
    # 9. Display a losing message and reveal the correct word when attempts reach zero
    if remaining_attempts == 0:
        print("\nGame Over! You've run out of attempts.")
        print(f"The correct word was: {word_to_guess}")

if __name__ == "__main__":
    play_hangman()
