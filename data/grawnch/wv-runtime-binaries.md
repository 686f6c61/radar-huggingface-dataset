# Grawnch/wv-runtime-binaries

## Resumen

`Grawnch/wv-runtime-binaries` no es un modelo de pesos en sentido estricto, sino un conjunto de binarios de runtime precompilados (librerías C-ABI, servidores nativos `wv-serve` y wheels de Python) para ejecutar una familia heterogénea de modelos MoE de gran tamaño sobre múltiples backends de hardware: CUDA, Apple Metal, Vulkan y CPU. El repositorio lo publica el usuario Grawnch bajo licencia Apache 2.0 y ocupa 27,0 GB, coherente con un paquete que agrega kernels y bibliotecas para varias arquitecturas.

La versión documentada en la model card es `v2.0.1` e incluye soporte explícito para modelos como `Mistral 5 / NemoChonk-Nano-95B-A7B` (formato `WV-v8.0`), `DeepSeek-V4.1-Flash-1214` (`WV-v7.0`, 1,93 bpw QTIP), `Qwen4-35B-A3B`, `Hy4.1-flash` (`WV-v8.1`, 220B), `Qwen3.8-Flash-Next 180B`, `Qwen3.8-27B`, `Hy4-Flash` e `Inkling-2-Mini`. Su relevancia radica en que implementa técnicas de inferencia avanzadas —decodificación especulativa en árbol, offload jerárquico a RAM/NVMe, cuantización QTIP y NVFP4, prefetch de router— en un runtime único y portable.

No se trata, por tanto, de un modelo evaluable con benchmarks de calidad lingüística: la ficha describe el runtime y las capacidades de inferencia que habilita, indicando explícitamente como no disponibles los datos que la información proporcionada no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia multi-backend (C-ABI, Rust/PyO3 y kernels C++/CUDA) para modelos MoE e híbridos; no es un modelo con arquitectura propia |
| Parametros totales | No disponible (el repositorio no contiene un modelo único; los modelos soportados van de 27B a 1214B según la model card) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como dato del runtime; la model card menciona `256K Paged KV` para `Qwen4-35B-A3B` |
| Tipos de cuantizacion | QTIP (v2/v3), NVFP4, FP8 (`FP8_ROW`), `Q4_G32`, `SWZ8_G32`, BF16; tasas citadas como `1.93 bpw` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Librerías C-ABI precompiladas, servidores nativos `wv-serve` (API compatible OpenAI/Anthropic) y wheels de Python; no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete se organiza en torno a un núcleo modular `v2.0` (`wv_core` con subsistemas `wv_core_gemm`, `wv_core_moe`, `wv_core_offload` y `wv_core_spec`, con `WV_CORE_PLUGIN_ABI_VERSION = 200`) y un shell en Rust (`core_loader`, `core_topology`, `core_spec`, `core_metrics`), más plugins por familia de modelo: `wv_arch_nemochonk` y `wv_arch_hy41`. Los binarios cubren `win_amd64`, `manylinux_2_28_x86_64`, `manylinux_2_28_aarch64` y `macosx_14_0_arm64` (Apple Silicon), con ABI v5, y objetivos de cómputo CUDA `sm_60`/`sm_61`/`sm_70`/`sm_75..sm_120a`, Metal 3.x, Vulkan 1.3 (`VK_KHR_cooperative_matrix` + `DP4A`) y CPU con `AVX-512 VBMI2/VNNI`, `AVX2` y ARM64 `NEON+DotProd+I8MM`.

No hay información sobre entrenamiento porque no se trata de un modelo entrenado. Las innovaciones descritas son de inferencia: prefill en dos pasadas con Tensor Cores `TC64`/`TC128` y mapas `expert_slot_i32` por bloque; caché SLRU dinámica en GPU peer (`cuda:1..P`) para expertos derramados a RAM; decodificación especulativa `IsoWreath-Parallel v2` con árbol `LiteTree` de 6 a 8 nodos y *prediction carry* (`carry_top_k=8`); prefetch de router `Mode-1.5` con MLP `ReLU²`, bigramas hasheados y LUT entre capas `L -> L+1, L+2`; kernels QTIP antisimétricos con `vpshufb` en AVX2 (`2,91×–3,88×`) y `SplitMix64` precalculado (`5,91×`); y telemetría Prometheus (`wv_peer_slru_*`, `wv_cold_fisher_dropped_total`) con SDK PyO3 `WvRustEngine`.

