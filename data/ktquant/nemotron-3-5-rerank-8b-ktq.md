# ktquant/nemotron-3.5-rerank-8b-ktq

## Resumen

Nemotron 3.5 Rerank 8B (KTQ-v1) es una cuantizacion de tercera generacion del reranker multimodal nvidia/Nemotron-3.5-Rerank-8B-BF16, publicada por KTQuant el 27 de diciembre de 2026. El modelo original de NVIDIA es un reranker de 8.000 millones de parametros disenado para reordenar pasajes de texto y elementos visuales (imagenes) en pipelines de recuperacion, con una torre de vision Pixtral de 24 capas y soporte de contexto largo mediante YaRN.

La variante KTQ-v1 aplica un esquema de cuantizacion propio denominado Knapsack Trellis Quant (KTQ), con codebooks híbridos `cub` + `mad` y una asignacion de 0,125 bits por capa. Se distribuye en tres niveles (`m650`, `m600`, `m488`) que reducen el tamano del checkpoint de 15,62 GiB en BF16 a entre 6,02 y 7,42 GiB, manteniendo una correlacion de Pearson de 0,9998-0,9999 frente al modelo sin cuantizar y un Top-1 Match del 100 % en las pruebas del autor.

Su relevancia radica en que permite co-alojar en una unica GPU de consumo profesional (AMD Radeon AI PRO R9700, 32 GB) el reranker junto con otros modelos de 8B (Embed 8B y Decision 8B) sin una perdida medible de calidad de ranking. No obstante, los pesos requieren el runtime Radiance 2.13.0 o superior y el plugin radiance-ktq, no siendo compatibles con llama.cpp, vLLM ni Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision Pixtral de 24 capas + encoder de texto); reranker cross-encoder |
| Parametros totales | 8B (segun nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (`max-model-len: 32768`); verificado con YaRN a 24K |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) con codebooks `cub` + `mad` y 0,125 bits por capa; tres niveles: `m650`, `m600`, `m488` |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Radiance `.rad` (formato propietario); el modelo base esta en BF16 |
| Tamano del checkpoint | `m650`: 7,42 GiB; `m600`: 6,99 GiB; `m488`: 6,02 GiB; BF16 de referencia: 15,62 GiB |
| Capas mantenidas en BF16 | `embed_tokens`, `score.weight`, normas, torre de vision Pixtral completa y `chat_template.jinja` |
| Libreria requerida | Radiance 2.13.0+ con plugin radiance-ktq r0.7.9+ |
| Pipeline | text-ranking (multimodal-reranking) |
| Tamano del repositorio | 21,9 GB |

## Arquitectura y entrenamiento

El modelo base es un reranker cross-encoder de NVIDIA construido sobre un transformer multimodal: un encoder de texto acoplado a una torre de vision Pixtral de 24 capas que procesa entradas de imagen y texto conjuntamente. La cabeza de puntuacion (`score.weight`) produce un score de relevancia por par consulta-documento. La arquitectura soporta contexto extendido mediante YaRN, configurado hasta 32.768 tokens en la configuracion de despliegue proporcionada.

La contribucion tecnica de esta ficha no es el entrenamiento del modelo base (no se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO), sino el esquema de cuantizacion KTQ-v1. KTQ combina codebooks de trellis en dos variantes (`cub` y `mad`) con una asignacion por capas tipo knapsack de 0,125 bits, lo que permite comprimir el checkpoint a aproximadamente el 38-46 % de su tamano BF16 conservando las capas criticas para el ranking (embeddings, cabeza de score y normas) en precision BF16. El autor reporta que las tres variantes mantienen un delta de nDCG@5 de 0,0000 frente al BF16 y un Top-1 Match del 100 %, y que superan sin errores en tiempo de ejecucion las pruebas de reranking multimodal con imagenes Pixtral y de contexto largo con YaRN a 24K.

## Capacidades

- Reranking de pasajes de texto: ordenacion de documentos candidatos por relevancia respecto a una consulta, con salida de score continuo.
- Reranking multimodal: evaluacion de imagenes junto con texto mediante la torre de vision Pixtral de 24 capas.
- Contexto largo de hasta 32.768 tokens, validado a 24K con YaRN.
- Comprension multilingue: no disponible (el autor no declara la lista de idiomas).
- Descubrimiento de imagenes y busqueda visual: casos de reranking de resultados visuales para motores de busqueda.
- Integracion en pipelines de recuperacion como etapa de reordenacion tras un retriever bi-encoder.
- No se declara soporte de tool calling, function calling ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.
- Compatibilidad con cuantizacion KTQ en tres niveles que permiten intercambiar calidad frente a huella de memoria sin cambiar el runtime.

