import random 

#generate a random number between 1 and 50 

guess_number = random.randint(1,50)

print("Welcome to Number Guessing Game")

print("Pick a number between 1 and 50") 

attempts = 0 

max_attempts = 3

while attempts < max_attempts :


    user_guess = int(input("Enter your guess number :"))

    attempts = attempts + 1 

    if user_guess > guess_number:
        print("Your guess is too high . Try Again :")

    elif user_guess < guess_number:
        print("Your guess is too low . Try Again :")

    else:
        print("Congratulations You guessed the correct number.")
        print("Number of attempts:", attempts)
        break 


if user_guess != guess_number and attempts == max_attempts :
    print("Sorry you have used your attempts. The correct number was", guess_number)






