# Grawnch/wv-runtime-binaries

## Resumen

WV Universal Runtime Binaries (`v1.6.6`) es un repositorio de binarios precompilados de un runtime de inferencia multi-backend denominado WV, distribuido por el usuario Grawnch bajo licencia Apache 2.0. No se trata de un modelo de lenguaje en el sentido estricto: es un conjunto de librerías C-ABI y servidores nativos (`wv-serve`) que ejecutan checkpoints de terceros (Mistral 5, DeepSeek-V4.1-Flash, Qwen4-35B-A3B, Qwen3.8, Hy4-Flash, Inkling-2-Mini) mediante formatos propietarios de cuantización (WV-v8.0 con QTIP-V2, NVFP4; WV-v7.0 con QTIP a 1,93 bpw; WV-v6.6).

El proyecto aborda la inferencia de modelos MoE de gran tamano en hardware heterogéneo, incluyendo GPUs de consumo con VRAM ajustada, Apple Silicon, Vulkan y CPU con extensiones AVX-512/AVX2 y ARM64 NEON+I8MM. Su relevancia reside en que propone decodificación especulativa con árbol (`IsoWreath-Parallel`), caché SLRU en VRAM de GPUs peer y offload en tres niveles (VRAM → VRAM peer → RAM), lo que permite ejecutar checkpoints de decenas o cientos de miles de millones de parámetros en configuraciones multi-GPU de gama media.

El repositorio ocupa 20,8 GB, no registra descargas ni likes en el momento de la consulta, y no publica la longitud de contexto, el número de parámetros ni los idiomas soportados de forma directa, ya que esos datos dependen de cada checkpoint que el runtime ejecuta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia multi-backend (C-ABI) para modelos MoE; no es un modelo propio |
| Parametros totales | No disponible (depende del checkpoint: p. ej. Qwen4-35B-A3B, Qwen3.8-Flash-Next 180B, NemoChonk-Nano-95B-A7B) |
| Parametros activos | No disponible (MoE segun checkpoint; 7B activos en el caso A7B) |
| Longitud de contexto | No disponible (el runtime documenta Paged KV de 256K para Qwen4-35B-A3B) |
| Tipos de cuantizacion | QTIP-V2, QTIP-V3, QTIP a 1,93 bpw, 1,74 bpw, 2,25 bpw, 3,01 bpw, NVFP4, FP8, SWZ8/SWZ4, BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Binarios nativos C-ABI y wheels de Python por plataforma; gestiona pesos en formatos propios (QTIP, NVFP4, FP8, BF16) |

## Arquitectura y entrenamiento

El artefacto distribuido no es un modelo entrenado sino un runtime compilado para cinco familias de backends: CUDA (`sm_60`, `sm_61`, `sm_70`, `sm_75` a `sm_120a`), Apple Metal 3.x, Vulkan 1.3 con `VK_KHR_cooperative_matrix` y `DP4A`, CPU x86 con `AVX-512 VBMI2/VNNI` y `AVX2`, y ARM64 con `NEON+DotProd+I8MM`. Los paquetes cubren `win_amd64`, `manylinux_2_28_x86_64`, `manylinux_2_28_aarch64` y `macosx_14_0_arm64` (Apple Silicon), con ABI v5, y se acompañan de wheels de Python multiplataforma y de servidores nativos `wv-serve` compatibles con las APIs de OpenAI y Anthropic.

Las innovaciones técnicas descritas en la model card se centran en el rendimiento de kernels y en la gestión de memoria de modelos MoE. Destacan: kernels QTIP con acumulación antisimétrica `G[255-k] == -G[k]` y `vpshufb` para evitar gathers microcodificados (`vpgatherdd`), LUTs `s_G` de 8 KiB sin conflictos de bancos, `lm_head` con coalescing de 128 bytes y `SWZ8_G32` (5× a 8× menos tráfico DRAM en verificación), prefetch de router (`Mode-1.5` con MLP `ReLU²` y LUT entre capas `L -> L+1, L+2`), decodificación especulativa en árbol `IsoWreath-Parallel v2` (`LiteTree` de 6 a 8 nodos, `carry_top_k=8`), caché dinámica SLRU en GPUs peer (`cuda:1..P`), cascada de tres niveles VRAM → VRAM peer → RAM dual-pipe, y modo peer asimétrico entre GPUs de distinta generación (por ejemplo `RTX 5060 Ti 16 GB` `sm_120` junto a `RTX 3060 12 GB` `sm_86`, con relé Dual-Graph seguro para WDDM). También se documenta un muestreo `p-SAM` de burst de alta confianza (`WV_Q4_SAMPLED_SAM_BURST_MAX`, valor por defecto 14) y telemetría en `/health` y `/metrics` (Prometheus).

