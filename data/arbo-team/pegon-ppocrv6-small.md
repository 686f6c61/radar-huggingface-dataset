# arbo-team/pegon-ppocrv6-small

## Resumen

Pegon PP-OCRv6 Small es un modelo de reconocimiento optico de caracteres (OCR) especializado en texto de una sola linea escrito en escritura pegon, la adaptacion del alfabeto arabe utilizada historicamente para escribir javanes e indonesio. Lo desarrolla el equipo ARBO (arbo-team) y se distribuye bajo licencia Apache 2.0. El modelo parte de `medyas/arabic_PP-OCRv6_small_rec`, un reconocedor arabe de PP-OCRv6, y se ha afinado para emitir texto pegon en Unicode canonico, incluyendo grafemas propios como چ, ڠ, ڤ, ڬ y ڽ.

La relevancia practica esta en la digitalizacion de manuscritos y libros tradicionales (kitab) en pegon, un material escasamente cubierto por los OCR comerciales y por los modelos arabes genericos. El modelo es deliberadamente ligero: 12 MB en formato ONNX, pensado para ejecucion en CPU, movil y dispositivos de borde, lo que facilita el despliegue en escenarios con recursos limitados.

Tecnicamente es una red convolucional-recurrente-ligera (PPLCNetV4 + LightSVTR + CTCHead) con 749 clases de salida, entrada de imagen de una linea de 48 pixeles de alto y anchura variable hasta 480. Su ambito es acotado: reconocimiento de linea ya recortada, no deteccion ni segmentacion de pagina completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PPLCNetV4 (small) + LightSVTR + CTCHead |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR de linea; entrada de imagen 3x48xW, W recomendada 480) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX de 12 MB y pesos Paddle) |
| Idiomas soportados | javanes (jv), indonesio (id), arabe (ar, como base del script) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 14), Paddle Inference y checkpoint Paddle (`best_accuracy.pdparams`) |

## Arquitectura y entrenamiento

El modelo combina un extractor de caracteristicas convolucional PPLCNetV4 en su variante small con un cabezal LightSVTR y una capa CTC para decodificacion secuencia-a-secuencia sin alineamiento explicito. La salida tiene 749 clases: token blank, 747 caracteres del diccionario y espacio. La entrada es una imagen BGR normalizada con `(img / 255.0 - 0.5) / 0.5`, en formato `[N, 3, 48, W]`, con relleno a la derecha hasta W=480.

El afinado se realizo sobre lineas sinteticas de estilo kitab en pegon, segun indica la model card, y el conjunto de validacion empleado para las metricas tambien es sintetico (2.500 lineas de 2 a 5 palabras y hasta 38 caracteres). No se detalla en la informacion disponible el volumen total de datos de entrenamiento, la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (no procede en un OCR, pero no se confirma). El dataset declarado en los metadatos es `wikimedia/wikipedia`, presumiblemente como fuente de texto para generar las lineas sinteticas.

## Capacidades

- Reconocimiento de texto pegon en Unicode canonico a partir de imagenes de linea recortadas.
- Emision de grafemas pegon especificos (چ U+0686, ڠ U+06A0, ڤ U+06A4, ڬ U+06AC, ڽ U+06BD, ٓ U+0653).
- Procesamiento de lineas de 2 a 5 palabras y hasta 38 caracteres en el rango evaluado.
- Ejecucion en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Integracion en pipelines OCR de dos etapas junto a un detector de lineas (por ejemplo, PP-OCRv5 det).
- Cobertura multilingue limitada al ambito pegon (javanes e indonesio) con base arabe.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.

## Casos de uso

