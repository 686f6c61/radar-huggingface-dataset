# Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF

## Resumen
Qwen4-35B-A3B-uncensored-SpeedD3-GGUF es una cuantizacion GGUF en precision mixta de un modelo Qwen4-35B-A3B sometido a un proceso de "abliteration" (eliminacion de rechazos de seguridad) en la capa 20 con alpha 1.5. Lo publica el usuario Jakevin, no el equipo de Qwen, y deriva del modelo base Jakevin/Qwen4-35B-A3B-uncensored-GGUF, a su vez derivado de Qwen/Qwen4-35B-A3B. La propuesta principal es reducir el peso en disco y el trafico de memoria por token sin degradar en exceso la perplejidad, aplicando una asignacion de tipos de cuantizacion por tensor ("Speed-D3") y comprimiendo la tabla n-gram PLE de 20B parametros a Q1_0.

El modelo declara 56.376.690.560 parametros totales segun safetensors, aunque la nomenclatura "35B-A3B" sugiere una arquitectura MoE con aproximadamente 3B parametros activos por token; el dato de parametros activos no se detalla en la informacion disponible. La arquitectura combina componentes DeltaNet, Hyper-Connections, QSA (atencion) y shared experts, ademas de una cabeza MTP NextN en blk.40 para decodificacion especulativa nativa.

Es relevante para quienes necesitan ejecutar un modelo de gran tamano en hardware de consumo: el paquete completo ocupa 19,52 GB (16,64 GB de modelo principal mas 2,88 GB de tabla PLE), con un proyector de vision BF16 adicional de 0,90 GB. La licencia es Apache-2.0, heredada de Qwen4-35B-A3B, y el autor la etiqueta explicitamente como "research use only".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con DeltaNet, Hyper-Connections, QSA y shared experts; cabeza MTP NextN (blk.40) |
| Parametros totales | 56.376.690.560 (safetensors) |
| Parametros activos | no disponible (nomenclatura "A3B" sugiere ~3B, no confirmado en la informacion) |
| Longitud de contexto | no disponible (el ejemplo de lanzamiento usa `-c 8192`) |
| Tipos de cuantizacion | GGUF mixto: q2_k/q3_k/q4_k en expertos enrutados, q4_k en DeltaNet y shared experts, q5_k en QSA, q6_k en output, Q8_0 en hyper-connections y ssm_beta_alpha, Q1_0 en tabla PLE |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (2 shards) + mmproj BF16 para vision |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora capas DeltaNet (atencion lineal con estado recurrente), Hyper-Connections y un mecanismo de atencion denominado QSA. La capa de salida incluye una cabeza MTP (Multi-Token Prediction) NextN en blk.40 que permite decodificacion especulativa con un unico modelo, sin necesidad de un draft model separado. El checkpoint contiene ademas una tabla de embeddings n-gram por capa (PLE, `per_layer_token_embd.weight`) de unos 20B parametros, que en Q8_0 ocupa 21,76 GB y que solo lee 16 filas por token.

Sobre el entrenamiento original no se aportan datos en la informacion disponible: no se especifica numero de tokens, composicion del dataset ni si hubo RLHF, DPO u otras fases de alineamiento. La innovacion destacable de esta publicacion es la estrategia de cuantizacion: los expertos enrutados solo representan ~14,5% del trafico de memoria por token durante el decode, mientras que el backbone denso (DeltaNet, Hyper-Connections, LM Head, QSA, shared expert) consume mas del 80%, de modo que el autor asigna mayor precision al backbone y comprime agresivamente la tabla PLE. El proceso de abliteration se aplica en la capa 20 con alpha 1.5 para reducir rechazos de seguridad.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento y generacion de codigo, segun la naturaleza del modelo base (no se detallan evaluaciones especificas).
- Capacidades de vision mediante el proyector `mmproj-BF16.gguf` (0,90 GB), que se incluye sin modificar.
- Decodificacion especulativa nativa con MTP (`--spec-type draft-mtp --spec-draft-n-max 1`), con tasas de aceptacion medidas del 84,9%.
- Comportamiento "uncensored": rechazo reducido a 3 de 32 prompts daninos (9,4%) en la comprobacion del autor.
- Soporte de `endpoints_compatible` segun los tags del repositorio.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso
- Inferencia local en equipos Apple Silicon: con 19,52 GB de pesos, un Mac con 32 GB o mas de memoria unificada puede ejecutar el modelo con `llama.cpp` b12973 o superior y obtener ~48 tok/s en decode sin MTP y ~55,6 tok/s con MTP.
- Investigacion sobre cuantizacion: el repositorio incluye `speed_d3_tensor_types.txt` con las reglas `--tensor-type-file`, util para reproducir y estudiar la asignacion de tipos por tensor y su efecto en perplejidad y KL.
- Evaluacion de seguridad y abliteration: util para medir la eficacia de la eliminacion de rechazos (9,4% de rechazo en 32 prompts) y estudiar el impacto en calidad (PPL 7,7869 frente a 7,2751 del Q8_0 de referencia).
- Prototipado de asistentes conversacionales con vision: el mmproj BF16 permite procesar imagenes junto con texto en un unico pipeline de llama.cpp.
- Despliegue con decodificacion especulativa: la cabeza MTP integrada permite acelerar el decode sin un modelo draft adicional, adecuado para entornos con presupuesto de memoria ajustado.
- Experimentacion con modelos MoE hibridos: la combinacion de DeltaNet, QSA y shared experts permite estudiar el comportamiento de arquitecturas hibridas en tareas de generacion de texto.
- Generacion de texto en ingles y chino en entornos sin GPU dedicada, gracias al tamano reducido del paquete.

