# ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF

## Resumen

ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF es un repositorio de artefactos GGUF preparados para ejecucion con `ggml-vulkan` en equipos de escritorio, mini-PC y portatiles con GPU integrada. No es un modelo generador independiente, sino el drafter de decodificacion especulativa D-MTP (Diffusion Multi-Token Prediction) del modelo base Qwen/Qwen4-35B-A3B, convertido desde los pesos safetensors de Piggy12/Qwen4-35B-A3B-dmtp (Apache-2.0). Su proposito es acelerar la inferencia de Qwen4-35B-A3B en `llama.cpp` bajo Vulkan sin requerir variables de entorno manuales.

El modelo subyacente Qwen4-35B-A3B es un transformer MoE con 358.857.216 parametros registrados en los metadatos del Hub, de los cuales 35B totales y 3B activos segun la nomenclatura del autor. El drafter D-MTP tiene tan solo 375,5 MiB en Q8_0 o 695,3 MiB en F16, y se usa en conjuncion con el modelo objetivo cuantizado (por ejemplo, Q3_K_S o UD-IQ3_S). El contexto declarado en los benchmarks alcanza hasta 944K tokens (~1M) mediante la opcion `--qsa-photon`.

El interes actual del repositorio radica en que combina tres piezas: arquitectura `LLM_ARCH_DFLASH` con hyper-connections GatedResidual, decodificacion especulativa con aceptacion de draft del 59,7% al 100% segun contexto, y ejecucion en iGPU Radeon 890M con rendimiento medido de 25,42 a 80,38 tok/s en ventanas de 1M y 2K respectivamente. Es un caso practico de optimizacion agresiva para entornos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM_ARCH_DFLASH (draft D-MTP sobre Qwen4-35B-A3B); GatedResidual hyper-connections con `hc_count=4` y `hc_low_rank=256` |
| Parametros totales | 358.857.216 (metadatos del Hub); modelo base declarado como 35B totales / 3B activos |
| Parametros activos | 3B segun nomenclatura A3B del modelo base (no disponible en metadatos del drafter) |
| Longitud de contexto | Hasta 944K (~1M) verificado con `--qsa-photon`; contexto nativo Qwen4-35B-A3B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0 y F16 (drafter D-MTP); el modelo objetivo admite Q3_K_S, UD-IQ3_S y otras (no listadas) |
| Idiomas soportados | No disponible (no declarados en el repositorio) |
| Licencia | Apache-2.0 (pesos del modelo y upstream); MITNC-1.0 para el motor ArifiLabs y scripts de conversion |
| Formato de pesos | GGUF (con `tokenizer_gguf` tomado del modelo objetivo) |

## Arquitectura y entrenamiento

El drafter D-MTP implementa un mecanismo de Diffusion Multi-Token Prediction que predice multiples tokens por paso para decodificacion especulativa. El GGUF generado por ArifiLabs pliega los gammas centrados en cero (`+1.0`), fusiona los pesos `hc_{attn,ffn}_down_inject` (lo que ahorra 10 matmuls por bloque) y añade convoluciones agrupadas nativas, un selector de candidatos top-16 con rango 256 y `mask_token_id=248280`. Estas transformaciones reducen el coste de verificacion durante la decodificacion especulativa sin alterar la aceptacion del drafter.

El modelo objetivo Qwen4-35B-A3B es un transformer Mixture-of-Experts con activaciones dispersas. Los detalles concretos de datos de entrenamiento, numero de tokens vistos, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. El paper arXiv:2611.37561 describe el metodo D-MTP, pero no se han extraido detalles del mismo en este repositorio. La innovacion tecnica destacable es el pipeline de conversion puro en Python + NumPy + `gguf-py` sin dependencia de PyTorch, y el soporte de `--lazy-mode`, `--kv-tail 256` y `--qsa-photon` en el engine ArifiLabs.

## Capacidades

