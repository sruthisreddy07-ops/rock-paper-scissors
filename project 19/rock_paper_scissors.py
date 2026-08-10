# Rock Paper Scissors Game

import random

print("===== Rock Paper Scissors =====")
print("1. Rock")
print("2. Paper")
print("3. Scissors")

choice = int(input("Enter your choice (1-3): "))

computer = random.randint(1, 3)

if choice == 1:
    player = "Rock"
elif choice == 2:
    player = "Paper"
elif choice == 3:
    player = "Scissors"
else:
    print("Invalid choice")
    exit()

if computer == 1:
    computer_choice = "Rock"
elif computer == 2:
    computer_choice = "Paper"
else:
    computer_choice = "Scissors"

print("You chose:", player)
print("Computer chose:", computer_choice)

if choice == computer:
    print("Result: Draw")

elif (choice == 1 and computer == 3) or \
     (choice == 2 and computer == 1) or \
     (choice == 3 and computer == 2):
    print("Result: You Win!")

else:
    print("Result: Computer Wins!")