## Capacidades

- Ejecución de modelos MoE de gran escala con cuantización de muy baja precisión (QTIP hasta `1.93 bpw`, NVFP4, FP8, `Q4_G32`).
- Servidores nativos sin Python `wv-serve` con API compatible con OpenAI y Anthropic.
- Offload jerárquico de expertos: VRAM, RAM de host vía UVA/mmap, SLRU en GPU peer y NVMe (`NVMe Engram` en `DeepSeek-V4.1-Flash-1214`).
- Decodificación especulativa con verificación en árbol (`LiteTree` de 6 a 8 nodos, `b_draft = 4` en modo `IsoWreath-Parallel`).
- Soporte de visión mediante codificadores ViT (`SigLIP2` 3D MRoPE, ViT perezoso de 32 capas, codificador de visión nativo en CUDA y Metal para `Qwen4-35B-A3B`).
- Atención híbrida: en `Hy4.1-flash`, 12 capas DSA más 30 capas SWA-512 con Gated-MLA, `compressed_indexer` e `iHC` de 4 flujos en FP32 con `sandwich_norm`.
- Enrutado MoE con `LatentMoE` de 1536 expertos en `Hy4.1-flash` y `DFly2.1`/`IsoWreath-Parallel v2` con fijado en L2.
- Paralelismo por pipeline (`PP=2`) y multidispositivo (`--peer-devices auto` Peer-SLRU).
- Telemetría y métricas en `/health` y Prometheus, con decodificación medida por EWMA ponderada por tokens.
- No se documentan capacidades de tool calling, agentes ni multilingüismo específicas del runtime; dependen del modelo servido, no del paquete de binarios.

## Casos de uso

- Despliegue local de modelos MoE de 95B a 220B en una única GPU consumer de 24 GiB: el runtime combina offload SLRU sin pérdida y prefill con Tensor Cores `TC64` para mantener el modelo en VRAM parcial más RAM de host, con mejoras citadas de `6×–10×` en prefill frente a la versión anterior.
- Servidor compatible con OpenAI/Anthropic en producción sin capa Python: `wv-serve` expone la API directamente desde binarios C-ABI, lo que reduce latencia de arranque y dependencias en contenedores.
- Inferencia multi-GPU con expertos calientes promovidos dinámicamente: los modelos que no caben en la VRAM agregada derraman expertos a RAM y el runtime los recalienta en la GPU peer mediante `peer_slru_packed`, útil en nodos con varias GPUs de gama media.
- Ejecución en Apple Silicon: los objetivos Metal 3.x y `macosx_14_0_arm64` permiten servir modelos cuantizados en equipos con memoria unificada, sin depender de CUDA.
- Ejecución en entornos x86 con AVX2 o AVX-512 sin GPU: los kernels QTIP antisimétricos y `SplitMix64` precalculado ofrecen aceleraciones de `2,91×–3,88×` y `5,91×` respectivamente sobre CPU Zen 3.
- Integración en servicios con requisitos de observabilidad: las métricas Prometheus (`wv_peer_slru_*`, contadores de aciertos SLRU, `wv_cold_fisher_dropped_total`) permiten ajustar umbrales de offload y detectar cuellos de botella PCIe.
- Prototipado de modelos híbridos con atención DSA/SWA: el plugin `wv_arch_hy41` sirve configuraciones híbridas de 42 capas con `LatentMoE` de 1536 expertos y `Q4_G32`/`FP8_ROW` para tablas Engram sin copia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo en la información disponible. La model card únicamente reporta ganancias de rendimiento internas del runtime frente a versiones anteriores, sin métricas de tareas estándar:

| Métrica reportada | Valor citado | Contexto |
|---|---|---|
| Prefill `TC64` split-tier | `2,4×–3,6×` | G4 (GPU de datacenter) |
| Prefill `TC64` split-tier | `6×–10×` | GPU consumer de 24 GiB |
| Kernel QTIP `vpshufb` AVX2 | `2,91×–3,88×` | Zen 3, `0.0-ULP` en las 12 tasas QTIP |
| `SplitMix64` precalculado | `5,91×` | Zen 3 |
| `lm_head` `SWZ8_G32` | `5×–8×` menos tráfico DRAM en verify | Verificación especulativa |
| Recall de miss en expertos offloaded | `>51%` combinado `L+1/L+2` | Prefetch de router, `0.0000` KLD |

