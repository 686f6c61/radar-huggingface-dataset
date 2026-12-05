# dotproductx/breadbowl-embed-v1.3

## Resumen

BreadBowl-Embed v1.3 es un modelo de recuperación de información (retrieval) y reranking desarrollado por dotproductx, construido como un fine-tuning del modelo base Qwen/Qwen3.5-0.8B-Base. Su propuesta central es unificar en un único modelo las dos fases clásicas de un pipeline RAG: la búsqueda de candidatos (retrieval) y su reordenación (reranking). Para ello codifica cada pasaje una sola vez en 16 slots, cada uno con un vector de routing y un vector de value, y reutiliza esos mismos vectores almacenados en el momento de la consulta.

La arquitectura sigue el paradigma de late interaction multi-vector: el backbone transformer procesa el pasaje en tiempo de indexación, mientras que en tiempo de búsqueda solo la consulta atraviesa el modelo. El reranking se resuelve mediante productos matriciales sobre los vectores de value ya almacenados, sin una segunda pasada de texto ni un cross-encoder adicional. La puntuación final combina 0,75 del routing y 0,25 del value.

Con 755.443.264 parámetros y una licencia Apache 2.0, el modelo está orientado a inglés y a tareas de similitud semántica y búsqueda documental. Su relevancia actual radica en que iguala a la pareja Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B en MS MARCO y TREC DL 2019, supera a esta combinación en 5,5 puntos de nDCG@10 en TREC DL 2020 y reduce el coste de reranking de 150 ms a 2,9 ms sobre los mismos candidatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 0.8B) con late interaction multi-vector de 16 slots |
| Parametros totales | 755.443.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (mencionado en la model card: 4.160 bytes por pasaje) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B-Base y lo fine-tunea para producir representaciones multi-vector de 16 slots por pasaje. Cada slot contiene un vector de routing de 256 dimensiones, empleado para localizar candidatos, y un vector de value de 256 dimensiones, empleado para el reranking. La puntuación de un par consulta-pasaje se calcula como 0,75 × routing + 0,25 × value, y el toolkit permite descomponer cada puntuación en las contribuciones de cada par de slots para su inspección.

El entrenamiento utiliza los datasets lightonai/embeddings-pre-training-curated, lightonai/embeddings-fine-tuning, sentence-transformers/embedding-training-data, allenai/scirepeval y qiaojin/PubMedQA. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La innovación técnica principal es la reutilización de los vectores almacenados para el reranking: no se lee el texto del candidato en tiempo de consulta, lo que elimina la necesidad de un cross-encoder y reduce el coste de reranking a unos pocos productos matriciales. El tamaño por pasaje es fijo (16 + 16 vectores) independientemente de la longitud del documento, y en int4 ocupa 4.160 bytes con una pérdida máxima declarada de 0,12 puntos.

## Capacidades

- Recuperación de pasajes (passage retrieval) sobre corpus a gran escala, con indexación de 8.841.823 pasajes en los experimentos reportados.
- Reranking de candidatos sin cross-encoder ni segunda pasada de texto, usando los vectores de value almacenados.
- Puntuación descomponible por par de slots (routing y value) para inspección y depuración.
- Codificación de documentos una sola vez en tiempo de indexación; en tiempo de consulta solo se codifica la query.
- Soporte de búsqueda con top_k y almacenamiento/recarga de índices mediante la librería breadbowl-embed.
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles (el modelo está especializado en retrieval y reranking, no en generación).
- Modo thinking, visión y audio: no disponibles.

## Casos de uso

- Búsqueda documental en corpus masivos: el modelo indexa cada pasaje una sola vez en 16 slots y permite recuperar y rerankear sobre millones de pasajes con una sola pasada del backbone en tiempo de consulta, lo que resulta adecuado para motores de búsqueda interna con corpus de varios millones de documentos.
- RAG de baja latencia: al eliminar el cross-encoder, el reranking se resuelve en 2,9 ms sobre los candidatos, lo que permite integrar la fase de reordenación en pipelines de generación aumentada con requisitos de latencia estrictos.
- Búsqueda científica y biomédica: el entrenamiento incluye allenai/scirepeval y qiaojin/PubMedQA, por lo que el modelo es adecuado para recuperación de literatura científica y pasajes biomédicos.
- Reranking de resultados de un retriever existente: el modelo puede recibir los candidatos de otro sistema y reordenarlos usando sus vectores de value almacenados, sin necesidad de desplegar un segundo modelo de reranking.
- Sistemas de preguntas y respuestas sobre documentación técnica: la combinación de routing y value en una sola puntuación permite localizar el pasaje relevante y ordenar los candidatos en una única etapa, simplificando la arquitectura del sistema.
- Evaluación y depuración de pipelines de retrieval: la descomposición de la puntuación en pares de slots permite analizar por qué un pasaje concreto ha sido recuperado o descartado, útil en tareas de auditoría y ajuste de sistemas de búsqueda.
- Despliegue con restricciones de memoria: el tamaño fijo de 4.160 bytes por pasaje en int4 facilita mantener índices de millones de documentos en memoria o en almacenamiento de baja latencia.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Num. modelos | MS MARCO dev | DL19 | DL20 |
|---|---:|---:|---:|---:|
| BreadBowl-Embed v1.3 | 1 | 41,7 | 74,6 | 73,1 |
| Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B | 2 | 41,9 | 72,0 | 67,6 |
| Jina v5 text-small + Qwen3-Reranker-0.6B | 2 | 42,0 | 72,6 | 66,8 |
| Qwen3-Embedding-0.6B solo | 1 | 38,0 | 66,8 | 67,6 |
| BreadBowl-Embed v1.3 + Qwen3-Reranker-4B | 2 | 44,6 | 75,3 | 75,3 |

