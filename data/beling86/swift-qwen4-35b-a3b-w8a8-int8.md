# Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8

## Resumen

Swift-Qwen4-35B-A3B-W8A8-INT8 es una cuantización W8A8 INT8 de alta fidelidad del modelo ukisai/Swift-Qwen4-35B-A3B, una destilación orientada a razonamiento eficiente del Qwen/Qwen4-35B-A3B. La publica el usuario Beling86 bajo licencia Apache-2.0 y está pensada específicamente para servir el modelo en una única GPU NVIDIA Ampere (SM80, 64 GiB) mediante vLLM, con decodificación especulativa DFlash2 y descarga a disco de la tabla PLE en BF16.

El modelo conserva la arquitectura MoE del original, con 40 capas de las que 36 son expertos enrutados cuantizados a INT8 simétrico por canal (27.648 tensores 2D sin fusionar) y 4 capas "calientes" protegidas en BF16 (L0, L6, L7, L22). La atención destilada por Swift (30 capas GDN y 10 QSA) permanece íntegra en BF16, al igual que routers, normas, embed_tokens, lm_head y la tabla PLE de n-gramas.

La relevancia de esta ficha radica en que demuestra que una cuantización INT8 bien diseñada puede superar en fidelidad a la propia cuantización FP8 oficial de Qwen4 en contexto corto y largo, con un footprint de backbone en GPU de 38,37 GiB y capacidad de alcanzar 245,7 tok/s en decodificación de un solo flujo sobre una CMP 170HX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (30 capas GDN + 10 capas QSA) |
| Parametros totales | 55.518.065.827 (según safetensors) |
| Parametros activos | 35B (denominación A3B, según nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 INT8 (per-channel simétrico en pesos, dinámico por token en activaciones); W8A16 disponible en el mismo checkpoint; BF16 en capas protegidas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 19 shards |

## Arquitectura y entrenamiento

El modelo base Swift-Qwen4-35B-A3B es una destilación de razonamiento eficiente de Qwen4-35B-A3B que reduce aproximadamente un 48% los tokens de "thinking" respecto al original. La arquitectura combina capas de atención lineal GDN (Gated Delta Network) con capas de atención QSA (Qwen Sparse Attention), organizadas en 40 capas totales. La componente MoE cuenta con 256 expertos enrutados por capa más un shared expert, con routers y Hyper-Connections en BF16.

La cuantización de Beling86 aplica INT8 simétrico por canal a los pesos de 36 de las 40 capas MoE, dejando las 4 capas empíricamente más sensibles (L0, L6, L7, L22) en BF16. Una auditoría de 64.361 tensores confirmó que la destilación de UkisAI solo modificó 130 tensores BF16 de atención (rel_l2 ≈ 0,09–0,12%), y todos ellos se preservan sin tocar en esta versión. La tabla PLE de n-gramas (128 shards, 38,15 GiB) se mantiene en BF16 y se descarga a NVMe mediante `disk_offload`. El tower de visión (0,83 GiB) y la cabeza MTP (1,60 GiB) se han eliminado, resultando en un checkpoint solo de texto sin predicción multi-token.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" eficiente (hereda la reducción de tokens de razonamiento del modelo base).
- Generación de código y tareas agénticas de programación (el conjunto de evaluación incluye `agentic_code` y `code`).
- Razonamiento matemático y de sentido común (categorías `reasoning` en la evaluación).
- Conversación multi-turno y generación de prosa (`chat`, `prose_mix`).
- Procesamiento de contexto largo con dispersión QSA activa (evaluado hasta 4K tokens en la suite de validación).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible explícitamente en la model card, aunque el modelo base Qwen4 suele soportarlo.
- Capacidades de visión: eliminadas en esta versión (vision tower descartado, `language_model_only: true`).
- Predicción multi-token (MTP): eliminada (`num_nextn_predict_layers: 0`).

## Casos de uso

- Servicio de razonamiento en una sola GPU Ampere: el modelo cabe en 38,37 GiB de VRAM con la tabla PLE en disco, permitiendo desplegar un MoE de 55B parámetros en una única CMP 170HX de 64 GiB sin necesidad de multi-GPU.
- Generación de código en producción: la evaluación incluye `agentic_code` y `code`, y el soporte de vLLM con OpenAI-compatible endpoints permite integrarlo en pipelines de CI/CD o asistentes de IDE.
- Despliegue con decodificación especulativa: la integración con DFlash2 (K=7) alcanza 245,7 tok/s en un solo flujo, adecuado para asistentes interactivos de baja latencia.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar la fidelidad de W8A8 frente a FP8 oficial, con métricas KL, Top-1 y ΔNLL publicadas sobre 24.528 y 16.380 posiciones.
- Razonamiento de contexto largo: las 10 capas QSA con dispersión activa permiten manejar documentos extensos (evaluado a 4K tokens con KL de 0,060).
- Investigación en destilación de razonamiento: al preservar intactos los 130 tensores destilados por UkisAI, permite estudiar el efecto de la cuantización sobre el delta de destilación sin contaminación.
- Atención al cliente automatizada: el modelo conserva capacidades de chat multi-turno, aunque la ventana de contexto no se especifica en la información disponible.

## Benchmarks y rendimiento

| Metrica | W8A8 (triton) | W8A16 (humming) | Qwen4 FP8 (referencia) |
|---|---:|---:|---:|
| KL medio (512 ctx) | 0,033937 | 0,030568 | 0,04141 (W8A16) / 0,04443 (W8A8 Hopper) |
| KL mediana (512 ctx) | 0,006888 | 0,006081 | no disponible |
| KL P99 (512 ctx) | 0,41975 | 0,36577 | no disponible |
| Top-1 (512 ctx) | 94,15% | 94,37% | 93,30% / 92,93% |
| ΔNLL (512 ctx) | -0,00126 | -0,00231 | no disponible |
| KL medio (4K ctx) | 0,060056 | 0,053178 | 0,06777 / 0,08144 |
| Top-1 (4K ctx) | 92,55% | 92,80% | 91,78% / 91,04% |
| Paridad Top-1 teacher (12 win) | 11/12 (91,7%) | 11/12 (91,7%) | no disponible |
| Decodificación single-stream | 108,2 tok/s | 108,2 tok/s | no disponible |
| Decodificación agregada (5 prompts) | 338,6 tok/s | 341,1 tok/s | no disponible |
| Decodificación con DFlash2 (K=7) | 245,7 tok/s | no disponible | no disponible |

## Requisitos de hardware

- VRAM del backbone en GPU: 38,37 GiB (27,14 GiB expertos INT8 + 6,00 GiB expertos BF16 protegidos + 2,39 GiB atención BF16 + 2,84 GiB tensores densos).
- Almacenamiento en NVMe: 38,15 GiB adicionales para la tabla PLE en BF16 con `disk_offload`.
- Checkpoint total en disco: 76,56 GiB (19 shards safetensors).
- GPU objetivo: NVIDIA Ampere SM80 de 64 GiB; validado en CMP 170HX 64 GiB. Deja 19–21+ GiB libres de HBM2e incluso con DFlash2 cargado.
- GPU recomendadas: A100 80GB, A100 40GB (ajustado), CMP 170HX 64GB. En RTX 4090 (24 GiB) no cabe el backbone completo en VRAM.
- Cabe en consumer GPU: no en configuraciones estándar de 24 GiB; requiere 64 GiB o descarga parcial adicional.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), con soporte de `compressed-tensors`, backends `triton` (W8A8) y `humming` (W8A16), y decodificación especulativa DFlash2.
- Latencia y throughput: 108,2 tok/s single-stream, 338,6–341,1 tok/s agregado en 5 prompts, 245,7 tok/s con DFlash2 K=7 en CMP 170HX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-W8A8-INT8 (este) | 55,5B totales / 35B activos | no disponible | W8A8 INT8 + BF16 selectivo | Apache-2.0 | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B (base) | 55,5B totales / 35B activos | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B activos | no disponible | BF16 / FP8 oficial | no disponible | Hugging Face |
| Qwen4 FP8 oficial (referencia de calidad) | 35B activos | no disponible | FP8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo solo de texto: el vision tower y la cabeza MTP han sido eliminados, por lo que no admite entradas de imagen ni predicción multi-token.
- Requiere GPU Ampere SM80 de 64 GiB para el despliegue previsto; no es viable en GPUs consumer de 24 GiB sin estrategias adicionales de offload.
- La tabla PLE debe residir en NVMe (38,15 GiB) y descargarse a disco, lo que añade dependencia de almacenamiento rápido y puede afectar la latencia en el primer token.
- La ventana de contexto no se especifica en la información proporcionada; la evaluación solo cubre hasta 4K tokens.
- Idiomas soportados no documentados; el comportamiento multilingüe no está validado.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo o toxicidad en la información disponible.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen4 original antes de uso comercial.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente.
- La cuantización protege 4 capas concretas (L0, L6, L7, L22) elegidas empíricamente; otros dominios de uso podrían requerir protección distinta.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Swift-Qwen4-35B-A3B-W8A8-INT8
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio vLLM: https://github.com/vllm-project/vllm
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
