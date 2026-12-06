# HeOCR/heocr-reader-print

## Resumen

heocr-reader-print v1.0 (anteriormente `heocr-lines-print`) es un modelo OCR especializado en el reconocimiento de una unica linea de texto hebreo impreso antiguo. Lo desarrolla HeOCR, un proyecto centrado en la digitalizacion de documentos hebreos historicos, y resuelve el problema de transcribir impresos de finales del siglo XIX y principios del XX, literatura hebrea y textos con niqqud (puntuacion vocalica), tanto en escritura cuadrada como en escritura Rashi. Se distribuye como un unico fichero ONNX de 30.638.224 bytes y se integra en la herramienta de linea de comandos `heocr`, donde Tesseract localiza las lineas de la pagina y este modelo las lee.

Tecnicamente es una red convolucional seguida de un codificador transformer con salida CTC, de 15,3 millones de parametros almacenados en 16 bits, entrenada desde cero. La entrada es una linea de imagen en escala de grises de 48 pixeles de alto y anchura variable; la salida es la secuencia de caracteres en orden de pagina, con los signos de niqqud. El modelo incluye en sus metadatos el alfabeto y un umbral de confianza (0,927) por debajo del cual `heocr` conserva el texto de Tesseract.

La relevancia del modelo radica en su especializacion: cubre un nicho (hebreo impreso antiguo con vocalizacion y escritura Rashi) que los OCR genericos no resuelven bien, y lo hace con un modelo pequeno que corre en CPU con ONNX Runtime, sin necesidad de GPU. Su licencia Apache 2.0 facilita la integracion en proyectos de digitalizacion patrimonial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + codificador transformer con salida CTC (CRNN) |
| Parametros totales | 15,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen de anchura variable, una linea) |
| Tipos de cuantizacion | pesos almacenados en 16 bits; no se documentan otras cuantizaciones |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr_lines_print.onnx`, 30.638.224 bytes, sha256 `6cfe4d23cc823aab4c2dee4de704555bbb4adbc3982cfe1793a8356ae4036ff8`) |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente convolucional (CRNN): una pila de convoluciones extrae caracteristicas de la imagen de la linea y un codificador transformer modela la secuencia, con una cabeza de salida CTC que alinea caracteres e imagen sin necesidad de segmentacion explicita. La entrada es una imagen en grises de 48 pixeles de alto con valores normalizados como `1 - pixel/255`, de anchura arbitraria, y admite una linea o un lote. La salida son caracteres en el orden en que aparecen en la pagina, de izquierda a derecha, incluyendo niqqud; `heocr` se encarga de reordenarlos en orden de lectura. El fichero ONNX incluye metadatos con el alfabeto (`heocr.crnn.alphabet`) y el limite de confianza (`heocr.crnn.min_confidence`, 0,927; para impresos vocalizados se usa 0,80).

El entrenamiento se realizo desde cero en diciembre de 2026 con 16 millones de muestras de lineas. Las fuentes incluyen el dataset de lineas de Rivok Labs (CC BY-SA 4.0), los pares linea-texto de HeOCR (CC BY-SA 4.0), actas plenarias de la Knesset y gacetas oficiales israelies (excluidas de copyright por la seccion 6 de la Copyright Act de 2007), hojas impresas propias fotografiadas y escaneadas (imagenes CC0 1.0), y lineas generadas sinteticamente con fuentes abiertas. Destacan 123.032 lineas del Talmud de Vilna (Romm): 21.007 lineas de Gemara con texto del Talmud Bavli de Hebrew Wikisource via Sefaria y 102.025 lineas de Rashi, Rashbam y Tosafot con textos de la edicion de Vilna de Sefaria. Las lineas se augmentaron recortando, redimensionando, desgastando, desenfocando e inclinando. Cada linea se verifico contra las paginas de test de HeOCR antes del entrenamiento.

## Capacidades

- Reconocimiento OCR de una linea de hebreo impreso, en escritura cuadrada y en escritura Rashi.
- Transcripcion con niqqud (puntuacion vocalica) en impresos vocalizados.
- Salida de caracteres en orden de pagina con confianza por linea, integrable en un pipeline OCR por lineas.
- Funcionamiento en CPU con ONNX Runtime, sin GPU.
- Integracion con Tesseract dentro de `heocr`: Tesseract detecta lineas y este modelo las lee, con fallback al texto de Tesseract cuando la confianza cae por debajo del umbral.
- Soporte de lotes de lineas en una sola inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades generativas: es un modelo puramente discriminativo de imagen a texto.

## Casos de uso

- Digitalizacion de libros y publicaciones periodicas hebreas de finales del siglo XIX y principios del XX: el modelo esta entrenado especificamente con escaneos de esa epoca y reconoce tanto texto vocalizado como no vocalizado, lo que permite transcribir corpus historicos con una herramienta ligera en CPU.
- Transcripcion del Talmud de Vilna con comentarios: las 123.032 lineas de entrenamiento de Gemara, Rashi, Rashbam y Tosafot lo hacen adecuado para digitalizar ediciones del Talmud con sus comentarios en escritura Rashi.
- Pipeline OCR hibrido con Tesseract: en `heocr`, Tesseract segmenta la pagina y este modelo lee cada linea; cuando la confianza baja del umbral configurado, se conserva el texto de Tesseract, lo que reduce errores en lineas dificiles.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en un procesador ordinario, permite transcribir grandes volumenes de escaneos en infraestructura de bajo coste.
- Digitalizacion de textos vocalizados (niqqud) para proyectos linguisticos o liturgicos: el modelo emite los signos vocalicos junto a las consonantes, algo que muchos OCR genericos descartan.
- Extraccion de texto de documentos oficiales israelies historicos (actas de la Knesset, gacetas Reshumot) para archivo y busqueda: el modelo se entreno con lineas de esas fuentes.
- Enriquecimiento de corpus de humanidades digitales: combinado con `heocr`, permite generar transcripciones alineadas con la imagen de cada linea y revisar solo las lineas de baja confianza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un resultado held-out publicado para este fichero por si solo; HeOCR publica cifras unicamente de paginas que no participaron en el entrenamiento ni en la seleccion de modelo, y para sistemas completos (heocr 0.4.4 con el tipo de impreso indicado), no para ficheros individuales.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo esta pensado para ejecutarse en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles ni necesarias para el caso de uso previsto; el modelo no documenta aceleracion por GPU.
- Cabe en GPU consumer: si, aunque no es el escenario objetivo; el modelo ocupa unos 30,6 MB en disco.
- Opciones de despliegue: ONNX Runtime (via la herramienta `heocr` 0.4.2 o superior, o instalacion desde GitHub), con Tesseract para la segmentacion de lineas de la pagina.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-print v1.0 | OCR CRNN + transformer, ONNX | 15,3 M | linea de 48 px de alto, anchura variable | Apache 2.0 | Hugging Face |
| HeOCR lines modern | OCR de lineas de hebreo moderno | no disponible | no disponible | no disponible | Hugging Face |
| Tesseract (modelos hebreos) | OCR clasico | no disponible | pagina completa | Apache 2.0 | open source |

La model card remite a HeOCR lines modern para documentos de oficina modernos y descarta el uso en escritura manual. No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No esta disenado para documentos de oficina modernos ni para escritura manual.
- Puntos debiles conocidos: impresos desvaidos; palabras vocalizadas junto a texto pequeno sin vocalizar en la misma linea, donde se pierden los signos; confusion entre ג y נ, y entre ה y ח en impresos desgastados.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir caracteres incorrectos en lineas de baja calidad; el umbral de confianza (0,927, o 0,80 para vocalizado) mitiga el problema solo si se integra con el fallback a Tesseract de `heocr`.
- Limitacion idiomatica: solo hebreo; no soporta otros idiomas ni transliteracion.
- Restricciones de licencia: los pesos son Apache 2.0, pero las lineas de entrenamiento conservan sus propias licencias (CC BY-SA 4.0 de Rivok Labs, Hebrew Wikisource y HeOCR; CC0 1.0 de imagenes propias; textos de Project Ben-Yehuda de dominio publico; textos de Sefaria de dominio publico). Algunas lineas provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no esta verificado.
- Ambito de uso en produccion: requiere un paso previo de segmentacion de lineas (Tesseract en `heocr`); el modelo no procesa paginas completas por si solo.
- El modelo no incluye fuentes en su distribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-print
- Repositorio de la herramienta heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Modelo HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- Dataset Rivok/tesseract-heb-rivok-v2-lines: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR/hebrew-print-line-pairs: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Hebrew Wikisource: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
