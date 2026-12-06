# iamtatsuki05/Sentence-Llama-Bi-JP-0.5B

## Resumen

Sentence-Llama-Bi-JP-0.5B es un modelo de embeddings de frases (sentence embeddings) especializado en japones, desarrollado por iamtatsuki05 dentro de la familia MIREI. Se trata de un modelo bi-encoder construido sobre una arquitectura Llama de tipo decoder, adaptado a la extraccion de representaciones vectoriales mediante la tecnica LLM2Vec, y afinado de forma supervisada sobre el dataset cl-nagoya/ruri-v3-dataset-ft. Genera embeddings de 1280 dimensiones mediante mean pooling y admite secuencias de hasta 8192 tokens.

El modelo parte de iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT (un checkpoint preentrenado de forma debilmente supervisada) y recibe un ajuste fino supervisado con pares de frases, lo que lo orienta a tareas de recuperacion de informacion (retrieval), similitud semantica (STS), clasificacion, reranking y clustering en japones. Con 661,9 millones de parametros totales (530 millones sin contar los embeddings), se situa en la gama de modelos de embeddings de tamano medio, competitivo con alternativas como ModernBERT o Sarashina de la misma familia.

Su relevancia actual radica en la exploracion de si las arquitecturas decoder (como Llama) pueden igualar o superar a las encoder (como ModernBERT) en la generacion de embeddings de frases bajo condiciones controladas. El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y esta integrado en el ecosistema sentence-transformers, ademas de ser compatible con text-embeddings-inference y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (decoder transformer, adaptado a embeddings con LLM2Vec) |
| Parametros totales | 661.976.320 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en uso tipico) |
| Idiomas soportados | japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension del embedding | 1280 (mean pooling) |
| Tokenizer | SentencePiece, vocabulario de 102.400 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Modelo base | iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT |
| Dataset de ajuste | cl-nagoya/ruri-v3-dataset-ft |
| Tamano del repo | 2,7 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Llama de tipo decoder transformer, que se adapta a la produccion de embeddings de frases mediante la metodologia LLM2Vec, la cual convierte representaciones internas de un modelo causal en embeddings de oracion utiles para recuperacion. La representacion final se obtiene por mean pooling sobre las salidas del modelo, dando lugar a vectores de 1280 dimensiones normalizados para similitud coseno. La codificacion posicional es RoPE y el tokenizer es SentencePiece con un vocabulario de 102.400 entradas.

El entrenamiento se articula en dos fases: primero un preentrenamiento debilmente supervisado que da lugar al checkpoint -PT, y despues un ajuste fino supervisado sobre cl-nagoya/ruri-v3-dataset-ft, un dataset de pares de frases en japones orientado a tareas de recuperacion. La model card no detalla el numero exacto de tokens de entrenamiento ni la composicion completa del dataset, por lo que esos datos no estan disponibles. La innovacion principal del trabajo consiste en analizar comparativamente el rendimiento de arquitecturas encoder frente a decoder en la generacion de embeddings de frases bajo condiciones controladas, tal como recoge el paper asociado.

## Capacidades

- Generacion de embeddings de frases en japones de 1280 dimensiones para similitud semantica y recuperacion.
- Recuperacion de informacion (retrieval) densa: codificacion de consultas y documentos en un espacio vectorial comun.
- Similitud semantica de textos (STS) en japones.
- Clasificacion de textos y clustering basados en representaciones vectoriales.
- Reranking de resultados de busqueda mediante puntuaciones de similitud coseno.
- Procesamiento de secuencias largas de hasta 8192 tokens, adecuado para documentos extensos.
- Integracion con sentence-transformers, text-embeddings-inference y endpoints compatibles de Hugging Face.
- Soporte de atencion con flash-attn 2 para acelerar la inferencia.

## Casos de uso

- Busqueda semantica en japones: el modelo codifica consultas y documentos en vectores de 1280 dimensiones, permitiendo recuperar pasajes relevantes por similitud coseno en lugar de coincidencia lexica, con soporte de hasta 8192 tokens por documento.
- Sistemas de preguntas y respuestas sobre documentacion: se indexan fragmentos largos de manuales o articulos y se recuperan los mas relevantes para cada consulta del usuario, aprovechando la ventana de contexto extendida.
- Deduplicacion y agrupamiento de contenidos: el clustering sobre embeddings permite agrupar noticias, resenas o tickets de soporte semanticamente similares en japones.
- Reranking en pipelines de busqueda hibrida: tras una recuperacion inicial por BM25, el modelo reordena los candidatos calculando similitud coseno entre consulta y documento.
- Moderacion y clasificacion de contenido: las representaciones vectoriales sirven como entrada a clasificadores ligeros para categorizar textos japoneses por tematica o toxicidad.
- Sistemas de recomendacion basados en contenido: se calcula la similitud entre la descripcion de un item y el perfil textual del usuario para sugerir articulos afines.
- Construccion de bases de datos vectoriales para RAG: los embeddings se almacenan en motores como FAISS, Qdrant o Milvus para alimentar pipelines de generacion aumentada por recuperacion en japones.

