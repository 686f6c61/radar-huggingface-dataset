# castorini/gaggle-reranker-0.9b-20261108

## Resumen

Gaggle reranker 0.9B (identificador `castorini/gaggle-reranker-0.9b-20261108`) es un modelo de reordenamiento (reranking) pointwise para recuperación de información, desarrollado por el grupo Castorini. Puntúa pares (consulta, pasaje) uno a uno y se emplea para reordenar los candidatos devueltos por un recuperador de primera etapa como BM25. Su función es mejorar la precisión de los resultados finales sin el coste computacional de un modelo de mayor tamaño.

El modelo se construye sobre un backbone propio de 0,89B parámetros preentrenado desde cero sobre el corpus ClimbMix, sin depender de ningún modelo de terceros. La arquitectura es un transformer nanochat de 32 capas, anchura 1.152, 9 cabezas de dimensión 128 y contexto de 2.048 tokens. El reranker final conserva 0,85B parámetros, ya que descarta las filas de salida del modelo de lenguaje salvo las dos que usa para puntuar.

Su relevancia radica en la relación calidad/tamaño: con aproximadamente una cuarta parte de los parámetros del reranker de 3,2B de la misma familia, queda solo 0,009 nDCG@10 por debajo en TREC DL y 0,014 por debajo en BEIR. Todo el pipeline (corpus, receta de preentrenamiento y datos de ajuste) es público y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer nanochat causal, 32 capas, anchura 1.152, 9 cabezas de dimension 128, value embeddings en cada cuarta capa |
| Parametros totales | 849.349.818 (0,85B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado con truncamiento a 128 tokens de consulta y 512 de pasaje) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (custom_code, libreria nanochat) |

## Arquitectura y entrenamiento

El backbone es un transformer causal de tipo nanochat con 32 capas, anchura 1.152, 9 cabezas de atención de dimensión 128 y un contexto de 2.048 tokens. Incorpora value embeddings en cada cuarta capa. El modelo se preentrenó desde cero sobre ClimbMix durante 287B tokens (hasta el paso 229.067). La puntuación se obtiene como `s(q, d) = logit(" true") − logit(" false")` en el último token del prompt, leída de dos filas preentrenadas de la cabeza del modelo de lenguaje (2 × 1.152 = 2.304 parámetros); no se añadió ninguna cabeza de clasificación. El prompt es `<|bos|>Query: {query}\nPassage: {passage}\nRelevant:` y el tokenizador es un BPE a nivel de byte de 32.768 entradas.

El ajuste fino usa el dataset RLHN-250K (247.534 instancias), un subconjunto curado de siete colecciones de recuperación de la mezcla de entrenamiento de BGE en el que una cascada de LLM reetiqueta falsos negativos como positivos. El objetivo es estimación contrastiva localizada (LCE): un softmax sobre un positivo y K negativos duros muestreados por consulta, con temperatura τ = 1 y K ∈ {7, 15, 23} elegido por instancia. No hay destilación, datos sintéticos ni modelo profesor. El entrenamiento consistió en una época con AdamW (β = 0,9/0,95, weight decay 0,01), learning rate máximo de 5 × 10⁻⁵ con 150 pasos de calentamiento y decaimiento coseno, clipping de gradiente en norma global 12, batch efectivo de 128 grupos de consulta por actualización y 1.928 actualizaciones en una NVIDIA H200, con pesos y estado del optimizador en FP32 y matmuls en TF32.

## Capacidades

