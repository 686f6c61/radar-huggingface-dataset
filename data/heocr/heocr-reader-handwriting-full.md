# HeOCR/heocr-reader-handwriting-full

## Resumen

`heocr-reader-handwriting-full` es un modelo de reconocimiento de escritura manual hebrea a nivel de línea (HTR, *handwriting text recognition*) desarrollado por HeOCR. Convierte una imagen en escala de grises de una línea manuscrita en una secuencia de caracteres hebreos mediante una red HTR-VT (convoluciones más vision transformer) con salida CTC, distribuida en formato ONNX con cuantización dinámica int8 en las capas MatMul. El artefacto principal ocupa unos 47,2 MB y el repositorio completo 0,1 GB.

La característica más importante de esta variante es que es la versión *full* (v1.3): se entrenó con la misma receta y hiperparámetros que la versión medida v1.2, pero ampliando el conjunto de líneas reales con las páginas de desarrollo y test de Pinkas, el benchmark de escritura manual de ivrit.ai y el conjunto de escritura infantil F de HeOCR. El autor declara explícitamente que el modelo es *unmeasured*: no se ha evaluado sobre ningún conjunto y no debe compararse en los benchmarks de HeOCR. Las cifras publicadas de v1.2 sirven como estimación conservadora.

Es relevante porque cubre un nicho poco atendido (OCR de manuscrito hebreo) con un modelo pequeño, ejecutable en CPU con ONNX Runtime y con licencia Apache 2.0, lo que facilita su integración en pipelines de digitalización de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTR-VT (convoluciones + vision transformer) con salida CTC |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen: `[1, 1, 64, width]`, ancho múltiplo de 4 hasta 2048) |
| Tipos de cuantizacion | int8 dinámica en capas MatMul (pesos almacenados en 8 bits) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-full-v1.3.onnx`, 47.218.690 bytes) |

## Arquitectura y entrenamiento

La red es HTR-VT, una combinación de capas convolucionales y un vision transformer con cabeza CTC que emite log-probabilidades sobre 54 caracteres más un token *blank*, en el orden en que aparecen en la página. La entrada es una imagen de una línea en escala de grises normalizada como `1 - pixel/255`, con altura fija de 64 píxeles y ancho variable hasta 2048. El modelo se entrenó desde inicialización aleatoria en cuatro etapas, compartiendo la primera etapa con v1.2 (no se reentrenó): líneas de las páginas TRAIN de NorHand v3 y de Belfort, más 43.588 líneas hebreas de fuentes abiertas de HeOCR.

En la etapa hebrea se usaron esas 43.588 líneas de `HeOCR/handwriting-line-pairs` (capa CC0) y 977 líneas de The Pinkas Dataset: 557 de páginas TRAIN, 154 de páginas DEV y 266 de las páginas oficiales TEST del publicador. Las páginas se recortaron a líneas siguiendo los polígonos PAGE del publicador, se convirtieron a gris y las etiquetas se normalizaron a Unicode NFC con espacios colapsados. Respecto a v1.2, solo cambian los tamaños de los pools de líneas reales (cada línea se muestrea menos veces); las semillas, pasos, tasas de aprendizaje y proporción de líneas reales frente a generadas son idénticos.

La decodificación combina un haz (*beam*) de 12 con un modelo de seis-gramas de caracteres y un prior de palabras, ambos incluidos en el repositorio (`heocr_lines_handwriting.alphabet.json` y `heocr_lines_handwriting.priors.json.gz`), implementados en `heocr/ocr/handwriting_reader.py`.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea (image-to-text).
- Salida CTC con log-probabilidades por carácter, apta para decodificación con haz y priors lingüísticos.
- Manejo de anchos variables de imagen (múltiplos de 4 hasta 2048 píxeles).
- Ejecución en CPU con ONNX Runtime, sin necesidad de GPU.
- Normalización de etiquetas a Unicode NFC y colapso de espacios en el pipeline de entrenamiento.
- No soporta tool calling, agentes, visión general ni otros idiomas distintos del hebreo.

## Casos de uso

- Digitalización de archivos históricos en hebreo: el modelo procesa líneas recortadas de páginas escaneadas y devuelve transcripciones, integrándose en pipelines que segmentan la página en líneas y aplican OCR línea a línea.
- Procesamiento de documentos comunitarios y registros manuscritos: al ser un modelo de 47 MB ejecutable en CPU, permite transcripción por lotes en servidores sin GPU.
- Indexación y búsqueda de corpus manuscritos: la salida de texto permite construir índices de búsqueda sobre colecciones de documentos hebreos escaneados.
- Asistencia a la transcripción humana: el texto generado sirve como borrador que un revisor corrige, reduciendo el tiempo de transcripción manual.
- Investigación en HTR hebreo: como línea de desarrollo separada de los modelos medidos, sirve para estudiar el efecto de ampliar datos reales, aunque no debe usarse para comparar en benchmarks de HeOCR.
- Aplicaciones educativas con escritura infantil: el entrenamiento incluye el conjunto de escritura infantil F de HeOCR, lo que lo hace adecuado para ejercicios de lectura de caligrafía infantil hebrea.
- Integración en herramientas de escritorio o móviles: el formato ONNX y el tamaño reducido permiten desplegarlo en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo es *unmeasured* y que no se ha puntuado en ningún conjunto; las cifras de la versión medida v1.2 (en la página de benchmarks de HeOCR) son la estimación esperada, probablemente conservadora, para este modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 47,2 MB en ONNX con cuantización int8 dinámica y se ejecuta en CPU con ONNX Runtime.
- GPU recomendadas: no aplica; cualquier GPU es opcional y no se documenta soporte específico.
- Cabe en cualquier equipo consumer, incluidos portátiles sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime (librería `onnx`), con el decodificador de HeOCR (`heocr/ocr/handwriting_reader.py`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| heocr-reader-handwriting-full v1.3 | HTR hebreo, ONNX | no disponible | línea gris 64 x ancho (máx. 2048) | no medido | Apache 2.0 | Hugging Face |
| heocr-reader-handwriting v1.2 | HTR hebreo, ONNX | no disponible | línea gris 64 x ancho | medido en benchmarks HeOCR | Apache 2.0 | Hugging Face |
| Kraken (HTR genérico) | HTR multiidioma | no disponible | línea | no disponible en esta ficha | no disponible | código abierto |

La comparación directa con v1.2 es la más pertinente: comparten receta, arquitectura y decodificador, y difieren en que v1.3 amplía los datos reales de entrenamiento a costa de perder la evaluación independiente. No se dispone de datos de benchmarks de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo es *unmeasured*: no hay ninguna cifra de rendimiento propia y no debe compararse en los benchmarks de HeOCR.
- Está permanentemente excluido de evaluación en Pinkas DEV, Pinkas TEST, CHURRO-DS, filas METATR derivadas de Pinkas, conjuntos de escritura del personal de HeOCR, el benchmark de ivrit.ai (configuraciones `lines` y `pages`), el conjunto infantil F y cualquier conjunto que contenga páginas o líneas de los datos de entrenamiento.
- Solo reconoce hebreo; no soporta otros idiomas ni texto impreso.
- Opera a nivel de línea: requiere un paso previo de segmentación de página en líneas.
- El ancho máximo de entrada es de 2048 píxeles; líneas más anchas deben redimensionarse o dividirse.
- Riesgo de alucinación y errores de transcripción inherente a CTC con decodificación por haz y priors; no se han publicado tasas de error para esta versión.
- Licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen conjuntos con licencias propias (NorHand y Belfort CC BY 4.0, Pinkas CC BY 4.0, capa CC0 de HeOCR) cuyas condiciones de atribución deben respetarse al redistribuir o citar.
- Al haberse entrenado con páginas de test públicas, cualquier evaluación futura sobre esos conjuntos estará contaminada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-full
- Versión medida v1.2: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Versión anterior v1.2 de la variante full: https://huggingface.co/HeOCR/heocr-reader-handwriting-full/tree/v1.2
- Repositorio de código: https://github.com/HeOCR/heocr
- Decodificador: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Página de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Dataset HeOCR/handwriting-line-pairs: https://huggingface.co/datasets/HeOCR/handwriting-line-pairs
- NorHand v3: https://zenodo.org/records/10255840
- Belfort: https://zenodo.org/records/8041668
- The Pinkas Dataset: https://doi.org/10.5281/zenodo.3569694
- Artículo Pinkas (ICDAR 2019): https://doi.org/10.1109/ICDAR.2019.00122
