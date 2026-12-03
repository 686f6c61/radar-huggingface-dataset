# finvector/mistral_lora_investo_pair_merged

## Resumen

`finvector/mistral_lora_investo_pair_merged` es un modelo de embeddings de texto derivado de Mistral-7B, publicado por el usuario finvector en Hugging Face. Se distribuye como un modelo de sentence-transformers para la tarea de feature-extraction (extraccion de representaciones vectoriales), con 7.110.660.096 parametros segun los pesos en safetensors, lo que corresponde a la arquitectura Mistral-7B. El nombre sugiere un ajuste fino mediante LoRA sobre pares de datos (pair) del dominio de inversiones, seguido de una fusion (merged) de los adaptadores en los pesos base.

El modelo resuelve el problema de generar embeddings densos de frases y documentos para tareas de similitud semantica, clasificacion y recuperacion de informacion. Es relevante para quien necesite un encoder de 7B con vocacion multilingue (los benchmarks incluidos cubren ingles, aleman, espanol, frances, japones y chino) y que pueda desplegarse con text-embeddings-inference o sentence-transformers. La model card declara resultados en la suite MTEB y C-MTEB, con un rendimiento notable en clasificacion (95,9 % de accuracy en AmazonPolarity) y resultados mas modestos en STS chino.

La licencia MIT facilita su uso comercial, aunque el modelo base Mistral-7B tiene sus propias condiciones que conviene verificar. El repositorio ocupa 71,1 GB, coherente con pesos en fp32 o multiples formatos, y cuenta con 78 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral-7B) adaptado como encoder de embeddings |
| Parametros totales | 7.110.660.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (declarado); benchmarks cubren en, de, es, fr, ja, zh |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Tamano del repositorio | 71,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Mistral-7B, un transformer decoder-only con atencion de ventana deslizante y grouped-query attention, y se ha reconvertido al paradigma de embeddings de sentence-transformers. El sufijo `lora_investo_pair_merged` indica que se aplico un ajuste fino con LoRA sobre pares de textos del dominio de inversiones y que posteriormente los adaptadores se fusionaron en los pesos base, de modo que la inferencia no requiere cargar modulos LoRA adicionales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF/DPO. Tampoco se detalla si se empleo pooling medio o last-token, ni si se anadio una capa de proyeccion. La model card referencia los papers arXiv:2401.00368 (probablemente relacionado con E5-Mistral), arXiv:2104.08663 (E5), arXiv:2210.07316 (GTR) y arXiv:2212.03533, lo que sugiere una metodologia inspirada en los encoders de embeddings basados en LLM con instrucciones.

## Capacidades

