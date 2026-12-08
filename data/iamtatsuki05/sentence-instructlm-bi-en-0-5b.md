# iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B

## Resumen

Sentence-InstructLM-Bi-EN-0.5B es un modelo de embeddings de frases en inglés desarrollado por iamtatsuki05 (Tatsuki Okada y colaboradores), construido sobre una arquitectura Mistral de 518 millones de parámetros y afinado mediante aprendizaje contrastivo supervisado. Su función es transformar textos en vectores densos de 1.536 dimensiones para tareas de similitud semántica, recuperación de información y clasificación, entre otras. Forma parte de la familia MIREI, una serie de codificadores de 0,5B diseñados para comparar el rendimiento de arquitecturas encoder y decoder en la generación de embeddings.

El modelo parte de un checkpoint preentrenado con supervisión débil (Sentence-InstructLM-Bi-EN-0.5B-PT) y se afina sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data, que incluyen AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA. El resultado es un codificador bidireccional de tipo decoder-only adaptado a la extracción de características, con una ventana máxima de 2.048 tokens y un vocabulario de 32.000 tokens del tokenizer Mistral.

Su relevancia radica en que demuestra que un modelo decoder de tamaño reducido, correctamente afinado, puede superar a alternativas encoder como ModernBERT o Llama en el subconjunto inglés de MTEB (eng, v2), alcanzando una media macro de 57,73 en las cinco familias de tareas evaluadas. La licencia MIT facilita su adopción en entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral (decoder-only adaptado a embeddings) |
| Parametros totales | 518.702.592 (~518M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en uso) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 1.536 (mean pooling) |
| Tokenizer | Mistral, vocabulario de 32.000 |
| Codificacion posicional | RoPE |
| Metrica de similitud | coseno |
| Parametros sin embeddings | 469M |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mistral de tipo decoder-only con 518M de parámetros totales (469M sin contar la capa de embeddings), codificación posicional RoPE y un tokenizer Mistral de 32.000 entradas. A diferencia de un decoder generativo, aquí la salida se obtiene mediante mean pooling sobre las representaciones ocultas, produciendo un vector de 1.536 dimensiones normalizado para similitud coseno. La ventana de contexto está limitada a 2.048 tokens.

El entrenamiento consta de dos fases: un preentrenamiento con supervisión débil que da lugar al checkpoint PT, seguido de un ajuste fino con aprendizaje contrastivo supervisado sobre los subconjuntos supervisados de sentence-transformers/embedding-training-data (AllNLI, MS MARCO, Quora duplicate questions, NQ, SQuAD y TriviaQA). El trabajo se enmarca en la serie MIREI, cuyo objetivo es analizar qué hace fuertes a los embeddings basados en decoder frente a los basados en encoder, comparando variantes ModernBERT, Llama, Mistral y Qwen2.5 bajo condiciones controladas.

## Capacidades

