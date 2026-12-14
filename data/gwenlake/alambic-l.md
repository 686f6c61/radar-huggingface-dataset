# gwenlake/alambic-l

## Resumen

Alambic-L es un reranker (cross-encoder) especializado en texto biomédico y clínico, desarrollado por gwenlake. Con 310 millones de parámetros, está destilado del reranker Qwen3-Reranker-4B y conserva aproximadamente el 93 % de la calidad de su profesor con trece veces menos parámetros, igualándolo en recuperación de ensayos clínicos. Forma parte de una familia de tres modelos (Alambic-S de 68M, Alambic-M de 120M y Alambic-L de 310M) que pueden ejecutarse sin GPU.

El modelo resuelve el problema de la segunda fase de recuperación de información (reranking) en dominios donde los rerankers generalistas pierden precisión: literatura biomédica, ensayos clínicos y preguntas médicas. Se inicializa desde BioClinical ModernBERT large y se entrena mediante destilación listwise de las puntuaciones de su profesor, lo que lo hace adecuado para pipelines de RAG médico donde el coste computacional y la latencia importan.

Es relevante ahora porque ofrece una alternativa abierta (Apache 2.0), ligera y ejecutable en CPU para tareas de ranking médico, un nicho tradicionalmente dominado por modelos mucho más grandes o por servicios propietarios. Su ventana de entrenamiento es de 1.024 tokens, aunque acepta entradas de hasta 8.192.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (21 capas, salida temprana de un encoder de 28 capas, hidden size 1024) |
| Parámetros totales | 310.031.361 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con 1.024 tokens; acepta hasta 8.192 |
| Tipos de cuantización | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Alambic-L es un cross-encoder basado en ModernBERT: toma un par consulta-pasaje y devuelve una puntuación de relevancia. Concretamente, es una salida temprana (early exit) de 21 capas de un encoder de 28 capas, con tamaño oculto de 1024, inicializado desde BioClinical ModernBERT large (`thomas-sounack/BioClinical-ModernBERT-large`). No requiere instrucción ni prefijo en la entrada.

El entrenamiento consiste en destilación listwise de las puntuaciones de Qwen3-Reranker-4B sobre aproximadamente 257.000 listas de candidatos, compuestas de question answering biomédico, consultas sintéticas sobre resúmenes de PubMed y ensayos clínicos generadas por un generador de pesos abiertos, y consultas largas que requieren razonamiento. En las listas de razonamiento se combina un segundo profesor más potente, Nemotron-3.5-Rerank-8B, con el primero. Los datos de entrenamiento se filtraron contra todos los conjuntos de test antes del entrenamiento para evitar contaminación.

## Capacidades

- Ranking de pasajes para recuperación de información y RAG sobre literatura biomédica, ensayos clínicos y question answering médico.
- Puntuación de relevancia consulta-pasaje como cross-encoder estándar, sin instrucciones ni prefijos.
- Manejo de consultas largas que requieren razonamiento, aunque con mayor brecha frente a rerankers grandes.
- Procesamiento de entradas de hasta 8.192 tokens (entrenado con 1.024).
- Ejecución sin GPU, con throughput viable en CPU.
- Compatible con `sentence-transformers` (CrossEncoder), `transformers` y text-embeddings-inference.
- No soporta tool calling, agentes ni capacidades multimodales.

## Casos de uso

- RAG médico sobre PubMed: el modelo reordena los 100 candidatos recuperados por BM25 o un retriever denso antes de pasarlos al generador, mejorando la precisión de las citas en respuestas sobre literatura biomédica.
- Búsqueda en ensayos clínicos: con un nDCG@10 de 0,414 en TREC Clinical Trials 2021/2022 y BIRCO, es adecuado para sistemas que localizan estudios relevantes para un criterio de elegibilidad o una pregunta de investigación.
- Asistencia a la revisión sistemática: filtra y ordena grandes volúmenes de resúmenes para priorizar los artículos que un revisor humano debe leer primero.
- Búsqueda clínica interna en hospitales: al ejecutarse en CPU (8,4 pares/s en un Xeon Platinum 8468 con 8 hilos), permite desplegar reranking en infraestructura sin GPU.
- Enriquecimiento de bases de conocimiento farmacológicas: puntúa la relevancia de fragmentos de documentación sobre fármacos, contraindicaciones e interacciones.
- Evaluación de calidad de recuperación: sirve como componente de referencia en pipelines de evaluación de sistemas de búsqueda médica gracias a sus resultados publicados y protocolo reproducible.
- Pre-filtrado en pipelines de alta carga: con 1.603 pares/s en una H100 en bf16, puede reordenar grandes lotes antes de un modelo mayor.

