import random

number = random.randint(1,100)

attempts = 0

print('Welcome to Number Guessing Game')
print('Guess the number between 1 and 100')

while True:

    print('Enter your guessing number :')

    guess = int(input())
    attempts+=1

    if guess  < number:
        print('Too Low... Think High')

    elif guess > number:
        print('Too High... Think Low')

    else:
        print('Congratulations! The Guessed number is correct')
        print('No of Attempts : ', attempts)
        break