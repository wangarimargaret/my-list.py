# Question  1: Create an empty list
my_list = []
# Explanation: I initialize an empty list called 'my_list'. This is the starting point for storing elements.

# Question 2: Append elements 10, 20, 30, 40
my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)
# Explanation: The 'append()' method adds elements to the end of the list, one at a time.

# Question 3: Insert the value 15 at the second position
my_list.insert(1, 15)
# Explanation: The 'insert(index, value)' method places the value 15 at index 1 (second position).
# The list now becomes: [10, 15, 20, 30, 40]

# Question 4: Extend the list with another list [50, 60, 70]
my_list.extend([50, 60, 70])
# Explanation: The 'extend()' method adds all elements from the given list to the end of 'my_list'.
# The list now becomes: [10, 15, 20, 30, 40, 50, 60, 70]

# Question 5: Remove the last element from the list
my_list.pop()
# Explanation: The 'pop()' method removes the last element by default.
# The list now becomes: [10, 15, 20, 30, 40, 50, 60]

# Question 6: Sort the list in ascending order
my_list.sort()
# Explanation: The 'sort()' method rearranges the list elements from smallest to largest.

# Question 7: Find and print the index of the value 30
index_of_30 = my_list.index(30)
print("The index of 30 is:", index_of_30)
# Explanation: The 'index(value)' method returns the position of the first occurrence of the value.