- Generacion de texto conversacional (pipeline declarado como conversacional en las etiquetas del Hub).
- Decodificacion especulativa con verificacion bit-exacta (SHA-256 verificado en Q8_0 a 2K).
- Razonamiento de codigo (44,15 tok/s medidos en contexto 2K para codigo).
- Contexto largo verificado: recall exacto 5/5 + 7747 en ventanas de 32K, 64K, 128K, 472K y 944K.
- Inferencia en GPU integrada via Vulkan con `ggml-vulkan`, sin variables de entorno manuales.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte de draft drafter encadenado (`-md` en `llama-server`).
- Capacidad de vision, audio y tool calling no documentada en el repositorio.

## Casos de uso

- Aceleracion de inferencia en mini-PC y portatiles: usar el drafter con Qwen4-35B-A3B-dondon-Q3_K_S y `llama-server` en Vulkan permite mantener entre 25 y 45 tok/s incluso a 472K-944K de contexto con solo 8,2 GiB de KV cache, un escenario inviable para modelos MoE de 35B sin especulacion.
- Asistentes conversacionales de contexto largo: el recall exacto 5/5 + 7747 verificado hasta 944K valida casos de busqueda y síntesis sobre documentos extensos con `--qsa-photon --qsa-photon-topk 512`.
- Generacion de codigo asistida en IDE sobre iGPU: 44,15 tok/s en 2K con aceptacion de draft del 59,7% lo hace adecuado para autocompletado y refactorizacion interactiva en equipos sin GPU dedicada.
- Investigacion sobre decodificacion especulativa: el repositorio expone receta reproducible de conversion, benchmarks desde 2K hasta 1M y comparativas interactivas, util para reproducir resultados o adaptar el drafter a otros modelos Qwen4.
- Prototipado de pipelines agenticos con presupuesto de memoria limitado: 182,4 MiB de KV a 2K y 412 MiB a 32K permiten levantar multiples sesiones concurrentes en hardware de consumo.
- Analisis de documentos con contexto extremo (472K-944K): combinado con el modelo objetivo y las opciones de cuantizacion Q3_K_S, cabe en 96 GB DDR5 unificada de un Ryzen AI 9 HX 370, cubriendo casos de compliance, revision de codigo completo o analisis de logs extensos.

## Benchmarks y rendimiento

Medidos en Minisforum AI X1 Pro (Ryzen AI 9 HX 370 / Radeon 890M, 96 GB DDR5-5600) con `llama-server` v1.2.7 / v1.2.6 y Qwen4-35B-A3B-dondon-Q3_K_S, temperatura 0 y seed 42:

