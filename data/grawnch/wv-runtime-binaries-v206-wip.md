# Grawnch/wv-runtime-binaries-v206-wip

## Resumen

WV Universal Runtime Binaries v2.0.6 es un repositorio de binarios precompilados y librerias C-ABI multiplataforma publicado por Grawnch, no un modelo de lenguaje en si mismo. Su proposito es servir de runtime de inferencia de alto rendimiento para una familia concreta de modelos (Mistral 5, DeepSeek-V4.1-Flash, Qwen4, Hy4.1-Flash, Muse-Glimmer, entre otros) con kernels propios CUDA, Metal, Vulkan y CPU, ademas de servidores nativos compatibles con las APIs de OpenAI y Anthropic y wheels de Python multiplataforma.

El paquete cubre arquitecturas MoE y densas con tecnicas de cuantizacion propietaria (QTIP-V2/V3, NVFP4, SWZ4/SWZ8), decodificacion especulativa MTP y DFlash2, offloading a NVMe con formato `.wvssd` y KV cache paginada de hasta 1M de tokens en caso de Muse-Glimmer. La relevancia ahora radica en que ofrece una via de despliegue alternativa a vLLM/llama.cpp para modelos hibridos (DSA + SWA + Gated-MLA) y multi-GPU en GPUs de consumo (RTX 5060 Ti, Blackwell `sm_120a`).

El repositorio ocupa 0.1 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime C-ABI multiplataforma con kernels CUDA, Metal 3.x, Vulkan 1.3 y CPU; soporta modelos transformer densos, MoE, hibridos (Gated-MLA + DSA + SWA) y ViT multimodal |
| Parametros totales | no disponible (el runtime no es un modelo; los modelos soportados van de 27B a 1214B) |
| Parametros activos | no disponible (aplica a los modelos soportados, no al runtime) |
| Longitud de contexto | hasta 1M tokens para Muse-Glimmer-1.5-30B (bounce-staged RAM-KV); 256K Paged KV para Qwen4-35B-A3B |
| Tipos de cuantizacion | QTIP-V2, QTIP-V3, NVFP4, Q4_G32, Q8_G32, SWZ4, SWZ8_G32, FP8_ROW, 1.93 bpw (DeepSeek-V4.1), 2.25 bpw y 3.01 bpw (Muse-Glimmer) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible como formato de pesos generico; el runtime usa bibliotecas C-ABI (`.so`/`.dll`/`.dylib`), wheels Python y el formato de offloading `.wvssd` (`WVSSD001`) |

## Arquitectura y entrenamiento

Se trata de un runtime de inferencia, no de un modelo entrenado, por lo que no hay dataset de entrenamiento ni proceso de RLHF/DPO asociado. El proyecto organiza el codigo en subsistemas C++/CUDA compartidos (`wv_core_gemm`, `wv_core_moe`, `wv_core_offload`, `wv_core_spec`, con `WV_CORE_PLUGIN_ABI_VERSION = 200`) y un shell en Rust (`core_loader`, `core_topology`, `core_spec`, `core_metrics`), al que se añaden plugins por familia: `wv_arch_nemochonk`, `wv_arch_hy41` y `wv_arch_glimmer`.

Entre las innovaciones tecnicas documentadas en la version 2.0.6 figuran: prefill con TMA 2D/1D compartido y cuBLASLt FP8 `sm_120` con bucketing estricto; kernels `splitgu_k3_v3`, `w2_k1536_v3` y `splitgu_k4_v3` con separacion FWHT; fusion Engram de 5 vias; `mtp_verify_graphs[10]` con grafos CUDA condicionales 12.8+; decodificacion especulativa basada en `DFlash2`, `DFly2.1`, `IsoWreath-Parallel v2` y MTP de profundidad 3; y un subsistema de offloading Tier-3 a NVMe con repacker `.wvssd` alineado a bloques de 4 KiB, cache S3-FIFO en host con guardas de memoria en Linux y WDDM (47%), acceso paralelo `O_DIRECT`/`OVERLAPPED` y DMA `cuFile` GDS sobre BAR1.

