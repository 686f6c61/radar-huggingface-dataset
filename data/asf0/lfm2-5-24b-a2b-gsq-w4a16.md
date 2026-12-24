# asf0/LFM2.5-24B-A2B-GSQ-W4A16

## Resumen

LFM2.5-24B-A2B-GSQ-W4A16 es una cuantizacion mixta de precision del modelo LiquidAI/LFM2.5-24B-A2B, publicada por el usuario asf0. Se trata de un derivado cuantizado en formato `compressed-tensors` (`pack-quantized`) con esquema W4A16 generalizado y una capa selectiva de proyecciones promovidas a W8A16, disenado para funcionar sin kernels personalizados en vLLM estandar.

El modelo base es un Mixture-of-Experts hibrido de 40 capas con 64 expertos enrutados y atencion combinada con convolucion corta, con un total de 24B parametros nominales y 2B activos. Esta cuantizacion reduce el peso en disco a unos 13 GB y el uso de VRAM a unos 13,57 GiB en vLLM estandar, frente a 48,19 GiB en BF16 y 24,53 GiB en FP8, lo que permite ejecutarlo en una GPU de 16 GB.

Su relevancia actual radica en que mantiene una calidad cercana a FP8 en GSM8K emparejado (50,8% frente a 51,6%, p = 0,856) y mejora la aceptacion de decodificacion especulativa DSpark en c=4 (3,14 frente a 2,98 tok/step), con soporte de tool calling y parser de razonamiento en vLLM. Hereda la licencia LFM Open License v1.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida (convolucion corta + atencion), transformer con 40 capas y 64 expertos enrutados |
| Parametros totales | 24B (nominales, segun nombre del modelo; no verificado) |
| Parametros activos | 2B (nominales, segun nombre del modelo; no verificado) |
| Longitud de contexto | 131.072 tokens (configurado en vLLM con `--max-model-len 131072`) |
| Tipos de cuantizacion | W4A16-g32 + W8A16-g128 (top 15% de proyecciones densas), uint4b8 y uint8b128 simetricos |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`other` / `lfm1.0`) |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`) |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B combina capas de convolucion corta (`short_conv`) con atencion, organizadas en 40 capas con 64 expertos enrutados en las capas MoE y capas densas en las posiciones 0 y 1. La cuantizacion de asf0 aplica un proceso en tres fases sobre los pesos BF16:

- Fase 1: GSQ por bloques con straight-through estimator (150 pasos, W4A16-g32, lr=0,03) sobre 64 secuencias de 1024 tokens de dominios multiples (WikiText-103, codigo Python, GSM8K, Wikipedia en frances y espanol) para todas las lineales densas; y GPTQ por experto con Hessians exactos mediante Cholesky (Act-Order GPTQ, W4A16-g32) para los 38 x 64 expertos enrutados (w1, w3, w2).
- Fase 2: RCO guiado por sensibilidad que promueve el top 15% del presupuesto extra de bytes (33 proyecciones densas) a W8A16-g128, respetando los limites de modulos fusionados de vLLM.
- Fase 3: KL-QAD extremo a extremo sobre escalas por grupo y pesos de RMSNorm (160 pasos) contra logprobs top-64 de un profesor BF16 en cache (256 secuencias de 1024 tokens), restaurando la instantanea de menor KL de validacion.

Los embeddings (`embed_tokens`), `lm_head`, los kernels depthwise de `short_conv.conv` y los routers de los expertos (`feed_forward.gate`) permanecen en BF16.

## Capacidades

- Generacion de texto conversacional con plantillas de chat (pipeline `conversational`).
- Tool calling / function calling, verificado en vLLM con `--tool-call-parser lfm2`.
- Razonamiento multi-paso con parser `deepseek_r1` (etiquetas think) verificado PASS.
- Decodificacion especulativa DSpark con `LiquidAI/LFM2.5-24B-A2B-DSpark` (hasta 4 tokens especulativos).
- Prefill largo verificado con 4206 tokens y ventana configurable de hasta 131072 tokens.
- Multilingue: no confirmado en la informacion disponible (el calibrado incluye datos en frances y espanol, pero no se declaran idiomas soportados).
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con una ventana configurable de hasta 131072 tokens, lo que permite mantener historial extenso y contexto de cuenta sin recortes agresivos.
- Asistente de codigo en produccion: el soporte de tool calling con el parser `lfm2` permite integrarlo en pipelines que invocan ejecutores, linters o APIs, con la ventaja de caber en una GPU de 16 GB.
- Razonamiento con modo thinking en entornos con presupuesto de memoria limitado: el parser `deepseek_r1` y el modo razonamiento offline del modelo permiten usarlo en estaciones de trabajo con una sola GPU consumer.
- Despliegue en GPU unificada (AMD Strix Halo / Radeon 8060S): con `libstrix` alcanza 61,7 tok/s (c=1) y 124,2 tok/s (c=4) en generacion con DSpark, y 3429 tok/s en prefill, lo que lo hace viable en portatiles o mini-PC de memoria unificada.
- Servicio de generacion de alto rendimiento con decodificacion especulativa: la aceptacion de 3,14 tok/step en c=4 mejora el throughput frente a FP8 en el mismo hardware.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye artefactos y recetas de GSQ, Act-Order GPTQ, RCO y KL-QAD, utiles para investigacion de compresion de MoE.
- Procesado de documentos largos con prefill de varios miles de tokens: se ha verificado PASS un prefill de 4206 tokens, apto para resumen o extraccion sobre contratos, informes o logs extensos.

## Benchmarks y rendimiento

Evaluados en vLLM V1 sobre WikiText-2 retenido (depth=2048 con `<bos>`), GSM8K emparejado (n=250, greedy, thinking off) y aceptacion DSpark con `SPEC_TOKENS=4`.

| Checkpoint | Disco | VRAM (vLLM estandar) | BOS-KLD @ 2k (menor mejor) | PPL vs BF16 (5,917) | DSpark tok/step (c=1 / c=4) | GSM8K emparejado (n=250) |
|---|---:|---:|---:|---:|---:|---:|
| LFM2.5-24B-A2B (BF16 ref) | 45 GB | 48,19 GiB | 0,000 | 5,917 | — | — |
| LFM2.5-24B-A2B-FP8 | 24 GB | 24,53 GiB | 0,04992 | 6,076 (+2,67%) | 3,12 / 2,98 | 129/250 (51,6%) |
| GSQ-W4A16 | 13 GB | 13,57 GiB | 0,13857 | 5,674 (-4,12%) | 3,07 / 3,14 | 127/250 (50,8%) |

Prueba de McNemar exacta bilateral sobre GSM8K emparejado: p = 0,856 (solo FP8 = 16, solo GSQ = 14).

Rendimiento en AMD Strix Halo (Radeon 8060S, `ghcr.io/asf0/strix-vllm:latest`):

| Modo | Metrica | Valor |
|---|---|---:|
| Plano (depth=2048, vLLM estandar) | Decode | 49,58 tok/s (+22% vs BF16 40,62) |
| Plano (depth=2048, libstrix) | Prefill | 3429 tok/s (+56% vs 2201 estandar) |
| DSpark servido (c=1) | Decode | 61,7 tok/s |
| DSpark servido (c=4) | Decode | 124,2 tok/s |
| DSpark servido (c=1/c=4) | Aceptacion | 3,07 / 3,14 tok/step |
| Memoria (GPU_UTIL=0,80) | Pesos | 14,36 GiB (incluye DSpark + w4rescore) |
| Memoria (GPU_UTIL=0,80) | KV int8 | 83,16 GiB (5,43M tokens, 41,46x @ 131k) |

## Requisitos de hardware

- VRAM para inferencia: 13,57 GiB en vLLM estandar (pesos en disco 13 GB); con DSpark y `w4rescore` en Strix Halo, 14,36 GiB de pesos.
- GPU recomendadas: NVIDIA con 16 GB o mas (Marlin), AMD ROCm, y GPUs de memoria unificada.
- Cabe en consumer GPU: si, en cualquier tarjeta con al menos 16 GB de VRAM (por ejemplo RTX 4080 / 4090 con margen para KV cache), aunque la ventana de 131072 tokens exige margen adicional de KV.
- Opciones de despliegue: vLLM estandar (soporte nativo `compressed-tensors` `pack-quantized`, sin kernels personalizados), vLLM V1, contenedor `ghcr.io/asf0/strix-vllm:latest` para Strix Halo. No se documenta soporte para llama.cpp, Ollama o TGI.
- Flags recomendados en vLLM: `--max-model-len 131072 --enable-auto-tool-choice --tool-call-parser lfm2 --reasoning-parser deepseek_r1 --override-generation-config '{"temperature": 0.1, "top_k": 50, "repetition_penalty": 1.05}'`.
- En AMD Strix Halo: `--attention-backend=TRITON_ATTN --kv-cache-dtype=int8_per_token_head`, `STRIX_LM_HEAD_W8=w4rescore`, `STRIX_DRAFT_HEAD_W4=128`.
- Latencia y throughput medidos (Strix Halo, depth=2048): 49,58 tok/s decode en vLLM estandar; 61,7 / 124,2 tok/s con DSpark servido; 3429 tok/s de prefill con `libstrix`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en GSM8K emparejado | VRAM en vLLM | Licencia |
|---|---:|---:|---:|---:|---|
| LFM2.5-24B-A2B (BF16) | 24B totales / 2B activos (nominal) | 131072 | Referencia (no medida) | 48,19 GiB | LFM Open License v1.0 |
| LFM2.5-24B-A2B-FP8 | 24B totales / 2B activos (nominal) | 131072 | 129/250 (51,6%) | 24,53 GiB | LFM Open License v1.0 |
| LFM2.5-24B-A2B-GSQ-W4A16 | 24B totales / 2B activos (nominal) | 131072 | 127/250 (50,8%) | 13,57 GiB | LFM Open License v1.0 |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce una divergencia medida frente a BF16 (BOS-KLD 0,13857 frente a 0,04992 en FP8), por lo que la fidelidad a logprobs es menor que en FP8 aunque la perplexidad observada sea inferior (5,674 frente a 5,917).
- La evaluacion emparejada de GSM8K usa solo 250 ejemplos; la diferencia frente a FP8 no es significativa (p = 0,856), pero el tamano muestral es limitado.
- El recuento de parametros no esta verificado y no se ha de inferir de los pesos.
- No se declaran idiomas soportados ni evaluaciones multilingues formales; el calibrado incluyo frances y espanol, pero no garantiza calidad equivalente.
- Licencia `other` (LFM Open License v1.0): deben revisarse las condiciones del archivo LICENSE para uso comercial y de redistribucion; el derivado hereda la licencia del modelo base.
- Requiere vLLM con soporte `compressed-tensors` `pack-quantized`; no hay pesos GGUF ni soporte documentado para llama.cpp u Ollama.
- El modelo es de tipo investigacion/reciente (repo creado el 2026-12-23), sin descargas ni likes, por lo que la validacion comunitaria es practicamente nula.
- Los valores de throughput de Strix Halo dependen de configuraciones especificas (`STRIX_LM_HEAD_W8=w4rescore`, KV int8) y de un contenedor propio, no de vLLM estandar.
- Riesgo de alucinacion inherente a modelos generativos: no se han publicado evaluaciones de fidelidad factual en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/asf0/LFM2.5-24B-A2B-GSQ-W4A16
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Modelo DSpark: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-DSpark
- Repositorio libstrix: https://github.com/asf0/libstrix
- Imagen de contenedor Strix Halo: https://ghcr.io/asf0/strix-vllm:latest
