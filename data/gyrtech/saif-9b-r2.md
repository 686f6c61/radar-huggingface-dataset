# GyrTech/saif-9b-r2

## Resumen

Saif 9B r2 es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por GyrTech y publicado como checkpoint congelado junto con el motor de inferencia empleado en su evaluacion oficial. El modelo esta orientado a la toma de decisiones (decision-making) y se presenta como la submission publica para el leaderboard Decision Index, con un indice publico de 69.48 sobre el suite 0.3 (37 benchmarks, cinco areas). No es un modelo conversacional generico: su diseno gira en torno a una cabeza de lectura (readout head) que puntua opciones discretas mediante producto escalar, en lugar de generar texto libre.

Arquitectura y tamano: el backbone es `Qwen3_5ForCausalLM` en bfloat16, con 8.953.803.264 parametros totales, hidden size 4096, 32 capas, vocabulario de 248.320 tokens, embeddings de salida no atados (untied) y un maximo de 262.144 posiciones de embedding. Sobre ese backbone se anade una cabeza `lm_initialized_linear_codes` de version 2 con 1.718 codigos de opcion y hidden size 4096, cuyas filas se inicializan exactamente desde las filas de salida del modelo de lenguaje.

Su relevancia actual es metodologica: el repositorio incluye los pesos congelados (`model.safetensors`, `head.safetensors`), los ficheros del motor (`decision_index_engine.py`, `saif_v2_core.py`, `singlepass.py`) y un `receipt.json` con hashes que el motor reverifica en tiempo de carga, de modo que el run reportado puede reproducirse y re-puntuarse. La licencia declarada es apache-2.0, heredada de la revision base fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`Qwen3_5ForCausalLM`) con cabeza de lectura `lm_initialized_linear_codes` v2; atencion completa cada cuarta capa |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 262.144 posiciones de embedding maximas (max_position_embeddings); contexto operativo de inferencia no especificado |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bfloat16; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, `head.safetensors`), bfloat16 |

Otros datos tecnicos: hidden size 4096, 32 capas, vocabulario 248.320, embeddings de salida no atados, tamano del repo 18,0 GB, revision base fijada `c202236235762e1c871ad0ccb60c8ee5ba337b9a`.

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y aplica un ajuste fino completo continuo combinado con entrenamiento especializado dirigido, cubriendo recuperacion y clasificacion, artes y gusto humano, razonamiento y reparacion de datos estructurados. El entrenamiento cierra con un cooldown multi-ronda de 512 pasos coseno, learning rate inicial 5e-06 y fraccion minima de learning rate 0.0, en el paso global 2560. La optimizacion usa bitsandbytes AdamW8bit, weight decay 0.01 en el backbone, gradient clipping en bf16 y gradient checkpointing. La cabeza tiene un grupo de learning rate separado a 0.001 con weight decay cero, mientras el backbone usa 5e-06 sobre el mismo schedule multiplicativo. El micro-batch es de 1 con 16.384 tokens, 32 registros por paso, guardados cada 256 pasos, fracciones de evaluacion [1.0] y semilla/data_seed 3407. Las capas de atencion completa aparecen cada cuarta capa.

La innovacion principal es el mecanismo de lectura: la cabeza v2 contiene 1.718 codigos de opcion con hidden size 4096, inicializados con paridad exacta respecto a las filas de salida del modelo de lenguaje (diferencia absoluta maxima inicial 0.0), y puntua mediante `h_answer @ W[code_token].T`. La inferencia usa lectura conjunta con atencion bidireccional en una sola pasada (K=1), sin prefix caching, sin truncamiento y sin generacion. El entorno del run reportado es torch 2.8.0+cu128 y transformers 5.17.0, con un unico proceso y batch size 1. La politica de datos excluye solapamiento exacto de items con el Decision Index y sus paneles, y el banco de datos conserva metadatos por fila de fuente, licencia, revision y split; no se redistribuye ningun dataset ni texto fuente en el repositorio.

## Capacidades

