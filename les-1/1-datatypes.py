# %%
# Question 1
# A customer buys two products and wants to know which one is more
# expensive. Ask for the prices of both products and print whether the first
# product is more expensive than the second (just `True` or `False` is
# sufficient).

def exercise_1():
    price1 = float(input("Enter the price of the first product: "))
    price2 = float(input("Enter the price of the second product: "))
    print(price1 > price2)


# %%
# Question 2
# Someone wants to check whether they are legally an adult. Ask for the
# user's age, and print whether the age is 18 or higher.

def exercise_2():
    age = int(input("Enter your age: "))
    print(age >= 18)


# %%
# Question 3
# A sensor has not sent any data yet. Store the sensor value as None and
# print whether it currently has data. Then assign a numeric value to the
# sensor and print again whether it has data. Try to predict the output before
# running the code. Hint: to check if it currently has data, check if the value
# is not equal to None.

def exercise_3():
    sensor = None
    print(sensor != None)
    sensor = 42.5
    print(sensor != None)

# %%
# Question 4
# What do you think happens if you convert any number (float or integer) to
# a boolean with `bool()`? Try it for different numbers and see if you can spot
# a pattern.

def exercise_4():
    print(bool(0))
    print(bool(1))
    print(bool(-1))
    print(bool(0.0))
    print(bool(3.14))

# %%
# Question 5
# Two temperature measurements are taken outside. Check if they are in an
# acceptable range from each other (e.g. only have a difference of max 0.5 ºC).
# Hint: you can use `abs(temp1 - temp2)` to get the absolute difference.

def exercise_5():
    temp1 = float(input("Enter the first temperature: "))
    temp2 = float(input("Enter the second temperature: "))
    print(abs(temp1 - temp2) <= 0.5)
