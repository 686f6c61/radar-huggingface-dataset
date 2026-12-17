# HeOCR/heocr-lines-modern

## Resumen

heocr-lines-modern (denominado `heocr-reader-modern` v1.0 en la model card) es un modelo OCR especializado en reconocimiento de lineas de texto impreso en hebreo moderno, desarrollado por el proyecto HeOCR. Su funcion es leer una sola linea impresa —incluyendo numeros, puntuacion y texto en ingles— a partir de una imagen en escala de grises de 48 pixeles de alto, y devolver la secuencia de caracteres en orden de pagina (izquierda a derecha).

El modelo forma parte de la herramienta `heocr`, que lo utiliza para releer las lineas detectadas por Tesseract en escaneos: Tesseract localiza las lineas y este modelo las transcribe, manteniendo el texto de Tesseract cuando la confianza del modelo cae por debajo de un umbral configurable (0.929). Se distribuye como un unico fichero ONNX de 16,9 MB y 8,4 millones de parametros, ejecutable en CPU con ONNX Runtime, lo que lo hace adecuado para pipelines de digitalizacion sin GPU.

Es relevante porque cubre un nicho poco atendido (OCR de hebreo impreso moderno con CTC y transformer encoder ligero) y porque su integracion en `heocr` desde la version 0.4.2/0.4.4 lo convierte en un componente por defecto para escaneos de documentos modernos como cartas, formularios, informes y boletines oficiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + transformer encoder de 6 capas con salida CTC |
| Parametros totales | 8,4 millones (almacenados en 16 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada: una linea de imagen de 48 px de alto y ancho arbitrario) |
| Tipos de cuantizacion | no disponible (pesos en 16 bits dentro del ONNX) |
| Idiomas soportados | hebreo (`he`), con numeros, puntuacion y texto en ingles dentro de la linea |
| Licencia | Apache 2.0 (pesos); datos de entrenamiento con sus licencias propias (CC BY-SA 4.0, CC0, dominio publico, etc.) |
| Formato de pesos | ONNX (`heocr_lines_modern.onnx`, 16.933.302 bytes, sha256 `e541e4b3c271e75876200eba6d406a6c955f9ed9206d99d72632ad549f9ebd18`) |

## Arquitectura y entrenamiento

El modelo combina capas convolucionales con un transformer encoder de 6 capas y una cabeza de salida CTC (Connectionist Temporal Classification), lo que permite transcribir secuencias de longitud variable sin alineamiento previo entre imagen y texto. Tiene 8,4 millones de parametros almacenados en 16 bits y fue entrenado desde cero, sin partir de ningun otro modelo. La entrada es una linea de impresion en gris de 48 pixeles de alto con valores de pixel normalizados como `1 - pixel/255`, de ancho arbitrario, y admite una linea o un lote. La salida son caracteres en el orden en que aparecen en la pagina, de izquierda a derecha; `heocr` se encarga de reordenarlos en orden de lectura. El fichero ONNX incluye metadatos con el alfabeto (`heocr.crnn.alphabet`) y el limite de confianza (`heocr.crnn.min_confidence`, 0.929).

El entrenamiento se realizo en diciembre de 2026 sobre 14 millones de muestras de lineas procedentes de varias fuentes: el dataset de lineas de Rivok Labs (`Rivok/tesseract-heb-rivok-v2-lines`, CC BY-SA 4.0), el dataset propio `HeOCR/hebrew-print-line-pairs` (CC BY-SA 4.0), actas plenarias de la Knesset y boletines oficiales del Estado de Israel (excluidos de copyright por la seccion 6 de la Copyright Act de 2007), hojas impresas propias fotografiadas y escaneadas (imagenes CC0 1.0), y lineas generadas sinteticamente con fuentes abiertas. Las lineas se modificaron para el entrenamiento (recorte, redimensionado, desgaste, desenfoque e inclinacion). Cada linea se comprobo contra las paginas de test de HeOCR antes del entrenamiento y ninguna se descarto por serlo. Algunas lineas provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no esta verificado.

## Capacidades

- Reconocimiento OCR de lineas de texto impreso en hebreo moderno, incluyendo numeros, puntuacion y texto en ingles dentro de la misma linea.
- Salida por CTC con orden de caracteres de izquierda a derecha tal como aparecen en la pagina.
- Metadatos de confianza por linea (`heocr.crnn.min_confidence`, 0.929) para decidir cuando mantener el texto de Tesseract.
- Procesamiento por lotes de lineas y anchos arbitrarios.
- Ejecucion en CPU con ONNX Runtime, sin requisitos de GPU.
- Integracion con `heocr` para digitalizacion de escaneos: Tesseract detecta lineas, este modelo las relee.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision general: es un modelo especifico de image-to-text para lineas.
- Capacidad multilingue limitada al hebreo con incrustaciones de ingles y numeros.

## Casos de uso

