# gwenlake/alambic-s

## Resumen

Alambic-S es un reranker (cross-encoder) especializado en texto biomédico y clínico, desarrollado por Gwenlake y publicado en Hugging Face bajo el identificador `gwenlake/alambic-s`. Con 68 millones de parámetros, su función es puntuar la relevancia de un pasaje respecto a una consulta dentro de un pipeline de recuperación de información (RAG), no generar respuestas. El modelo está destilado a partir de Qwen3-Reranker-4B y forma parte de una familia de tres modelos (Alambic-S, Alambic-M y Alambic-L) documentada en el paper *Alambic: Open Medical Rerankers* (arXiv:2612.26959).

Su relevancia radica en que, según la model card, supera a todos los rerankers abiertos de hasta 568M de parámetros en los cuatro benchmarks médicos evaluados (bio-en, Clinical trials, HAKARI medical y MTEB medical), manteniendo un tamaño lo bastante reducido para ejecutarse en CPU sin GPU. Está construido sobre una arquitectura ModernBERT de 19 capas con tamaño oculto de 512, inicializado desde el encoder Ettin 68M (`jhu-clsp/ettin-encoder-68m`), y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder, 19 capas, hidden size 512 |
| Parametros totales | 68.407.809 (~68M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con entradas de hasta 1.024 tokens; acepta hasta 7.999 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, ejecutable en fp32 y bf16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 0,3 GB) |

## Arquitectura y entrenamiento

Alambic-S es un cross-encoder basado en ModernBERT, con 19 capas y dimensión oculta de 512, inicializado desde el encoder `jhu-clsp/ettin-encoder-68m`. Recibe un par (consulta, pasaje) y devuelve una puntuación de relevancia; no requiere instrucciones ni prefijos especiales. Fue entrenado con entradas de hasta 1.024 tokens, aunque en evaluación admite secuencias de hasta 7.999 tokens.

El entrenamiento consistió en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos, que combinan preguntas biomédicas, consultas sintéticas generadas sobre resúmenes de PubMed y ensayos clínicos, y consultas largas que requieren razonamiento. En las listas de razonamiento se combinó además un segundo profesor más potente, Nemotron-3.5-Rerank-8B. Los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento para evitar contaminación.

## Capacidades

- Puntuación de relevancia consulta-pasaje mediante cross-encoder, apta para reordenar candidatos de una primera etapa de recuperación (por ejemplo, resultados de BM25).
- Especialización en dominios biomédico, clínico y de ensayos clínicos (literatura PubMed, tareas de recuperación médica, preguntas clínicas).
- Soporte de consultas largas de hasta 7.999 tokens, útil para pasajes extensos o consultas con razonamiento.
- No requiere instrucciones ni prefijos: funciona directamente con pares (query, passage).
- Integración sencilla con `sentence-transformers` (`CrossEncoder`) y con `transformers` (`AutoModelForSequenceClassification`).
- Compatible con Text Embeddings Inference (TEI) y endpoints compatibles según los tags del Hub.
- Capacidad de ordenación optimizada en CPU: ordenar los candidatos por longitud antes de agrupar en lotes produce puntuaciones idénticas y acelera el reranking de 100 candidatos entre 2,4 y 2,9 veces.
- No es un modelo generativo: no produce texto, no tiene modo de razonamiento explícito ni capacidades multimodales.

## Casos de uso

- RAG sobre literatura biomédica: reordenar los 100 primeros candidatos devueltos por un buscador léxico (BM25) o vectorial para mejorar la precisión del contexto entregado al LLM en un sistema de preguntas y respuestas sobre PubMed.
- Recuperación en ensayos clínicos: ordenar candidatos de bases de datos de ensayos clínicos (como TREC Clinical Trials) para localizar estudios relevantes a una consulta clínica concreta.
- Búsqueda de evidencia en sistemas internos de hospitales o aseguradoras: integrar el reranker como segunda etapa de un pipeline de recuperación documental sobre guías clínicas y protocolos, aprovechando que se ejecuta en CPU sin GPU.
- Asistente de revisión sistemática: priorizar artículos candidatos según su relevancia a una pregunta de investigación, reduciendo el volumen de documentos que el revisor debe leer manualmente.
- Reranking en plataformas de datos médicos: usar el modelo como componente de un pipeline de búsqueda semántica en entornos con recursos limitados (sin GPU), gracias a su tamaño de 68M y a su rendimiento en CPU (44,8 pares por segundo con 8 hilos).
- Evaluación y benchmarking de sistemas de recuperación médica: emplear el modelo como componente de referencia en experimentos de recuperación sobre conjuntos como bio-en, HAKARI medical o MTEB medical, donde la model card publica resultados reproducibles.
- Búsqueda de respuestas clínicas en preguntas de razonamiento: reordenar candidatos para consultas largas que requieren varios pasos de razonamiento, aprovechando la ventana de hasta 7.999 tokens, aunque con la limitación de que la brecha frente a rerankers grandes es mayor en este tipo de consultas.

## Benchmarks y rendimiento

Resultados de nDCG@10 tras reordenar los 100 primeros candidatos de la primera etapa (HAKARI es la puntuación del leaderboard, de 0 a 100):

