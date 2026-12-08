# keras/mxbai_embed_large_v1_en

## Resumen

mxbai_embed_large_v1_en es la implementación en KerasHub del modelo de embeddings de frases mxbai-embed-large-v1, desarrollado originalmente por mixedbread-ai. Convierte texto en representaciones vectoriales densas de 1024 dimensiones, pensadas para busqueda semantica, recuperacion aumentada por generacion (RAG), clustering y clasificacion. Esta variante concreta del repositorio es un port a Keras (formato de pesos de KerasHub) que permite ejecutar el modelo sobre cualquiera de los backends soportados por Keras 3: JAX, PyTorch y TensorFlow.

El modelo se basa en una arquitectura BERT-large de 24 capas con 335.141.888 parametros y emplea Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones menores (por ejemplo 512 o 256) y renormalizarlos sin reentrenar, manteniendo buena parte del rendimiento. Esta caracteristica es especialmente util para reducir costes de almacenamiento y latencia en indices vectoriales a gran escala.

Es relevante porque ofrece, dentro del ecosistema Keras, un modelo de embeddings que la model card describe como uno de los mejor valorados entre los modelos open source en el leaderboard MTEB. La ficha se centra en la variante inglesa de 1024 dimensiones; el autor mantiene ademas variantes alemana, 2D-Matryoshka y extra-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder, 24 capas) |
| Parametros totales | 335.141.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (variante _en) |
| Licencia | no disponible |
| Formato de pesos | pesos KerasHub (repositorio de 1.3 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura es un encoder transformer tipo BERT-large de 24 capas que produce embeddings densos de 1024 dimensiones. El modelo incorpora Matryoshka Representation Learning, una tecnica que entrena las representaciones para que las primeras dimensiones del vector concentren la informacion mas relevante, de modo que truncar el embedding a 512 o 256 dimensiones y renormalizar sigue dando resultados utiles. La model card menciona tambien una variante 2D-Matryoshka que permite reducir tanto la dimension del embedding como el numero de capas del transformer.

Segun la model card, el modelo fue entrenado sobre datos de alta calidad en ingles. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Para recuperacion, el modelo espera que la consulta se prefije con la instruccion de busqueda de mxbai ("Represent this sentence for searching relevant passages:") mientras que los pasajes se dejan como texto plano; esta asimetria es relevante para obtener el rendimiento esperado.

## Capacidades

- Generacion de embeddings de frases de 1024 dimensiones para similitud semantica.
- Recuperacion de pasajes (retrieval) mediante prefijo de instruccion en la consulta.
- Busqueda semantica y construccion de indices vectoriales.
- Agrupamiento (clustering) de documentos o frases por similitud.
- Clasificacion de texto basada en representaciones vectoriales.
- Reduccion de dimensionalidad mediante truncado Matryoshka (512, 256, etc.) con renormalizacion.
- Soporte de ejecucion multi-backend a traves de Keras 3 (JAX, PyTorch, TensorFlow).
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en documentacion interna: indexar los pasajes con `encode_documents` y consultar con el prefijo de busqueda para recuperar los fragmentos mas relevantes por similitud coseno.
- RAG sobre base de conocimiento: generar embeddings de los chunks de una base documental y recuperar los mas cercanos a la pregunta del usuario antes de pasarlos a un LLM generador.
- Deduplicacion y clustering de tickets de soporte: agrupar incidencias con texto similar para detectar patrones recurrentes y reducir el volumen manual.
- Clasificacion de correos o mensajes: usar el embedding como entrada de un clasificador ligero (regresion logistica, SVM) entrenado con pocas etiquetas.
- Recomendacion de contenido: calcular similitud entre descripciones de articulos o recursos para sugerir items relacionados.
- Filtrado de candidatos en busqueda hıbrida: combinar la similitud densa del modelo con busqueda por palabras clave (BM25) para mejorar la cobertura.
- Reduccion de costes en indices grandes: truncar los embeddings a 256 dimensiones con MRL para disminuir el almacenamiento y acelerar la busqueda aproximada, aceptando una perdida controlada de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card afirma que el modelo esta entre los mejores modelos de embeddings open source en el leaderboard MTEB, pero no se incluyen puntuaciones concretas ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 335 millones de parametros, en precision fp32 el modelo ocupa aproximadamente 1,3 GB de pesos; en fp16 alrededor de 0,7 GB, mas memoria para activaciones y batch.
- GPU recomendadas: no disponibles en la informacion. Por tamano, cualquier GPU con al menos 4-8 GB de VRAM deberia poder ejecutarlo en fp16 con batches moderados.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no se confirma en la documentacion.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension del embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mxbai_embed_large_v1_en (esta ficha) | 335.141.888 | 1024 (MRL) | no disponible | no disponible | KerasHub / HF |
| mxbai_embed_2d_large_en | 335.141.888 | 1024 (2D-Matryoshka) | no disponible | no disponible | KerasHub / HF |
| mxbai_embed_xsmall_en | 22.713.216 | 384 (MRL) | no disponible | no disponible | KerasHub / HF |

Las tres variantes pertenecen a la misma familia y comparten caracteristicas; la 2D anade reduccion de capas y la xsmall (basada en MiniLM-L6-v2) prioriza velocidad y tamano reducido. No se dispone de datos de benchmarks para comparar el rendimiento relativo entre ellas.

## Limitaciones y advertencias

- Modelo exclusivamente de embeddings: no genera texto ni responde preguntas por si mismo.
- Entrenado para ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- La longitud maxima de contexto no se especifica en la informacion disponible; textos largos pueden requerir troceado.
- El uso correcto en retrieval exige aplicar el prefijo de instruccion a la consulta; omitirlo puede degradar la calidad de la recuperacion.
- La licencia no aparece en la informacion proporcionada, por lo que debe verificarse antes de un uso comercial.
- Riesgo de sesgos heredados de los datos de entrenamiento en ingles; no se documentan evaluaciones de sesgo.
- El truncado Matryoshka reduce la calidad; conviene validar la dimension elegida con un conjunto de evaluacion propio.
- El repositorio tiene un numero muy bajo de descargas y likes, lo que sugiere poca validacion por parte de la comunidad en esta variante concreta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/mxbai_embed_large_v1_en
- Modelo original mxbai-embed-large-v1: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
- Variante extra-small: https://huggingface.co/mixedbread-ai/mxbai-embed-xsmall-v1
- Variante 2D-Matryoshka: https://huggingface.co/mixedbread-ai/mxbai-embed-2d-large-v1
- Documentacion de la API de BERT en KerasHub: https://keras.io/keras_hub/api/models/bert/
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en KerasHub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