## Benchmarks y rendimiento

nDCG@10 tras reordenar los 100 mejores candidatos de la primera fase; HAKARI es la puntuación del leaderboard (0 a 100).

| Modelo | Parámetros | bio-en | Clinical trials | HAKARI medical | MTEB medical |
|---|---|---|---|---|---|
| Alambic-L | 310M | 0,360 | 0,414 | 44,6 | 0,399 |
| ettin-reranker-400m | 400M | 0,305 | 0,377 | 38,5 | 0,356 |
| mxbai-rerank-base-v2 | 0,5B | 0,307 | 0,379 | 38,2 | 0,359 |
| Qwen3-Reranker-0.6B | 0,6B | 0,345 | 0,376 | 41,5 | 0,383 |
| Qwen3-Reranker-4B (profesor) | 4B | 0,384 | 0,407 | 48,2 | 0,429 |

Fuera del dominio biomédico:

| Benchmark | Alambic-L | ettin-reranker-400m |
|---|---|---|
| NanoBEIR (13 conjuntos) | 0,716 | 0,724 |
| MTEB(eng, v2), 10 tareas de recuperación | 0,562 | 0,585 |

Velocidad (pares por segundo, entradas de hasta 512 tokens):

| Hardware | Alambic-L |
|---|---|
| Una GPU H100, bf16 | 1.603 |
| CPU, 8 hilos (Intel Xeon Platinum 8468), fp32 | 8,4 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 0,6-0,7 GB solo para pesos; con activaciones y lotes pequeños, menos de 2 GB.
- GPU recomendadas: H100 para máximo throughput (1.603 pares/s en bf16); cualquier GPU consumer con 4 GB o más de VRAM es suficiente para este tamaño.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y también en CPU.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `transformers`, text-embeddings-inference; el autor no menciona vLLM, llama.cpp ni Ollama.
- Latencia y throughput: 1.603 pares/s en H100 bf16; 8,4 pares/s en CPU de 8 hilos fp32. En CPU, ordenar los candidatos por longitud antes de agrupar en lotes acelera el reranking de 100 candidatos entre 2,4 y 2,9 veces con puntuaciones idénticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTEB medical | Licencia | Ejecutable en CPU |
|---|---|---|---|---|---|
| Alambic-L | 310M | 8.192 | 0,399 | Apache 2.0 | Sí |
| ettin-reranker-400m | 400M | no disponible | 0,356 | no disponible | no disponible |
| mxbai-rerank-base-v2 | 0,5B | no disponible | 0,359 | no disponible | no disponible |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | 0,383 | no disponible | no disponible |
| Qwen3-Reranker-4B | 4B | no disponible | 0,429 | no disponible | no disponible |

Alambic-L supera a todos los rerankers de tamaño comparable en los cuatro benchmarks biomédicos y se queda por debajo del profesor de 4B en bio-en, HAKARI y MTEB medical, aunque lo iguala en ensayos clínicos (0,414 frente a 0,407).

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Especializado en dominio biomédico: en recuperación general queda ligeramente por debajo de un reranker generalista del mismo tamaño (NanoBEIR 0,716 frente a 0,724; MTEB(eng, v2) 0,562 frente a 0,585).
- Sus consultas de entrenamiento son sintéticas, lo que puede introducir un desajuste con distribuciones reales de consultas.
- La brecha restante frente a rerankers grandes se concentra en consultas que requieren razonamiento en varios pasos.
- Recupera documentos; no da consejo médico ni es una herramienta de apoyo a la decisión clínica.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial sin restricciones adicionales conocidas.

## Enlaces

- Hugging Face: https://huggingface.co/gwenlake/alambic-l
- Modelo base: https://huggingface.co/thomas-sounack/BioClinical-ModernBERT-large
- Alambic-S: https://huggingface.co/gwenlake/alambic-s
- Alambic-M: https://huggingface.co/gwenlake/alambic-m
- Paper, blog, repositorio o demo: no disponible en la información proporcionada.