- Generacion de embeddings densos para frases y documentos, orientados a similitud semantica y recuperacion.
- Clasificacion de texto por similitud coseno o entrenamiento de cabezas lineales sobre los embeddings.
- Recuperacion de informacion (retrieval) en dominios multilingues, con resultados MTEB en ArguAna y otros conjuntos.
- Soporte de tareas STS (semantic textual similarity) en chino e ingles segun los benchmarks declarados.
- Capacidad multilingue parcial: los benchmarks cubren en, de, es, fr, ja y zh, aunque el campo `language` solo declara `en`.
- No se documenta soporte de tool calling, agentes, vision ni audio; es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en corpus financieros: el modelo puede indexar documentos y consultas en el dominio de inversiones (por el ajuste `investo_pair`) y recuperar pasajes relevantes mediante similitud coseno, aprovechando su tamano de 7B para capturar matices.
- Clasificacion de resenas y opiniones: con 95,9 % de accuracy en AmazonPolarity y resultados en AmazonReviews en varios idiomas, sirve para enrutar o etiquetar resenas de productos y servicios financieros.
- Deduplicacion y agrupamiento de documentos: los embeddings permiten clustering de noticias, informes o correos para reducir redundancia en pipelines de datos.
- Sistemas de recomendacion basados en contenido: representar items y perfiles de usuario en el mismo espacio vectorial para calcular afinidad semantica.
- Moderacion y deteccion de similitud entre textos: comparar pares de mensajes para detectar duplicados, plantillas o contenido casi identico en foros y atención al cliente.
- Recuperacion aumentada (RAG) en ingles y otros idiomas europeos: usar el modelo como retriever en una arquitectura RAG, con la cautela de que el contexto maximo no esta documentado.
- Analisis de similitud en investigacion: calcular correlaciones de Pearson y Spearman sobre pares de frases en experimentos de NLP, tal como reporta la model card en C-MTEB.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| STS | MTEB AFQMC (validacion) | cos_sim_spearman | 38,99 |
| STS | MTEB AFQMC (validacion) | cos_sim_pearson | 37,86 |
| STS | MTEB ATEC (test) | cos_sim_spearman | 42,84 |
| STS | MTEB ATEC (test) | cos_sim_pearson | 43,34 |
| Clasificacion | AmazonCounterfactual (en) | accuracy | 78,69 |
| Clasificacion | AmazonCounterfactual (de) | accuracy | 74,05 |
| Clasificacion | AmazonCounterfactual (en-ext) | accuracy | 77,93 |
| Clasificacion | AmazonCounterfactual (ja) | accuracy | 77,22 |
| Clasificacion | AmazonPolarity | accuracy | 95,91 |
| Clasificacion | AmazonReviews (en) | accuracy | 55,79 |
| Clasificacion | AmazonReviews (de) | accuracy | 53,26 |
| Clasificacion | AmazonReviews (es) | accuracy | 50,33 |
| Clasificacion | AmazonReviews (fr) | accuracy | 49,30 |
| Clasificacion | AmazonReviews (ja) | accuracy | 48,69 |
| Clasificacion | AmazonReviews (zh) | accuracy | 46,24 |
| Retrieval | ArguAna | ndcg_at_10 | 61,88 |
| Retrieval | ArguAna | map_at_10 | 53,08 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K, ya que el modelo no esta orientado a generacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 14-15 GB para los 7,1B parametros, mas overhead de activaciones y batch.
- En fp32: en torno a 28-29 GB, lo que exige GPU de 32 GB o superior (A100 40 GB, H100, L40S).
- En cuantizacion de 8 bits: unos 7-8 GB; en 4 bits: unos 4-5 GB, aunque no se documentan formatos GGUF oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con batches moderados.
- Cabe en GPU de consumo con cuantizacion o fp16 en 24 GB; en 16 GB requiere cuantizacion.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (tag `text-embeddings-inference`), transformers, y endpoints compatibles (tag `endpoints_compatible`). No se confirma soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| finvector/mistral_lora_investo_pair_merged | 7,1B | no disponible | Embeddings (Mistral-7B) | MIT | Hugging Face |
| intfloat/e5-mistral-7b-instruct | 7,1B | no disponible | Embeddings (Mistral-7B) | MIT | Hugging Face |
| BAAI/bge-large-en-v1.5 | 335M | 512 tokens | Embeddings | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22M | 256 tokens | Embeddings | Apache-2.0 | Hugging Face |

El modelo se posiciona en la categoria de encoders de embeddings de 7B basados en Mistral, donde e5-mistral-7b-instruct es la referencia directa (el model-index del propio repositorio usa ese nombre). Frente a encoders pequenos como bge-large o MiniLM, ofrece mayor capacidad representacional a costa de un consumo de VRAM mucho mayor y latencias superiores. No se dispone de comparaciones de rendimiento verificadas entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como `verified: false`; no han sido validados de forma independiente.
- El campo `language` solo declara `en`, aunque los benchmarks cubren otros idiomas; el soporte multilingue real no esta garantizado.
- Los resultados en STS chino (AFQMC, ATEC) son bajos (Spearman en torno a 38-43), lo que sugiere un rendimiento limitado en ese idioma.
- No se documenta la longitud maxima de contexto, lo que impide planificar el troceado de documentos con precision.
- El ajuste sobre pares del dominio de inversiones puede introducir sesgo hacia ese dominio y degradar el rendimiento en otros.
- No se documentan sesgos conocidos ni evaluaciones de robustez o toxicidad.
- Aunque la licencia es MIT, el modelo base Mistral-7B tiene sus propias condiciones de uso que deben revisarse antes de un despliegue comercial.
- El repositorio ocupa 71,1 GB y tiene muy poca traccion (78 descargas, 0 likes), por lo que la comunidad y el soporte son limitados.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si la posibilidad de representaciones poco fiables en dominios alejados del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/finvector/mistral_lora_investo_pair_merged
- Paper arXiv:2401.00368: https://arxiv.org/abs/2401.00368
- Paper arXiv:2104.08663: https://arxiv.org/abs/2104.08663
- Paper arXiv:2210.07316: https://arxiv.org/abs/2210.07316
- Paper arXiv:2212.03533: https://arxiv.org/abs/2212.03533
- Modelo base Mistral-7B: https://huggingface.co/mistralai/Mistral-7B-v0.1
- Referencia e5-mistral-7b-instruct: https://huggingface.co/intfloat/e5-mistral-7b-instruct