## Capacidades

- Ejecucion de inferencia sobre backends CUDA (`sm_60`, `sm_61`, `sm_70`, `sm_75..sm_120a`), Apple Metal 3.x, Vulkan 1.3 (`VK_KHR_cooperative_matrix` + `DP4A`) y CPU (`AVX-512 VBMI2/VNNI`, `AVX2`, ARM64 NEON + DotProd + I8MM).
- Servidores nativos `wv-serve` con APIs compatibles con OpenAI y Anthropic, sin dependencia de Python en tiempo de ejecucion.
- Soporte de modelos especificos: Mistral 5 / NemoChonk-Nano-95B-A7B (WV-v8.0), DeepSeek-V4.1-Flash-1214 (WV-v7.0), Qwen4-35B-A3B (WV-v8.0 y WV-v6.6), Hy4.1-flash (WV-v8.1/WV-v8.2), Muse-Glimmer-1.5-30B (WV-v8.1), Qwen3.8-Flash-Next 180B, Qwen3.8-27B, Hy4-Flash e Inkling-2-Mini.
- Vision encoder nativo en CUDA y Metal, con ViT SigLIP2 (3D MRoPE) para Hy4.1-flash y ViT lazy de 50 capas para imagen y video en Muse-Glimmer.
- Decodificacion especulativa con MTP de profundidad 3 (`1L-MTP`), `DFlash2` con `b_draft=8..16` adaptativo, `DFly2.1` e `IsoWreath-Eagle` / `IsoWreath-Parallel v2`.
- KV cache paginada de 256K (Qwen4) y hasta 1M con bounce-staged RAM-KV (Muse-Glimmer).
- Offloading a NVMe (`--ssd-offload`, `--ssd-cache-dir`, `--ssd-deadline-drop`, `--ram-budget-gb`) con paridad exacta de 0.0 ULP respecto a VRAM completa en Qwen4, NemoChonk y Hy4.1-Flash.
- Multi-GPU en hardware de consumo: aislamiento de ring de 2 slots, caps CTA `min_sms` deterministas para `rs_ag` y `LL_PUSH`, `Peer-SLRU` y `--turbo-offload`.
- Telemetria Prometheus con 13 metricas `wv_nvme_*` y latencia EMA online (`cost_ema_ms`).
- Soporte de arquitecturas hibridas con Gated-MLA, `iHC` de 4 streams, `LatentMoE` con 1536 expertos, `Engram` y indices comprimidos.
- No se documenta soporte de tool calling o de agentes mas alla de lo que ofrezcan los modelos subyacentes y la compatibilidad de API.

## Casos de uso

- Despliegue de servidores compatibles con OpenAI y Anthropic sin capa Python: `wv-serve` expone endpoints directos, lo que reduce latencia y dependencias en contenedores de produccion.
- Inferencia de MoE de gran tamano en GPU de consumo: Qwen4-35B-A3B y Muse-Glimmer-1.5-30B se ejecutan en 16-24 GiB con cuantizacion de 2.25-3.01 bpw, haciendo viables modelos que en precision completa requeririan multi-GPU de datacenter.
- Despliegue multi-GPU con RTX 5060 Ti: el runtime documenta `TP=2` y `TP=4` con `nc_zero_flag_boot = 288.1 tok/s` y `Q4 TP=2` con `PF4K = 7,979 tok/s`, adecuado para estaciones de trabajo economicas con varios modelos consumer.
- Modelos con ventana de contexto muy larga: Muse-Glimmer admite hasta 1M de tokens mediante bounce-staged RAM-KV, util para analisis de documentos extensos y tareas de codigo sobre repositorios completos.
- Offloading a NVMe para modelos que no caben en RAM: el formato `.wvssd` con `cuFile` GDS permite ejecutar modelos como NemoChonk-95B o Hy4.1-Flash con presupuesto de VRAM reducido y paridad 0.0 ULP, orientado a servidores con un solo disco NVMe y GPUs de gama media.
- Procesamiento multimodal de imagen y video: los ViT nativos de Hy4.1-flash (SigLIP2 3D MRoPE) y Muse-Glimmer (ViT lazy de 50 capas) permiten cargas de trabajo de vision sin un servidor de vision separado.
- Integracion en pipelines de evaluacion y benchmarking: los plugins por familia y los binarios C-ABI permiten medir BLAS y kernels especificos (`PF4K`, `cap12`, `cap24`) de forma reproducible con grafos CUDA condicionales.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de throughput del runtime, no benchmarks academicos de modelos.

