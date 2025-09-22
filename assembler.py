# Sarah Simbulan
# I pledge my honor that I have abided by the Stevens Honor System.

class CPUAssembler:
    
    def __init__(self):
        self.instructions = {
            "ADD": self.encode_add,
            "SUB": self.encode_sub,
            "LDR": self.encode_ldr,
            "STR": self.encode_str
        }

    def encode_add(self, destination, source1, source2):
        offset = "00000000"
        src2_reg = "00"
        dest_reg = format(int(destination[1]), '02b')
        src1_reg = format(int(source1[1]), '02b')
        if "X" in source2:
            opcode = "001"
            src2_reg = format(int(source2[1]), '02b')
        else:
            opcode = "000" 
            offset = format(int(source2), '08b')
        return opcode + offset + src2_reg + src1_reg + dest_reg

    def encode_sub(self, destination, source1, source2):
        offset = "00000000"
        src2_reg = "00"
        dest_reg = format(int(destination[1]), '02b')
        src1_reg = format(int(source1[1]), '02b')
        if "X" in source2:
            opcode = "011"
            src2_reg = format(int(source2[1]), '02b')
        else:
            opcode = "010" 
            offset = format(int(source2), '08b')
        return opcode + offset + src2_reg + src1_reg + dest_reg


    def encode_ldr(self, destination, source1, imm):
        opcode = "110"  
        dest_reg = format(int(destination[1]), '02b')   
        src1_reg = format(int(source1[1]), '02b')
        offset = format(int(imm), '08b')
        return opcode + offset + "00" + src1_reg + dest_reg

    # Encodes the STR instruction (Opcode: 011)
    def encode_str(self, source2, source1, imm):
        opcode = "100" 
        source1_reg = format(int(source1[1]), '02b')  
        source2_reg = format(int(source2[1]), '02b')
        offset = format(int(imm), '08b') 
        return opcode + offset + source2_reg + source1_reg + "00"
    
    def create_text(self, opcodes, filename) :
        file = open(filename, "w")
        file.write("v3.0 hex words addressed\n")
        hex_values = []
        for opcode in opcodes:
            int_value = int(opcode, 2)
            hex_value = hex(int_value)
            hex_values.append(hex_value[2:])
        address = 0
        length = 0
        adr_str = hex(address)
        line = adr_str[2:] + ": "
        for value in hex_values:
            if length == 3:
                file.write(line + "\n")
                address += 3
                adr_str = hex(address)
                length = 0
                line = adr_str[2:] + ": "
            line += value + " "
            length += 1
        if line.strip():
            file.write(line)
        file.close()
    
    def create_data(self, lines, filename):
        file = open(filename, "w")
        file.write("v3.0 hex words addressed\n")
        i = lines.index(".data\n")
        data = lines[i+1:]
        hex_values = []
        for value in data:
            value = value.strip("\n")
            hex_value = hex(int(value))
            hex_values.append(hex_value[2:])
        address = 0
        length = 0
        adr_str = hex(address)
        line = adr_str[2:] + ": "
        for value in hex_values:
            if length == 6:
                file.write(line + "\n")
                address += 6
                adr_str = hex(address)
                length = 0
                line = adr_str[2:] + ": "
            line += value + " "
            length += 1
        if line.strip():
            file.write(line)
        file.close()

    def assemble(self, input_file, output_file1, output_file2):
        opcodes = []
        with open(input_file, "r") as file:
            lines = file.readlines()
        data_index = len(lines)
        text_index = lines.index(".text\n") + 1
        if ".data\n" in lines :
            self.create_data(lines, output_file1)
            data_index = lines.index(".data\n")
        for line in lines[text_index:data_index]:
            temp = line.strip()
            if not temp:
                continue
            parts = line.split(" ")
            instruction = parts[0]
            if instruction in self.instructions:
                opcode = self.instructions[instruction](parts[1], parts[2], parts[3].strip("\n"))
                opcodes.append(opcode)
            else:
                print(f"Error: Invalid instruction {instruction}")
        self.create_text(opcodes, output_file2)

    

if __name__ == "__main__":
    assembler = CPUAssembler() 
    assembler.assemble("assembly.txt", "data.txt", "instructions.txt")
