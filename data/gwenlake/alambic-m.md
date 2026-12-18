# gwenlake/alambic-m

## Resumen

Alambic-M es un modelo de reranking (cross-encoder) especializado en texto biomédico y clínico, desarrollado por Gwenlake. Con 120 millones de parámetros, su función es puntuar la relevancia de un pasaje respecto a una consulta dentro de pipelines de recuperación y generación aumentada por recuperación (RAG). Deriva de BioClinical ModernBERT base mediante destilación listwise de las puntuaciones de Qwen3-Reranker-4B.

Su relevancia radica en la eficiencia: según la model card, supera a Qwen3-Reranker-0.6B (cinco veces más grande) y a mxbai-rerank-large-v2 (doce veces más grande) en los benchmarks médicos del autor, y puede ejecutarse sin GPU. Forma parte de una familia de tres modelos destilados (Alambic-S de 68M, Alambic-M de 120M y Alambic-L de 310M) publicados junto al artículo "Alambic: Open Medical Rerankers".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (16 capas, salida temprana de un encoder de 22 capas, hidden size 768) |
| Parametros totales | 119.515.393 (aproximadamente 120M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado con entradas de hasta 1.024 tokens; acepta hasta 8.192 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Alambic-M es un cross-encoder basado en ModernBERT de 16 capas, inicializado desde `thomas-sounack/BioClinical-ModernBERT-base`. Recibe una consulta y un pasaje y devuelve una puntuación de relevancia, sin necesidad de instrucción ni prefijo. El modelo base es un encoder de 22 capas del que se toma una salida temprana de 16 capas.

El entrenamiento consistió en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos, que incluyen preguntas biomédicas, consultas sintéticas sobre resúmenes de PubMed y ensayos clínicos generadas por un generador de pesos abiertos, y consultas largas que requieren razonamiento. En las listas de razonamiento se combina un segundo profesor más potente, Nemotron-3.5-Rerank-8B. Los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento para evitar contaminación.

## Capacidades

- Reranking de pasajes para recuperación y RAG sobre literatura biomédica, ensayos clínicos y preguntas médicas.
- Cross-encoder estándar: puntúa pares consulta-pasaje sin instrucciones ni prefijos.
- Entradas de hasta 8.192 tokens (aunque el entrenamiento se realizó con hasta 1.024).
- Compatible con `sentence-transformers` (clase `CrossEncoder`) y con `transformers` (`AutoModelForSequenceClassification`).
- Soporte de `text-embeddings-inference` y endpoints compatibles según los tags del Hub.
- Optimización para CPU: ordenar los candidatos por longitud antes de hacer batching acelera el reranking de 100 candidatos entre 2,4 y 2,9 veces con puntuaciones idénticas.
- No dispone de tool calling, agentes, visión, audio ni modo de razonamiento explícito: es un modelo de ranking, no generativo.

## Casos de uso

- RAG sobre literatura biomédica: reordenar los 100 mejores candidatos de una búsqueda BM25 o vectorial antes de pasarlos al LLM generador, mejorando la precisión de las respuestas con citas de PubMed.
- Búsqueda en ensayos clínicos: localizar ensayos relevantes para una consulta clínica concreta (por ejemplo, criterios de inclusión o tratamientos), gracias a su especialización en TREC Clinical Trials y BIRCO.
- Preguntas médicas con razonamiento: rankear pasajes para consultas largas que requieren varios pasos, usando la ventana extendida de hasta 8.192 tokens.
- Despliegue en entornos sin GPU: reranking en servidores CPU (24,9 pares por segundo con 8 hilos en un Intel Xeon Platinum 8468 en fp32), adecuado para clínicas o laboratorios con infraestructura limitada.
- Filtrado de resultados en buscadores internos de documentación clínica: reducir falsos positivos antes de mostrar resultados a profesionales sanitarios.
- Evaluación de sistemas de recuperación: usar el modelo como componente de referencia en pipelines de evaluación de recuperación médica (bio-en, MTEB medical).
- Procesamiento por lotes a gran escala: con 3.047 pares por segundo en una H100 en bf16, es viable reordenar corpus completos de resúmenes PubMed.

## Benchmarks y rendimiento

nDCG@10 tras reordenar los 100 mejores candidatos de la primera etapa; HAKARI es la puntuación del leaderboard (0 a 100).

| Modelo | Parametros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-M | 120M | 0.352 | 0.403 | 43.6 | 0.390 |
| ettin-reranker-150m | 150M | 0.294 | 0.376 | 37.0 | 0.344 |
| MedCPT-Cross-Encoder | 110M | 0.279 | 0.354 | 33.4 | 0.297 |
| jina-reranker-v2-base | 278M | 0.293 | 0.355 | 37.8 | 0.340 |
| Qwen3-Reranker-0.6B | 0.6B | 0.345 | 0.376 | 41.5 | 0.383 |
| Qwen3-Reranker-4B (profesor) | 4B | 0.384 | 0.407 | 48.2 | 0.429 |

Fuera del dominio biomédico, el modelo queda ligeramente por debajo de un reranker general del mismo tamaño:

| Benchmark | Alambic-M | ettin-reranker-150m |
|---|---|---|
| NanoBEIR (13 datasets) | 0.700 | 0.715 |
| MTEB(eng, v2), 10 tareas de retrieval | 0.550 | 0.575 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-M |
|---|---|
| Una GPU H100, bf16 | 3.047 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 24,9 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 120M de parámetros en bf16 los pesos ocupan aproximadamente 240 MB, por lo que cabe en cualquier GPU consumer.
- GPU recomendadas: H100 para máximo rendimiento (3.047 pares por segundo en bf16); cualquier GPU consumer moderna es suficiente para uso interactivo.
- Cabe en GPU consumer: sí, con amplio margen (los pesos en fp32 ocupan menos de 0,5 GB, según el tamaño del repo).
- Opciones de despliegue: `sentence-transformers`, `transformers`, `text-embeddings-inference` y endpoints compatibles (según los tags del Hub).
- Latencia y throughput: 3.047 pares por segundo en H100 (bf16) y 24,9 pares por segundo en CPU de 8 hilos (fp32), con entradas de hasta 512 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Rendimiento (MTEB medical) |
|---|---|---|---|---|---|
| Alambic-M | 120M | 8.192 tokens | Biomédico y clínico | Apache 2.0 | 0.390 |
| Alambic-S | 68M | No disponible | Biomédico y clínico | Apache 2.0 | 0.361 |
| Alambic-L | 310M | No disponible | Biomédico y clínico | Apache 2.0 | 0.399 |
| MedCPT-Cross-Encoder | 110M | No disponible | Biomédico | No disponible | 0.297 |
| ettin-reranker-150m | 150M | No disponible | General | No disponible | 0.344 |
| Qwen3-Reranker-0.6B | 0.6B | No disponible | General | No disponible | 0.383 |

## Limitaciones y advertencias

- Modelo especializado: en recuperación de dominio general queda por debajo de rerankers generales del mismo tamaño (NanoBEIR 0.700 frente a 0.715; MTEB(eng, v2) 0.550 frente a 0.575).
- Solo inglés: no soporta otros idiomas.
- Las consultas de entrenamiento son sintéticas, lo que puede introducir sesgos respecto a consultas reales de usuarios.
- La brecha restante frente a rerankers grandes se concentra en consultas que requieren razonamiento multi-paso.
- No es una herramienta de asesoramiento médico ni de soporte a decisiones clínicas: recupera documentos, no genera recomendaciones.
- Licencia Apache 2.0: permite uso comercial con atribución, sin restricciones adicionales conocidas.
- El modelo tiene pocas descargas (22) y likes (2) en el Hub, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/gwenlake/alambic-m
- Artículo: https://arxiv.org/abs/2612.26959
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-base
- Alambic-S: https://huggingface.co/gwenlake/alambic-s
- Alambic-L: https://huggingface.co/gwenlake/alambic-l
- Web de Gwenlake: https://gwenlake.com/
- Documentación de Gwenlake Atlas: https://docs.gwenlake.com/atlas/
- LinkedIn de Gwenlake: https://fr.linkedin.com/company/gwenlake
