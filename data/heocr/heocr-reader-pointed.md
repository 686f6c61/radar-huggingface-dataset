# HeOCR/heocr-reader-pointed

## Resumen

heocr-reader-pointed es un modelo OCR especializado en el reconocimiento de una unica linea de texto hebreo impreso con niqqud (puntuacion vocalica). Lo desarrolla HeOCR y se distribuye como un fichero ONNX de 17,9 MB con 15,6 millones de parametros, pensado para ejecutarse en CPU mediante ONNX Runtime. Resuelve un nicho concreto que los motores OCR genericos cubren mal: la lectura de hebreo vocalizado en poesia, literatura infantil, libros de texto, biblias impresas y libros de oracion.

El modelo no funciona de forma aislada: se integra en la herramienta heocr, donde Tesseract localiza las lineas de la pagina y este lector las transcribe con sus puntos vocalicos, manteniendo el texto de Tesseract alli donde la confianza del modelo es baja (umbral de 0,80). Es continuacion de heocr-reader-print v1.1, al que anade una entrada de convencion de impresion (moderna, biblica o liturgica) y una correccion aprendida de las salidas de puntos.

Su relevancia radica en la combinacion de tamano minimo, licencia Apache 2.0 y soporte explicito de las tres convenciones de impresion del hebreo vocalizado, algo poco frecuente en modelos OCR abiertos. La fecha de creacion del repositorio (diciembre de 2026) y la ausencia de descargas indican que es un lanzamiento muy reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN + encoder transformer con salida CTC |
| Parametros totales | 15,6 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de una linea, ancho arbitrario) |
| Tipos de cuantizacion | pesos de las matrices en 8 bits, una escala por canal de salida |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-pointed-v1.0.onnx`, 17.897.531 bytes) |

## Arquitectura y entrenamiento

El modelo reutiliza las convoluciones y el encoder transformer de heocr-reader-print, con una cabeza de salida CTC. Sobre esa base anade una entrada que codifica la convencion de impresion (indice en `heocr.crnn.conventions`) y una correccion aprendida de las salidas de puntos para esa convencion. La entrada es una imagen en escala de grises de 48 pixeles de alto, con valores `1 - pixel/255`, de ancho arbitrario, en una sola linea o en lote. La salida son caracteres en el orden en que aparecen en la pagina, de izquierda a derecha, con el niqqud; heocr se encarga de reordenarlos en orden de lectura. Los metadatos del fichero incluyen el alfabeto, las convenciones, el limite de confianza (0,80) y un pequeno clasificador (`heocr.crnn.cantillation_router`) que etiqueta una linea como biblica o liturgica segun los signos de acentuacion que detecta.

El entrenamiento continuo heocr-reader-print v1.1 en dos fases. La primera ajusto una correccion de las salidas de puntos para la convencion biblica sobre 1.754 lineas: 1.546 imagenes recortadas de fotografias privadas de una biblia impresa y 208 lineas de escaneos de dominio publico de la Biblia de Letteris; las convenciones moderna y liturgica conservaron las salidas del modelo base. La segunda fase consistio en 987 pasos sobre 49.214 lineas: 47.373 lineas sinteticas de convencion moderna generadas con fuentes abiertas a partir de textos de Project Ben-Yehuda (29.818 lineas, 3.832 con niqqud propio), Sefaria (5.683 lineas con niqqud propio), actas del plenario de la Knesset (7.121 lineas) y leyes israelies (4.751 lineas, 1.865 con niqqud propio); las 33.993 lineas sin niqqud propio se vocalizaron con `dicta-il/dictabert-large-char-menaked` de Dicta (CC BY 4.0). Se anadieron 1.546 lineas de biblia (convencion biblica) emparejadas con el texto publico del Codex de Leningrado de Westminster y 295 lineas de libros de oracion (convencion liturgica) recortadas de escaneos de dominio publico en Wikimedia Commons (Siddur Farhi, Siddur Torah Ohr, Siddur Seder HaAvodah y el siddur del Gaon de Vilna). Las lineas se aumentaron con recortes, redimensionado, desgaste, desenfoque e inclinacion, y se excluyeron las lineas de los conjuntos de desarrollo y de evaluacion de HeOCR.

## Capacidades

- Reconocimiento OCR de una linea de hebreo impreso con niqqud completo, en las convenciones moderna, biblica y liturgica.
- Salida de caracteres con sus puntos vocalicos en orden de aparicion en la pagina.
- Clasificacion automatica de la convencion de una linea (biblica o liturgica) mediante el clasificador de cantilacion incluido en los metadatos.
- Entrada por lotes de lineas de ancho arbitrario.
- Ejecucion en CPU con ONNX Runtime, sin GPU.
- Integracion con la herramienta heocr, que combina la deteccion de lineas de Tesseract con este lector y aplica un umbral de confianza de 0,80 para decidir cuando conservar el texto de Tesseract.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.

## Casos de uso

- Digitalizacion de biblias impresas: el modelo lee cada linea vocalizada con la convencion biblica y permite reconstruir el texto con niqqud para busquedas y edicion, combinado con la segmentacion de lineas de Tesseract.
- Conversion de libros de oracion a texto editable: con la convencion liturgica, permite indexar sidurim y majzorim escaneados sin perder los puntos vocalicos.
- Digitalizacion de poesia y literatura infantil en hebreo vocalizado: el modelo esta entrenado con lineas modernas con niqqud y cubre el formato tipico de estos libros.
- Creacion de corpus vocalizados para NLP: permite generar texto hebreo con niqqud a partir de escaneos para entrenar o evaluar modelos de vocalizacion y de sintesis de voz.
- Accesibilidad: conversion de material impreso vocalizado a texto digital legible por lectores de pantalla o sintetizadores de voz, donde el niqqud es necesario para una pronunciacion correcta.
- Preservacion de fondos antiguos: procesamiento por lotes de escaneos de dominio publico (como los usados en el propio entrenamiento) para producir transcripciones revisables por humanos, con el umbral de confianza como mecanismo de control de calidad.
- Verificacion de OCR en pipelines editoriales: el umbral de 0,80 y la integracion con Tesseract permiten marcar lineas dudosas para revision manual en lugar de propagar errores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que HeOCR solo publica cifras de paginas que no participaron en el entrenamiento ni en la seleccion del modelo, y para el conjunto de heocr en lugar de para ficheros individuales; las cifras de la version de heocr que adopte este lector se publicaran en la pagina de benchmarks de HeOCR.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta pensado para CPU con ONNX Runtime.
- GPU recomendadas: no necesarias. Cualquier GPU compatible con ONNX Runtime puede acelerar la inferencia, pero no se especifican modelos concretos.
- Cabe en cualquier GPU de consumo e incluso en equipos sin GPU: el fichero ONNX ocupa 17,9 MB y el modelo tiene 15,6 millones de parametros.
- Opciones de despliegue: ONNX Runtime (via la herramienta heocr, con `heocr --download-model pointed`), o integracion directa del fichero ONNX en pipelines propios.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-pointed | 15,6 M | linea de 48 px de alto, ancho arbitrario | hebreo con niqqud | Apache 2.0 | ONNX en Hugging Face |
| heocr-reader-print | no disponible | linea de impresion | hebreo | Apache 2.0 | ONNX en Hugging Face |
| heocr-reader-modern | no disponible | linea de impresion | hebreo moderno sin puntos | Apache 2.0 | ONNX en Hugging Face |
| Tesseract (modelo hebreo) | no disponible | pagina completa | hebreo | Apache 2.0 | Motor OCR de proposito general |

La comparativa se limita a los modelos de la propia familia HeOCR y a Tesseract, que la model card menciona como componente de segmentacion. No se dispone de datos de rendimiento comparativo entre ellos en la informacion proporcionada.

## Limitaciones y advertencias

- No distingue qamats de qamats qatan.
- Rendimiento debil con puntos pequenos o rotos en impresiones desgastadas.
- No escribe signos de cantilacion (te'amim) ni meteg.
- No esta disenado para documentos modernos sin niqqud (para eso existe heocr-reader-modern) ni para escritura manual.
- Solo soporta hebreo; no hay capacidades multilingues.
- El umbral de confianza de 0,80 y la sustitucion por el texto de Tesseract implican que parte de la salida puede no provenir del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el fichero NOTICE incluye creditos que deben conservarse; parte de los datos de entrenamiento derivan de textos con atribucion (Dicta, CC BY 4.0) y de material no distribuido (fotografias privadas de una biblia).
- No hay resultados de evaluacion publicados para este fichero concreto, por lo que su calidad en produccion no esta cuantificada de forma independiente.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de errores de transcripcion en lineas de baja calidad que superen el umbral de confianza.
- El repositorio no tiene descargas ni likes y su fecha de creacion es muy reciente, lo que limita la evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-pointed
- Modelo base: https://huggingface.co/HeOCR/heocr-reader-print
- Modelo para hebreo moderno sin puntos: https://huggingface.co/HeOCR/heocr-reader-modern
- Repositorio de la herramienta heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Modelo de vocalizacion de Dicta: https://huggingface.co/dicta-il/dictabert-large-char-menaked
