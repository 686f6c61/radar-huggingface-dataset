# HeOCR/heocr-lines-print

## Resumen

heocr-lines-print (v1.1, tambien llamado `heocr-reader-print v1.1`) es un modelo OCR de reconocimiento de lineas de texto impreso en hebreo antiguo, desarrollado por HeOCR. Convierte una imagen de una sola linea de impresion en hebreo (48 pixeles de alto, cualquier anchura) en la cadena de caracteres correspondiente, incluyendo los signos diacriticos (niqqud), y esta pensado para libros y publicaciones periodicas de finales del siglo XIX y principios del XX, asi como para el Talmud de Vilna con sus comentarios, tanto en escritura cuadrada como en Rashi.

El modelo tiene 15,3 millones de parametros, combina capas convolucionales con un encoder transformer y una salida CTC, y se distribuye en formato ONNX. La version v1.1 es una copia cuantizada a int8 de v1.0 (misma red y mismo entrenamiento, aproximadamente la mitad de tamano: 16,6 MB frente a 30,6 MB) para poder incluirse dentro del paquete `heocr`, que usa Tesseract para localizar las lineas y este modelo para leerlas, conservando el texto de Tesseract cuando la confianza del modelo cae por debajo de un umbral (0,927, o 0,80 en impresion con niqqud).