No se aportan datos sobre el entrenamiento de los checkpoints soportados, como número de tokens, composición del dataset o uso de RLHF/DPO, porque el runtime es independiente de esos entrenamientos.

## Capacidades

- Ejecución de modelos MoE con cuantización de precisión mixta (QTIP-V2/V3, NVFP4, FP8) sobre CUDA, Metal, Vulkan y CPU.
- Decodificación especulativa en árbol (`IsoWreath-Parallel v2`) con verificación topológica automática y `Prediction Carry`.
- Servidores nativos sin dependencia de Python (`wv-serve`) con interfaces compatibles con OpenAI y Anthropic.
- Soporte de múltiples GPUs en modo peer asimétrico, incluyendo generación mixta (por ejemplo `sm_120` junto a `sm_86`) con relé seguro para WDDM.
- Gestión de KV cache paginada (Paged KV de 256K en Qwen4-35B-A3B) y Elastic Cell-Paged FP8 KV.
- Telemetría expuesta en `/health` y `/metrics` con contadores Prometheus (`wv_peer_*`, `wv_peer_slru_*`, `wv_cold_fisher_dropped_total`).
- Soporte de visión en checkpoints concretos, con encoders de visión nativos en CUDA y Metal (Qwen4-35B-A3B) y ViT perezoso de 32 capas (DeepSeek-V4.1-Flash-1214).
- Modos de optimización opcionales: `--turbo-offload`, `--ple-mmap` (zero-copy), `--cold-fisher-drop <tau>`.
- No se describe soporte de tool calling, agentes multi-paso ni otras capacidades en la información disponible.

## Casos de uso

- Despliegue de servidores compatibles con OpenAI y Anthropic sin Python: `wv-serve` ofrece endpoints compatibles con ambas APIs, lo que permite sustituir un servidor Python por un binario nativo y reducir dependencias en entornos de producción.
- Inferencia multi-GPU de gama media: el modo peer asimétrico permite combinar GPUs de distintas generaciones (por ejemplo `RTX 5060 Ti 16 GB` y `RTX 3060 12 GB`) para ejecutar un MoE de 35B con 7B activos sin depender de NVLink ni de P2P, ya que el relé Dual-Graph es seguro para WDDM.
- Ajuste de un checkpoint de gran tamano en VRAM agregada: con 1,74 bpw el checkpoint indicado cabe en `16 + 12 GB` de VRAM sin spill a RAM; con 2,25 o 3,01 bpw solo la cola se derrama a CPU RAM mediante Dual-Pipe + SLRU, lo que permite elegir el equilibrio precisión/velocidad.
- Despliegue en Apple Silicon y portátiles ARM: los wheels `macosx_14_0_arm64` y los backends Metal 3.x y NEON+DotProd+I8MM permiten ejecutar checkpoints en equipos sin GPU NVIDIA.
- Despliegue en infraestructura Vulkan o CPU: los backends Vulkan 1.3 (`VK_KHR_cooperative_matrix` + `DP4A`) y CPU con AVX-512/AVX2 ofrecen alternativas en hosts sin CUDA.
- Prompt largo con KV cache paginada: la Paged KV de 256K en Qwen4-35B-A3B permite procesar entradas largas sin recompilar el modelo, útil para análisis de documentos extensos.
- Telemetría operativa: los contadores Prometheus en `/metrics` (`wv_peer_*`, `wv_peer_slru_*`, `wv_cold_fisher_dropped_total`) permiten monitorizar la ocupación de la caché SLRU peer y la tasa de aciertos de expertos offloaded.
- Evaluación de decodificación especulativa: `IsoWreath-Parallel v2` con `LiteTree` de 6 a 8 nodos y `carry_top_k=8` es adecuado para bancos de pruebas de aceptación especulativa y comparativas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependiente del checkpoint y de la tasa de cuantización. Ejemplo documentado: con 1,74 bpw, el checkpoint indicado cabe en 16 + 12 GB de VRAM sin spill a RAM; con 2,25 y 3,01 bpw, la cola restante se derrama a CPU RAM mediante Dual-Pipe.
- GPUs recomendadas: arquitecturas CUDA `sm_60`, `sm_61`, `sm_70`, `sm_75` a `sm_120a` (incluye `sm_75` T4 y `sm_120` RTX 5060 Ti); Apple Metal 3.x en Apple Silicon; Vulkan 1.3 con `VK_KHR_cooperative_matrix` + `DP4A`.
- Cabe en GPU de consumo: sí, para checkpoints cuantizados (ejemplo explícito con `RTX 5060 Ti 16 GB` + `RTX 3060 12 GB`).
- Opciones de despliegue: `wv-serve` (servidor nativo, APIs OpenAI/Anthropic), wheels de Python multiplataforma, backends CUDA, Metal, Vulkan y CPU. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica. Se documentan mejoras relativas (por ejemplo `2,91×–3,88×` en QTIP-V3 con `vpshufb`, `5,91×` en `SplitMix64`, `5×–8×` menos tráfico DRAM en `lm_head`, retorno `10×` menor en reducción de K remota), sin cifras absolutas.