## Casos de uso

- Reranking de resultados en un motor de busqueda RAG: tras recuperar los 50-100 mejores pasajes con un bi-encoder (por ejemplo Embed 8B), el modelo reordena los candidatos con un cross-encoder que atiende pares consulta-documento de forma conjunta y con contexto de 32K, lo que mejora la precision Top-k de forma sustancial sin recurrir a un LLM generativo.
- Reranking multimodal de productos en comercio electronico: la torre Pixtral permite puntuar pares consulta-imagen y consulta-texto-imagen, de modo que una busqueda "zapatillas de trail para piedra" puede reordenar fichas de producto cuya relevancia depende tanto del texto como de la fotografia.
- Busqueda en repositorios documentales con imagenes escaneadas: facturas, contratos o articulos cientificos con figuras se reordenan combinando la transcripcion textual y la representacion visual, evitando que los documentos solo-texto dominen el Top-k.
- Co-alojamiento en una unica GPU para pipelines de recuperacion y agentes: la variante `m488` (6,02 GiB) permite residir junto con Embed 8B y Decision 8B en una Radeon AI PRO R9700 de 32 GB, reduciendo el coste de infraestructura frente a soluciones que exigen multiples instancias o GPUs.
- Reranking en entornos con requisitos de memoria estrictos (edge, servidores compartidos): los niveles `m600` y `m650` permiten desplegar el modelo en GPUs de gama profesional RDNA4 con 16-24 GB sin degradar la precision de ranking medida.
- Evaluacion de calidad de generacion y filtrado de candidatos: en un pipeline de generacion aumentada, el reranker puntua respuestas candidatas antes de pasar al LLM final, descartando las irrelevantes con latencia de prefill de aproximadamente 7.600 tokens por segundo en una Radeon R9700.
- Validacion offline de indices de recuperacion: los tres niveles de cuantizacion permiten ejecutar A/B tests de configuraciones de busqueda con memoria reducida, manteniendo < 0,0002 de deriva en la correlacion de Pearson respecto a BF16.

## Benchmarks y rendimiento

Mediciones publicadas por el autor, evaluadas en 1x AMD Radeon AI PRO R9700 (`gfx1201`, TP1) frente a BF16 con `RADIANCE_KTQ_PREFILL=i8g128`:

| Tier | Archivo | Tamano | Pearson vs BF16 | Top-1 Match | Delta nDCG@5 | Prefill (1x R9700) |
|---|---|---:|---:|---:|---:|---:|
| BF16 | Referencia | 15,62 GiB | 1,000000 | 100,0 % | - | - |
| m650 | `nemotron-3.5-rerank-8b-ktq-v1-m650.rad` | 7,42 GiB | 0,999940 | 100,0 % | 0,0000 | 7.613 tok/s |
| m600 | `nemotron-3.5-rerank-8b-ktq-v1-m600.rad` | 6,99 GiB | 0,999922 | 100,0 % | 0,0000 | 7.642 tok/s |
| m488 | `nemotron-3.5-rerank-8b-ktq-v1-m488.rad` | 6,02 GiB | 0,999859 | 100,0 % | 0,0000 | 7.734 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BEIR, MTEB) en la informacion disponible. Las unicas metricas son la correlacion de Pearson, el Top-1 Match, el delta de nDCG@5 y el throughput de prefill respecto a BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: 6,02-7,42 GiB para los pesos cuantizados; se anade el KV cache correspondiente al contexto configurado (`max-model-len: 32768`, `max-num-batched-tokens: 32768`).
- GPU de referencia validada: AMD Radeon AI PRO R9700 (RDNA4, `gfx1201`) con 32 GB y TP1. No hay validacion publicada en GPUs NVIDIA ni en otras arquitecturas.
- Cabe en GPU de consumo profesional de gama media-alta; el requisito de runtime limita el uso a GPUs compatibles con Radiance (RDNA4).
- Opciones de despliegue: exclusivamente Radiance 2.13.0 (o 2.14.0+) con plugin radiance-ktq r0.7.9+. Para mayor compatibilidad en entornos text-only se pueden configurar `embedding-placement: ram` y `vision-tower-placement: ram`, liberando VRAM a costa de latencia.
- Prefill: 7.613-7.734 tokens/s en Radeon R9700 (varia poco entre niveles; el nivel `m488` es ligeramente el mas rapido por menor volumen de parametros).
- Latencia y throughput de decodificacion: no disponibles (el autor solo reporta prefill).
- No compatible, segun la informacion disponible, con vLLM, llama.cpp, Ollama, TGI ni Hugging Face Transformers, al requerir archivos `.rad` y el runtime Radiance.