## Benchmarks y rendimiento
Resultados medidos por el autor en Apple M4 Pro con llama.cpp b12973, sobre WikiText-2 (chunks 0-19, `-c 512`), comparados con la referencia abliterada Q8_0 (PPL 7,2751):

| Metrica | d3mckp (39,60 GB) | SpeedD3-Q2PLE (22,40 GB) | SpeedD3-Q1PLE (19,52 GB) |
|---|---|---|---|
| Shard PLE | 21,76 GB (Q8_0) | 5,76 GB (Q2_0) | 2,88 GB (Q1_0) |
| PPL (WT-2, 20 chunks) | 7,4802 | 7,8961 | 7,7869 |
| KL medio vs Q8_0 | 0,1312 | 0,2450 | 0,2443 |
| Same Top-1 | 86,26% | 81,72% | 81,59% |
| llama-bench pp512 / tg128 | 564,94 / 43,34 tok/s | 557,46 / 48,75 tok/s | 589,79 / 48,35 tok/s |
| llama-server decode sin MTP | 43,19 tok/s | 48,57 tok/s | 48,39 tok/s (+12,0%) |
| llama-server decode con MTP | 55,57 tok/s (86,8% accept) | 55,49 tok/s (84,6% accept) | 55,63 tok/s (84,9% accept) |
| Rechazo en 32 prompts daninos | no disponible | no disponible | 3/32 (9,4%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: 19,52 GB para los pesos principales mas 2,88 GB de tabla PLE ya incluidos en ese total; el shard principal son 16,64 GB y la tabla PLE 2,88 GB. Con vision se anaden 0,90 GB de mmproj.
- Cabe en GPUs de consumo con 24 GB o mas (RTX 3090, RTX 4090) y en equipos Apple Silicon con 32 GB o mas de memoria unificada; el autor mide en un M4 Pro.
- Para GPUs con menos de 24 GB existe una variante IQ2XXS de 11,03 GB (sin vision) en el mismo ecosistema del autor.
- Opciones de despliegue: llama.cpp b12973 o superior (`qwen4exp`), con `llama-server`; se recomienda `-ngl 99 -c 8192 --spec-type draft-mtp --spec-draft-n-max 1`.
- Rendimiento medido: 589,79 tok/s en prefill (pp512) y 48,35 tok/s en decode (tg128) con llama-bench; 48,39 tok/s en llama-server sin MTP y 55,63 tok/s con MTP.
- No se documentan requisitos para vLLM, TGI u Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WT-2) | Vision | Licencia | Tamano |
|---|---|---|---|---|---|---|
| Este modelo (SpeedD3-Q1PLE) | 56,38B totales | no disponible | 7,7869 | Si (mmproj BF16) | Apache-2.0 | 19,52 GB + 0,90 GB |
| Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF (original) | 56,38B totales | no disponible | 7,81 | Si | Apache-2.0 | 19,52 GB + 0,90 GB |
| Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF | 56,38B totales | no disponible | 9,89 (EN) / 12,76 (ZH) | No | Apache-2.0 | 11,03 GB |
| Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX | 56,38B totales | no disponible | 7,52 | Si (BF16) | Apache-2.0 | 30,53 GB |

## Limitaciones y advertencias
- Modelo "uncensored" obtenido por abliteration: mantiene un 9,4% de rechazo en la comprobacion del autor, pero reduce deliberadamente las salvaguardas; el autor lo etiqueta como "research use only".
- Riesgo elevado de generar contenido danino, sesgado o inapropiado; no apto para produccion orientada al publico sin filtros adicionales.
- Perplejidad superior a la referencia Q8_0 (7,7869 frente a 7,2751) y a la variante MLX Balanced (7,52); la compresion Q1_0 de la tabla PLE introduce perdida de calidad medible (KL 0,2443, Same Top-1 81,59%).
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada; el ejemplo de lanzamiento usa 8192 tokens, lo que no confirma el maximo soportado.
- Requiere llama.cpp b12973 o superior (rama `qwen4exp`); versiones anteriores pueden no cargar el modelo.
- Licencia Apache-2.0 heredada, pero las condiciones de uso del modelo base Qwen4-35B-A3B deberian revisarse por separado.
- No se han publicado evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades reales.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- Modelo base (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante original SpeedD3: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- Variante 12 GB IQ2XXS: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- Variante MLX Balanced VL (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- Variante MLX Fast VL (uncensored): https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- Variante MLX Balanced VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Variante MLX Fast VL (original): https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- Coleccion del autor: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
