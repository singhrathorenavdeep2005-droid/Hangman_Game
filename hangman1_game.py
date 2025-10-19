import random

word_list = ["apple", "beautiful", "potato", "cherry", "mango"]
lives = 6
chosen_word = random.choice(word_list)
display = []

for i in range(len(chosen_word)):
    display += '_'

print(" ".join(display))
game_over = False

while not game_over:
    guessed_letter = input("Guess a letter: ").lower()

    if guessed_letter in chosen_word:
        for position in range(len(chosen_word)):
            letter = chosen_word[position]
            if letter == guessed_letter:
                display[position] = guessed_letter
    else:
        print("❌ Wrong guess!")
        lives -= 1
        print(f"Lives left: {lives}")
        if lives == 0:
            game_over = True
            print("\n💀 You lose! The word was:", chosen_word)

    print(" ".join(display))

    if '_' not in display:
        game_over = True
        print("\n🎉 You win! The word was:", chosen_word)
