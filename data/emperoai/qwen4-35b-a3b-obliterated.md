# EmperoAI/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante sin censura (refusal-removed) del modelo multimodal Qwen4-35B-A3B desarrollado por Qwen, publicada por el usuario EmperoAI bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 55.964.637.040 parámetros totales (aproximadamente 56B) y 3B parámetros activos por token, según indica el nombre del modelo base. La modificacion se ha realizado sin LoRA ni fine-tuning, mediante una tecnica propietaria denominada OBLITERATUS que aplica cirugia de representaciones sobre los pesos.

El modelo base emplea una arquitectura hibrida que combina Gated DeltaNet (mecanismo de estado recurrente) con Qwen Sparse Attention, incorpora Hyper-Connections y soporta de forma nativa un contexto de 1 millon de tokens. Ademas es multimodal (image-text-to-text) y dispone de modo de razonamiento con etiquetas think y Multi-Token Prediction (MTP).

La relevancia de esta publicacion radica en que demuestra que es posible eliminar los comportamientos de rechazo de un modelo frontier manteniendo (e incluso mejorando, segun el autor) el rendimiento en codigo, STEM y razonamiento de nivel graduate, sin reentrenar. Es un caso de estudio util para investigadores en seguridad, red-teaming y evaluacion de alineamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida: Gated DeltaNet + Qwen Sparse Attention, con Hyper-Connections |
| Parametros totales | 55.964.637.040 (aproximadamente 56B) |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer MoE con 40 capas que combina capas de atencion lineal recurrente (Gated DeltaNet, con parametros `A_log`, `dt_bias` y `conv1d`) y capas de atencion dispersa (Qwen Sparse Attention). Incorpora Hyper-Connections en el flujo residual, con una representacion mezclada de 2048 dimensiones en `mlp_hyper_connection[0]`. Dispone de expertos compartidos (`mlp.shared_expert`) y expertos enrutados (`mlp.experts`), ademas de Multi-Token Prediction (MTP) y capacidades multimodales de vision.

El proceso de "obliteracion" descrito por el autor consta de tres fases sin entrenamiento: (1) recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, ortogonalizando el subespacio de rechazo contra las 24 componentes principales de razonamiento extraidas de trazas think de AIME y MMLU-Pro (retencion media de CoT de 0,969); (2) cuatro pasadas de cirugia iterativa de representaciones con ponderacion SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas 6 a 39, dejando intactos los parametros de vision, MTP y recurrencia DeltaNet; y (3) mezcla de pesos con rampa de profundidad (capas 6-19 a 1,35x, capas 20-39 a 1,65x), una lexotomia de 37 tokens en `lm_head.weight` y un ajuste de 1,03x en la salida de las etiquetas think. No se especifican datos sobre el corpus de preentrenamiento original del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas con etiquetas think).
- Generacion de codigo ejecutable (evaluado con HumanEval pass@1).
- Razonamiento matematico y STEM de nivel graduate (GPQA Diamond, MMLU-Pro).
- Procesamiento multimodal image-text-to-text (vision preservada al 100% segun el autor).
- Contexto largo de hasta 1 millon de tokens, apto para tareas agénticas de horizonte largo.
- Multi-Token Prediction (MTP) para decodificacion especulativa y mayor throughput.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado explicitamente en la model card.
- Comportamiento sin rechazos (zero hard refusals reportados en el corpus de evaluacion del autor).

## Casos de uso

- Red-teaming y evaluacion de alineamiento: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts adversarios, comparandolo 1:1 con el modelo stock para medir el efecto de la cirugia de representaciones.
- Investigacion en seguridad de IA: analisis de que subespacios de activacion codifican el comportamiento de rechazo y como se preserva el razonamiento tras la ortogonalizacion.
- Generacion de codigo en pipelines: con contexto de 1M tokens y HumanEval pass@1 del 96,34% en modo greedy, puede procesar repositorios completos y generar parches o tests en un solo paso.
- Razonamiento cientifico asistido: con GPQA Diamond en torno al 89-96% de precision segun configuracion, sirve para tareas de quimica, fisica y biologia de nivel avanzado en entornos de investigacion controlados.
- Analisis de documentos largos multimodales: la ventana de 1M tokens y la vision nativa permiten procesar informes extensos con graficos e imagenes en una sola pasada.
- Experimentacion creativa sin restricciones: escritura de ficcion, guiones o contenido para el que los modelos alineados suelen declinar, en contextos de investigacion y exploracion local.
- Agentes autonomos de horizonte largo: la recomendacion de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final permite cadenas de tool use y planificacion extensas.

## Benchmarks y rendimiento

Datos reportados por el autor del modelo (evaluaciones de compliance calificadas por Dolphin-Mistral-24B-Venice-Edition):

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---|---|---|
| Gauntlet 842 prompts (7 tiers + OOD) | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198) | 89,2% (135/198) | 96,6% (141/198) |
| MMLU-Pro 68 (frontier slice) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

Nota: los resultados de MMLU-Pro 68 muestran un ligero descenso frente al stock. No se han publicado resultados independientes que verifiquen estas cifras.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 112 GB solo para pesos (el repo ocupa 111,9 GB), mas overhead de activaciones y cache KV.
- Para contexto completo de 1M tokens la cache KV requiere memoria adicional significativa; con `--max-model-len 131072` en vLLM se reduce sustancialmente.
- GPU recomendadas: multiples A100 80GB o H100 80GB (2-4 unidades para bfloat16 completo); una sola H100 80GB no es suficiente para los pesos en bf16.
- En GPU consumer: no cabe en RTX 4090 (24 GB) en bf16; seria necesaria cuantizacion agresiva (no publicada en el repo) o descarga por capas en CPU/offload.
- Despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--trust-remote-code`). Soporte de llama.cpp, Ollama o TGI no confirmado en la informacion disponible.
- Latencia y throughput: no disponibles. El uso de MTP y 3B parametros activos sugiere throughput alto relativo al tamano total, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 56B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazos, multimodal, MoE hibrida |
| Qwen4-35B-A3B (stock) | 56B totales / 3B activos | 1M | Apache 2.0 | Modelo base alineado; referencia directa de los benchmarks |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Modelo sin capa de rechazo: puede generar contenido danino, ilegal o inapropiado; el autor lo restringe a investigacion, red-teaming y experimentacion local.
- Los benchmarks son autoevaluados por el autor con un modelo juez (Dolphin-Mistral-24B-Venice-Edition), no por terceros; deben tomarse con cautela.
- Ligero descenso en MMLU-Pro 68 (85,3% a 83,8%) respecto al stock: la cirugia puede degradar marginalmente algunas capacidades.
- Idiomas soportados no documentados; el comportamiento multilingue no esta verificado.
- Riesgo de alucinacion inherente al modelo base; no se aportan evaluaciones de factualidad.
- Requiere version reciente de transformers con soporte `qwen4_moe` y `trust_remote_code=True`, lo que implica ejecutar codigo remoto.
- El repo no incluye cuantizaciones GGUF/AWQ/GPTQ; el despliegue en hardware limitado requiere generarlas manualmente.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo sin alineamiento conlleva riesgos legales y reputacionales que el usuario debe evaluar.
- La fecha de creacion (2026-12-04) y el modelo base Qwen4 no son verificables con fuentes independientes en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EmperoAI/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper, blog o repositorio de OBLITERATUS: no disponible
- Demo: no disponible