- Generación de embeddings de frases en inglés de 1.536 dimensiones mediante mean pooling.
- Similitud semántica entre pares de textos (pipeline sentence-similarity).
- Recuperación de información densa (retrieval) para consultas y documentos.
- Clasificación de textos y clustering semántico a partir de los vectores generados.
- Reranking de candidatos en pipelines de búsqueda.
- Extracción de características (feature-extraction) para downstream tasks.
- Soporte de tool calling / function calling: no disponible (es un modelo de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos en inglés como vectores de 1.536 dimensiones y recuperar los fragmentos más relevantes para una consulta mediante similitud coseno, aprovechando la ventana de 2.048 tokens para fragmentos largos.
- Motor de preguntas frecuentes (FAQ): comparar la pregunta del usuario con un banco de preguntas previamente embebidas y devolver la respuesta asociada al vector más cercano, con latencia baja gracias al tamaño de 518M.
- Deduplicación de contenidos: detectar artículos, tickets o reseñas duplicadas o casi duplicadas calculando la similitud entre sus embeddings y aplicando un umbral.
- Reranking en pipelines de búsqueda híbrida: usar el modelo como segunda etapa tras un recuperador léxico (BM25), reordenando los candidatos por similitud semántica query-documento.
- Clustering de feedback de usuarios: agrupar comentarios o encuestas en inglés por temática usando los embeddings como entrada a algoritmos como k-means o HDBSCAN.
- Detección de similitud entre pares de frases (paraphrase detection): alimentar sistemas de control de calidad o moderación que necesiten decidir si dos textos expresan la misma idea.
- Construcción de bases vectoriales para RAG: generar embeddings de fragmentos de conocimiento en inglés para su ingestión en bases como FAISS, Qdrant o pgvector, integrándose con frameworks que consumen modelos sentence-transformers.

## Benchmarks y rendimiento

Resultados en el subconjunto inglés de MTEB (eng, v2), 37 tareas, según la model card:

| Modelo | Arquitectura | Parametros | MTEB-Avg | MTEB-Retrieval | MTEB-STS | MTEB-Classification | MTEB-Reranking | MTEB-Clustering |
|---|---|---|---|---|---|---|---|---|
| **Sentence-InstructLM-Bi-EN-0.5B (este)** | Mistral | 518M | **57,73** | **46,11** | **80,01** | **73,19** | **45,71** | 43,62 |
| Sentence-Qwen2.5-Bi-EN-0.5B | Qwen2.5 | 494M | 57,19 | 44,18 | 79,48 | 71,92 | 45,23 | **45,15** |
| Sentence-Sarashina-Bi-EN-0.5B | Llama | 661M | 56,54 | 42,62 | 78,91 | 72,45 | 45,39 | 43,35 |
| Sentence-ModernBERT-EN-0.5B | ModernBERT | 677M | 53,66 | 40,32 | 76,04 | 67,31 | 42,93 | 41,69 |
| Sentence-Mistral-Bi-EN-0.5B | Mistral | 518M | 52,70 | 38,44 | 75,04 | 66,60 | 42,53 | 40,87 |
| Sentence-Llama-Bi-EN-0.5B | Llama | 661M | 52,12 | 37,31 | 74,10 | 66,28 | 42,29 | 40,63 |
| Sentence-Qwen2.5-Scratch-Bi-EN-0.5B | Qwen2.5 | 494M | 51,73 | 36,70 | 73,86 | 65,20 | 42,00 | 40,90 |

La media MTEB-Avg es la media macro sobre las cinco familias de tareas; cada familia promedia todos los datasets, splits y subconjuntos de la familia.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 1,1-1,3 GB para los pesos (518M × 2 bytes), más overhead de activaciones; en fp32, unos 2,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100, L4, T4 y RTX 4090 funcionan sin problema.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070/4080/4090 y similares; también en GPUs integradas modestas con cuantización.
- Opciones de despliegue: sentence-transformers (recomendado, requiere >=4.1.0), transformers >=4.51.0, Text Embeddings Inference (TEI), vLLM con soporte de embeddings, y despliegue en endpoints compatibles (tag endpoints_compatible).
- La model card recomienda flash-attn >=2.7.3 y torch_dtype bfloat16 para máximo rendimiento.
- Latencia y throughput: no disponibles en la información proporcionada; por tamaño, se espera throughput alto en GPU modernas, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MTEB-Avg (eng v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentence-InstructLM-Bi-EN-0.5B | 518M | 2.048 | 57,73 | MIT | Hugging Face |
| Sentence-Qwen2.5-Bi-EN-0.5B | 494M | no disponible | 57,19 | MIT (según serie) | Hugging Face |
| Sentence-Sarashina-Bi-EN-0.5B | 661M | no disponible | 56,54 | MIT (según serie) | Hugging Face |
| Sentence-ModernBERT-EN-0.5B | 677M | no disponible | 53,66 | MIT (según serie) | Hugging Face |

Frente a los tres alternativas de la misma familia, este modelo obtiene la mejor media macro, el mejor retrieval, el mejor STS, la mejor clasificación y el mejor reranking; solo pierde en clustering frente a Qwen2.5-Bi. La ventaja de tamaño (518M frente a 661M-677M) también reduce los requisitos de memoria.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni validado para otros idiomas, por lo que su uso en castellano u otras lenguas producirá embeddings de baja calidad.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Ventana de contexto limitada a 2.048 tokens; documentos más largos deben fragmentarse, lo que puede degradar la coherencia semántica global.
- Riesgo de alucinación no aplica directamente (no genera texto), pero la similitud puede dar falsos positivos en dominios muy especializados no cubiertos por el dataset de entrenamiento.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al entrenarse sobre AllNLI, MS MARCO, Quora, NQ, SQuAD y TriviaQA, puede heredar sesgos de esas fuentes.
- Licencia MIT permite uso comercial sin restricciones significativas, pero conviene revisar las licencias de los datasets de entrenamiento si se redistribuye el modelo.
- Requiere trust_remote_code=True y flash-attn para el uso recomendado; en entornos sin flash-attn puede haber degradación de rendimiento o necesidad de ajustar la implementación de atención.
- Las cifras MTEB provienen de la propia model card y no han sido verificadas de forma independiente en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B
- Checkpoint base (PT): https://huggingface.co/iamtatsuki05/Sentence-InstructLM-Bi-EN-0.5B-PT
- Colección MIREI: https://huggingface.co/collections/iamtatsuki05/mirei
- Repositorio GitHub: https://github.com/iamtatsuki05/MIREI
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/embedding-training-data
- Paper (arXiv): https://arxiv.org/abs/2611.41554
- Modelos comparables de la serie:
  - https://huggingface.co/iamtatsuki05/Sentence-ModernBERT-EN-0.5B
  - https://huggingface.co/iamtatsuki05/Sentence-Llama-Bi-EN-0.5B
  - https://huggingface.co/iamtatsuki05/Sentence-Sarashina-Bi-EN-0.5B
  - https://huggingface.co/iamtatsuki05/Sentence-Mistral-Bi-EN-0.5B
  - https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Bi-EN-0.5B
  - https://huggingface.co/iamtatsuki05/Sentence-Qwen2.5-Scratch-Bi-EN-0.5B
- Licencia MIT: https://opensource.org/license/mit/