Su relevancia radica en que cubre un nicho poco atendido: OCR de hebreo historico con diacriticos y tipografias rabinicas, ejecutable en CPU con ONNX Runtime y con licencia Apache 2.0, lo que facilita su integracion en pipelines de digitalizacion de patrimonio bibliografico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + encoder transformer con salida CTC (CRNN) |
| Parametros totales | 15,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada: una linea de imagen de 48 px de alto y anchura arbitraria) |
| Tipos de cuantizacion | int8 dinamica (ONNX Runtime 1.32.0, signed int8, solo MatMul, una escala por canal de salida) en v1.1; fp16 en v1.0 |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-print-v1.1.onnx`, 16.630.109 bytes; v1.0: `heocr-reader-print-v1.0.onnx` / `heocr_lines_print.onnx`, 30.638.224 bytes) |

## Arquitectura y entrenamiento

La red combina capas convolucionales con un encoder transformer y una cabeza de salida CTC, con 15,3 millones de parametros. Se entreno desde cero, sin continuar ningun otro modelo. La entrada es una linea de impresion en escala de grises de 48 pixeles de alto con valores de pixel normalizados como `1 - pixel/255`, de anchura arbitraria, en una sola linea o en lote. La salida son los caracteres en el orden en que aparecen en la pagina, de izquierda a derecha, con los niqqud; es `heocr` quien los reordena en orden de lectura. Los metadatos del archivo incluyen el alfabeto (`heocr.crnn.alphabet`) y el limite de confianza (`heocr.crnn.min_confidence`, 0,927).

Los datos de entrenamiento proceden de varias fuentes: lineas del dataset de lineas de Rivok Labs (CC BY-SA 4.0, imagenes de escaneos de dominio publico de Wikimedia Commons y textos de Wikisource hebreo), lineas de HeOCR Hebrew print line pairs (CC BY-SA 4.0, escaneos de dominio publico en Israel de Internet Archive y Wikimedia Commons, textos de Project Ben-Yehuda y Wikisource), actas plenarias de la Knesset y boletines oficiales del Estado de Israel (excluidos de derechos de autor por la seccion 6 de la Copyright Act de 2007), hojas impresas propias de HeOCR fotografiadas y escaneadas (imagenes CC0 1.0), lineas generadas sinteticamente con fuentes abiertas, y 123.032 lineas del Talmud de Vilna (Romm) de HeOCR Hebrew print line pairs: 21.007 lineas de Gemara con texto del Talmud Bavli de Wikisource hebreo via Sefaria (CC BY-SA 4.0) y 102.025 lineas de Rashi, Rashbam y Tosafot con textos de dominio publico de la edicion de Vilna de Sefaria. No se distribuye ninguna fuente con el modelo.

## Capacidades

- Reconocimiento OCR de lineas de texto impreso en hebreo, de izquierda a derecha, con soporte de niqqud (signos diacriticos).
- Cobertura de escritura cuadrada y de escritura Rashi.
- Orientado a impresion historica: libros y publicaciones periodicas de finales del siglo XIX y principios del XX, y Talmud de Vilna con comentarios.
- Entrada flexible: lineas de 48 px de alto y anchura arbitraria, procesables una a una o en lote.
- Ejecucion en CPU con ONNX Runtime, sin necesidad de GPU.
- Confianza por linea mediante umbral configurable en metadatos (0,927 general, 0,80 para impresion con niqqud), pensado para combinarse con Tesseract como respaldo.
- No dispone de tool calling, capacidades de agente, vision general, audio ni modo de razonamiento: es un modelo especializado de image-to-text.

## Casos de uso

- Digitalizacion de libros y periodicos historicos: el modelo lee linea a linea escaneos de finales del siglo XIX y principios del XX, con o sin niqqud, lo que permite generar texto buscable a partir de colecciones de bibliotecas.
- Procesamiento del Talmud de Vilna: entrenado especificamente con lineas de Gemara, Rashi, Rashbam y Tosafot de la edicion de Vilna, puede transcribir paginas con comentarios rabinicos en escritura Rashi y cuadrada.
- Integracion en el pipeline `heocr`: Tesseract detecta las lineas de la pagina, este modelo las lee y, si la confianza cae por debajo del umbral, se conserva el texto de Tesseract; util para digitalizacion masiva con control de calidad por linea.
- Extraccion de texto de PDFs escaneados con capa de texto poco fiable: `heocr --force-ocr` relee la pagina con este modelo cuando la capa de texto del escaneo no es fiable.
- Investigacion en humanidades digitales: generacion de corpus de hebreo historico con diacriticos para analisis linguistico, busqueda full-text y estudios de variacion tipografica.
- Correccion y comparacion de ediciones: al leer lineas con niqqud y escritura Rashi, permite alinear transcripciones de distintas impresiones de una misma obra.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar 16,6 MB en v1.1, es adecuado para servidores modestos o procesamiento local en bibliotecas y archivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que, en las lineas de desarrollo de HeOCR, v1.1 lee igual que v1.0 con una diferencia de unos pocos caracteres, pero se trata de una comprobacion de desarrollo y no de un resultado sobre conjunto reservado. No existe un resultado reservado publicado para este archivo por si solo; las cifras de HeOCR corresponden a sistemas completos (`heocr` 0.4.4 con el tipo de impresion indicado) sobre conjuntos reservados registrados de impresion antigua y literaria, publicadas en la pagina de benchmarks de HeOCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para ejecutarse en CPU con ONNX Runtime. En GPU, el peso en v1.1 es de 16,6 MB y en v1.0 de 30,6 MB, por lo que la huella de memoria es minima.
- GPU recomendadas: no disponible; no se especifican GPU concretas. Cualquier GPU capaz de ejecutar ONNX Runtime serviria, pero el caso de uso declarado es CPU.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo, aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime (requisito declarado); integrado en el paquete `heocr` (desde 0.4.10 v1.1 va incluido; en 0.4.2-0.4.8.4 se descarga v1.0 con `heocr --download-model heocr_lines_print`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-lines-print v1.1 | 15,3 M | Linea de imagen de 48 px de alto, anchura arbitraria | Sin resultado reservado publicado para el archivo; cifras solo del sistema `heocr` completo | Apache 2.0 | Hugging Face (ONNX), incluido en `heocr` >= 0.4.10 |
| HeOCR lines modern | no disponible | no disponible | no disponible | no disponible | Hugging Face (`HeOCR/heocr-lines-modern`) |
| Tesseract (hebreo) | no disponible | Pagina o linea completa | Usado por `heocr` como detector de lineas y respaldo de texto | no disponible en la informacion | Incluido como dependencia en `heocr` |

La model card solo menciona explicitamente `HeOCR lines modern` como modelo hermano para documentos de oficina modernos y Tesseract como componente del sistema `heocr`; no se proporcionan datos comparativos de parametros, contexto ni rendimiento para esos modelos.

## Limitaciones y advertencias

- No esta hecho para documentos de oficina modernos (existe `HeOCR lines modern` para ese caso) ni para escritura manuscrita.
- Puntos debiles conocidos: impresion descolorida; palabras con niqqud junto a texto sin puntos y de tamano pequeno en la misma linea, donde los puntos se pierden; confusion entre ג y נ, y entre ה y ח en impresion desgastada.
- No hay resultado reservado publicado para este archivo por si solo; las cifras de HeOCR corresponden al sistema completo, no al modelo aislado.
- El modelo devuelve caracteres en orden de izquierda a derecha; el reordenamiento en orden de lectura lo hace `heocr`, por lo que un uso directo del ONNX requiere gestionar ese paso.
- La salida depende de un umbral de confianza (0,927, o 0,80 con niqqud) pensado para el respaldo con Tesseract; fuera de ese pipeline hay que definir la politica de confianza.
- Licencia Apache 2.0 para el modelo, pero los datos de entrenamiento incluyen material CC BY-SA 4.0 (Rivok Labs, Wikisource hebreo, Sefaria) con requisitos de atribucion; conviene revisar las obligaciones de atribucion si se redistribuye o se documenta el origen de los datos.
- No se distribuye ninguna fuente con el modelo; las lineas sinteticas se generaron con fuentes abiertas.
- Al ser un modelo especializado de OCR, no ofrece generacion de texto, razonamiento, tool calling ni capacidades multilingues fuera del hebreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-print
- Repositorio heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset Rivok/tesseract-heb-rivok-v2-lines: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR/hebrew-print-line-pairs: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Modelo hermano HeOCR lines modern: https://huggingface.co/HeOCR/heocr-lines-modern
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
- Talmud Bavli en Wikisource hebreo: https://he.wikisource.org/wiki/תלמוד_בבלי