Métricas adicionales declaradas para v1.3:

| Metrica | Valor |
|---|---|
| MS MARCO dev, nDCG@10 (QKV, 0,75 routing + 0,25 value, slot-hit width 128) | 41,71 |
| MS MARCO dev, nDCG@10 (QK, solo routing, slot-hit width 128) | 39,30 |
| MS MARCO dev, Recall@100 (slot-hit width 128, relevance >= 1) | 84,46 |
| TREC DL 2019, nDCG@10 (QKV) | 74,63 |
| TREC DL 2019, nDCG@10 (QK) | 71,56 |
| TREC DL 2019, Recall@100 (relevance >= 2) | 57,01 |
| TREC DL 2020, nDCG@10 (QKV) | 73,14 |
| TREC DL 2020, nDCG@10 (QK) | 68,73 |
| TREC DL 2020, Recall@100 (relevance >= 2) | 63,71 |
| BEIR, media sobre 15 tareas | 55,1 |

El autor declara además 6 victorias, 9 empates y 0 derrotas frente a modelos publicados de tamaño similar, y un tiempo de reranking de 2,9 ms frente a 150 ms del cross-encoder Qwen3-Reranker-0.6B sobre los mismos candidatos (72 por consulta de media, en una RTX 5090).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 755 millones de parámetros; en fp16 requiere aproximadamente 1,5 GB solo para los pesos, y en int4 alrededor de 0,4 GB. No se ha publicado una estimación oficial de VRAM total.
- GPU recomendadas: los benchmarks del autor se ejecutaron en una RTX 5090. Por tamaño, el modelo cabe en GPUs consumer como RTX 4090, RTX 3090 o RTX 5090, así como en A100 y H100.
- Cabe en GPU consumer: sí, dado su tamaño de 0,8B de parámetros.
- Opciones de despliegue: la model card indica la librería breadbowl-embed, instalable desde GitHub (`pip install "git+https://github.com/BreadBowlAI/breadbowl-embed.git"`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: el autor reporta 2,9 ms para rerankear 72 candidatos por consulta en una RTX 5090, frente a 150 ms del cross-encoder Qwen3-Reranker-0.6B. No se publican cifras de throughput de indexación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MS MARCO dev nDCG@10 | DL19 nDCG@10 | DL20 nDCG@10 | Licencia | Modelos necesarios |
|---|---:|---|---:|---:|---:|---|---:|
| BreadBowl-Embed v1.3 | 755 M | no disponible | 41,7 | 74,6 | 73,1 | apache-2.0 | 1 |
| Qwen3-Embedding-0.6B + Qwen3-Reranker-0.6B | no disponible | no disponible | 41,9 | 72,0 | 67,6 | no disponible | 2 |
| Jina v5 text-small + Qwen3-Reranker-0.6B | no disponible | no disponible | 42,0 | 72,6 | 66,8 | no disponible | 2 |
| Qwen3-Embedding-0.6B solo | no disponible | no disponible | 38,0 | 66,8 | 67,6 | no disponible | 1 |

La ventaja diferencial de v1.3 frente a las combinaciones de dos modelos es el coste de reranking (2,9 ms frente a 150 ms) y la superioridad en DL20. Frente a Qwen3-Embedding-0.6B solo, v1.3 mejora en las tres métricas. Los datos de parámetros, contexto y licencia de los modelos comparados no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se han publicado capacidades multilingües.
- No está diseñado para generación de texto, razonamiento, código ni tool calling; es un modelo especializado en retrieval y reranking.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo `verified: false` en el model-index).
- La puntuación depende de una combinación fija de routing y value (0,75 / 0,25); no se documenta el comportamiento con otros pesos.
- La cuantización a int4 introduce una pérdida declarada de hasta 0,12 puntos, sin detalle del benchmark sobre el que se mide.
- No se detallan sesgos conocidos, riesgos de alucinación (limitados por no ser un modelo generativo) ni restricciones adicionales de la licencia Apache 2.0 para uso comercial.
- La longitud de contexto no está disponible, lo que impide evaluar su comportamiento con pasajes muy largos.
- El despliegue requiere la librería breadbowl-embed, instalable desde GitHub; no se documenta compatibilidad con frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/dotproductx/breadbowl-embed-v1.3
- Paper: [BreadBowl-Embed: Encode Once, Retrieve and Rerank](paper/breadbowl-embed-v1.3.pdf)
- Blog de lanzamiento: https://breadbowl.ai/blog/breadbowl-embed-v1-3/
- Repositorio de la librería: https://github.com/BreadBowlAI/breadbowl-embed
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