- Digitalizacion de manuscritos y libros kitab en pegon: el modelo convierte lineas recortadas de escaneos historicos en texto Unicode editable, lo que permite indexar y buscar en corpus que hasta ahora solo existian en papel.
- Construccion de un pipeline OCR completo: combinado con un detector de lineas como PP-OCRv5 det, se puede procesar una pagina completa detectando lineas y pasandolas una a una al reconocedor.
- Archivo y preservacion digital en bibliotecas y centros de estudios islamicos del sudeste asiatico: el bajo coste computacional permite procesar grandes volumenes en servidores sin GPU.
- Aplicaciones moviles de traduccion o lectura asistida: los 12 MB en ONNX caben en un dispositivo movil y permiten reconocimiento en el propio terminal sin conexion.
- Investigacion linguistica y corpus: generacion de transcripciones para estudios de lexico y ortografia pegon a partir de fuentes digitalizadas.
- Herramientas de accesibilidad y educacion: conversion de materiales docentes en pegon a texto digital para su uso en plataformas de aprendizaje.
- Digitalizacion de documentos administrativos o religiosos en indonesio con influencia arabe, siempre que el texto emplee grafia pegon.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card, medidos sobre validacion sintetica de estilo kitab:

| Metrica | Valor |
|---|---|
| Exactitud de linea exacta (validacion) | 66,88 % |
| Distancia de edicion normalizada (validacion) | 0,9660 |
| Precision de caracter en prueba de humo ONNX Runtime (5 lineas) | 98,15 % |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el caso habitual; el modelo esta pensado para CPU. En GPU el consumo es minimo (12 MB de pesos ONNX).
- GPU recomendadas: cualquiera con soporte ONNX Runtime o Paddle; no requiere GPU dedicada. Funciona en A100, H100, RTX 4090 o GPUs integradas sin problema.
- Cabe en cualquier GPU de consumo e incluso en CPU de movil o dispositivos de borde.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider o CUDAExecutionProvider), Paddle Inference, y conversion a otros runtimes ONNX compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano (12 MB) se espera latencia de milisegundos por linea en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas/script | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| arbo-team/pegon-ppocrv6-small | OCR linea (PPLCNetV4 + LightSVTR) | pegon (jv, id) | 12 MB ONNX | Apache 2.0 | Afinado especifico para pegon |
| medyas/arabic_PP-OCRv6_small_rec | OCR linea PP-OCRv6 | arabe | no disponible | no disponible | Modelo base; cubre arabe vocalizado |
| PP-OCRv5 det (deteccion) | Detector de lineas | multilingue | no disponible | no disponible | Complementario, no sustituto: detecta lineas para este reconocedor |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce lineas individuales ya recortadas; no detecta ni segmenta paginas completas. Requiere un detector upstream.
- Entrenado sobre lineas sinteticas de estilo kitab sin harakat (diacriticos arabes completos); para arabe clasico vocalizado conviene usar el modelo base o reentrenar con corpus mixto.
- La exactitud de linea exacta en validacion es del 66,88 %, lo que implica que una de cada tres lineas puede contener errores; la distancia de edicion normalizada de 0,9660 sugiere que los errores son de pocos caracteres, pero exige revision humana en produccion.
- La validacion se realizo sobre datos sinteticos, no sobre escaneos reales; el rendimiento en documentos historicos reales puede diferir y no esta documentado.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse con texto derivado de Wikipedia y lineas sinteticas puede tener menor cobertura de variantes ortograficas o caligraficas minoritarias.
- Riesgo de alucinacion: en OCR, el riesgo se traduce en sustituciones o inserciones de caracteres plausibles; conviene validar con diccionarios o modelos de lenguaje en tareas criticas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones propias que conviene verificar antes de redistribuir.
- No apto para tareas de razonamiento, generacion libre, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbo-team/pegon-ppocrv6-small
- Modelo base: https://huggingface.co/medyas/arabic_PP-OCRv6_small_rec
- Codigo de entrenamiento y exportacion: https://github.com/ARBO-TEAM/pegon-ppocrv6-small
- Dataset declarado: https://huggingface.co/datasets/wikimedia/wikipedia
