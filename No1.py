# Generate a random number
import random

number_to_guess = random.randint(1, 100)
tries = 0

# Loop
while True:
    try:
        guess = int(input("Guess a number between 1 and 100: "))  
        tries += 1

        if guess < number_to_guess:
            print("Too low!") 

        elif guess > number_to_guess:
            print("Too high!")

            

        else:
            print(f"Well done! You got it in {tries} tries.")
            break 


    except ValueError:
        print("Enter a valid number.") 

 
  # Ask the user to guess the number


  # IF not a valid number 
  #   Print an error 
  # If number < guess
  #    Print too low
  # If number > guess
  #    Print too high
  # Else 
  #   Print well done