## Benchmarks y rendimiento

Resultados en JMTEB v2 (media macro sobre cinco familias de tareas):

| Modelo | Arquitectura | Parametros | JMTEB-Avg | Retrieval | STS | Classification | Reranking | Clustering |
|---|---|---|---|---|---|---|---|---|
| Sentence-ModernBERT-JP-0.5B | ModernBERT | 679M | 62,07 | 61,11 | 80,61 | 55,38 | 65,11 | 48,15 |
| Sentence-Llama-Bi-JP-0.5B (este modelo) | Llama | 661M | 57,13 | 50,17 | 77,67 | 52,96 | 56,99 | 47,85 |
| Sentence-Sarashina-Bi-0.5B | Llama | 661M | 62,81 | 55,47 | 83,44 | 58,50 | 66,82 | 49,80 |

Las puntuaciones se miden sobre JMTEB v2; cada puntuacion de familia promedia todos los datasets, splits y subconjuntos de la familia, y JMTEB-Avg es la media macro de las cinco familias. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,5 GB en bfloat16 para los pesos (661,9 millones de parametros), mas memoria adicional para activaciones y batches, que depende de la longitud de secuencia y del tamano de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para uso en bfloat16 con batches pequenos; A100, H100 o L40S para despliegues de alto throughput.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; tambien es viable en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference, endpoints de Hugging Face y servidores compatibles con la API de embeddings. Requiere sentence-transformers >= 4.1.0, transformers >= 4.51.0, accelerate >= 1.6.0, sentencepiece >= 0.2.0 y flash-attn >= 2.7.3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | JMTEB-Avg | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sentence-Llama-Bi-JP-0.5B | Llama | 661M | 8192 | 57,13 | MIT | Hugging Face |
| Sentence-ModernBERT-JP-0.5B | ModernBERT | 679M | no disponible | 62,07 | no disponible | Hugging Face |
| Sentence-Sarashina-Bi-0.5B | Llama | 661M | no disponible | 62,81 | no disponible | Hugging Face |

Dentro de la misma familia MIREI, el modelo Sarashina obtiene la mejor puntuacion media (62,81) y el ModernBERT destaca en retrieval (61,11), mientras que este Sentence-Llama-Bi-JP-0.5B queda por detras en la mayoria de familias, aunque mantiene un rendimiento competitivo en STS (77,67) y clustering (47,85). La comparativa se limita a los modelos publicados por el mismo autor en la model card; no se dispone de datos de otros modelos japoneses de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en japones; su rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Al ser un modelo de embeddings y no generativo, no produce texto: solo representaciones vectoriales, por lo que no debe usarse para tareas de generacion.
- No se han publicado analisis de sesgos para este modelo; se desconoce su comportamiento ante textos con sesgos de genero, edad o procedencia.
- Riesgo de alucinacion no aplica en sentido estricto (no genera texto), pero la similitud semantica puede producir recuperaciones erroneas si los documentos indexados no cubren el dominio.
- La ventana de 8192 tokens limita el tamano de documento indexable en una sola pasada; documentos mas largos requieren chunking.
- Aunque la licencia es MIT y permite uso comercial, conviene revisar las condiciones del modelo base y del dataset de ajuste antes de desplegarlo en produccion.
- El modelo requiere dependencias especificas (flash-attn, sentence-transformers >= 4.1.0) y trust_remote_code para cargar codigo personalizado, lo que implica revisar el codigo remoto antes de ejecutarlo en entornos sensibles.
- El numero de descargas (80) y de likes (0) es bajo, lo que sugiere una validacion limitada por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B
- Modelo base: https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-JP-0.5B-PT
- Coleccion MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de ajuste: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Paper (arXiv): https://arxiv.org/abs/2611.41554
- Modelo hermano ModernBERT: https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-JP-0.5B
- Modelo hermano Sarashina: https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-0.5B
- Licencia MIT: https://opensource.org/license/mit/
