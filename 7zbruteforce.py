import subprocess
import sys
from string import ascii_letters
from string import digits
numChars = 16;
def main():
	if(len(sys.argv)!=3):
		print("uh...")
		return
	archive = sys.argv[1]
	test([], archive);
def arr_text(array):
	result = "";
	i = 0;
	while i < len(array):
		result += (ascii_letters+digits)[array[i]]
		i+=1
	return result;
def increase_arr(arr):
	arr[0]+=1;
	i = 1;
	while i-1 < len(arr) and arr[i-1] >= len(ascii_letters+digits):
		arr[i-1]=0;
		if i == numChars:
			return [];
		if len(arr) <= i:
			arr += [0]; # += ?
			print("increased len to "+len(arr));
			return arr;
		arr[i]+=1;
		i+=1;
	return arr;
	
def test(arr, archive):
	if(len(arr) == 0):
		arr = [0];
	while(len(arr)!=0):
		test_string = arr_text(arr);
		stdout = subprocess.call(
			"7z t -p'{0}' {1}".format(test_string, archive), 
			stderr=subprocess.DEVNULL, 
			stdout=subprocess.DEVNULL, 
			shell=True
		)
		if stdout == 0:
			print("Password found: " + test_string)
			return 1;
		arr = increase_arr(arr);
		if (len(arr)==0):
			print("failed.")
			return 0;
	return 0;

if __name__ == "__main__":
	if len(sys.argv) == 3:
		main()
	else:
		print("missing args")
