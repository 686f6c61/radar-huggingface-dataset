# HeOCR/heocr-reader-handwriting-experimental

## Resumen
heocr-reader-handwriting-experimental v0.1 es un modelo experimental de reconocimiento de escritura manuscrita en hebreo (htr) desarrollado por HeOCR. Se trata de un reconocedor de líneas individuales, no de páginas completas: recibe una línea de texto en escala de grises y devuelve log-probabilidades CTC para 54 caracteres y un token en blanco, en orden visual. No forma parte de la librería `heocr` ni de la aplicación HeOCR, y no es la siguiente versión de `heocr-reader-handwriting`; es una variante descrita por sus autores como "Generated lines, then 971 real lines".

Su relevancia radica en que prueba un enfoque de entrenamiento donde la mayor parte de los datos son líneas generadas sintéticamente por ordenador (219.851 líneas) seguidas de un ajuste fino con 971 líneas manuscritas reales. En el benchmark de ivrit.ai obtiene un 18,52 % de errores de carácter frente al 23,30 % de v1.4, aunque con varias advertencias importantes de los propios autores sobre la fiabilidad de esa comparación. El modelo se distribuye como un único archivo ONNX de 47,2 MB ejecutable en CPU, lo que lo hace muy ligero para integrarse en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (salida CTC con vocabulario de 54 caracteres y token en blanco) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto conversacional; entrada de ancho variable divisible por 4, hasta 2048 píxeles, altura fija 64, escala de grises |
| Tipos de cuantizacion | ONNX (formato ya empaquetado); no se describen cuantizaciones alternativas |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-handwriting-experimental-v0.1.onnx`, 47.218.690 bytes, SHA-256 `e4295bce05208708bb98279e9e77ca12dcc508d9e14b8505511e834b36d30c8a`) |

## Arquitectura y entrenamiento
El modelo se ejecuta con ONNX Runtime sobre CPU. Toma una entrada `pixels` de forma `[1, 1, 64, width]` en float32, normalizada como `1 - pixel/255`, y produce `logprobs` con las log-probabilidades CTC de 54 caracteres más un token en blanco, en orden visual. Reutiliza el mismo formato de entrada y los mismos dos archivos de decodificación que `heocr-reader-handwriting v1.4`, que se incluyen en el repositorio.

El entrenamiento se realizó en dos fases: primero, 60.000 pasos desde pesos aleatorios sobre 219.851 líneas generadas sintéticamente; después, 4.000 pasos adicionales mezclando líneas generadas con 971 líneas reales, que constituían el 35 % de cada lote. De esas 971 líneas reales, 557 proceden de The Pinkas Dataset y 414 son líneas contemporáneas aportadas por voluntarios a HeOCR. Los autores indican que no publican las líneas generadas ni las aportadas. Las fuentes de los datos se citan en el archivo NOTICE del repositorio.

## Capacidades
- Reconocimiento óptico de texto manuscrito en hebreo moderno, línea a línea.
- Salida CTC en orden visual, adecuada para decodificación estándar con el código de `heocr` (`handwriting_reader.py`).
- Soporte de entrada en escala de grises con ancho arbitrario divisible por cuatro hasta 2048 píxeles y altura fija de 64.
- Integración en CPU mediante ONNX Runtime, sin necesidad de GPU.
- No realiza detección ni segmentación de líneas: la entrada debe ser ya una línea recortada.
- No se documentan capacidades de tool calling, agentes, visión general ni audio.

## Casos de uso
- Digitalización de archivos judíos contemporáneos: se puede pasar cada línea recortada al modelo para obtener transcripciones editables en hebreo, con revisión humana obligatoria por la tasa de error elevada.
- Procesamiento de registros comunitarios históricos: siempre que se acepte que el rendimiento empeora en escritura antigua (18,89 % de error de carácter en el conjunto interno de los autores), puede servir como borrador inicial revisable.
- Transcripción asistida de fichas y formularios: útil para convertir a texto líneas de manuscrito escaneado en pipelines de digitalización por aurora documental.
- Investigación en reconocimiento de escritura manuscrita: el modelo y su receta (sintético mas ajuste fino sobre líneas reales) sirven como línea base reproducible y ligera.
- Integración en aplicaciones sin GPU: al ejecutarse en CPU con ONNX Runtime permite añadir transcripción de hebreo manuscrito a aplicaciones de escritorio o servidores modestos.
- Evaluación comparativa de pipelines de OCR: el modelo y los mismos archivos de decodificación que v1.4 permiten lanzar experimentos de A/B sobre el mismo pipeline sin cambiar el resto de la arquitectura.
- Flujos de revisión con numeración y fechas: dado que los autores recomiendan comprobar nombres, números y fechas contra la imagen, puede utilizarse como primer paso en procesos de digitalización con doble verificación.

## Benchmarks y rendimiento
El único benchmark publicado en la model card es el de escritura manuscrita hebrea de ivrit.ai (225 líneas de 10 escritores, línea a línea; menor es mejor; intervalos al 95 %).

| Lector | Errores de caracter | Errores de palabra |
|---|---|---|
| Este modelo | 18,52 % [14,02, 21,74] | 56,49 % [45,75, 64,12] |
| heocr-reader-handwriting v1.4 | 23,30 % [17,89, 28,49] | 65,93 % [55,90, 74,48] |

En el conjunto interno de desarrollo de los autores (cinco páginas de registros comunitarios antiguos), este modelo obtiene un 18,89 % de errores de carácter frente al 15,58 % de v1.4.

## Requisitos de hardware
- Inferencia en CPU con ONNX Runtime; el archivo ocupa 47,2 MB, por lo que cabe en prácticamente cualquier máquina.
- No se documenta necesidad de VRAM; no se ha publicado información sobre uso en GPU.
- No hay recomendaciones específicas de GPU por parte de los autores.
- Opciones de despliegue: ONNX Runtime en CPU mediante el código de decodificación de `heocr` (`handwriting_reader.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (ivrit.ai) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-reader-handwriting-experimental v0.1 | No disponible | Línea de ancho ≤2048 px, 64 px de alto | 18,52 % error de carácter | Apache 2.0 | ONNX, CPU |
| heocr-reader-handwriting v1.4 | No disponible | Misma interfaz | 23,30 % error de carácter | No disponible en la información | No disponible en la información |
| Otros modelos de HTR en hebreo | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Peor rendimiento en escritura antigua: en el conjunto interno de registros comunitarios antiguos obtiene 18,89 % de errores de carácter frente al 15,58 % de v1.4.
- Parte de la mejora en el benchmark puede deberse a que las condiciones de página de algunas líneas generadas se ajustaron a partir de una descripción de las páginas del benchmark, aunque no se usaron ni páginas ni textos del mismo; los autores no pueden cuantificar cuánto ayudó esto.
- El resultado del benchmark se basa en diez escritores y un único entrenamiento, por lo que dice poco sobre escritura manuscrita en general.
- Algunas líneas de entrenamiento tienen defectos: 91.422 líneas generadas provienen de una versión de generador que falló la comprobación de calidad (al menos 19 líneas de cada 100 resultaron defectuosas frente a un límite del 2 %). Además, entre las 557 líneas reales de The Pinkas Dataset, 12 etiquetas tienen palabras en orden incorrecto y 12 contienen un '#' que no aparece en la página.
- Confunde letras similares y comete muchos más errores que una persona; los autores recomiendan verificar nombres, números y fechas contra la imagen.
- Solo procesa líneas individuales: no localiza las líneas dentro de una página.
- El modelo no superó la prueba propia de memorización: por su regla interna, no pasó (se dejaron 9 palabras distintas en 8 líneas que no estaban en la imagen). Tras revisar esas líneas no se hallaron indicios de continuación por memoria, pero la prueba solo cubre la continuación desde el inicio de una línea y no descarta otras formas de extracción de información de los pesos.
- Licencia Apache 2.0, compatible con uso comercial; las fuentes de entrenamiento y sus créditos figuran en NOTICE.
- Los archivos de datos de entrenamiento no se publican con el modelo.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/HeOCR/heocr-reader-handwriting-experimental
- Librería `heocr`: https://github.com/HeOCR/heocr
- Código del lector de escritura manuscrita: https://github.com/HeOCR/heocr/blob/main/src/heocr/ocr/handwriting_reader.py
- Modelo anterior `heocr-reader-handwriting`: https://huggingface.co/HeOCR/heocr-reader-handwriting
- Artículo de HeOCR sobre escritura sintética: https://heocr.org/en/synthetic-handwriting.html
- Benchmark de ivrit.ai: https://huggingface.co/datasets/ivrit-ai/hebrew-handwriting-ocr-benchmark
- The Pinkas Dataset: https://zenodo.org/records/3569694
