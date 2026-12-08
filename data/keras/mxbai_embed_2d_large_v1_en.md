# keras/mxbai_embed_2d_large_v1_en

## Resumen

MxbAI Embed 2D Large v1 (en) es un modelo de embeddings de frases (sentence embeddings) publicado en Keras Hub a partir de los pesos originales de mixedbread-ai. Convierte texto en vectores densos de 1024 dimensiones pensados para busqueda semantica, recuperacion aumentada por generacion (RAG), clustering y clasificacion. Este repositorio concreto es la version empaquetada para Keras Hub del modelo `mxbai-embed-2d-large-v1` de mixedbread-ai, lo que permite cargarlo con una sola linea mediante `keras_hub.models.BertTextEmbedder.from_preset`.

La arquitectura subyacente es BERT-large, con 24 capas y 335.141.888 parametros (aproximadamente 335 M). Su rasgo diferencial es la variante "2D-Matryoshka": combina Matryoshka Representation Learning (reduccion de la dimension del embedding truncando las primeras componentes y renormalizando) con reduccion de capas del transformer, de modo que se puede elegir un punto de compromiso entre calidad y coste computacional sin reentrenar.

Es relevante para quien ya trabaja con Keras o Keras Hub y necesita un encoder de recuperacion de calidad sin salir del ecosistema Keras 3 (JAX, PyTorch o TensorFlow como backend). El repositorio tiene 1,5 GB de pesos y un uso muy bajo en Hugging Face (10 descargas, 0 likes en el momento de la consulta), por lo que conviene tratarlo como un artefacto de conveniencia de Keras Hub mas que como el canal principal de distribucion del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-large (transformer encoder), 24 capas |
| Parametros totales | 335.141.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los modelos BERT de referencia suelen limitarse a 512 tokens, pero no se confirma aqui) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (variante `_en`); la familia incluye variantes en aleman, pero este preset es solo ingles |
| Licencia | no disponible |
| Formato de pesos | pesos Keras Hub (preset `keras_hub`); tamano del repo 1,5 GB |
| Dimension del embedding | 1024 (truncable por Matryoshka a 512, 256, etc.) |
| Reduccion de capas | si (2D-Matryoshka) |
| Libreria | keras-hub |
| Prefijo de consulta | "Represent this sentence for searching relevant passages:" para queries de retrieval |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-large de 24 capas que produce un vector denso de 1024 dimensiones por texto. La innovacion principal es el esquema 2D-Matryoshka: ademas de la reduccion clasica de dimension del embedding (quedarse con las primeras N componentes y renormalizar), permite recortar el numero de capas del transformer, ofreciendo dos ejes independientes de ajuste calidad-coste en inferencia. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

El empaquetado en Keras Hub expone la API `BertTextEmbedder`, con metodos `encode_text`, `encode_documents` y `similarity`. Para retrieval se debe prefijar la consulta con la instruccion de busqueda y dejar los pasajes sin prefijo, tal como muestra la model card. La truncacion Matryoshka se aplica manualmente sobre el array de salida y requiere renormalizar con norma L2.

## Capacidades

- Generacion de embeddings densos de frases para similitud semantica y recuperacion de pasajes.
- Busqueda semantica y recuperacion para RAG (con prefijo de instruccion en las queries).
- Clustering y clasificacion de textos a partir de los vectores.
- Reduccion flexible de dimensionalidad (Matryoshka): 1024, 512, 256, etc., con renormalizacion.
- Reduccion de capas del transformer (variante 2D) para recortar coste de inferencia.
- Multilingue: no; este preset es solo para ingles.
- Tool calling / function calling: no aplica (es un modelo de embeddings, no generativo).
- Agentes y razonamiento multi-paso: no aplica directamente; se usa como recuperador dentro de pipelines de agentes.
- Vision o audio: no disponible.

## Casos de uso

