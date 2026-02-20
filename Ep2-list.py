"""List Declaration"""
lst = [0] * 5
# print(lst)

"""Accessing List"""
numbers = [1, 2, 3, 4, 5, 6, 7]
# print(numbers[-3])
# [start: end : step]
short_nums = numbers[::-1]
# print(short_nums)

"""Unpacking List"""
# nums = [1, 2, 3, 4, 5]
# first, second, *other_element = nums
# print("First", first)
# print("Second", second)
# print("Other", other_element)
# print(*nums)

"""Loop over List"""
nums = [10, 20, 30, 40, 50]

# for i in range(len(nums)):
#     print(nums[i])

# for num in nums:
#     print(num)

# for idx, num in enumerate(nums):
#     print(f"Index: {idx} val: {num}")

# for i in range(len(nums)):
#     print(nums[-i])# -1 x

# for i in reversed(range(len(nums))):
#     print(nums[i])

# for num in reversed(nums):
#     print(num)


"""Adding & Removing Items"""
# arr = []
# print(len(arr))
# arr.append(100)
# print(len(arr))
# print(arr)
# arr.append(100)
# print(len(arr))
# print(arr)
# arr.append(100)
# print(len(arr))
# print(arr)
# arr.append(100)
# print(len(arr))
# print(arr)

# arr = [-1] * 5
# arr[0] = 10
# print(arr)

arr = [10, 20, 30, 40, 50]
# arr.insert(1, 100)
# print(arr)

del arr[1:4]
print(arr)