| Contexto | Decode (tok/s) | 2K pico (tok/s) | Prefill (tok/s) | Aceptacion draft | KV cache | Recall |
|---|---:|---:|---:|---:|---:|---|
| 2K (v1.2.7) | 44,15 code / 38,12 chat | 80,38 | 615,7 | 59,7% | 182,4 MiB | SHA bit-exacto |
| 32K | 37,68 | 37,68 | 598,7 | 100,0% | 412,0 MiB | 5/5 + 7747 exacto |
| 64K (PHOTON-512) | 49,73 | 49,73 | 651,4 | 89,5% | 718,1 MiB | 5/5 + 7747 exacto |
| 128K (v1.2.7) | 45,62 | 45,62 | 653,2 | 91,9% | 1.330,3 MiB | 5/5 + 7747 exacto |
| 472K (PHOTON-512) | 33,91 | 33,91 | 598,7 | 91,9% | 4.448,8 MiB | 5/5 + 7747 exacto |
| 944K (PHOTON-512) | 25,42 | 25,42 | 547,9 | 89,5% | 8.199,8 MiB | 5/5 + 7747 exacto |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de calidad del modelo objetivo en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para el drafter: 375,5 MiB en Q8_0 y 695,3 MiB en F16 sobre GPU integrada o dedicada (Vulkan).
- KV cache del modelo objetivo: desde 182,4 MiB a 2K hasta 8.199,8 MiB a 944K (~1M).
- GPU recomendadas: Radeon 890M iGPU (verificado), GPUs Vulkan compatibles (no se listan modelos concretos). No hay datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, verificado en Radeon 890M con 96 GB de memoria unificada. En GPUs dedicadas, VRAM requerida depende del modelo objetivo cuantizado, no disponible.
- Opciones de despliegue: `llama-server` de ArifiLabs `llama.cpp` v1.2.7-b13157 o v1.3.0-b13203 (Windows y Linux Vulkan). No se mencionan vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: ver tabla de benchmarks; 25,42 a 80,38 tok/s en decodificacion y 547,9 a 653,2 tok/s en prefill segun contexto.
- Opciones relevantes: `--lazy-mode on --kv-tail 256 -dev Vulkan0 -ngl 999 -ngld 999 -np 1 -fa on`, y `--qsa-photon --qsa-photon-topk 512` para contextos superiores a 256K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF | 375,5 MiB (Q8_0) / 695,3 MiB (F16) | Hasta ~1M via PHOTON | Hasta 80,38 tok/s 2K en iGPU | Apache-2.0 / MITNC-1.0 | Repo GGUF ArifiLabs |
| Piggy12/Qwen4-35B-A3B-dmtp | No disponible | No disponible | No disponible en este repo | Apache-2.0 | Safetensors upstream |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | Base; sin datos de benchmarks en este repo | No disponible en la info | Modelo base en Qwen |
| Otros drafters para `llama.cpp` | No disponibles | No disponibles | No disponibles | No disponibles | No disponibles |

No se dispone de comparativas cuantitativas con drafters alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere una build especifica de `llama.cpp` de ArifiLabs (Vulkan); no se garantiza compatibilidad con `llama.cpp` upstream ni con otros backends.
- Tan solo es un drafter D-MTP: no genera texto por si mismo sin un modelo objetivo Qwen4-35B-A3B compatible.
- Los benchmarks declarados se han medido en una unica configuracion (Ryzen AI 9 HX 370 + Radeon 890M + 96 GB DDR5); no hay datos para GPUs discretas ni CPUs puras.
- Licencia doble: los pesos del drafter son Apache-2.0, pero el motor, convertidores, kernels Vulkan y receta de cuantizacion de ArifiLabs estan bajo MITNC-1.0, con condiciones especificas no detalladas en el repo. Verificar antes de uso comercial del engine.
- Soporte de idiomas no declarado; no apto para despliegues multilingues sin validacion propia.
- Recall exacto verificado con un unico patron (5/5 + 7747); no constituye evaluacion amplia de calidad.
- No se han publicado benchmarks de calidad (MMLU, HumanEval, GSM8K) del modelo base en este repositorio; no se puede inferir rendimiento de razonamiento o generacion.
- La calidad de la cuantizacion Q3_K_S del modelo objetivo usado en los benchmarks es inferior a Q8_0/F16; el rendimiento en tareas sensibles a precision puede degradarse.
- Riesgo de alucinacion no evaluado; no hay datos de red-teaming ni de filtraje de datos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream del drafter D-MTP: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- Paper de investigacion: https://arxiv.org/abs/2611.37561
- Motor llama.cpp de ArifiLabs (releases): https://github.com/ArifiLabs/llama.cpp/releases
- Script de conversion: https://github.com/ArifiLabs/llama.cpp/blob/main/scripts/convert_dmtp_to_gguf.py
- Licencia de ArifiLabs: https://github.com/ArifiLabs/llama.cpp/blob/main/LICENSE
- Benchmarks interactivos: https://arifilabs.com/llama-cpp/
- Voice engine companion: https://github.com/ArifiLabs/llama-voice.cpp
- Repositorio ArifiLabs en Hugging Face: https://huggingface.co/ArifiLabs
- Verificacion de checksums: https://huggingface.co/ArifiLabs/Qwen4-35B-A3B-DMTP-GGUF/blob/main/SHA256SUMS.txt