- Reordenamiento pointwise de pares (consulta, pasaje) mediante puntuación logit de los tokens " true" y " false".
- Reordenamiento de candidatos de primera etapa (por ejemplo, top-100 de BM25) para mejorar nDCG@10.
- Puntuación de relevancia en recuperación de información general y dominios específicos (biomedicina, noticias, ciencia, finanzas).
- Procesamiento de consultas de hasta 128 tokens y pasajes de hasta 512 tokens en el régimen de entrenamiento, con margen hasta 2.048 tokens en inferencia.
- Integración con la librería `sentence-transformers` y con `transformers` (>= 4.52) mediante `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Método `rerank(query, passages, tokenizer=...)` que devuelve pares (puntuación, pasaje) ordenados.
- Capacidad multilingüe: no disponible (solo inglés).
- Soporte de tool calling, agentes, visión o audio: no disponible.

## Casos de uso

- Reordenamiento en motores de búsqueda documental: se recuperan los 100 mejores candidatos con BM25 y el modelo los reordena; en TREC DL mejora el nDCG@10 medio de 0,393 a 0,632, lo que lo hace adecuado para pipelines de búsqueda web o corporativa.
- Búsqueda biomédica y científica: obtiene 0,852 en TREC-COVID y 0,773 en SciFact, por lo que sirve para reordenar resultados en buscadores de literatura médica o repositorios científicos.
- Atención al cliente con base de conocimiento: reordena artículos y FAQ recuperados por un buscador léxico antes de pasarlos a un LLM generador, reduciendo el contexto irrelevante.
- Sistemas RAG (generación aumentada por recuperación): actúa como segunda etapa entre el retriever y el generador, mejorando la precisión de los pasajes que se inyectan en el prompt.
- Búsqueda en dominios financieros y de noticias: con 0,440 en FiQA y 0,499 en TREC-News, es útil para reordenar resultados en portales financieros o agregadores de noticias.
- Filtrado de duplicados y relevancia en pipelines de datos: puntúa pares consulta-documento para descartar candidatos poco relevantes antes de etapas costosas.
- Evaluación de sistemas de recuperación: al ser un reranker ligero (0,85B), permite iterar rápidamente sobre conjuntos de evaluación BEIR y TREC sin grandes recursos de GPU.

## Benchmarks y rendimiento

nDCG@10 reordenando los 100 mejores candidatos de BM25 recuperados con Pyserini, truncamiento 128/512 y evaluación con `trec_eval`.

| | DL19 | DL20 | DL21 | DL22 | DL23 | Media |
|---|---:|---:|---:|---:|---:|---:|
| BM25 (primera etapa) | 0,506 | 0,480 | 0,446 | 0,269 | 0,263 | 0,393 |
| Este modelo (0,85B) | 0,759 | 0,714 | 0,710 | 0,525 | 0,450 | 0,632 |
| gaggle-reranker-20261005 (3,2B) | 0,757 | 0,723 | 0,714 | 0,533 | 0,480 | 0,641 |

| | COVID | News | Robust04 | NFCorpus | SciFact | SCIDOCS | FiQA | Media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 (primera etapa) | 0,595 | 0,395 | 0,407 | 0,322 | 0,679 | 0,149 | 0,236 | 0,398 |
| Este modelo (0,85B) | 0,852 | 0,499 | 0,563 | 0,378 | 0,773 | 0,227 | 0,440 | 0,533 |
| gaggle-reranker-20261005 (3,2B) | 0,859 | 0,515 | 0,592 | 0,380 | 0,790 | 0,236 | 0,455 | 0,547 |

Frente a las ejecuciones individuales del backbone de 3,3B con la misma receta (medias de cuatro: 0,640 en DL y 0,544 en BEIR), este modelo queda 0,008 por debajo en TREC DL y 0,011 por debajo en BEIR. Cuatro ejecuciones de esta receta sobre el backbone de 3,3B varían aproximadamente 0,003 en cada media de benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en bfloat16, un modelo de 0,85B ocupa aproximadamente 1,7 GB, más overhead de activaciones y tokenizador.
- GPU recomendadas: el autor muestra salida en una NVIDIA L40S; el entrenamiento se realizó en una NVIDIA H200. Cualquier GPU con suficiente VRAM para bfloat16 debería servir.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más en bfloat16 (estimación basada en el tamaño de parámetros, no confirmada por el autor).
- Opciones de despliegue: `transformers` (>= 4.52) con `trust_remote_code=True`, integración con `sentence-transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TREC DL (media) | BEIR (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| gaggle-reranker-0.9b-20261108 | 0,85B | 2.048 | 0,632 | 0,533 | MIT | Hugging Face |
| gaggle-reranker-20261005 | 3,2B | No disponible | 0,641 | 0,547 | No disponible | Hugging Face |
| BM25 (primera etapa) | No aplica | No aplica | 0,393 | 0,398 | No aplica | Pyserini |

No se dispone de datos de otros rerankers comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües.
- Entrenado con truncamiento a 128 tokens de consulta y 512 de pasaje; aunque en inferencia el límite es el contexto de 2.048 tokens, el rendimiento fuera del régimen de entrenamiento no está validado.
- Cuatro de las siete colecciones BEIR (TREC-COVID, TREC-News, Robust04 y NFCorpus) están fuera del dominio de RLHN-250K, por lo que el rendimiento en dominios no vistos puede degradarse.
- Es un modelo de una sola ejecución, no un model soup; la varianza entre ejecuciones de la misma receta en el backbone de 3,3B es de aproximadamente 0,003 en cada media de benchmark.
- Riesgo de alucinación: no aplica de forma directa al ser un reranker, pero las puntuaciones pueden ser poco fiables en pares consulta-pasaje muy alejados de la distribución de entrenamiento.
- Sesgos conocidos: no disponibles.
- Licencia MIT, que permite uso comercial sin restricciones adicionales declaradas.
- Requiere `trust_remote_code=True` por el uso de código personalizado de la librería nanochat, lo que implica ejecutar código del repositorio.
- El modelo descarta la cabeza del modelo de lenguaje salvo dos filas; no puede usarse para generación de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castorini/gaggle-reranker-0.9b-20261108
- Modelo base: https://huggingface.co/castorini/gaggle-nanochat-0.9b-pretrained-climbmix-20261105
- Reranker de 3,2B de la familia: https://huggingface.co/castorini/gaggle-reranker-20261005
- Dataset de entrenamiento: https://huggingface.co/datasets/rlhn/rlhn-250K
- Pyserini: https://github.com/castorini/pyserini
- Paper (arXiv): https://arxiv.org/abs/2610.11922