- Puntuacion de opciones discretas (decision-making) mediante cabeza de lectura sobre 1.718 codigos, en lugar de generacion autoregresiva.
- Recuperacion y clasificacion, segun la metodologia de entrenamiento declarada.
- Razonamiento y reparacion de datos estructurados, segun la metodologia de entrenamiento declarada.
- Evaluacion tipo benchmark en una sola pasada con atencion bidireccional y lectura conjunta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Reproduccion de resultados de leaderboard: cargar el checkpoint congelado con el motor incluido (`decision_index_engine.py`, `saif_v2_core.py`, `singlepass.py`) y re-puntuar el suite 0.3, ya que el motor reverifica los hashes de `receipt.json` al cargar.
- Clasificacion de items con etiquetas predefinidas: usar la cabeza de lectura para puntuar cada item contra un conjunto fijo de codigos de opcion, sin generar texto, lo que reduce latencia y variabilidad.
- Recuperacion y ranking: aprovechar el entrenamiento declarado en retrieval para ordenar candidatos por la puntuacion `h_answer @ W[code_token].T`.
- Reparacion de datos estructurados: aplicar el modelo a tareas de normalizacion o correccion de registros, area cubierta explicitamente en su entrenamiento especializado.
- Evaluacion comparativa de modelos: emplear el pipeline oficial del Decision Index con este checkpoint como referencia reproducible frente a otras submissions.
- Investigacion sobre cabezas de lectura inicializadas desde el LM: el checkpoint sirve para estudiar la paridad de inicializacion entre la cabeza y las filas de salida del modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decision Index publico (suite 0.3) | 69,48 |
| Benchmarks del suite | 37 (cinco areas) |
| Peticiones puntuadas | 140.178 (`complete: true`) |
| Latencia mediana | 51,5 ms |
| Latencia media | 132,0 ms |
| Latencia p95 | 240,1 ms |
| Hardware | 1 x NVIDIA RTX PRO 6000 Blackwell |

No se han publicado resultados de benchmarks individuales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; solo se reporta el indice agregado del suite 0.3.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa aproximadamente 17,9 GB en pesos (8,95 mil millones de parametros), mas overhead de activaciones y del motor; el repo completo mide 18,0 GB.
- GPU recomendadas: el run oficial se ejecuto en 1 x NVIDIA RTX PRO 6000 Blackwell. Por tamano, encaja en GPU con 24 GB o mas (RTX 4090, A100 40 GB, H100).
- Cabe en consumer GPU: si, en tarjetas con al menos 24 GB de VRAM en bfloat16; no se documentan variantes cuantizadas que reduzcan el requisito.
- Opciones de despliegue: el autor publica un motor propio (`decision_index_engine:SaifEngine`) sobre torch 2.8.0+cu128 y transformers 5.17.0, con batch size 1 y sin prefix caching. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: latencia mediana 51,5 ms, media 132,0 ms y p95 240,1 ms con batch size 1 en RTX PRO 6000 Blackwell; no se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saif 9B r2 (GyrTech) | 8,95 B | 262.144 posiciones de embedding | Decision-making con cabeza de lectura, sin generacion | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible en la informacion | Modelo generativo base | apache-2.0 (segun la model card del autor) | Hugging Face |
| Alternativas de decision-making de 9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo no genera texto: la inferencia es de una sola pasada con lectura conjunta y sin generacion, por lo que no sirve como chatbot ni para tareas generativas abiertas.
- La cabeza de lectura esta limitada a 1.718 codigos de opcion; las tareas deben formularse como eleccion entre opciones predefinidas.
- No se documentan idiomas soportados; el comportamiento multilingue es desconocido.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; el autor no reporta analisis de sesgo.
- La licencia apache-2.0 se hereda de la revision base verificada, pero el autor advierte explicitamente que no otorga derechos sobre los datos de entrenamiento ni resuelve todas las cuestiones de uso downstream.
- El banco de datos incluye fuentes con licencias share-alike, no comerciales y sin especificar; no se redistribuye ningun dataset, y cualquier liberacion futura de datos requeriria revision de los metadatos por fila.
- El checkpoint esta congelado y ligado a un motor concreto; el motor reverifica hashes, de modo que modificar los ficheros rompe la carga.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion externa de la comunidad.
- No hay datos publicados sobre cuantizacion, por lo que el despliegue en GPUs de menos de 24 GB no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/GyrTech/saif-9b-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de resultados: `GyrTech/decision-index-results`, ruta `runs/saif-9b-r2/scores.json` (referenciado en la model card; URL no proporcionada)
- Kit Decision Index: `python -m decision_index pipeline`, commit `25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d` (URL no proporcionada)
- Ficheros del motor en el repositorio: `decision_index_engine.py`, `saif_v2_core.py`, `singlepass.py`, `receipt.json`
