# Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8

## Resumen

NemoChonk-Nano-95B-A7B-MXFP4-W8A8 es una cuantizacion especifica del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicada por el usuario Beling86. Se trata de un checkpoint de tipo Mixture-of-Experts (MoE) con 95.000 millones de parametros totales y 7.000 millones activos por token, segun se deduce de la nomenclatura del propio identificador. La cuantizacion combina pesos MXFP4 nativos en los expertos enrutados (preservados bit-exactos respecto al QAT original) con lineales W8A8 INT8 en el tronco principal, empleando SmoothQuant y GPTQ con redondeo por columna de Cholesky secuencial en Triton.

El objetivo declarado del autor es servir el modelo en una unica GPU Ampere SM80 de 64 GiB (concretamente una NVIDIA CMP 170HX) con alta concurrencia (B = 50 secuencias paralelas). Para ello se elimina la torre de vision (276 tensores, 3,11 GiB) y se reduce el checkpoint a 53,246 GiB repartidos en 12 shards. La relevancia de esta ficha radica en que documenta una receta de cuantizacion hibrida poco habitual (MXFP4 + W8A8 INT8 + SmoothQuant + GPTQ) orientada a hardware SM80 sin soporte nativo de FP8, con metricas de divergencia KL frente al modelo sin cuantizar.