- Digitalizacion de boletines oficiales (Reshumot) y actas de la Knesset: el modelo lee lineas de impresion oficial con confianza alta gracias a su entrenamiento con ese tipo de documentos, y `heocr` conserva el texto de Tesseract cuando la confianza baja de 0.929, lo que reduce errores en corpus legales.
- Procesamiento de formularios y cartas modernos escaneados: al aceptar lineas de ancho arbitrario y 48 px de alto, se puede segmentar cada campo o linea y transcribirlos en lote en CPU, sin infraestructura de GPU.
- Pipelines de archivado masivo en servidores sin GPU: el fichero ONNX de 16,9 MB y 8,4 millones de parametros se ejecuta con ONNX Runtime en un procesador ordinario, adecuado para digitalizar lotes grandes de documentos con coste de infraestructura minimo.
- Relectura y correccion de salidas de Tesseract: el modo de uso principal de `heocr` relee las lineas que Tesseract ha detectado y sustituye el texto solo cuando el modelo supera el umbral de confianza, mejorando transcripciones existentes sin rehacer el pipeline.
- Extraccion de numeros y referencias en documentos administrativos: el modelo lee numeros y puntuacion dentro de la linea; `heocr` marca los numeros en los que este modelo y Tesseract discrepan para revision manual, lo que resulta util en informes y expedientes donde las cifras son criticas.
- Generacion de conjuntos de datos de texto hebreo a partir de escaneos en dominio publico (Project Ben-Yehuda, Wikisource): permite transcribir reimpresiones y digitalizaciones para alimentar corpus de investigacion, teniendo en cuenta las licencias de los datos de entrenamiento.
- Limpieza de documentos con mezcla de hebreo e ingles: al reconocer texto en ingles incrustado en la linea, sirve para documentos bilingues como articulos de Wikinews o publicaciones de acceso abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este fichero de forma aislada. La model card indica que HeOCR solo publica cifras de paginas que no participaron en entrenamiento ni en la seleccion del modelo, y para sistemas completos en lugar de ficheros individuales. Las cifras de `heocr` 0.4.4 (que usa este modelo por defecto en escaneos ordinarios) en cada conjunto registrado estan en la pagina de benchmarks de HeOCR (https://heocr.org/en/benchmarks.html), pero corresponden al sistema completo, no a este modelo por separado.

## Requisitos de hardware

- VRAM estimada: no aplica para ejecucion en GPU; el modelo corre en CPU con ONNX Runtime. El fichero ONNX ocupa 16,9 MB y tiene 8,4 millones de parametros en 16 bits.
- GPU recomendadas: no disponible; no se requiere GPU.
- Cabe en consumer GPU: no aplica (disenado para CPU). En caso de ejecutarse en GPU via ONNX Runtime, el consumo seria minimo, pero no se documenta.
- Opciones de despliegue: ONNX Runtime (libreria `onnx`), integrado en el paquete `heocr` (version 0.4.2 en adelante, por defecto en escaneos ordinarios; la rueda 0.4.4 lo incluye; instalacion desde GitHub con `heocr --download-model heocr_lines_modern`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-lines-modern | OCR de lineas (CNN + transformer encoder + CTC) | 8,4 M | Linea de imagen de 48 px de alto, ancho arbitrario | Apache 2.0 | ONNX en Hugging Face, integrado en `heocr` |
| Tesseract (hebreo) | OCR de pagina completa | no disponible | Pagina completa | Apache 2.0 | Sistema externo; usado junto a este modelo en `heocr` |
| Modelos OCR genericos (p. ej. basados en transformer) | OCR de pagina/linea | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada. La unica comparacion documentada es funcional: `heocr` usa Tesseract para detectar lineas y este modelo para releerlas, conservando el texto de Tesseract cuando la confianza del modelo es inferior a 0.929.

## Limitaciones y advertencias

- No esta disenado para fotos, impresion antigua, impresion con punta como uso principal ni escritura manuscrita.
- En escaneos tenues y copias de mala calidad confunde letras de forma similar (ח, ה y ת; ו y י; ב y כ).
- Puede leer un numero de forma incorrecta con aparente seguridad; `heocr` marca los numeros en los que este modelo y Tesseract discrepan, pero conviene verificar contra la pagina los que sean importantes.
- No hay resultado held-out publicado para este fichero por separado; las cifras publicadas corresponden al sistema `heocr` completo.
- Los datos de entrenamiento tienen licencias diversas (CC BY-SA 4.0 con atribucion a Rivok Labs y a los contribuyentes de Wikisource, CC0, dominio publico, Unicode License v3); aunque los pesos son Apache 2.0, el uso y redistribucion deben respetar las atribuciones indicadas en `CREDITS.heocr_lines_modern.txt`.
- Algunas lineas de entrenamiento provienen de reimpresiones de 1932 a 1936 cuyo estatus en Estados Unidos no esta verificado.
- El modelo no distribuye ninguna fuente tipografica; las lineas sinteticas se generaron con fuentes abiertas.
- La salida esta en orden de pagina (izquierda a derecha); el reordenado en orden de lectura hebreo depende de `heocr`.
- El umbral de confianza (0.929) esta fijado en los metadatos del fichero; cambiarlo requiere ajustar la integracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-modern
- Repositorio de HeOCR: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset Rivok/tesseract-heb-rivok-v2-lines: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR/hebrew-print-line-pairs: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Hebrew Wikisource: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
