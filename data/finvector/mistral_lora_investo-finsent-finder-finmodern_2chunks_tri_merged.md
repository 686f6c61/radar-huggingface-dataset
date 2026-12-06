# finvector/mistral_lora_investo-finsent-finder-finmodern_2chunks_tri_merged

## Resumen

El modelo `mistral_lora_investo-finsent-finder-finmodern_2chunks_tri_merged` es un modelo de embeddings de frases (sentence transformer) publicado por el usuario finvector en Hugging Face. Parte de una base Mistral de aproximadamente 7.110 millones de parametros y ha sido adaptado mediante tecnicas LoRA y fusion de pesos (merge) para tareas de extraccion de caracteristicas y similitud semantica, orientado a dominios financieros segun indica su nombre (finsent, finmodern). Su pipeline declarado es `feature-extraction` y esta pensado para integrarse en el ecosistema sentence-transformers.

El modelo se presenta como una variante afinada sobre la familia e5-mistral-7b-instruct, segun el `model-index` de su model card, y declara resultados en tareas del benchmark MTEB (clasificacion, recuperacion y similitud semantica). Es relevante para desarrolladores que necesitan un encoder de embeddings de 7B con licencia MIT, aunque la informacion publica sobre su entrenamiento concreto es limitada y el numero de descargas y likes es cero en el momento de la consulta.

La ficha se basa exclusivamente en los metadatos de Hugging Face y en los resultados declarados por el autor en la model card. No se dispone de documentacion adicional sobre el dataset de entrenamiento, la configuracion de LoRA ni el proceso de fusion de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Mistral, adaptado como sentence transformer (feature-extraction) |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos); los benchmarks incluyen evaluaciones en de, es, fr, ja y zh |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repositorio | 14,2 GB |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Mistral con 7.110 millones de parametros, reconfigurado como modelo de embeddings de frases mediante la libreria sentence-transformers. El nombre del repositorio indica un proceso de ajuste con LoRA sobre datos financieros (`investo-finsent-finder-finmodern`), procesados en dos fragmentos (`2chunks`) y con una fusion triple de pesos (`tri_merged`), lo que sugiere la combinacion de tres adaptadores o checkpoints en un unico modelo final.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). El `model-index` referencia la base e5-mistral-7b-instruct, lo que implica que hereda el enfoque de embeddings de instrucciones de esa familia, pero no se detalla el procedimiento exacto de ajuste ni la configuracion de LoRA.

## Capacidades

- Generacion de embeddings de frases y documentos para tareas de similitud semantica y recuperacion de informacion.
- Extraccion de caracteristicas (`feature-extraction`) compatible con sentence-transformers.
- Clasificacion de texto por similitud coseno o distancia euclidea/manhattan, segun los benchmarks declarados.
- Recuperacion de pasajes (retrieval) evaluada en MTEB (ArguAna y otros).
- Soporte de evaluacion en MTEB y C-MTEB, con resultados declarados en varios idiomas (en, de, es, fr, ja, zh).
- Compatible con text-embeddings-inference y endpoints de Hugging Face segun los tags.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Busqueda semantica en documentacion financiera: el modelo genera embeddings de fragmentos de informes y permite recuperar pasajes relevantes por similitud coseno, aprovechando su ajuste declarado en dominio financiero.
- Clasificacion de sentimiento en resenas y noticias: los benchmarks de AmazonReviews y AmazonCounterfactual muestran capacidad de clasificacion multilingue, util para monitorizar opinion de mercado.
- Deduplicacion de registros y entidades: mediante similitud entre embeddings se pueden agrupar descripciones de productos o entidades financieras con variaciones de redaccion.
- Motor de recomendacion de contenido: embeddings de articulos o productos permiten calcular vecinos cercanos para sugerencias personalizadas.
- Enrutamiento de consultas en atencion al cliente: clasificar la intencion del usuario comparando el embedding de la consulta con embeddings de plantillas predefinidas.
- Analisis de similitud entre pares de frases para control de calidad de traducciones o parafrasis, usando las metricas de correlacion declaradas en tareas STS.
- Indexacion vectorial para RAG: integrar el modelo en una base vectorial (FAISS, Qdrant, pgvector) para recuperacion aumentada en asistentes sobre corpus financieros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` (no verificados, `verified: false`). Se muestran las metricas principales; el listado completo incluye variantes pearson/spearman para coseno, euclidea y manhattan.

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validation) | cos_sim_spearman | 38,99 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,84 |
| Classification | AmazonCounterfactual (en) | accuracy | 78,69 |
| Classification | AmazonCounterfactual (de) | accuracy | 74,05 |
| Classification | AmazonCounterfactual (ja) | accuracy | 77,22 |
| Classification | AmazonPolarity | accuracy | 95,91 |
| Classification | AmazonReviews (en) | accuracy | 55,79 |
| Classification | AmazonReviews (es) | accuracy | 50,33 |
| Classification | AmazonReviews (de) | accuracy | 53,26 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo es de embeddings y no de generacion de texto.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 14,2 GB solo para pesos, mas overhead de activaciones y tokenizador; se recomienda al menos 16-18 GB para inferencia comoda.
- VRAM estimada en int8: alrededor de 7-8 GB; en int4: alrededor de 4-5 GB (cuantizacion no documentada por el autor, estimacion a partir del tamano de parametros).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX A6000 (48 GB) para fp16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 4080 con cuantizacion; en fp16 requiere al menos 16 GB.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), vLLM con soporte de embeddings, llama.cpp/Ollama si se generan pesos GGUF (no publicados por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mistral_lora_investo-finsent-finder-finmodern_2chunks_tri_merged | 7,11B | no disponible | Embeddings (Mistral) | MIT | Hugging Face |
| e5-mistral-7b-instruct | 7,11B | no disponible | Embeddings (Mistral) | MIT | Hugging Face |
| BGE-M3 | no disponible | no disponible | Embeddings multilingue | MIT | Hugging Face |
| gte-Qwen2-7B-instruct | ~7B | no disponible | Embeddings | Apache 2.0 | Hugging Face |

La comparativa se limita a la categoria de modelos de embeddings de ~7B; no se dispone de resultados comparativos verificados entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tomarse con cautela.
- El modelo esta etiquetado como monolingue (en) en los metadatos, aunque se evalua en otros idiomas; el rendimiento fuera del ingles puede degradarse.
- No hay documentacion sobre el dataset de entrenamiento, lo que impide evaluar sesgos y cobertura del dominio financiero.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si puede producir similitudes espurias en dominios alejados del entrenamiento.
- El proceso de fusion triple (`tri_merged`) no esta documentado; puede haber perdida de capacidades respecto a los checkpoints originales.
- Licencia MIT permite uso comercial, pero se recomienda revisar las condiciones de la base Mistral y de e5-mistral-7b-instruct por posibles obligaciones heredadas.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de uso en produccion ni validacion independiente.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_investo-finsent-finder-finmodern_2chunks_tri_merged
- Paper de referencia e5-mistral (arxiv:2401.00368): https://arxiv.org/abs/2401.00368
- Paper de referencia Sentence-BERT (arxiv:2104.08663): https://arxiv.org/abs/2104.08663
- Paper de referencia MTEB (arxiv:2210.07316): https://arxiv.org/abs/2210.07316
- Paper de referencia C-MTEB (arxiv:2212.03533): https://arxiv.org/abs/2212.03533
- Repositorio sentence-transformers: https://github.com/UKPLab/sentence-transformers
- Repositorio MTEB: https://github.com/embeddings-benchmark/mteb
