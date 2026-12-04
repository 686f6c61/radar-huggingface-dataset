# hiboy89/bge-large-zh-v1.5

## Resumen

bge-large-zh-v1.5 es un modelo de embeddings de frases (sentence embeddings) en chino, perteneciente a la familia BGE (BAAI General Embedding) desarrollada por el Beijing Academy of Artificial Intelligence (BAAI). Este repositorio concreto, publicado por el usuario hiboy89, replica los pesos del modelo original `BAAI/bge-large-zh-v1.5` bajo licencia MIT. El modelo convierte texto en vectores densos de alta dimensionalidad que permiten tareas de similitud semantica, recuperacion de informacion y clustering sobre corpus en chino.

La version v1.5 se publico en septiembre de 2023 con el objetivo de corregir la distribucion de similitudes de la version anterior y mejorar la capacidad de recuperacion sin necesidad de instrucciones en la query. Esta construido sobre una arquitectura BERT de tipo encoder, con aproximadamente 326 millones de parametros y una longitud maxima de secuencia de 512 tokens. Es una pieza habitual en pipelines de RAG (retrieval-augmented generation) para dominios en chino, donde sirve como retriever denso.

Su relevancia actual radica en que sigue siendo uno de los modelos de embeddings chinos mas utilizados en la practica, con integracion directa en librerias como sentence-transformers, LangChain y text-embeddings-inference. El repositorio tiene un tamano de 1,3 GB y los pesos se distribuyen en formato PyTorch/safetensors compatibles con la API de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) |
| Parametros totales | ~326 millones (aproximado, segun familia BGE-large) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en fp32/fp16; admite cuantizacion via herramientas externas) |
| Idiomas soportados | chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors / PyTorch (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura BERT de tipo encoder con atencion bidireccional completa, dimension de embedding de 1024 y 24 capas de transformer (configuracion estandar de la familia BGE-large). Produce un unico vector de 1024 dimensiones por texto mediante pooling sobre el token CLS. La longitud maxima de entrada es de 512 tokens.

El entrenamiento de la familia BGE combina datos de pares de texto en chino e ingles, con mineria de negativos duros y una fase de ajuste fino sobre tareas de recuperacion. La version v1.5 introduce cambios en la distribucion de similitudes y elimina la dependencia de instrucciones en la query para la recuperacion, lo que simplifica su uso en produccion. La model card cita el informe tecnico de BGE (arXiv:2309.07597) y los datos masivos de entrenamiento publicados por BAAI (BAAI-MTP), aunque no detalla el numero exacto de tokens utilizados ni la composicion completa del dataset en este repositorio.

## Capacidades

- Generacion de embeddings densos de 1024 dimensiones para textos en chino.
- Similitud semantica entre pares de frases y documentos.
- Recuperacion densa (dense retrieval) para sistemas RAG en chino.
- Clustering y deduplicacion semantica de documentos.
- Clasificacion de texto por similitud a prototipos.
- Integracion con sentence-transformers, Transformers, LangChain y text-embeddings-inference.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente de embeddings.

## Casos de uso

- Recuperacion en pipelines RAG para dominios en chino: el modelo indexa fragmentos de documentacion y recupera los mas relevantes para alimentar a un LLM generador, gracias a sus embeddings de 1024 dimensiones y su ventana de 512 tokens.
- Busqueda semantica en bases de conocimiento internas: se generan embeddings de los documentos y de las consultas de usuario para devolver resultados por significado y no solo por coincidencia lexica.
- Deduplicacion de registros: se calculan embeddings de entradas de una base de datos y se agrupan por similitud coseno para eliminar duplicados.
- Moderacion y clasificacion de contenido: se comparan embeddings de mensajes con prototipos de categorias para etiquetar automaticamente.
- Sistemas de recomendacion de articulos o productos: se mide similitud entre el historial del usuario y el catalogo mediante vectores densos.
- Clustering de opiniones o tickets de soporte: se agrupan textos por tematica para analisis de tendencias sin etiquetas previas.
- Filtrado previo en motores de busqueda hibridos: se combina con recuperacion lexica (BM25) para mejorar el recall en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la familia BGE-large alcanzo el primer puesto en MTEB y C-MTEB en agosto de 2023, pero no incluye cifras concretas en este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en fp32 para los pesos; en fp16 alrededor de 0,7 GB, mas memoria para activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o RTX 4090 no son necesarias para este tamano.
- Cabe en GPU de consumo: si, en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Tambien puede ejecutarse en CPU con latencias mayores (adecuado para indexacion por lotes).
- Opciones de despliegue: sentence-transformers, Transformers, text-embeddings-inference (TEI), LangChain, FastAPI con PyTorch.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-large-zh-v1.5 (este repo) | ~326 M | 512 | chino | MIT | Hugging Face |
| BAAI/bge-m3 | no disponible | 8192 | 100+ idiomas | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | ~326 M | 512 | ingles | MIT | Hugging Face |
| BAAI/bge-small-zh-v1.5 | no disponible | 512 | chino | MIT | Hugging Face |

BGE-M3 es la alternativa mas completa de la misma familia: soporta multiples idiomas, contexto de 8192 tokens y recuperacion densa, dispersa y multi-vector. bge-large-en-v1.5 es la variante en ingles con el mismo tamano. bge-small-zh-v1.5 es la variante reducida en chino para entornos con menos recursos.

## Limitaciones y advertencias

- Solo soporta chino; no es multilingue.
- Ventana maxima de 512 tokens: los documentos largos deben fragmentarse antes de generar embeddings.
- Riesgo de sesgos presentes en los datos de entrenamiento originales de BAAI, no documentados en este repositorio.
- Este repositorio es una replica publicada por un tercero (hiboy89), no el repositorio oficial de BAAI; conviene verificar la integridad de los pesos frente al original.
- No es un modelo generativo: no produce texto, solo vectores.
- Aunque la licencia es MIT, el uso comercial debe validarse contra los terminos del modelo original de BAAI.
- Sin datos de benchmarks publicados en este repositorio, el rendimiento debe validarse en el dominio concreto de uso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hiboy89/bge-large-zh-v1.5
- Modelo original: https://huggingface.co/BAAI/bge-large-zh-v1.5
- Repositorio FlagEmbedding: https://github.com/FlagOpen/FlagEmbedding
- BGE-M3: https://huggingface.co/BAAI/bge-m3
- Informe tecnico BGE: https://arxiv.org/pdf/2309.07597.pdf
- Datos de entrenamiento BAAI-MTP: https://data.baai.ac.cn/details/BAAI-MTP
- C-MTEB: https://github.com/FlagOpen/FlagEmbedding/tree/master/C_MTEB
- Leaderboard MTEB: https://huggingface.co/spaces/mteb/leaderboard
- Paper Activation Beacon: https://arxiv.org/abs/2401.03462
- Paper LLaRA: https://arxiv.org/abs/2312.15503
- Paper LM-Cocktail: https://arxiv.org/abs/2311.13534
- Paper LLM-Embedder: https://arxiv.org/pdf/2310.07554.pdf