La licencia es Apache 2.0, tanto en el modelo base como en la cuantizacion derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas DSA (NoPE MQA) y GDP (gated delta rule, `causal_conv1d` + FLA `chunk_gated_delta_rule`), segun la receta de calibracion |
| Parametros totales | 95B (por nomenclatura del modelo base) |
| Parametros activos | 7B (por nomenclatura del modelo base) |
| Longitud de contexto | 262.144 tokens (mencionado en la model card) |
| Tipos de cuantizacion | MXFP4 nativo (expertos enrutados, 59.392 pesos `uint8` + escalas UE8M0) y W8A8 INT8 (221 lineales del tronco, SmoothQuant + GPTQ); BF16 en embeddings, LM head, routers, indexadores DSA, normas y algunas proyecciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (12 shards, <= 4,50 GiB cada uno; tamano total del repo 57,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales con 7B activos, segun la nomenclatura del identificador. La receta de cuantizacion revela que la arquitectura combina capas con atencion DSA (NoPE MQA) y capas GDP con `causal_conv1d`, `chunk_gated_delta_rule` con `num_householder=3` y `RMSNormGated(group_size=64)`. Existen 28 capas MoE del backbone mas 1 capa MoE MTP (Multi-Token Prediction), con un total de 59.392 pesos de expertos enrutados. Tambien hay 32 capas GDP con `attention.o_norm` y 8 capas DSA con MQA.

La cuantizacion se realizo mediante calibracion con 48 secuencias de 512 tokens (24.576 tokens) en modo bloque-secuencial, con pliegues SmoothQuant sin perdida de RMSNorm a Linear (alpha=0,5, scale_pow=0,85, pow2=True) y redondeo GPTQ con Cholesky secuencial en Triton (block_size=128, damp_frac=0,01). Los expertos enrutados se mantienen en MXFP4 nativo bit-exacto (KL = 0,000 en expertos enrutados), ejecutados en SM80 via Humming. Las 221 lineales del tronco se cuantizan a INT8 simetrico por canal con activaciones dinamicas INT8 por token, usando `CutlassInt8LinearKernel` sobre Tensor Cores INT8 de SM80. La torre de vision original (276 tensores, 3,11 GiB) fue eliminada, dando un modelo solo-texto mas una cabeza MTP de 3 tokens.

## Capacidades

- Generacion de texto en modo solo-texto (la torre de vision fue eliminada en esta cuantizacion).
- Razonamiento y generacion de codigo, segun las capacidades del modelo base (no se detallan en la model card).
- Decodificacion especulativa mediante MTP (Multi-Token Prediction) con 3 tokens de borrador, con lineales `mtp_layers.0` cuantizadas a INT8 para drafting en regimen compute-bound con B = 50.
- Soporte de contexto largo: 262.144 tokens, con ~1,35M tokens de KV cache FP8 disponibles en 64 GiB.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia de alta concurrencia en una unica GPU SM80 de 64 GiB: el checkpoint de 53,246 GiB deja ~6,65 GiB para KV cache FP8, suficiente para B = 50 secuencias en contexto de 262k, lo que permite desplegar un MoE de 95B en hardware Ampere sin FP8 nativo.
- Razonamiento y generacion de codigo con contexto largo: la ventana de 262.144 tokens y la cabeza MTP de 3 tokens permiten generar respuestas largas con decodificacion especulativa, reduciendo la latencia por token en tareas de generacion extensa.
- Pipelines de evaluacion de cuantizaciones: el checkpoint incluye metricas KL frente al modelo sin cuantizar, por lo que sirve como referencia reproducible para estudiar el impacto de recetas hibridas MXFP4 + W8A8 INT8.
- Despliegue en entornos con GPUs CMP 170HX (SM80): el repositorio incluye el parche `vllm_sm80_nemochonk.patch` y el fork de vLLM necesario, lo que permite servir el modelo en hardware de mineria reconvertido a inferencia.
- Investigacion sobre atencion hibrida DSA + GDP: la receta documenta pliegues SmoothQuant especificos para capas GDP (`w_beta`, `w_decay`, `conv1d`) y DSA, util como guia para cuantizar arquitecturas hibridas similares.
- Servicio de chat solo-texto en produccion: al haberse eliminado la torre de vision, el checkpoint es adecuado para endpoints de texto puro donde no se requiere entrada multimodal, ahorrando 3,11 GiB de VRAM.

## Benchmarks y rendimiento

La model card reporta unicamente metricas de divergencia KL frente al modelo sin cuantizar (texto solo, MXFP4/BF16), evaluadas sobre 24 x 512 posiciones disjuntas (12.264 posiciones) en el vocabulario completo de 262.144 tokens en FP32:

| Metrica | Valor |
|---|---|
| KL media (±SEM) | 0,003225 ± 0,000125 |
| KL mediana | 0,000704 |
| KL P90 / P95 / P99 | 0,00723 / 0,01226 / 0,03121 |
| Acuerdo Top-1 | 98,12% |
| Perplejidad (ref -> cuantizado) | 3,687 -> 3,684 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 53,246 GiB de pesos en 12 shards; en una GPU de 64 GiB quedan ~6,65 GiB para KV cache FP8 (~1,35M tokens a ~5,16 KiB/token en 8 capas MQA DSA).
- GPU recomendadas: NVIDIA CMP 170HX (SM80, 64 GiB) es el objetivo declarado; cualquier GPU Ampere SM80 con >= 64 GiB deberia ser compatible con los parches incluidos.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; 53,246 GiB excede la VRAM de cualquier GPU consumer actual (maximo 24-32 GiB), por lo que no cabe en una unica consumer GPU.
- Opciones de despliegue: vLLM (fork `mistral/Mistral5-NemoChonk-Preview @ 16916ca8d8` con parches SM80 incluidos en el repo); llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; la model card menciona regimen compute-bound con B = 50 para el drafting MTP, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-MXFP4-W8A8 (esta ficha) | 95B totales / 7B activos | 262.144 | MXFP4 + W8A8 INT8 | Apache 2.0 | Hugging Face (repo 57,2 GB) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 262.144 | BF16 + MXFP4 QAT, multimodal | Apache 2.0 | Hugging Face |
| Baseline texto solo MXFP4/BF16 (mencionado en la model card) | 95B totales / 7B activos | 262.144 | MXFP4 + BF16 | Apache 2.0 | no disponible como repo independiente |

No se dispone de datos de benchmarks para comparar el rendimiento frente a alternativas de la misma categoria; la unica comparacion cuantitativa disponible es la divergencia KL frente al baseline texto solo (KL media 0,003225, acuerdo Top-1 98,12%).

## Limitaciones y advertencias

- Modelo solo-texto: la torre de vision fue eliminada, por lo que no soporta entradas de imagen.
- La cuantizacion introduce una divergencia no nula frente al modelo sin cuantizar (KL media 0,003225, P99 0,03121, acuerdo Top-1 98,12%); en tareas sensibles a tokens de baja probabilidad puede haber degradacion.
- Hardware objetivo restringido: los parches incluidos estan orientados a SM80 (Ampere) y al fork especifico de vLLM `mistral/Mistral5-NemoChonk-Preview @ 16916ca8d8`; en otras GPUs o versiones de vLLM el soporte no esta garantizado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado y actualizado el mismo dia (17 de diciembre de 2026), por lo que no hay validacion comunitaria del checkpoint.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingue sin verificar el modelo base.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben evaluarse heredados del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los parches de vLLM deben cumplir sus propias condiciones; el fork de vLLM citado no tiene licencia explicitada en la informacion disponible.
- La calibracion se realizo con solo 24.576 tokens, lo que puede ser insuficiente para distribuciones de dominio muy alejadas del conjunto de calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/NemoChonk-Nano-95B-A7B-MXFP4-W8A8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Guia de despliegue incluida en el repo: `how_to_serve.md`
- Parche de vLLM para SM80: `vllm_sm80_nemochonk.patch` y `sm80_vllm_patch.py` (incluidos en el repositorio)
- Fork de vLLM referenciado: `mistral/Mistral5-NemoChonk-Preview @ 16916ca8d8`
