# keras/modern_bert_embed_base

## Resumen

`keras/modern_bert_embed_base` es la implementacion en KerasHub del modelo de embeddings de frases `nomic-ai/modernbert-embed-base`, un fine-tune de ModernBERT Base orientado a generacion de embeddings de oraciones. ModernBERT es un transformer encoder-only modernizado desarrollado por Answer.AI y LightOn que actualiza la receta original de BERT con embeddings posicionales rotatorios (RoPE), atencion alternada local y global, capas feed-forward GeGLU y una ventana de contexto de 8.192 tokens. El modelo base se entreno sobre 2 billones de tokens de texto y codigo.

Este checkpoint concreto aplica la receta de entrenamiento de Nomic Embed sobre ModernBERT Base, produciendo embeddings de 768 dimensiones mediante mean pooling y normalizacion L2. Espera prefijos de tarea (`search_query: ` para consultas y `search_document: ` para documentos), un patron habitual en modelos de retrieval asimetrico. El modelo tiene 149,01 millones de parametros y 22 capas.

Su relevancia radica en que ofrece embeddings de alta calidad con contexto muy largo (8.192 tokens) en un paquete encoder-only compacto, lo que lo hace adecuado para busqueda semantica, RAG y clustering sobre documentos extensos. El repositorio incluye tambien el preset hermano `gte_modern_bert_base` de Alibaba-NLP, con pooling `[CLS]` y sin necesidad de prefijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT) |
| Parametros totales | 149,01 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); Apache 2.0 (codigo Keras) |
| Formato de pesos | KerasHub (repo de 0,6 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder-only transformer de 22 capas basado en ModernBERT, que sustituye los embeddings posicionales absolutos de BERT por embeddings posicionales rotatorios (RoPE), emplea atencion alternada local y global (intercalando capas con atencion local de ventana corta y capas con atencion global) y usa capas feed-forward GeGLU en lugar de las GELU clasicas. El modelo base se entreno sobre 2 billones de tokens de texto y codigo.

Sobre esa base, este checkpoint es un fine-tune de sentence embeddings siguiendo la receta de Nomic Embed: pooling por media de los tokens y normalizacion L2 de la salida, con un esquema de prefijos de tarea para retrieval asimetrico. No se dispone de informacion sobre el volumen exacto del dataset de fine-tune, la composicion del mismo ni si se emplearon tecnicas de RLHF o DPO. El preset hermano `gte_modern_bert_base` usa pooling `[CLS]` y embeddings sin normalizar.

## Capacidades

- Generacion de embeddings de frases de 768 dimensiones, normalizados L2 y con mean pooling.
- Retrieval asimetrico mediante prefijos de tarea (`search_query: ` y `search_document: `).
- Busqueda semantica y similitud por coseno sobre textos de hasta 8.192 tokens.
- Clustering y deduplicacion de documentos.
- Soporte de inputs largos (8.192 tokens), util para pasajes extensos frente a modelos con contexto de 512 tokens.
- No es un modelo generativo: no produce texto, no hace razonamiento, codigo ni matematicas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No se documentan capacidades multilingues especificas ni modo thinking, vision o audio.

## Casos de uso

- Busqueda semantica en RAG: indexar fragmentos de documentacion como documentos con prefijo `search_document: ` y codificar las consultas del usuario con `search_query: `, recuperando los pasajes mas similares por coseno. La ventana de 8.192 tokens permite indexar fragmentos largos sin trocear en exceso.
- Deduplicacion de corpus: codificar articulos o registros y agrupar por similitud para eliminar duplicados en pipelines de limpieza de datos.
- Clustering de tickets de soporte: agrupar incidencias por tematica usando los embeddings para priorizar y enrutar automaticamente.
- Recomendacion de contenido: calcular similitud entre descripciones de productos o articulos y el historial del usuario para generar recomendaciones.
- Moderacion y clasificacion semantica: usar los embeddings como caracteristicas de entrada a clasificadores ligeros (regresion logistica, SVM) para detectar contenido similar a patrones conocidos.
- Deteccion de plagio o near-duplicates: comparar pares de documentos largos gracias al contexto de 8.192 tokens, sin necesidad de truncar.
- Evaluacion de calidad de retrieval: emplear el modelo como retriever base en experimentos de evaluacion (BEIR, MTEB) dentro de entornos Keras/JAX/TensorFlow/PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 149,01 M de parametros; en fp32 ocupa aproximadamente 0,6 GB de pesos, y en fp16/bf16 alrededor de 0,3 GB. El consumo real depende del tamano de lote y de la longitud de secuencia (hasta 8.192 tokens).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequenos; A100/H100 solo necesarias para lotes grandes o secuencias largas.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso con secuencias largas.
- Opciones de despliegue: KerasHub con backend JAX, PyTorch o TensorFlow; el modelo original de Nomic puede servirse con frameworks de embeddings habituales, aunque esta ficha se limita a lo documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pooling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `keras/modern_bert_embed_base` (Nomic) | 149,01 M | 8.192 | Media + L2, prefijos | Apache 2.0 | KerasHub / HF |
| `gte_modern_bert_base` (Alibaba-NLP) | 149,01 M | 8.192 | `[CLS]`, sin normalizar | no disponible | KerasHub / HF |
| `nomic-ai/modernbert-embed-base` (original) | 149,01 M | 8.192 | Media + L2, prefijos | Apache 2.0 | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para completar texto, razonar ni generar codigo.
- Riesgo de alucinacion no aplica en sentido generativo, pero los embeddings pueden producir similitudes enganosas en dominios muy especializados.
- Requiere respetar los prefijos `search_query: ` y `search_document: ` para obtener el rendimiento esperado; omitirlos degrada la calidad del retrieval.
- Los embeddings ya vienen normalizados L2; no es necesario renormalizar, pero conviene verificar la version del preset.
- La longitud de contexto de 8.192 tokens implica coste cuadratico en atencion global; conviene reducir `sequence_length` para textos cortos, como indica la propia model card.
- No se documentan idiomas soportados; el rendimiento multilingue es incierto.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo original de Nomic.
- El repositorio tiene solo 26 descargas y 0 likes, lo que sugiere poca validacion comunitaria en el momento de la consulta.
- No se documentan cuantizaciones ni formatos GGUF, lo que limita el despliegue en llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/keras/modern_bert_embed_base
- Modelo original Nomic: https://huggingface.co/nomic-ai/modernbert-embed-base
- Modelo GTE de Alibaba-NLP: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- ModernBERT Base (Answer.AI / LightOn): https://huggingface.co/answerdotai/ModernBERT-base
- Documentacion de la API ModernBERT en KerasHub: https://keras.io/keras_hub/api/models/modern_bert/
- Notebook de inicio rapido: https://www.kaggle.com/code/ruchithaxwf/modernbert-quickstart
- Guia de inicio de KerasHub: https://keras.io/guides/keras_hub/getting_started/
- Guia de publicacion de modelos KerasHub: https://keras.io/guides/keras_hub/upload/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia del codigo KerasHub: https://github.com/keras-team/keras-hub/blob/master/LICENSE
- Keras: https://keras.io/
- Keras 3: https://keras.io/keras_3/