- Recuperacion para RAG: indexar los pasajes de una base documental con `encode_documents` y codificar la pregunta del usuario con el prefijo de busqueda; el coseno entre ambos vectores ordena los fragmentos candidatos para el LLM generador.
- Busqueda semantica en documentacion tecnica: sustituir o complementar la busqueda por palabras clave en un portal de documentacion, codificando titulos y secciones como pasajes y las consultas de los usuarios con el prefijo de instruccion.
- Deduplicacion y clustering de tickets de soporte: agrupar incidencias por similitud de embeddings con dimensionalidad truncada a 256 para reducir memoria del indice y acelerar el calculo.
- Clasificacion de textos por similitud a prototipos: calcular el embedding de cada clase y asignar la etiqueta de la clase mas cercana, util para moderacion o triaje de correos.
- Filtrado de candidatos en pipelines de datos: descartar pares pregunta-respuesta poco relacionados antes de un paso mas caro, usando embeddings truncados y umbrales de coseno.
- Sistemas de recomendacion de contenido textual: representar articulos o productos por su descripcion y recomendar por vecindad en el espacio de embeddings.
- Evaluacion de calidad de respuestas: medir la similitud semantica entre la respuesta de un modelo y una respuesta de referencia en suites de evaluacion automatizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la familia MxbAI Embed esta "top-ranked" en MTEB, pero no aporta cifras concretas para este preset ni para la variante 2D.

## Requisitos de hardware

- VRAM estimada: con pesos en fp32, unos 1,3 GB solo para parametros (335 M x 4 bytes); en fp16/bf16, unos 0,7 GB. El repositorio ocupa 1,5 GB en total.
- Cabe en GPU de consumo: si, en cualquier GPU con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4090, etc.), incluso en CPU para lotes pequenos.
- GPU recomendadas para alto throughput: A100, H100, L40S o RTX 4090 para indexacion masiva por lotes.
- Despliegue: Keras Hub con backend JAX, PyTorch o TensorFlow; tambien es posible exportar a otros runtimes, aunque la informacion disponible no detalla rutas de exportacion a GGUF, vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un encoder BERT-large de 335 M, el coste por lote es bajo comparado con modelos generativos del mismo orden de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| keras/mxbai_embed_2d_large_v1_en (este) | 335 M | 1024 (truncable) | no disponible | Ingles | no disponible | Empaquetado Keras Hub; 2D-Matryoshka (dimension y capas) |
| mixedbread-ai/mxbai-embed-large-v1 | 335 M | 1024 (truncable) | no disponible | Ingles | no disponible | Original de mixedbread-ai; Matryoshka solo en dimension |
| mixedbread-ai/mxbai-embed-2d-large-v1 | 335 M | 1024 (truncable) | no disponible | Ingles | no disponible | Original 2D-Matryoshka del que deriva este preset |
| mixedbread-ai/mxbai-embed-xsmall-v1 | 22,7 M | 384 (truncable) | no disponible | Ingles | no disponible | MiniLM-L6-v2; mucho mas rapido y compacto, menor calidad |

## Limitaciones y advertencias

- Solo ingles: este preset no soporta otros idiomas; usarlo con texto en castellano degradara la calidad de recuperacion.
- Modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento; debe combinarse con un LLM para RAG.
- Licencia no disponible: antes de uso comercial hay que verificar la licencia del modelo original en mixedbread-ai.
- Longitud de contexto no confirmada: si el limite es 512 tokens (habitual en BERT), los documentos largos deben trocearse antes de codificarlos.
- La truncacion Matryoshka exige renormalizar los vectores; omitirlo distorsiona las similitudes por coseno.
- El prefijo de instruccion solo debe aplicarse a las queries de retrieval, no a los pasajes; invertirlo reduce la calidad.
- Riesgo de alucinacion: no aplica directamente al ser un encoder, pero los recuperadores pueden devolver pasajes irrelevantes si el corpus no cubre la consulta.
- Repositorio con muy poca traccion (10 descargas, 0 likes): menor probabilidad de soporte comunitario y de correccion de errores en el empaquetado.
- Sesgos: no documentados en la informacion disponible; al entrenarse con datos en ingles, heredara los sesgos de ese corpus.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/keras/mxbai_embed_2d_large_v1_en
- Modelo original 2D: https://huggingface.co/mixedbread-ai/mxbai-embed-2d-large-v1
- Modelo original large v1: https://huggingface.co/mixedbread-ai/mxbai-embed-large-v1
- Modelo original xsmall v1: https://huggingface.co/mixedbread-ai/mxbai-embed-xsmall-v1
- Organizacion mixedbread-ai: https://huggingface.co/mixedbread-ai
- Documentacion de la API BERT en Keras Hub: https://keras.io/keras_hub/api/models/bert/
- Guia de inicio de Keras Hub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos en Keras Hub: https://keras.io/guides/keras_hub/upload/
- Keras: https://keras.io/
- Keras 3 (multi-backend): https://keras.io/keras_3/
