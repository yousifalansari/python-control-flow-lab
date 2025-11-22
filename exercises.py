# Exercise 0: Example
#
# This is a practice exercise to help you understand how to write code "inside" a provided Python function.
#
# We'll create a function that checks a condition and prints a specific greeting message based on that condition.
#
# Requirements:
# - The function is named `print_greeting`.
# - Inside the function, declare a variable `python_is_fun` and set it to `True`.
# - Use a conditional statement to check if `python_is_fun` is `True`.
# - If `python_is_fun` is `True`, print the message "Python is fun!"

def print_greeting():
    # Your code goes here. Remember to indent!
    python_is_fun = True
    if python_is_fun:
        print("Python is fun!")

# Call the function
print("Exc0:")
print_greeting()


# Exercise 1: Vowel or Consonant
#
# Write a Python function named `check_letter` that determines if a given letter
# is a vowel or a consonant.
#
# Requirements:
# - The function should prompt the user to enter a letter (a-z or A-Z) and determine its type.
# - It should handle both uppercase and lowercase letters.
# - If the letter is a vowel (a, e, i, o, u), print: "The letter x is a vowel."
# - If the letter is a consonant, print: "The letter x is a consonant."
# - Replace 'x' with the actual letter entered by the user.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Utilize the `in` operator to check for vowels.
# - Ensure to provide feedback for non-alphabetical or invalid entries.

def check_letter():
    letter = input("Enter a single letter (a-z or A-Z): ")

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid input. Please enter a single alphabet letter.")
        return

    lower_case_letter = letter.lower()

    if lower_case_letter in 'aeiou':
        print(f"The letter {letter} is a vowel.")
    else:
        print(f"The letter {letter} is a consonant.")

# Call the function
print("Exc1:")
check_letter()

# Exercise 2: Old enough to vote?
#
# Write a Python function named `check_voting_eligibility` that determines if a user is old enough to vote.
# Fill in the logic to perform the eligibility check inside the function.
#
# Function Details:
# - Prompt the user to input their age: "Please enter your age: "
# - Validate the input to ensure the age is a possible value (no negative numbers).
# - Determine if the user is eligible to vote. Set a variable for the voting age.
# - Print a message indicating whether the user is eligible to vote based on the entered age.
#
# Hints:
# - Use the `input()` function to capture the user's age.
# - Use `int()` to convert the input to an integer. Ensure to handle any conversion errors gracefully.
# - Use a conditional statement to check if the age meets the minimum voting age requirement.

def check_voting_eligibility():
    age = int(input("Please enter your age: "))

    if age < 0:
        print("Invalid input. Please enter a postive number.")
        return
    
    voting_age = 18

    if age >= 18:
        print("You are eligble to vote!")
    else:
        print("Better luck next time! (You are not eligible to vote)")


# Call the function
print("Exc2:")
check_voting_eligibility()

# Exercise 3: Calculate Dog Years
#
# Write a Python function named `calculate_dog_years` that calculates a dog's age in dog years.
# Fill in the logic to perform the calculation inside the function.
#
# Function Details:
# - Prompt the user to enter a dog's age: "Input a dog's age: "
# - Calculate the dog's age in dog years:
#      - The first two years of the dog's life count as 10 dog years each.
#      - Each subsequent year counts as 7 dog years.
# - Print the calculated age: "The dog's age in dog years is xx."
# - Replace 'xx' with the calculated dog years.
#
# Hints:
# - Use the `input()` function to capture user input.
# - Convert the string input to an integer using `int()`.
# - Apply conditional logic to perform the correct age calculation based on the dog's age.

def calculate_dog_years():
    dog_age = int(input("Input a dog's age: "))

    if dog_age > 2:
        dog_age_in_dog_years = (2*10) + (7*(dog_age -2))
        print(f"The dog's age in dog years is {dog_age_in_dog_years}")
    elif dog_age <= 2 and dog_age > 0:
        dog_age_in_dog_years = dog_age * 10
        print(f"The dog's age in dog years is {dog_age_in_dog_years}")
    else:
        print("Invalid dog age, please enter a postive number.")


# Call the function
print("Exc3:")
calculate_dog_years()


# Exercise 4: Weather Advice
#
# Write a Python script named `weather_advice` that provides clothing advice based on weather conditions.
#
# Requirements:
# - The script should prompt the user to enter if it is cold (yes/no).
# - Then, ask if it is raining (yes/no).
# - Use logical operators to determine clothing advice:
#   - If it is cold AND raining, print "Wear a waterproof coat."
#   - If it is cold BUT NOT raining, print "Wear a warm coat."
#   - If it is NOT cold but raining, print "Carry an umbrella."
#   - If it is NOT cold AND NOT raining, print "Wear light clothing."
#
# Hints:
# - Use logical operators (`AND`, `OR`, `NOT`) in your if statements to handle multiple conditions.

def weather_advice():
    cold_question =  input("Is the weather cold? (yes/no): ").strip().lower()
    if cold_question not in ("yes", "no"):
        print("Please enter a valid input, 'yes' or 'no' only")
        return
    is_cold = True if cold_question == "yes" else False
    raining_question = input("Is it raining? (yes/no): ").strip().lower()
    if raining_question not in ("yes", "no"):
        print("Please enter a valid input, 'yes' or 'no' only")
        return
    is_raining = True if raining_question == "yes" else False

    if is_cold and is_raining:
        print("Wear a waterproof coat.")
    elif is_cold and not is_raining:
        print("Wear a warm coat.")
    elif not is_cold and is_raining:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")



# Call the function
print("Exc4:")
weather_advice()


# Exercise 5: What's the Season?
#
# Write a Python function named `determine_season` that figures out the season based on the entered date.
#
# Requirements:
# - The function should first prompt the user to enter the month (as three characters): "Enter the month of the year (Jan - Dec):"
# - Then, the function should prompt the user to enter the day of the month: "Enter the day of the month:"
# - Determine the current season based on the date:
#      - Dec 21 - Mar 19: Winter
#      - Mar 20 - Jun 20: Spring
#      - Jun 21 - Sep 21: Summer
#      - Sep 22 - Dec 20: Fall
# - Print the season for the entered date in the format: "<Mmm> <dd> is in <season>."
#
# Hints:
# - Use 'in' to check if a string is in a list or tuple.
# - Adjust the season based on the day of the month when needed.
# - Ensure to validate input formats and handle unexpected inputs gracefully.

def determine_season():
    months = ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
    month = input("Enter the month of the year (Jan - Dec): ").strip().lower()
    
    if len(month) != 3 or month not in months:
        print("Please enter each month as three letters, Ex: Jan, Feb, Dec, Mar, etc.")
        return
    
    day = input("Enter day of the month: ").strip()
    if not day.isdigit():
        print("Please enter a valid numeric day.")
        return
    
    day = int(day)
    if day <= 0 or day > 31:
        print("Please enter a valid day, 1-31 only.")
        return

    month_num = months.index(month) + 1

    if (month == "dec" and day >= 21) or (month_num < 3) or (month == "mar" and day <= 19):
        season = "Winter"
    elif (month == "mar" and day >= 20) or (month_num < 6) or (month == "jun" and day <= 20):
        season = "Spring"
    elif (month == "jun" and day >= 21) or (month_num < 9) or (month == "sep" and day <= 21):
        season = "Summer"
    else:
        season = "Fall"

    print(f"{month.title()} {day:02d} is in the {season}.")

# call the function
print("Exc5:")
determine_season()



