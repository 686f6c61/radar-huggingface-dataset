# HeOCR/heocr-reader-handwriting-full

## Resumen

heocr-reader-handwriting-full es un modelo de reconocimiento de escritura manuscrita (HTR, *handwriting text recognition*) para hebreo, desarrollado por HeOCR. Lee una unica linea manuscrita de hebreo y devuelve la secuencia de caracteres en el orden en que aparecen en la pagina. La version aqui descrita es la v1.2 de la rama *full*, una variante entrenada con todos los conjuntos abiertos disponibles para esa compilacion, incluidos los conjuntos de referencia publicos Pinkas DEV y Pinkas TEST.

El modelo emplea una red HTR-VT (convoluciones y un transformer de vision) con salida CTC, entrenada desde inicializacion aleatoria y cuantizada a 8 bits en las capas MatMul. Se distribuye como un unico fichero ONNX de 47.218.690 bytes que se ejecuta con ONNX Runtime sobre un procesador convencional, sin necesidad de GPU. La salida son log-probabilidades CTC sobre 54 caracteres y un token en blanco, que se decodifican con un haz de 12 fusionado con un modelo de caracteres de orden seis y un prior de palabras.

La particularidad de esta version es que es **no medida** (*unmeasured*): el autor declara explicitamente que no se ha evaluado ni se evaluara en ningun conjunto, porque entreno con paginas de los conjuntos de referencia publicos. Para estimaciones de rendimiento debe usarse la version medida heocr-reader-handwriting v1.2, de la que esta hereda receta y ajustes. Es relevante para quienes trabajan con patrimonio documental hebreo y necesitan el lector que ha visto mas escritura manuscrita real, aceptando que no existe una cifra publicada propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR-VT (convoluciones y transformer de vision) con salida CTC |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagen de una linea; anchura hasta 2048 px, multiple de 4) |
| Tipos de cuantizacion | int8 dinamica en las capas MatMul (pesos de matriz en 8 bits) |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-full-v1.2.onnx`) |

## Arquitectura y entrenamiento

La red es una HTR-VT: una pila de capas convolucionales seguida de un transformer de vision, con cabeza de salida CTC. Se entreno desde inicializacion aleatoria en cuatro pasos, con las mismas semillas, numero de pasos, tasas de aprendizaje y reglas de muestreo que la v1.2 medida; la unica diferencia es que el conjunto de lineas historicas reales es mayor, por lo que cada linea se muestrea menos veces. La proporcion de lineas reales frente a generadas se mantiene identica a la de v1.2 en cada paso.

Los datos de entrenamiento incluyen lineas de paginas TRAIN de NorHand v3 (Biblioteca Nacional de Noruega, CC BY 4.0) y de Belfort (CC BY 4.0), 43.588 lineas hebreas de fuentes abiertas de HeOCR (HeOCR/handwriting-line-pairs v1.0.0, capa CC0) y 977 lineas de The Pinkas Dataset: 557 lineas de paginas TRAIN de HeOCR, 154 lineas de paginas DEV (105_2, 112_1, 121_1, 121_2, 127_1) y 266 lineas de las paginas oficiales TEST del editor (132_1 a 134_2). Ademas se emplean 64.000 lineas generadas por el generador de escritura manuscrita moderna de HeOCR (80% de los muestreos) junto con las 977 lineas de Pinkas (20%). Las paginas se recortaron a lineas siguiendo los poligonos PAGE del editor, se convirtieron a gris y las etiquetas se normalizaron a Unicode NFC con espacios colapsados.

La entrada del modelo es `pixels`, una linea en escala de grises con forma `[1, 1, 64, width]`, donde `width` es multiplo de 4 hasta 2048 y los valores son `1 - pixel/255`. La salida es `logprobs`, log-probabilidades CTC sobre 54 caracteres y un blanco. La decodificacion usa un haz de 12 fusionado con `heocr_lines_handwriting.alphabet.json` y `heocr_lines_handwriting.priors.json.gz` (modelo de caracteres de orden seis y prior de palabras de v1.2, con los textos de las lineas de Pinkas anadidas contabilizados).

## Capacidades

- Reconocimiento de escritura manuscrita hebrea linea a linea (HTR), con salida de texto en el orden de lectura de la pagina.
- Decodificacion CTC con haz de 12 y fusion con modelo de lenguaje de caracteres y prior de palabras para mejorar la coherencia ortografica.
- Entrada de imagen en escala de grises normalizada, con anchura flexible hasta 2048 px.
- Ejecucion en CPU mediante ONNX Runtime, sin dependencia de GPU.
- Entrenado con datos historicos (Pinkas, NorHand, Belfort) y escritura moderna generada, lo que cubre tanto manuscritos historicos como caligrafia moderna.
- No soporta *tool calling*, agentes, vision general, audio ni razonamiento multimodal: es un modelo especializado de OCR/HTR de una sola linea.
- Capacidad multilingue limitada al hebreo (los datos auxiliares de NorHand y Belfort se usan para preentrenamiento, no como idiomas de salida).

## Casos de uso

- Digitalizacion de archivos historicos hebreos: el modelo procesa lineas recortadas de manuscritos digitalizados y devuelve transcripciones que pueden indexarse en un buscador documental. Es adecuado porque se entreno con lineas historicas reales de Pinkas y otros corpus patrimoniales.
- Proyectos de genealogia y patrimonio familiar: transcripcion de cartas, registros y cuadernos manuscritos en hebreo para su conservacion y consulta. La ejecucion en CPU permite desplegarlo en equipos modestos de archivo.
- Pipeline de OCR por lineas en servidores sin GPU: al ser un ONNX de 47 MB que corre con ONNX Runtime sobre procesador, se integra en servicios de digitalizacion masiva donde no hay aceleradores disponibles.
- Extraccion de texto para corpus linguisticos: generacion de transcripciones alineadas con imagenes de linea para entrenar o evaluar otros modelos de HTR hebreo, usando la salida CTC y los ficheros de alfabeto y priors.
- Investigacion en HTR: punto de partida o referencia para experimentos de reconocimiento de escritura hebrea, dado que el autor publica la receta de entrenamiento en cuatro pasos y los conjuntos empleados.
- Procesamiento en el borde o en local: al no requerir GPU ni servicios externos, puede ejecutarse en estaciones de trabajo de investigadores que necesitan procesar documentos sensibles sin enviarlos a la nube.
- Mejora de accesibilidad documental: conversion de manuscritos hebreos a texto seleccionable y legible por lectores de pantalla, con la salvedad de que la calidad debe validarse contra la version medida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que el modelo es *unmeasured*: no se ha puntuado en ningun conjunto (ni en el sitio de HeOCR ni en ninguna clasificacion) y no se comparara en los benchmarks de HeOCR. Las cifras publicadas de la version medida heocr-reader-handwriting v1.2, disponibles en la pagina de benchmarks de HeOCR, son la estimacion esperada (probablemente conservadora) para este modelo, pero no son cifras propias de esta version.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con ONNX Runtime podria usarse, pero no es el escenario previsto.
- Cabe en GPU de consumo: si, aunque no es necesario; el fichero ONNX ocupa unos 47 MB.
- Opciones de despliegue: ONNX Runtime (principal), con el lector de referencia heocr/ocr/handwriting_reader.py del repositorio de HeOCR para la decodificacion con haz y priors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto/entrada | Licencia | Estado de evaluacion |
|---|---|---|---|---|---|
| heocr-reader-handwriting-full v1.2 | HTR linea, ONNX int8 | hebreo | imagen de linea hasta 2048 px | Apache 2.0 | no medido |
| heocr-reader-handwriting v1.2 | HTR linea | hebreo | imagen de linea | Apache 2.0 | medido en benchmarks HeOCR |
| Kraken (motor generico HTR) | HTR por lineas con modelos entrenables | multilingue | imagen de linea | segun modelo | variable |

La comparacion directa con la version medida v1.2 es la mas relevante: comparten arquitectura, receta y ficheros de decodificacion, y solo difiere el conjunto de lineas reales de entrenamiento (la *full* incluye paginas DEV y TEST de Pinkas). No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer comparaciones numericas.

## Limitaciones y advertencias

- Modelo no medido: no existe ninguna cifra de rendimiento propia y el autor prohibe compararlo en los benchmarks de HeOCR. Cualquier estimacion debe tomarse de la version medida v1.2.
- Inelegible permanentemente para evaluacion en Pinkas DEV, Pinkas TEST, CHURRO-DS, filas METATR derivadas de Pinkas y los conjuntos de escritura del personal de HeOCR, porque entreno con paginas de esos conjuntos.
- Contaminacion de datos conocida: incluye 154 lineas de paginas DEV y 266 lineas de paginas TEST oficiales de Pinkas, por lo que sus resultados en esos conjuntos estarian inflados y no son validos.
- Especializado en hebreo y en una sola linea: no procesa parrafos ni paginas completas de una vez; requiere un paso previo de segmentacion por lineas.
- Entrada restringida a imagenes en gris normalizadas (`1 - pixel/255`) con anchura multiplo de 4 hasta 2048 px; fuera de ese formato el rendimiento puede degradarse.
- Riesgo de error en caracteres ambiguos y en caligrafias muy alejadas de los datos de entrenamiento; la decodificacion con priors puede introducir sesgo hacia palabras frecuentes del corpus.
- Licencia Apache 2.0 permite uso comercial, pero debe citarse adecuadamente The Pinkas Dataset (ICDAR 2019), NorHand v3 y Belfort segun sus licencias CC BY 4.0.
- Los conjuntos ivrit.ai hebrew-handwriting-ocr-benchmark y el conjunto F de escritura infantil de HeOCR no estan incluidos en esta version; se incorporaran en la siguiente version *full*.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-full
- Version medida v1.2: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Codigo del lector (decodificacion): https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Dataset HeOCR/handwriting-line-pairs: https://huggingface.co/datasets/HeOCR/handwriting-line-pairs
- The Pinkas Dataset (Zenodo): https://doi.org/10.5281/zenodo.3569694
- Paper The Pinkas Dataset (ICDAR 2019): https://doi.org/10.1109/ICDAR.2019.00122
- NorHand v3 (Zenodo): https://zenodo.org/records/10255840
- Belfort (Zenodo): https://zenodo.org/records/8041668