| Metrica | Resultado | Contexto |
|---|---|---|
| Qwen4-35B `PF4K` | 22,769 tok/s (+15.5%) | G4 `sm_120`, Q4 FP8 |
| Qwen4-35B `PF4K` | 7,979 tok/s (+61%) | `TP=2` en 2x RTX 5060 Ti |
| Qwen4-35B `PF4K` | 19,571 tok/s (26.2% FP8 MFU) | NC G4 |
| NemoChonk-95B decode | 355.0 / 334.1 tok/s | `cap24 <= 23.79 GiB`, CUDA 12.8+ Conditional-Graph MTP |
| NemoChonk-95B `full_default` | 274.4 -> 291.98 tok/s (+6.4%) | `NC_NVFP4` |
| NemoChonk-95B `cap24` | 98.8 -> 103.34 tok/s (+4.6%) | `NC_NVFP4` |
| NemoChonk-95B `cap24` | 86.3 -> 93.29 tok/s (+8.1%) | `NC_SWZ8` |
| NemoChonk `nc_zero_flag_boot` | 288.1 tok/s | `TP=4`, 4x RTX 5060 Ti |
| NemoChonk `nospec` / `1L-MTP` | 204.6 / 283.1 tok/s | `TP=4` |
| NemoChonk Peer-SLRU | 135.3 tok/s (+28.1%), 0 RAM spills | `TP=2` |
| NemoChonk `--turbo-offload` | 127.8 tok/s (2.46x) | `TP=2` |
| Hy4.1-Flash decode crudo | 38.4 -> 60.51 tok/s (+57.6%) | `wv-serve` |
| Hy4.1-Flash `DFly2.1` especulativo | 55.8 -> 87.61 tok/s (+57.0%) | `wv-serve` |
| Hy4.1-Flash prefill HTTP 4K | 2,120 -> 3,084 tok/s (+45.5%) | `wv-serve` |
| Hy4.1-Flash decode `M=8` | 1.84x | paridad 0.0 ULP |
| Muse-Glimmer prefill | 4,054-4,400 tok/s (24.2-26.2% FP8 MFU) | G4, +71%-91% |
| Muse-Glimmer decode | 186.2 / 185.8 tok/s (2.25 bpw) y 181.0 tok/s (3.01 bpw) | `DFlash2` `b_draft=8..16` |
| Qwen4 `cap12` | 140.1 -> 141.7 tok/s | `splitgu_k4_v3` |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: Muse-Glimmer-1.5-30B cabe en 16 GiB (2.25 bpw) y 24 GiB (3.01 bpw); NemoChonk-95B opera con limite de 24 GiB (`cap24 <= 23.79 GiB`); DeepSeek-V4.1-Flash se ejecuta a 1.93 bpw con offloading a NVMe.
- GPU compatibles: CUDA `sm_60`, `sm_61`, `sm_70`, `sm_75..sm_120a`; en la documentacion aparecen RTX 5060 Ti (Blackwell `sm_120a`) y "G4" como referencia de hardware; Apple Silicon con Metal 3.x; GPUs Vulkan 1.3 con `VK_KHR_cooperative_matrix` y `DP4A`.
- GPU consumer: si, con RTX 5060 Ti (2 y 4 unidades en configuraciones `TP=2`/`TP=4`) y tarjetas Blackwell de 16-24 GiB.
- CPU: soporte AVX-512 VBMI2/VNNI, AVX2 y ARM64 NEON + DotProd + I8MM, con wheels `manylinux_2_28_x86_64`, `manylinux_2_28_aarch64`, `win_amd64` y `macosx_14_0_arm64`.
- Opciones de despliegue: servidores nativos `wv-serve` (APIs OpenAI/Anthropic), wheels Python con ABI v5, plugins CUDA (`wv_arch_hy41`, `wv_arch_glimmer`, `wv_arch_nemochonk`) y offloading NVMe via `.wvssd`; no se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: los valores de la tabla de benchmarks anteriores; los datos de latencia de prefill y decode por token dependen de la configuracion (G4, `cap12`, `cap24`, `TP=2`, `TP=4`).

