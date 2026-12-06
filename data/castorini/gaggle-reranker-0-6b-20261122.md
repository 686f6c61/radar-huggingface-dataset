# castorini/gaggle-reranker-0.6b-20261122

## Resumen

Gaggle-reranker-0.6b-20261122 es un modelo de reranking pointwise desarrollado por el grupo Castorini (University of Waterloo), miembro de la familia Gaggle de rerankers. Se trata de un modelo decoder-only de 0,52B parámetros construido sobre el backbone nanochat, preentrenado desde cero sobre el corpus ClimbMix, y afinado para reordenar los candidatos devueltos por un recuperador de primera etapa (típicamente BM25). El modelo puntúa un par (query, pasaje) cada vez mediante la diferencia de logits entre los tokens "true" y "false" en el último token del prompt.

Su relevancia radica en que iguala el rendimiento medio del reranker Gaggle de 0,9B en TREC DL (0,634 frente a 0,632) y BEIR (0,533 frente a 0,533) con aproximadamente un sexto de los parámetros del reranker de 3,2B, y a solo 0,008 y 0,013 nDCG@10 de distancia respectivamente. Toda la cadena —corpus, receta de preentrenamiento y datos de ajuste fino— es pública, sin dependencia de backbones de terceros.

La arquitectura es un transformer causal de 28 capas, anchura 1.024, 8 cabezas de dimensión 128 y contexto de 2.048 tokens. Se distribuye con licencia MIT y pesos en safetensors, con código personalizado (custom_code) bajo la librería nanochat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (nanochat): 28 capas, anchura 1.024, 8 cabezas de dimension 128, atencion causal, value embeddings cada 7 capas |
| Parametros totales | 520.096.210 (0,52B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (backbone); entrenado con truncamiento a 128 tokens de query y 512 de pasaje |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code, libreria nanochat); compatible con sentence-transformers y Transformers >= 4.52 |

## Arquitectura y entrenamiento

El modelo reutiliza el transformer causal del backbone nanochat de 0,55B, preentrenado desde cero sobre ClimbMix durante 287B tokens (checkpoint en el paso 229.067). En lugar de anadir una cabeza de clasificacion, el reranker descarta las filas del LM head salvo dos (2 x 1.024 = 2.048 parametros) y puntua cada par con `s(q, d) = logit(" true") - logit(" false")` leido en el ultimo token del prompt. El prompt es `<|bos|>Query: {query}\nPassage: {passage}\nRelevant:`. El tokenizador es el BPE byte-level de 32.768 entradas del backbone.

El ajuste fino se realizo sobre RLHN-250K (247.534 instancias), un subconjunto curado de siete colecciones de recuperacion de la mezcla de entrenamiento de BGE en el que una cascada de LLM reetiqueta falsos negativos como positivos. El objetivo es localized contrastive estimation (LCE): un softmax sobre un positivo y K negativos duros muestreados por query, con temperatura 1 y K perteneciente a {7, 15, 23} segun el pool disponible. Una sola epoca con AdamW (beta 0,9/0,95, weight decay 0,01), learning rate pico 5e-5 con 150 pasos de warm-up y decaimiento coseno, clipping de gradiente en norma global 12, batch efectivo de 128 grupos de query, 1.928 actualizaciones en una NVIDIA H200 con pesos y estado del optimizador en FP32 y matmuls TF32. No hay destilacion, datos sinteticos ni profesor; es una unica ejecucion, no un model soup.

## Capacidades

- Reranking pointwise de pares (query, pasaje) para reordenar candidatos de un recuperador de primera etapa.
- Puntuacion mediante diferencia de logits entre dos filas del LM head, sin cabeza de clasificacion adicional.
- Manejo de contexto de hasta 2.048 tokens por par, aunque entrenado con 128/512.
- Integracion con sentence-transformers y Transformers (AutoModelForSequenceClassification).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al ingles.
- No es un modelo generativo de proposito general: su unica funcion es puntuar relevancia.

## Casos de uso

- Reordenacion de resultados en motores de busqueda: se recuperan los top-100 candidatos con BM25 (por ejemplo, Pyserini) y el modelo reordena esos 100 pares por relevancia. Es su escenario nativo de evaluacion y donde alcanza nDCG@10 de 0,634 en TREC DL.
- Busqueda semantica en dominios cientificos: con nDCG@10 de 0,774 en SciFact y 0,851 en TREC-COVID, es adecuado para reranking en corpus biomedicos y de literatura cientifica tras una primera etapa lexical.
- Atencion al cliente con base de conocimiento: dado un corpus de articulos de ayuda, se recuperan candidatos por palabra clave y el modelo reordena los fragmentos mas relevantes antes de pasarlos a un LLM generador, reduciendo alucinaciones por contexto irrelevante.
- RAG (retrieval-augmented generation): actua como segunda etapa del pipeline de recuperacion, refinando los pasajes que se inyectan en el prompt del generador. Su tamano de 0,52B permite desplegarlo junto al generador en la misma GPU.
- Busqueda en noticias y dominios abiertos: con 0,521 en TREC-News y 0,556 en Robust04, sirve para reordenar resultados de actualidad y noticias de dominio general.
- Filtrado de candidatos en pipelines de anotacion: puntuar pares query-documento para priorizar revision humana en tareas de curacion de datos o construccion de datasets de recuperacion.
- Despliegue en entornos con recursos limitados: al ocupar aproximadamente un sexto de los parametros del reranker de 3,2B con perdida inferior a 0,013 nDCG@10 en BEIR, es adecuado para servir en una sola GPU consumer con latencia baja.

