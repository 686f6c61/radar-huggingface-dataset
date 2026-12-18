# HeOCR/heocr-reader-handwriting

## Resumen

heocr-reader-handwriting v1.4 es un modelo OCR especializado en reconocimiento de lineas manuscritas en hebreo, desarrollado por HeOCR y publicado bajo licencia Apache 2.0. A diferencia de los sistemas OCR genericos basados en transformers grandes, este modelo emplea una arquitectura HTR-VT (reconocimiento de texto manuscrito con vision transformer compacta) con decodificacion CTC, disenada especificamente para inferencia en CPU con un unico archivo ONNX de 47,2 MB.

El modelo resuelve la transcripcion de lineas individuales de escritura manual hebrea, un nicho poco cubierto por los OCR comerciales, que suelen priorizar texto impreso o alfabetos latinos. Se distribuye con cuantizacion dinamica int8 de los pesos matriciales, lo que reduce el tamano del repositorio a 0,2 GB y permite ejecutarlo con ONNX Runtime sin GPU.

Su relevancia actual radica en que forma parte de un pipeline completo de HeOCR: el modelo no segmenta paginas ni detecta layout, sino que procesa recortes de una linea cada vez, delegando la segmentacion al cliente. La version v1.4 incorpora un fine-tune con un 65 % de lineas sinteticas (45 % de tercera generacion y 20 % de lineas conectadas) y un 35 % de escritura real, incluida en capturas alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR-VT (vision transformer para reconocimiento de texto manuscrito) con decodificacion CTC |
| Parametros totales | no disponible (peso del archivo ONNX: 47.218.690 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: imagen de linea de 64 px de alto y anchura divisible por 4, hasta 2048 px) |
| Tipos de cuantizacion | cuantizacion dinamica int8 de los pesos matriciales |
| Idiomas soportados | hebreo (he), yiddish (yi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-v1.4.onnx`) |

## Arquitectura y entrenamiento

El modelo se basa en HTR-VT, una arquitectura de vision transformer orientada a reconocimiento de lineas manuscritas con salida CTC. La entrada es una imagen en escala de grises en formato float32 con forma `[1, 1, 64, width]`, normalizada como `1 - pixel/255`, con anchura divisible por cuatro y un maximo de 2048 pixeles. La salida `logprobs` contiene probabilidades logaritmicas CTC para 54 caracteres mas un simbolo en blanco, en orden visual. La conversion a orden logico y la lectura multi-anchura se delegan al decoder de HeOCR.

El entrenamiento parte de inicializacion aleatoria y el fine-tune de la version v1.4 muestrea un 45 % de lineas sinteticas de tercera generacion, un 20 % de lineas sinteticas conectadas y un 35 % de escritura real, incluidas capturas alternativas. El archivo NOTICE del repositorio detalla las fuentes de entrenamiento, modificaciones, licencias y creditos. El alfabeto y los ficheros de priors de la version v1.0 se mantienen sin cambios. No se ha publicado informacion sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) en lineas individuales de hebreo, con soporte de yiddish.
- Transcripcion de imagenes en escala de grises a texto mediante decodificacion CTC.
- Lectura multi-anchura mediante el decoder de HeOCR, que combina salidas a distintas resoluciones y convierte del orden visual al orden logico.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Ejecucion con cuantizacion int8 dinamica de pesos matriciales.
- No realiza segmentacion de paginas ni deteccion de layout: requiere recortes de linea proporcionados por el cliente.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales mas alla de imagen a texto.

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo transcribe lineas manuscritas escaneadas una vez segmentadas, permitiendo indexar y buscar en corpus de archivo que de otro modo solo existirian en papel.
- Procesamiento de documentos administrativos manuscritos: formularios y registros en hebreo pueden convertirse a texto estructurado pasando cada campo recortado al modelo, con verificacion manual de los campos criticos.
- Integracion en pipelines de OCR de bajo coste: al ejecutarse en CPU con un archivo ONNX de 47 MB, puede desplegarse en servidores sin GPU o en entornos embebidos donde un modelo transformer grande no cabria.
- Investigacion en HTR y lenguas semiticas: el modelo sirve como linea base reproducible (licencia Apache 2.0, pesos publicos, SHA-256 documentado) para comparar tecnicas de reconocimiento de escritura hebrea.
- Transcripcion de notas y correspondencia personal: usuarios que digitalizan cuadernos o cartas manuscritas en hebreo o yiddish pueden obtener texto plano por linea con un script local.
- Herramientas de accesibilidad: conversion de documentos manuscritos a texto para lectores de pantalla o para alimentar sistemas de sintesis de voz en hebreo.
- Anotacion asistida de datasets: el modelo puede pre-anotar lineas manuscritas para que revisores humanos corrijan, acelerando la creacion de corpus etiquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB en CPU; el modelo pesa 47,2 MB en disco y la memoria de trabajo depende de la anchura de la linea (hasta 2048 px) y del runtime ONNX.
- GPU recomendadas: no requeridas; cualquier GPU compatible con ONNX Runtime aceleraria la inferencia, pero no se documentan requisitos.
- Cabe en cualquier equipo consumer: si, incluso en CPU de portatil o dispositivos embebidos, al ser un modelo int8 de menos de 50 MB.
- Opciones de despliegue: ONNX Runtime (documentado por el autor); el decoder de referencia esta en el repositorio `HeOCR/heocr` (fichero `src/heocr/ocr/handwriting_reader.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heocr-reader-handwriting v1.4 | HTR-VT + CTC (ONNX, int8) | no disponible (47,2 MB) | linea de 64 px de alto, hasta 2048 px de ancho | he, yi | Apache 2.0 | Hugging Face + GitHub HeOCR |
| Tesseract OCR | OCR clasico (LSTM) | no disponible | pagina o linea | multiples, incluido hebreo impreso | Apache 2.0 | open source |
| TrOCR (Microsoft) | transformer encoder-decoder | ~334 M (base) | linea de imagen | principalmente latin | MIT (segun variante) | Hugging Face |
| Kraken | OCR/HTR basado en redes segmentadas | no disponible | linea o pagina | multiples | Apache 2.0 | open source |

La comparativa se ofrece a nivel cualitativo: no se dispone de datos de benchmarks del modelo HeOCR que permitan una comparacion numerica con las alternativas. La ventaja diferencial del modelo es su especializacion en hebreo manuscrito con un peso muy reducido y ejecucion en CPU; Tesseract y Kraken cubren mas idiomas pero no estan optimizados para escritura manual hebrea, y TrOCR no incluye hebreo en sus modelos publicados habituales.

## Limitaciones y advertencias

- El modelo puede confundir letras similares y leer mal numeros o escritura poco familiar; el autor recomienda verificar los campos criticos contra la imagen original.
- No identifica escritores ni detecta el layout de la pagina: la segmentacion en lineas es responsabilidad del cliente.
- La salida esta en orden visual y requiere el decoder de HeOCR para convertirla a orden logico; usarlo sin el decoder produce texto incorrecto.
- La cuantizacion int8 dinamica puede introducir una pequena perdida de precision frente a pesos en punto flotante; no se documenta la magnitud de esa perdida.
- El alcance linguistico se limita a hebreo y yiddish; no hay soporte para otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el archivo NOTICE impone obligaciones de atribucion sobre las fuentes de entrenamiento y creditos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe evidencia publica de validacion por la comunidad.
- No se publican benchmarks ni evaluaciones independientes, lo que dificulta estimar la tasa de error en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Repositorio HeOCR en GitHub: https://github.com/HeOCR/heocr
- Decoder de referencia: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Dataset de pares linea manuscrita: https://huggingface.co/datasets/HeOCR/handwriting-line-pairs
- Dataset htext-cc0: https://huggingface.co/datasets/HeOCR/htext-cc0