| Modelo | Parametros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-S | 68M | 0,322 | 0,400 | 39,3 | 0,361 |
| ettin-reranker-68m | 68M | 0,282 | 0,353 | 36,3 | 0,336 |
| ms-marco-MiniLM-L6-v2 | 23M | 0,230 | 0,254 | 28,3 | 0,271 |
| Qwen3-Reranker-4B (profesor) | 4B | 0,384 | 0,407 | 48,2 | 0,429 |

Detalle de los conjuntos: bio-en agrupa 12 datasets biomédicos con 1.266 consultas (NFCorpus, SciFact, SCIDOCS y TREC-COVID decontaminados, más las ocho tareas R2MED, con top-100 de BM25); Clinical trials incluye TREC Clinical Trials 2021 y 2022 y BIRCO Clinical-Trial (175 consultas, top-100 de BM25); HAKARI medical es el leaderboard público con 13 datasets; MTEB medical es la media de 17 tareas de recuperación médica de MTEB con top-100 de BM25. Todos los modelos se midieron con los mismos candidatos y protocolo.

Fuera del dominio biomédico, el modelo rinde ligeramente por debajo de un reranker general del mismo tamaño:

| Benchmark | Alambic-S | ettin-reranker-68m |
|---|---|---|
| NanoBEIR (13 datasets) | 0,680 | 0,695 |
| MTEB(eng, v2), 10 tareas de recuperación | 0,540 | 0,569 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-S |
|---|---|
| Una GPU H100, bf16 | 3.765 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 44,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 68M de parámetros en bf16 los pesos ocupan aproximadamente 0,14 GB, por lo que cabe en cualquier GPU consumer con holgura.
- GPU recomendadas: la model card reporta 3.765 pares por segundo en una H100 con bf16; no se publican cifras para otras GPU.
- Cabe en GPU consumer: sí, por tamaño (68M de parámetros, repo de 0,3 GB); no se especifican modelos concretos de GPU consumer.
- Opciones de despliegue: `sentence-transformers` (`CrossEncoder`), `transformers` (`AutoModelForSequenceClassification`), Text Embeddings Inference (TEI) y endpoints compatibles (según los tags del Hub). También se ejecuta en CPU sin GPU.
- Latencia y throughput: 44,8 pares por segundo en CPU con 8 hilos (Intel Xeon Platinum 8468, fp32) y 3.765 pares por segundo en H100 con bf16, para entradas de hasta 512 tokens. Ordenar los candidatos por longitud antes de agrupar en lotes acelera el reranking de 100 candidatos entre 2,4 y 2,9 veces en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | bio-en | Clinical trials | HAKARI medical | MTEB medical | Licencia |
|---|---|---|---|---|---|---|---|
| Alambic-S | 68M | Entrenado a 1.024, acepta hasta 7.999 | 0,322 | 0,400 | 39,3 | 0,361 | Apache 2.0 |
| ettin-reranker-68m | 68M | no disponible | 0,282 | 0,353 | 36,3 | 0,336 | no disponible |
| ms-marco-MiniLM-L6-v2 | 23M | no disponible | 0,230 | 0,254 | 28,3 | 0,271 | no disponible |
| Qwen3-Reranker-4B (profesor) | 4B | no disponible | 0,384 | 0,407 | 48,2 | 0,429 | no disponible |

Dentro de la propia familia, la model card publica también Alambic-M (120M: 0,352 / 0,403 / 43,6 / 0,390) y Alambic-L (310M: 0,360 / 0,414 / 44,6 / 0,399), ambos con resultados superiores a Alambic-S en los cuatro benchmarks. En dominio general, ettin-reranker-68m supera ligeramente a Alambic-S en NanoBEIR (0,695 frente a 0,680) y en MTEB(eng, v2) (0,569 frente a 0,540).

## Limitaciones y advertencias

- El modelo es de dominio específico: solo está especializado en recuperación biomédica y clínica; en dominio general rinde por debajo de un reranker general del mismo tamaño.
- Solo soporta inglés.
- Las consultas de entrenamiento son sintéticas, lo que puede introducir sesgos de distribución respecto a consultas reales.
- La brecha restante frente a rerankers grandes se concentra en consultas que requieren razonamiento multi-paso.
- No es un modelo generativo ni un sistema de recomendación médica: recupera documentos, no da consejo médico y no debe usarse como herramienta de soporte a decisiones clínicas.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero sí existe riesgo de puntuaciones de relevancia erróneas en pasajes ambiguos o fuera del dominio entrenado.
- Restricciones de licencia: Apache 2.0 permite uso comercial; no se indican restricciones adicionales en la model card.
- El modelo base `jhu-clsp/ettin-encoder-68m` y los modelos comparados de la tabla no tienen licencia explícita en la información proporcionada.
- Versión y fecha: el modelo se creó el 14 de diciembre de 2026 y se actualizó el 18 de diciembre de 2026; con 20 descargas y 2 likes en el Hub, es un modelo reciente con poca validación externa todavía.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gwenlake/alambic-s
- Paper *Alambic: Open Medical Rerankers*: https://arxiv.org/abs/2612.26959
- Modelo base Ettin 68M: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Alambic-M: https://huggingface.co/gwenlake/alambic-m
- Alambic-L: https://huggingface.co/gwenlake/alambic-l
- Web de Gwenlake: https://gwenlake.com/
- Documentación de Gwenlake Atlas: https://docs.gwenlake.com/atlas/
- LinkedIn de Gwenlake: https://fr.linkedin.com/company/gwenlake
