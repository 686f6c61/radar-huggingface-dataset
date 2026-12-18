# gwenlake/alambic-l

## Resumen

Alambic-L es un modelo de reranking (cross-encoder) especializado en texto biomédico y clínico, desarrollado por Gwenlake. Se trata de un modelo de 310 millones de parámetros que puntúa pares consulta-pasaje para ordenar candidatos recuperados en una primera fase de búsqueda, y forma parte de una familia de tres modelos (Alambic-S, Alambic-M y Alambic-L) destilados a partir del teacher Qwen3-Reranker-4B.

La propuesta principal es la eficiencia: Alambic-L conserva aproximadamente el 93 % de la calidad de su teacher de 4B con trece veces menos parámetros, iguala al teacher en recuperación de ensayos clínicos y puede ejecutarse sin GPU. Está construido sobre BioClinical-ModernBERT-large, un encoder especializado en dominio clínico, y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque cubre un nicho concreto —reranking en pipelines RAG sobre literatura biomédica, ensayos clínicos y preguntas médicas— con un coste de despliegue muy bajo comparado con los rerankers generalistas de mayor tamaño, y con un protocolo de evaluación publicado y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder, 21 capas (early exit de un encoder de 28 capas), hidden size 1024 |
| Parametros totales | 310.031.361 (310M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con hasta 1.024 tokens; acepta hasta 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estándar de transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Alambic-L es un cross-encoder basado en ModernBERT, inicializado desde `thomas-sounack/BioClinical-ModernBERT-large`. La arquitectura final tiene 21 capas, resultado de aplicar un early exit sobre el encoder de 28 capas del modelo base, con un tamaño de capa oculta de 1024. Recibe un par (consulta, pasaje) y devuelve una puntuación de relevancia escalar, sin necesidad de instrucciones ni prefijos especiales.

El entrenamiento consistió en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos. Las listas provienen de tres fuentes: preguntas biomédicas de respuesta abierta, consultas sintéticas generadas sobre resúmenes de PubMed y ensayos clínicos por un generador de pesos abiertos, y consultas largas que requieren razonamiento. En las listas de razonamiento se combinó un segundo teacher, Nemotron-3.5-Rerank-8B, con el primero. Los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento para evitar contaminación.

## Capacidades

- Reranking de pasajes para recuperación de información biomédica, ensayos clínicos y preguntas médicas.
- Puntuación de relevancia consulta-pasaje mediante cross-encoder, sin instrucciones ni prefijos.
- Manejo de consultas largas que requieren razonamiento multi-paso, hasta 8.192 tokens.
- Integración como segunda etapa en pipelines RAG (reordena los top-k candidatos de un retriever de primera fase como BM25).
- Compatible con `sentence-transformers` (clase `CrossEncoder`), con `transformers` (`AutoModelForSequenceClassification`) y con `text-embeddings-inference`.
- No es un modelo generativo: no produce texto, no hace tool calling y no soporta agentes.

## Casos de uso

- Búsqueda en literatura biomédica: reordenar los top-100 resultados de BM25 o de un retriever denso sobre PubMed para mejorar el nDCG@10 en consultas médicas, aprovechando su especialización en dominio bio-en.
- Recuperación de ensayos clínicos: filtrar y ordenar candidatos de TREC Clinical Trials o BIRCO Clinical-Trial antes de alimentar un sistema de revisión; el modelo iguala al teacher de 4B en esta tarea con 310M de parámetros.
- Pipelines RAG clínicos: actuar como segunda etapa de reranking en sistemas de preguntas médicas donde la precisión del pasaje recuperado es crítica y la ventana de contexto del LLM generador es limitada.
- Despliegue en CPU sin GPU: al ejecutarse sin acelerador (8,4 pares/s en CPU de 8 hilos), es adecuado para entornos con restricciones de infraestructura o procesamiento por lotes nocturno sobre corpus grandes.
- Ordenación de resultados en buscadores internos de documentación médica: clasificar documentos por relevancia a una consulta en inglés dentro de un portal de conocimiento clínico.
- Evaluación de recuperadores: usar las puntuaciones del reranker como referencia para comparar la calidad de distintos retrievers de primera fase en un mismo corpus biomédico.
- Filtrado de candidatos en sistemas de evidencia médica: priorizar resúmenes y artículos antes de la extracción de información estructurada.

## Benchmarks y rendimiento

Resultados publicados por el autor (nDCG@10 tras reordenar los top-100 candidatos de la primera fase; HAKARI es la puntuación del leaderboard de 0 a 100):

| Modelo | Parámetros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-L | 310M | 0,360 | 0,414 | 44,6 | 0,399 |
| ettin-reranker-400m | 400M | 0,305 | 0,377 | 38,5 | 0,356 |
| mxbai-rerank-base-v2 | 0,5B | 0,307 | 0,379 | 38,2 | 0,359 |
| Qwen3-Reranker-0,6B | 0,6B | 0,345 | 0,376 | 41,5 | 0,383 |
| Qwen3-Reranker-4B (teacher) | 4B | 0,384 | 0,407 | 48,2 | 0,429 |

Composición de los benchmarks: bio-en agrupa 12 datasets biomédicos y 1.266 consultas (NFCorpus, SciFact, SCIDOCS y TREC-COVID descontaminados, más las ocho tareas R2MED) con top-100 de BM25; Clinical trials incluye TREC Clinical Trials 2021 y 2022 y BIRCO Clinical-Trial (175 consultas, top-100 de BM25); HAKARI medical es el leaderboard público con 13 datasets; MTEB medical es la media de 17 tareas de recuperación médica de MTEB.

Fuera del dominio biomédico el modelo rinde ligeramente por debajo de un reranker generalista del mismo tamaño:

| Benchmark | Alambic-L | ettin-reranker-400m |
|---|---|---|
| NanoBEIR (13 datasets) | 0,716 | 0,724 |
| MTEB(eng, v2), 10 tareas de recuperación | 0,562 | 0,585 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-L |
|---|---|
| Una GPU H100, bf16 | 1.603 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 8,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la documentación; con 310M de parámetros en bf16 son del orden de 0,6-0,8 GB de pesos, más memoria de activaciones según el tamaño de lote.
- GPU recomendadas: H100 para máximo throughput (1.603 pares/s en bf16); cualquier GPU consumer reciente puede ejecutarlo dado su tamaño.
- Cabe en GPU consumer: sí, con holgura en tarjetas de 8 GB o más.
- Ejecución en CPU: sí, con 8 hilos a 8,4 pares/s. El autor recomienda ordenar los candidatos por longitud antes de agrupar en lotes en CPU: las puntuaciones son idénticas y el reranking de 100 candidatos es entre 2,4 y 2,9 veces más rápido.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `transformers` (AutoModelForSequenceClassification), `text-embeddings-inference` (el modelo incluye el tag `text-embeddings-inference` y `endpoints_compatible`).
- Latencia y throughput: medidos a pares por segundo en los escenarios anteriores; no se publican latencias individuales.

## Comparativa con modelos similares

| Modelo | Parámetros | Dominio | Licencia | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|---|---|
| Alambic-L | 310M | Biomédico | Apache 2.0 | 0,360 | 0,414 | 44,6 | 0,399 |
| Alambic-M | 120M | Biomédico | no disponible | 0,352 | 0,403 | 43,6 | 0,390 |
| Alambic-S | 68M | Biomédico | no disponible | 0,322 | 0,400 | 39,3 | 0,361 |
| ettin-reranker-400m | 400M | Generalista | no disponible | 0,305 | 0,377 | 38,5 | 0,356 |
| mxbai-rerank-base-v2 | 0,5B | Generalista | no disponible | 0,307 | 0,379 | 38,2 | 0,359 |
| Qwen3-Reranker-0,6B | 0,6B | Generalista | no disponible | 0,345 | 0,376 | 41,5 | 0,383 |
| Qwen3-Reranker-4B (teacher) | 4B | Generalista | no disponible | 0,384 | 0,407 | 48,2 | 0,429 |

Todos los modelos se midieron con los mismos candidatos y el mismo protocolo. Alambic-L supera a los rerankers generalistas de tamaño similar en todos los benchmarks biomédicos y queda ligeramente por debajo en los generalistas (NanoBEIR y MTEB eng v2).

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas.
- Especialización: en recuperación generalista rinde ligeramente por debajo de rerankers generalistas de tamaño comparable (NanoBEIR 0,716 frente a 0,724).
- Brecha en razonamiento: la distancia restante respecto a rerankers grandes se concentra en consultas que requieren razonamiento multi-paso.
- Consultas sintéticas: las consultas de entrenamiento son sintéticas, lo que puede introducir un sesgo de distribución respecto a consultas reales de usuarios.
- No es asesoramiento médico: el modelo recupera documentos, no da consejo médico ni sirve como herramienta de soporte a decisiones clínicas.
- Riesgo de alucinación: al ser un cross-encoder que puntúa pasajes, no genera texto; el riesgo de alucinación recae en el LLM que consuma los pasajes reordenados.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas.
- Longitud: entrenado con entradas de hasta 1.024 tokens; aunque acepta hasta 8.192, el rendimiento en longitudes superiores al rango de entrenamiento no está validado explícitamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gwenlake/alambic-l
- Modelo hermano Alambic-S: https://huggingface.co/gwenlake/alambic-s
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large
- Paper (arXiv): https://arxiv.org/abs/2612.26959
- Web de Gwenlake: https://gwenlake.com/
- Documentación de Gwenlake Atlas: https://docs.gwenlake.com/atlas/
- LinkedIn de Gwenlake: https://fr.linkedin.com/company/gwenlake