## Comparativa con modelos similares

| Runtime / herramienta | Licencia | Backends | Cuantización | Multi-GPU peer | Servidor API | Observaciones |
|---|---|---|---|---|---|---|
| WV Universal Runtime (`v1.6.6`) | Apache 2.0 | CUDA, Metal, Vulkan, CPU, ARM64 | QTIP-V2/V3, NVFP4, FP8, SWZ8 | sí (peer asimétrico, WDDM-safe) | `wv-serve` (OpenAI/Anthropic) | Cache SLRU peer y cascada de 3 niveles |
| llama.cpp | MIT | CUDA, Metal, Vulkan, CPU | GGUF (Q4_0, Q4_K, Q8_0, etc.) | limitado | sí (llama-server) | Ecosistema GGUF maduro |
| vLLM | Apache 2.0 | CUDA (principalmente) | FP16/BF16, FP8, AWQ/GPTQ | sí (tensor/pipeline parallel) | sí (compatible OpenAI) | Optimizado para serving en datacenter |
| Ollama | MIT | CUDA, Metal, CPU | GGUF | limitado | sí | Envoltorio sobre llama.cpp |

Los datos de `llama.cpp`, `vLLM` y `Ollama` son de conocimiento general; la comparativa de WV se basa en lo descrito en su model card. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Es un runtime, no un modelo: las capacidades finales (contexto, idiomas, visión, calidad) dependen del checkpoint cargado y de su tarjeta de modelo.
- No se publican datos de evaluación, benchmarks ni comparativas de calidad frente a otros runtimes; solo mejoras relativas de kernels.
- La licencia Apache 2.0 del runtime no implica que los checkpoints ejecutables tengan esa licencia; debe verificarse la licencia de cada modelo cargado.
- El repositorio tiene 20,8 GB y registra 0 descargas y 0 likes; no hay evidencia pública de uso en producción ni comunidad activa.
- El soporte multi-GPU peer depende de la combinación de arquitecturas CUDA y del driver WDDM; el propio autor menciona relés Dual-Graph para evitar riesgos de TDR, lo que indica sensibilidad del sistema.
- No se documentan límites de contexto, idiomas soportados ni sesgos del modelo subyacente.
- Riesgo de alucinación: aplicable al modelo subyacente, no evaluado en la documentación disponible.
- La documentación usa nombres de modelos y formatos propios (WV-v8.0, WTIP, NemoChonk) que no corresponden a nomenclatura estándar; conviene verificarlos contra las fuentes oficiales antes de integrar en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/wv-runtime-binaries
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