## Comparativa con modelos similares

| Aspecto | WV Runtime v2.0.6 | vLLM | llama.cpp |
|---|---|---|---|
| Tipo | Runtime C-ABI + servidor nativo + wheels Python | Runtime Python/CUDA | Runtime C/C++ multiplataforma |
| Backends | CUDA, Metal, Vulkan, CPU | CUDA (y ROCm/TPU) | CUDA, Metal, Vulkan, CPU |
| Cuantizacion | QTIP-V2/V3, NVFP4, SWZ4/SWZ8, Q4_G32, FP8_ROW | GPTQ/AWQ/FP8 segun version | GGUF (Q2-Q8, IQ) |
| Offloading | NVMe `.wvssd` + `cuFile` GDS, RAM-KV | CPU offload, tensor parallel | mmap y offload parcial |
| Multi-GPU consumer | Documentado (`TP=2`/`TP=4` RTX 5060 Ti) | Si | Si |
| Contexto maximo | 1M (Muse-Glimmer), 256K (Qwen4) | Depende del modelo | Depende del modelo |
| Licencia | Apache-2.0 | Apache-2.0 | MIT |
| Disponibilidad | 0 descargas, 0 likes en HF | Amplia | Amplia |

No se dispone de datos suficientes para comparar rendimiento frente a vLLM o llama.cpp en las mismas condiciones de hardware y modelo.

## Limitaciones y advertencias

- No registra descargas ni likes en el momento de la consulta; el repositorio tiene 0.1 GB y version `v206-wip` (trabajo en curso), lo que implica que las APIs y plugins pueden cambiar sin garantia de estabilidad.
- No hay informacion sobre sesgos del runtime; estos dependerian de los modelos subyacentes, y el repositorio no documenta un analisis al respecto.
- El riesgo de alucinacion no depende del runtime, sino de los modelos servidos; no se documentan salvaguardas especificas.
- La documentacion esta orientada a usuarios expertos en CUDA y C-ABI: requiere compilar o cargar plugins por familia y configurar grafos CUDA condicionales 12.8+, B200 y NVMe con `cuFile`.
- El soporte de idiomas no esta declarado, por lo que no se garantiza comportamiento multilingue mas alla de lo que ofrezcan los modelos.
- Los requisitos de memoria en NVMe y host cache (limites de pin del 50% en Linux y 47% en WDDM) pueden provocar degradacion si el sistema bajo memoria; existe `--ram-budget-gb` y `--ssd-deadline-drop` como mitigaciones.
- No se detallan los tipos de cuantizacion disponibles por modelo ni el formato de pesos propio; falta informacion explicita sobre compatibilidad con binarios preexistentes.
- Licencia Apache-2.0: permisiva para uso comercial, con obligacion de mantener avisos de copyright y licencia; no se mencionan patentes adicionales.
- La paridad 0.0 ULP del offloading solo se declara para Qwen4, NemoChonk y Hy4.1-Flash; otros modelos pueden no estar cubiertos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/wv-runtime-binaries-v206-wip
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
