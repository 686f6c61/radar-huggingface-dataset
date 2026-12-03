# baobabtech/millid-medium-v1

## Resumen

MillID medium v1 es un modelo de identificacion de idioma (language identification) desarrollado por Baobab Tech. Su funcion es determinar el idioma y el sistema de escritura de un fragmento de texto, desde una celda de tabla hasta un parrafo completo, entre 1.641 etiquetas que combinan ISO 639-3 (idioma) e ISO 15924 (escritura): 1.550 idiomas escritos en 56 sistemas de escritura, mas 37 etiquetas para texto en una escritura cuyo idioma no puede determinar.

El modelo tiene 115,0 millones de parametros y se distribuye principalmente como un archivo ONNX de 455 MB, lo que permite ejecutarlo sin PyTorch ni un servidor, tanto en Python (NumPy) como en JavaScript (Node y navegadores). Es la talla intermedia de una familia de tres modelos (tiny v1.5, medium v1 y large v1.5) que comparten el mismo conjunto de etiquetas, de modo que cambiar de talla no requiere modificar el codigo.

Su relevancia radica en dos aspectos: cubre un numero muy elevado de idiomas, muchos de ellos de bajos recursos, y esta disenado especificamente para texto corto (un cuarto de sus datos de entrenamiento son pasajes de 20 a 80 caracteres, la longitud tipica de un encabezado o una celda de tabla), donde la identificacion de idioma resulta mas dificil. Ademas, al leer bytes UTF-8 en lugar de tokens, ninguna escritura queda fuera del vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con stem convolucional, 12 bloques, dimension 768, 12 cabezas de atencion |
| Parametros totales | 114.989.883 (115,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Hasta 255 bytes por pasaje; documentos de cualquier longitud mediante ventanas con `identify_document` |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 1.550 idiomas en 56 sistemas de escritura, mas 37 etiquetas `und_
