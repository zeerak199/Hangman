import random

word_list = ["apple", "banana", "orange", "grapes", "mango"]
secret_word = random.choice(word_list)

guessed_letters = []
lives = 6

display_word = ""
for letter in secret_word:
    display_word += "-"

while lives > 0:
    print("\nWord:", display_word)
    print("Lives left:", lives)

    guess = input("Guess a letter: ")

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        lives -= 1

    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter
        else:
            display_word += "-"

    if "-" not in display_word:
        print("\nCongratulations! You won!")
        print("The word was:", secret_word)
        break

if lives == 0:
    print("\nGame Over!")
    print("The word was:", secret_word)