## Benchmarks y rendimiento

nDCG@10 reordenando los top-100 candidatos BM25 recuperados con Pyserini, truncamiento 128/512, evaluado con trec_eval.

| Modelo | DL19 | DL20 | DL21 | DL22 | DL23 | Media TREC DL |
|---|---:|---:|---:|---:|---:|---:|
| BM25 (primera etapa) | 0,506 | 0,480 | 0,446 | 0,269 | 0,263 | 0,393 |
| Este modelo (0,52B) | 0,759 | 0,707 | 0,709 | 0,524 | 0,469 | 0,634 |
| gaggle-reranker-0.9b-20261108 (0,85B) | 0,759 | 0,714 | 0,710 | 0,525 | 0,450 | 0,632 |
| gaggle-reranker-20261005 (3,2B, soup de cuatro ejecuciones) | 0,757 | 0,723 | 0,714 | 0,533 | 0,480 | 0,641 |

| Modelo | COVID | News | Robust04 | NFCorpus | SciFact | SCIDOCS | FiQA | Media BEIR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BM25 (primera etapa) | 0,595 | 0,395 | 0,407 | 0,322 | 0,679 | 0,149 | 0,236 | 0,398 |
| Este modelo (0,52B) | 0,851 | 0,521 | 0,556 | 0,377 | 0,774 | 0,224 | 0,432 | 0,533 |
| gaggle-reranker-0.9b-20261108 (0,85B) | 0,852 | 0,499 | 0,563 | 0,378 | 0,773 | 0,227 | 0,440 | 0,533 |
| gaggle-reranker-20261005 (3,2B, soup de cuatro ejecuciones) | 0,859 | 0,515 | 0,592 | 0,380 | 0,790 | 0,236 | 0,455 | 0,547 |

Frente al reranker de 0,9B, las medias difieren en 0,002 en TREC DL y menos de 0,001 en BEIR. Las mayores diferencias por coleccion a favor de este modelo son DL23 (+0,019) y News (+0,022); a favor del 0,9B, FiQA (-0,008), DL20 y Robust04 (-0,007 cada una). Frente al soup de 3,2B, las mayores brechas son Robust04 (0,036), FiQA (0,024) y DL20 (0,016). Cuatro de las siete colecciones BEIR (TREC-COVID, TREC-News, Robust04 y NFCorpus) estan fuera de dominio respecto a RLHN-250K; FiQA y SCIDOCS tienen datos de entrenamiento hermanos en el dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Con 0,52B parametros, en FP16 requiere aproximadamente 1 GB de pesos; en FP32, unos 2 GB, mas memoria para activaciones y el tokenizador.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200. Para inferencia, cualquier GPU con al menos 2-4 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.).
- Opciones de despliegue: Transformers >= 4.52 con torch >= 2.5, sentence-transformers, y el ecosistema nanochat (custom_code). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media TREC DL | Media BEIR | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este modelo | 0,52B | 2.048 | 0,634 | 0,533 | MIT | Hugging Face |
| gaggle-reranker-0.9b-20261108 | 0,85B | 2.048 | 0,632 | 0,533 | MIT (familia Gaggle) | Hugging Face |
| gaggle-reranker-20261005 | 3,2B | 2.048 | 0,641 | 0,547 | MIT (familia Gaggle) | Hugging Face |

La comparativa se limita a la propia familia Gaggle, ya que la informacion proporcionada no incluye resultados frente a rerankers de otros autores (BGE reranker, Cohere rerank, etc.). El modelo de 0,52B ofrece la mejor relacion rendimiento/tamano de la familia: iguala al de 0,85B y queda a menos de 0,013 nDCG@10 del de 3,2B en BEIR, con un sexto de sus parametros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible. Al entrenarse sobre colecciones de recuperacion en ingles, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion: bajo en el sentido generativo, ya que el modelo no genera texto; su funcion es puntuar relevancia. El riesgo se traslada a una mala ordenacion si el par query-pasaje cae fuera de dominio.
- Limitaciones de contexto: entrenado con truncamiento a 128 tokens de query y 512 de pasaje; aunque en inferencia el limite es el contexto de 2.048 tokens del backbone, el comportamiento mas alla de la longitud de entrenamiento no esta garantizado.
- Limitaciones de idioma: solo ingles. Su uso con otros idiomas no esta validado.
- Restricciones de licencia: licencia MIT, permite uso comercial sin restricciones adicionales conocidas.
- Caveats para produccion: cuatro de las siete colecciones BEIR estan fuera de dominio respecto al dataset de entrenamiento, por lo que el rendimiento en dominios muy distintos puede degradarse. Es un unico run de entrenamiento, no un model soup, por lo que la varianza entre ejecuciones no esta promediada. Requiere Transformers >= 4.52 y torch >= 2.5, y depende de codigo personalizado (custom_code) de la libreria nanochat.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castorini/gaggle-reranker-0.6b-20261122
- Modelo base: https://huggingface.co/castorini/gaggle-nanochat-0.6b-pretrained-climbmix-20261121
- Reranker de 0,9B: https://huggingface.co/castorini/gaggle-reranker-0.9b-20261108
- Reranker de 3,2B: https://huggingface.co/castorini/gaggle-reranker-20261005
- Dataset RLHN-250K: https://huggingface.co/datasets/rlhn/rlhn-250K
- Pyserini: https://github.com/castorini/pyserini
- Paper (arXiv 2610.11922): https://arxiv.org/abs/2610.11922
