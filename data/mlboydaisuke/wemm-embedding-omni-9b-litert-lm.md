# mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM

## Resumen

WeMM-Embedding-Omni-9B-LiteRT-LM es una conversión a formato LiteRT-LM del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, realizada por el usuario mlboydaisuke. El modelo original es un encoder multimodal de 9.000 millones de parámetros que transforma textos e imágenes en vectores de 4.096 dimensiones, permitiendo búsqueda cruzada texto-imagen y recuperación semántica. Esta versión cuantizada a int8 está diseñada para ejecutarse en CPU mediante la librería LiteRT-LM de Google AI Edge, sin necesidad de GPU.

La relevancia de esta conversión radica en que permite desplegar un modelo de embeddings multimodal de gran tamaño en entornos sin acelerador gráfico, con un consumo de memoria en torno a 8 GB en disco y picos de RSS de 8 GB para textos. Sin embargo, la conversión sacrifica capacidades del original: no soporta audio ni vídeo, limita el contexto de texto a 2.041 tokens (frente a 32.768 del original) y fija la dimensión de salida en 4.096, eliminando las opciones de embeddings reducidos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de embeddings; no se detalla en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.041 tokens de texto; imagenes de hasta ~1 millon de pixeles (1.015 celdas de 32x32) |
| Tipos de cuantizacion | int8 (tabla de tokens y mayoria de capas lineales; proyecciones de gate/decay y patch de imagen sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (.litertlm), TFLite (.tflite) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. El modelo original tencent/WeMM-Embedding-Omni-9B es un modelo multimodal de embeddings de 9.000 millones de parametros que genera representaciones vectoriales de 4.096 dimensiones a partir de textos, imagenes, audio y video. Esta conversion LiteRT-LM conserva unicamente las rutas de texto e imagen.

La conversion se realizo a partir de la revision `933e6effc473c65757727bc549102b4d4a275a27` del modelo original, utilizando la ruta de embeddings de la herramienta hf-to-litertlm extendida al modelo de 9B. La cuantizacion aplicada es int8 en la tabla de tokens y en la mayoria de capas lineales, con cuantizacion de activaciones en tiempo de ejecucion para las capas lineales del modelo de texto. Las proyecciones de gate y decay de las capas recurrentes, asi como la proyeccion de parches de imagen, permanecen sin cuantizar. No se detallan datos sobre el entrenamiento del modelo original (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

La precision de la conversion frente al original en PyTorch (bf16, CPU) se midio con similitud coseno media de 0,992 (minimo 0,986) para 49 textos y 0,985 (minimo 0,979) para 6 imagenes. En pruebas de busqueda con Flickr8k, tanto el original como la conversion situaron el resultado correcto en primera posicion en todos los casos.

## Capacidades

- Generacion de embeddings de texto: cada texto se transforma en un vector de 4.096 numeros con norma L2 cercana a 1 (0,997 a 1,004).
- Generacion de embeddings de imagen: cada imagen se transforma en un vector de 4.096 numeros, comparable con los vectores de texto.
- Busqueda multimodal cruzada: permite buscar imagenes con texto y textos con imagenes mediante similitud coseno.
- Procesamiento de texto de hasta 2.041 tokens (2.048 con los 7 tokens especiales que anade el archivo); textos mas largos son rechazados con error.
- Procesamiento de imagenes de hasta aproximadamente 1 millon de pixeles (1.015 celdas de 32x32); imagenes mayores son rechazadas.
- Ejecucion en CPU sin GPU, mediante LiteRT-LM y ai-edge-litert.
- No soporta audio ni video (el modelo original si lo hace).
- No soporta tool calling, agentes ni generacion de texto: es un modelo de extraccion de caracteristicas (feature-extraction), no un modelo generativo.
- No ofrece dimensiones de embedding reducidas (64 a 2.048) que el original si proporciona; siempre devuelve 4.096 numeros.

## Casos de uso

- Busqueda de imagenes por descripcion textual: el modelo convierte consultas en texto e imagenes de un catalogo en vectores comparables, permitiendo recuperar imagenes relevantes mediante similitud coseno. Es adecuado porque unifica ambos modalidades en el mismo espacio vectorial de 4.096 dimensiones.
- Indexacion semantica de documentacion tecnica: textos de hasta 2.041 tokens pueden embeberse para construir indices vectoriales que permitan busqueda semantica sobre manuales, articulos o documentacion de API, ejecutandose en CPU en servidores sin GPU.
- Moderacion de contenido basada en similitud: comparar imagenes o textos entrantes contra vectores de referencia de contenido prohibido o permitido, usando la similitud coseno como criterio de clasificacion.
- Sistemas de recomendacion visual: generar embeddings de productos a partir de imagenes y descripciones para calcular similitud entre articulos y sugerir alternativas en catalogos de comercio electronico.
- Recuperacion aumentada en pipelines de datos: integrar el modelo en procesos de ingesta para generar embeddings de textos e imagenes que alimenten bases de datos vectoriales, aprovechando que la ejecucion en CPU evita depender de GPUs dedicadas.
- Clasificacion zero-shot de imagenes: comparar el embedding de una imagen contra embeddings de descripciones textuales de categorias para asignar la clase mas proxima, util en entornos con pocos datos etiquetados.
- Duplicados y near-duplicates en archivos multimedia: detectar imagenes o textos casi identicos en repositorios o archivos corporativos comparando sus vectores, con umbrales de similitud coseno ajustables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento proporcionados son:

| Metrica | Valor |
|---|---|
| Similitud coseno media vs. original (49 textos) | 0,992 (minimo 0,986) |
| Similitud coseno media vs. original (6 imagenes) | 0,985 (minimo 0,979) |
| Similitud coseno vs. original en Apple M4 Max (4 textos, 1 imagen) | 0,985 a 0,993 |
| Precision en busqueda Flickr8k (top-1) | 100% en todas las pruebas (20 caption-caption, 5 caption-photo, 5 photo-caption) |
| Memoria pico RSS (4 textos cortos) | 8,0 GB |
| Memoria pico RSS (2 imagenes) | 51,3 GB |
| Cache en disco (primera ejecucion, textos) | 6,95 GB |
| Cache en disco (primera ejecucion, imagenes) | 8,09 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para ejecutarse en CPU. No se proporcionan requisitos de VRAM para GPU.
- GPU recomendadas: no disponible; la documentacion solo menciona ejecucion en CPU (Backend.CPU con thread_count configurable).
- Cabe en consumer GPU: no disponible; la conversion esta orientada a CPU.
- Memoria RAM: pico de RSS de 8,0 GB con textos y 51,3 GB con imagenes en Linux x86-64.
- Almacenamiento: 8,10 GB para el archivo .litertlm, 0,48 GB para el archivo de vision .tflite, mas caches de 6,95 GB (textos) y 8,09 GB (imagenes) generadas en la primera ejecucion.
- Opciones de despliegue: LiteRT-LM (litert-lm 0.20.1) para textos; ai-edge-litert 2.4.1 para imagenes; script wemm_embed.py incluido en el repositorio. Verificado en Linux x86-64 con Python 3.12 o superior.
- Latencia y throughput: no disponibles; la documentacion indica que la velocidad "aun se esta ajustando".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Dimension embedding | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-LiteRT-LM (esta version) | 9B | 2.041 tokens | 4.096 fijo | Texto, imagen | Apache 2.0 | LiteRT-LM, TFLite |
| tencent/WeMM-Embedding-Omni-9B (original) | 9B | 32.768 tokens | 64 a 4.096 | Texto, imagen, audio, video | Apache 2.0 | PyTorch (bf16) |
| Otros modelos de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. La diferencia principal entre esta conversion y el modelo original es el contexto de texto (2.041 frente a 32.768 tokens), la ausencia de audio y video, la dimension fija de 4.096 y el formato de ejecucion (CPU con LiteRT-LM frente a PyTorch).

## Limitaciones y advertencias

- Textos de mas de 2.041 tokens son rechazados con error; el original admite hasta 32.768 tokens.
- Imagenes de mas de aproximadamente 1 millon de pixeles (1.015 celdas de 32x32) son rechazadas; tambien se rechazan imagenes con un lado mas de 200 veces mayor que el otro.
- Solo procesa una imagen fija por embedding, sin texto asociado; no admite pares imagen-texto en una misma llamada.
- No soporta audio ni video, capacidades presentes en el modelo original.
- No ofrece dimensiones de embedding reducidas (64 a 2.048); siempre devuelve 4.096 numeros.
- Los textos deben ser planos: el script rechaza textos vacios y textos que contengan `<|` o ``.
- El consumo de memoria con imagenes es elevado (51,3 GB de RSS en las pruebas), lo que limita su uso en maquinas con poca RAM.
- La primera ejecucion genera caches de 6,95 GB (textos) y 8,09 GB (imagenes) junto al archivo del modelo.
- No se ha probado en telefonos moviles.
- La velocidad de inferencia aun no esta optimizada segun el autor.
- Al ser un modelo de embeddings y no generativo, no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la calidad de la recuperacion depende de la similitud coseno y de los umbrales elegidos.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- LiteRT-LM (Google AI Edge): https://github.com/google-ai-edge/LiteRT-LM
- Herramienta de conversion hf-to-litertlm: https://github.com/john-rocky/hf-to-litertlm
- Archivo de modelo principal: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/WeMM-Embedding-Omni-9B_int8.litertlm
- Archivo de vision: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/WeMM-Embedding-Omni-9B_vision_int8.tflite
- Script de ejemplo: https://huggingface.co/mlboydaisuke/WeMM-Embedding-Omni-9B-LiteRT-LM/blob/main/wemm_embed.py
- Dataset Flickr8k (referencia de las pruebas): https://doi.org/10.1613/jair.3994
- Imagen de ejemplo de la model card original: https://huggingface.co/datasets/sentence-transformers/example-documents/blob/main/llama4_hgf.png