## Requisitos de hardware

- VRAM: no disponible como requisito único; el runtime está diseñado para operar con modelos que no caben en VRAM, derramando expertos a RAM de host y a GPU peer. La model card menciona explícitamente un objetivo de GPU consumer de 24 GiB.
- GPU compatibles: CUDA desde `sm_60` hasta `sm_120a` (incluye Pascal, Volta, Turing, Ampere, Ada y Blackwell), Apple Silicon con Metal 3.x y cualquier GPU con Vulkan 1.3 y `VK_KHR_cooperative_matrix` + `DP4A`.
- GPU de datacenter citadas: la model card menciona "G4" como referencia de prefill; no se detallan modelos concretos como A100 o H100.
- Consumer GPU: sí, con 24 GiB; se describe un modo dual-GPU consumer con `PP=2` y auto-topología en WDDM cuando `p2p=0`.
- CPU: x86 con `AVX-512 VBMI2/VNNI` o `AVX2`; ARM64 con `NEON+DotProd+I8MM`.
- Opciones de despliegue: `wv-serve` (servidor nativo OpenAI/Anthropic), wheels de Python con SDK PyO3 `WvRustEngine`, y plugins por arquitectura (`wv_arch_nemochonk`, `wv_arch_hy41`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; solo se citan factores de mejora relativos y la métrica `wv_decode_tok_per_s` basada en EWMA ponderada por tokens.
- Memoria de host: se mencionan `2.5 GiB` de boost SLRU sin pérdida en consumer de 24 GiB y `224 KiB` de LUT de prefetch entre capas.

## Comparativa con modelos similares

| Runtime / solución | Backends | Cuantización de baja precisión | Offload jerárquico | Decodificación especulativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Grawnch/wv-runtime-binaries` v2.0.1 | CUDA, Metal, Vulkan, CPU | QTIP v2/v3, NVFP4, FP8, `Q4_G32` | VRAM + RAM + peer GPU + NVMe | Árbol `LiteTree` 6-8 nodos | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| vLLM | CUDA, ROCm | FP8, AWQ, GPTQ | Limitado | Sí (speculative decoding) | Apache 2.0 | Amplia adopción |
| llama.cpp | CUDA, Metal, Vulkan, CPU | GGUF K-quants | Parcial (mmap) | Parcial | MIT | Amplia adopción |
| TensorRT-LLM | CUDA | FP8, INT4/INT8 | Limitado | Sí | Apache 2.0 | NVIDIA |

Los datos de vLLM, llama.cpp y TensorRT-LLM se incluyen como referencia de categoría; la información proporcionada no contiene comparativas directas del autor con estas soluciones.

## Limitaciones y advertencias

- El repositorio no incluye pesos de modelo: es un paquete de binarios de 27,0 GB que requiere descargar por separado los modelos soportados en sus formatos específicos (`WV-v6.6`, `WV-v7.0`, `WV-v8.0`, `WV-v8.1`).
- La model card está redactada en un registro muy técnico y autorreferencial, con nombres de características propietarias (`IsoWreath-Parallel`, `Engram`, `DSpark`, `DFly2.1`) que no cuentan con documentación externa verificable en la información disponible.
- No hay resultados de benchmarks de calidad publicados, por lo que no es posible evaluar la fidelidad de la inferencia más allá de las afirmaciones de paridad bit a bit (`0.0-ULP`) y `0.0000` KLD del autor.
- El repositorio registra 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad en el momento de la consulta.
- No se especifican idiomas soportados ni restricciones de uso comercial más allá de la licencia Apache 2.0 del propio runtime; las licencias de los modelos servidos son independientes y deben verificarse caso por caso.
- La compatibilidad se limita a la lista enumerada de arquitecturas; modelos fuera de esa lista no están soportados por los plugins `wv_arch_nemochonk` y `wv_arch_hy41`.
- El offload a RAM y a GPU peer introduce dependencia de ancho de banda PCIe y de la topología del sistema; los modos WDDM con `p2p=0` requieren configuración automática específica (`PP=2`, relay en el núcleo físico 1 en hosts de hasta 8 núcleos).
- La reproducción exacta de los modos especulativos depende de flags como `--cold-fisher-drop`, `--turbo-offload`, `--kv-offload ram` y `--b-max 64`, cuya interacción no está documentada en detalle.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/wv-runtime-binaries
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