## Comparativa con modelos similares

No hay benchmarks publicados en la informacion disponible que permitan comparar este modelo con alternativas de la misma categoria (por ejemplo rerankers de 8B o modelos multimodales de ranking). La comparacion se limita a las variantes internas de la propia ficha:

| Modelo | Tamano | Prefill | Pearson vs BF16 | Licencia | Runtime |
|---|---:|---:|---:|---|---|
| `m650` | 7,42 GiB | 7.613 tok/s | 0,999940 | openmdw-1.1 | Radiance + radiance-ktq |
| `m600` | 6,99 GiB | 7.642 tok/s | 0,999922 | openmdw-1.1 | Radiance + radiance-ktq |
| `m488` | 6,02 GiB | 7.734 tok/s | 0,999859 | openmdw-1.1 | Radiance + radiance-ktq |
| BF16 referencia | 15,62 GiB | - | 1,000000 | openmdw-1.1 | Radiance / Transformers |

No disponible: comparacion cuantitativa con Virtuoso 8B, BGE Reranker v2, Qwen3-Reranker u otros rerankers de la misma escala.

## Limitaciones y advertencias

- Requiere un runtime no estandar (Radiance 2.13.0 o superior y plugin radiance-ktq r0.7.9+); no puede ejecutarse directamente en vLLM, llama.cpp, Ollama ni Hugging Face Transformers sin adaptacion.
- Los pesos solo existen en formato `.rad`. El modelo base en BF16 debe obtenerse por separado si se necesita otra disponibilidad de formatos.
- La validacion se ha realizado unicamente en 1x AMD Radeon AI PRO R9700 (`gfx1201`) con TP1. El comportamiento en NVIDIA, en tensores paralelos TP>1 o en ARM/CPU no se ha publicado.
- No se documenta el reparto de la cuantizacion por capas ni el impacto fuera de las pruebas del autor; las metricas proporcionadas (Pearson, Top-1 Match, nDCG@5) no cubren dominios no evaluados.
- La licencia openmdw-1.1 (Model Data Weights) debe revisarse antes de un uso comercial: la model card la declara mediante `license: other` + `license_name: openmdw-1.1`, y no se detallan en la informacion disponible las clausulas de uso comercial, atribucion o restricciones.
- Idiomas soportados no disponibles: el autor no declara la cobertura linguistica, lo que supone un riesgo para despliegues multilingues.
- Sesgos conocidos: no disponibles; el autor no documenta evaluaciones de sesgo ni de robustez.
- Riesgo de alucinacion: no aplica como en modelos generativos, pero si existe riesgo de ordenaciones erroneas en dominios fuera del conjunto de evaluacion (imagenes medicas, contenido adversarial, dominios muy especializados).
- La cuantizacion mantiene en BF16 unicamente `embed_tokens`, `score.weight`, normas y la torre Pixtral; otras capas del encoder de texto son cuantizadas a precisión reducida, lo que puede degradar tareas diferentes al ranking.
- La variante `m488` (6,02 GiB) es la mas compacta, pero la model card la recomienda especificamente para co-alojamiento junto a Embed 8B y Decision 8B; para ranking casi sin perdidas recomienda `m650`.
- El contexto declarado en la configuracion de despliegue es 32.768 tokens, pero solo se ha verificado YaRN a 24K; mas alla de esa longitud el comportamiento no esta cuantificado.
- En caso de usar `RADIANCE_KTQ_PREFILL=off` en versiones r0.7.10..r0.7.15, hay que verificar la version del plugin: el autor indica que a partir de r0.7.16+ el prefill exacto `f16` es el modo por defecto.
- Para workloads sin imagenes, colocar embedding y torre de vision en RAM reduce VRAM pero incrementa la latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-rerank-8b-ktq
- Modelo base (NVIDIA, BF16): https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Repositorio del runtime Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin de cuantizacion radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Contacto del autor: mail@ktquant.org (KTQuant, `@keptn42`, `@Hero422`)
- Perfil del autor en Hugging Face: https://huggingface.co/ktquant
- Paper del modelo base: no disponible en la informacion proporcionada.
