# Grawnch/wv-runtime-binaries

## Resumen

`Grawnch/wv-runtime-binaries` no es un modelo de lenguaje en sentido estricto, sino un repositorio de binarios precompilados de un runtime de inferencia multiplataforma denominado WV Universal Runtime, en su versión `v1.5.42`. Lo publica el usuario Grawnch bajo licencia Apache 2.0 y ocupa 7,0 GB. Su función es ejecutar modelos MoE de gran tamaño (entre ellos `NemoChonk-Nano-95B-A7B`, `DeepSeek-V4.1-Flash-1214`, `Qwen4-35B-A3B`, `Qwen3.8-Flash-Next 180B`, `Qwen3.8-27B`, `Hy4-Flash` e `Inkling-2-Mini`) sobre distintos backends de hardware: CUDA, Apple Metal, Vulkan y CPU.

El paquete incluye bibliotecas C-ABI para `win_amd64`, `manylinux_2_28_x86_64`, `manylinux_2_28_aarch64` y `macosx_14_0_arm64` (Apple Silicon, ABI v5), con soporte de CUDA desde `sm_60` hasta `sm_120a`, Metal 3.x, Vulkan 1.3 con `VK_KHR_cooperative_matrix` y `DP4A`, y CPU con `AVX-512 VBMI2`/`VNNI`, `AVX2` y ARM64 NEON con DotProd e I8MM. También distribuye servidores nativos sin Python (`wv-serve`) compatibles con las APIs de OpenAI y Anthropic, además de wheels de Python multiplataforma.

Su relevancia radica en que concentra optimizaciones de inferencia muy específicas para modelos MoE cuantizados a muy bajos bits (1,74 bpw y 2,25 bpw con QTIP-V2 y NVFP4), decodificación especulativa propia (`IsoWreath-Parallel`, `DFlash2`, MTP de profundidad 3), offload de KV a RAM por UVA y ejecución multi-GPU con paralelismo de pipeline y de tensor. El repositorio no contiene pesos de modelo ni una model card de un modelo concreto: es infraestructura de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Runtime de inferencia C-ABI multi-backend (CUDA, Metal, Vulkan, CPU); no es un modelo |
| Parametros totales | No disponible (el repositorio pesa 7,0 GB en binarios) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como valor único; se mencionan ventanas de 256K con Paged KV para `Qwen4-35B-A3B` y shortlist de 64K para decodificación especulativa |
| Tipos de cuantizacion | QTIP-V2, NVFP4, `1.74bpw-Weave`, `2.25bpw-Weave`, `1.93 bpw` QTIP, `SWZ4_G32`, `SWZ8_G32`, `fp8`/`q8` para KV |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica (binarios y wheels); el runtime consume safetensors y `tekken.json` de los modelos soportados |

## Arquitectura y entrenamiento

El repositorio no describe un modelo entrenado, sino un runtime de inferencia. La arquitectura interna del runtime se organiza en kernels específicos por backend: en CUDA emplea `mma.m16n8k16.bf16` con load-swizzling `SWZ8_G32` para un `lm_head+argmax` fusionado de 512 CTA y cero tráfico DRAM (612 µs), MoE QTIP-V2 con Split-K de 4 warps sobre W2 (20,3 µs), buckets en memoria compartida (2,2 µs) y `NVFP4` a 128B. En Apple Silicon y Vulkan se apoya en Metal 3.x y en `VK_KHR_cooperative_matrix` con `DP4A`; en CPU, en instrucciones vectoriales AVX-512 VBMI2/VNNI, AVX2 y NEON con DotProd e I8MM.

Las innovaciones técnicas documentadas incluyen decodificación especulativa con un drafter `IsoWreath-Parallel` de 79,0 MiB residente en L2 (MLP de dos matrices con `ReLU^2`, `pos_mask_emb` aprendido y shortlist de 64K ordenada por frecuencia de corpus Tekken v15), `DFlash2` con reducción top-16, MTP nativo de profundidad 3, offload de KV a RAM mediante `cudaHostAllocMapped` con detección automática de desbordamiento de VRAM, paralelismo de pipeline `PP=2..N` y de tensor `TP=2|4`, presupuesto de VRAM submodular (`--vram-budget-gb`) y corrección de rollback multi-GPU con 15 instantáneas GDP preasignadas. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, porque no hay un modelo entrenado en este repositorio.

## Capacidades

- Ejecución de inferencia para modelos MoE de gran escala: `Mistral 5 / NemoChonk-Nano-95B-A7B`, `DeepSeek-V4.1-Flash-1214`, `Qwen4-35B-A3B`, `Qwen3.8-Flash-Next 180B`, `Qwen3.8-27B`, `Hy4-Flash` e `Inkling-2-Mini`.
- Servidores nativos sin Python (`wv-serve`) con endpoints compatibles con OpenAI (`/v1/completions`, `/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`).
- Decodificación especulativa: `IsoWreath-Parallel`, `DFlash2` y MTP de profundidad 3, con autodescubrimiento del drafter sin flags adicionales.
- Soporte multimodal con codificadores de visión nativos en CUDA y Metal (Pixtral de 30 capas, ViT perezoso de 32 capas para DeepSeek).
- Formateo de prompts Tekken v15 con BOS inicial obligatorio, `[TOOL_RESULTS]` sin doble escapado y bloque `[MODEL_SETTINGS]` con `reasoning_effort` (`low`/`high`/`max`).
- Muestreo con `min_p=0.005` por defecto, temperatura, top-p, penalizaciones y gramática, ejecutados en GPU.
- Gestión de KV cache con Paged KV de 256K, modo `fp8`/`q8`, offload a RAM por UVA y caché de prefijos compatible con CUDA Graphs.
- Ejecución multi-GPU heterogénea con `PP=2..N` y `TP=2|4`, incluida reducción shardeada y shortlist pre-reunida de 64K para `lm_head`.
- Paralelismo y batching con `B>1`, prefill troceado (`--prefill-chunk`) y presupuesto de VRAM configurable.

## Casos de uso

- Servidor de inferencia local compatible con OpenAI: `wv-serve` expone `/v1/chat/completions` y `/v1/messages` sin capa Python, de modo que un cliente existente puede apuntar a `localhost` y consumir un MoE de 95B con A7B activos sin reescribir la integración.
- Despliegue en Apple Silicon: los binarios `macosx_14_0_arm64` con Metal 3.x permiten ejecutar los modelos soportados en un Mac con memoria unificada, usando el backend Metal y el codificador de visión nativo.
- Inferencia en GPUs de consumo con VRAM limitada: el offload de KV a RAM por UVA y `--vram-budget-gb` permiten repartir un modelo entre dos GPUs pequeñas (el propio changelog cita `5060 Ti 16GB + 12GB` con `PP=2`) y mantener contexto largo con `--b-max 1`.
- Aceleración de la generación en producción: el drafter `IsoWreath-Parallel` eleva el throughput de 227,7 tok/s en decodificación cruda a 281,4–286,4 tok/s con especulación, lo que reduce el coste por token en servicios de chat de alta concurrencia.
- Agentes con tool calling: el runtime respeta las plantillas Tekken v15 con `[TOOL_RESULTS]` sin doble escapado y `reasoning_effort`, lo que evita derivas en el primer token y hace viable un bucle de agente multi-paso con herramientas.
- Procesamiento de documentos con visión: los codificadores ViT nativos (Pixtral de 30 capas, ViT perezoso de 32 capas) permiten extracción de información de imágenes y páginas escaneadas dentro del mismo servidor de inferencia.
- Evaluación de modelos cuantizados a muy bajo bit: el soporte de `1.74bpw-Weave`, `2.25bpw-Weave` y QTIP a `1.93 bpw` permite comparar calidad frente a throughput en un mismo runtime, con paridad bit-exacta verificada en 5 de 5 ejecuciones de 256 tokens.
- Despliegue en CPU sin GPU: el backend CPU con AVX-512 VBMI2/VNNI, AVX2 y NEON con DotProd e I8MM ofrece una vía de ejecución para entornos sin acelerador, aunque el changelog no publica cifras de rendimiento para este backend.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son de throughput y latencia del runtime, no de benchmarks de calidad de modelo (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor | Contexto |
|---|---|---|
| Throughput `IsoWreath-Parallel` en `1.74bpw-Weave` | 281,4 tok/s (`T=0.0`), 286,4 tok/s (`T=1.0`) | Blackwell, `b_draft=4`, 5/5 paridad bit-exacta a 256 tokens |
| Throughput `IsoWreath-Parallel` en `2.25bpw-Weave` | 248,1 / 237,6 tok/s | Zero-shot |
| Throughput `DFlash2` de serie (764 MiB) | 234–246 tok/s | `draft=0.96 ms` |
| Throughput MTP nativo de profundidad 3 | 258,8 / 245,5 tok/s | Comparativa interna |
| Throughput por fase (`1.74bpw-Weave`) | `think` 349–369 tok/s; `tool` 379–533 tok/s | `draft=0.62–0.64 ms` |
| Decodificación cruda CUDA (`NemoChonk`) | 227,7 tok/s | RTX PRO 6000 Blackwell |
| Decodificación con MTP de profundidad 3 | 285,8 tok/s | RTX PRO 6000 Blackwell |
| `p-SAM` literal / Baker | 628,7 / 498,8 tok/s | RTX PRO 6000 Blackwell |
| Kernel `lm_head+argmax` fusionado | 612 µs (9,6× de mejora) | 512 CTA, `SWZ8_G32`, cero DRAM |
| Kernel MoE Split-K W2 | 20,3 µs | 4 warps, QTIP-V2 |
| Buckets en memoria compartida | 2,2 µs (15× de mejora) | CUDA |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra cerrada. El repositorio menciona explícitamente configuraciones de `5060 Ti 16GB + 12GB` en `PP=2` y un presupuesto configurable con `--vram-budget-gb`, además de offload de KV a RAM por UVA para cuando el contexto excede la VRAM.
- GPUs recomendadas: RTX PRO 6000 Blackwell (cifras de referencia del changelog); CUDA soportada desde `sm_60` hasta `sm_120a`, lo que cubre Pascal, Volta, Turing, Ampere, Ada y Blackwell.
- GPU de consumo: sí, con cuantizaciones de 1,74 bpw y 2,25 bpw y reparto multi-GPU; el changelog cita dos tarjetas de 16 GB y 12 GB.
- Apple Silicon: sí, mediante `macosx_14_0_arm64` con Metal 3.x.
- Vulkan: sí, con Vulkan 1.3, `VK_KHR_cooperative_matrix` y `DP4A`.
- CPU: sí, con AVX-512 VBMI2/VNNI, AVX2 o ARM64 NEON con DotProd e I8MM.
- Opciones de despliegue: `wv-serve` nativo (sin Python) con APIs OpenAI y Anthropic, y wheels de Python multiplataforma. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver la tabla de benchmarks; el drafter `IsoWreath-Parallel` consume 79,0 MiB activos residentes en L2 y el `DFlash2` de serie ocupa 764 MiB.

## Comparativa con modelos similares

No aplica en sentido estricto: el repositorio no contiene un modelo, sino un runtime. La comparación pertinente es frente a otros motores de inferencia, y la información disponible solo permite contrastar con las alternativas internas que el propio changelog cita.

| Alternativa | Tipo | Throughput citado | Notas |
|---|---|---|---|
| `IsoWreath-Parallel` (este runtime) | Drafter especulativo, 79,0 MiB en L2 | 281,4–286,4 tok/s | Autodescubierto, sin flags extra, paridad bit-exacta 5/5 |
| `DFlash2` de serie | Drafter especulativo, 764 MiB | 234–246 tok/s | `draft=0.96 ms` |
| MTP nativo de profundidad 3 | Módulo de predicción multi-token | 258,8 / 245,5 tok/s | Integrado en el modelo |
| vLLM, llama.cpp, Ollama, TGI | Motores de inferencia externos | No disponible | No se documenta soporte ni comparativa |

## Limitaciones y advertencias

- El repositorio no es un modelo: no contiene pesos, no tiene pipeline declarado y no declara idiomas soportados. No debe citarse como modelo en evaluaciones de calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creación y actualización son de 2026; la madurez y el soporte de la comunidad no están acreditados.
- La model card está dominada por notas de versión muy densas y específicas de un hardware concreto (Blackwell, RTX PRO 6000); muchas cifras de rendimiento no son extrapolables a otras GPUs.
- Las cifras de throughput corresponden a configuraciones concretas (`b_draft=4`, `1.74bpw-Weave`, `T=0.0`/`T=1.0`) y no incluyen latencia de prefill ni comportamiento bajo concurrencia real.
- El changelog documenta correcciones de errores graves recientes (HTTP 500 por corrupción de rollback GDP en ráfagas `p-SAM` con `k_draft > 11`, deriva en el primer token por BOS ausente), lo que indica que versiones anteriores del runtime tenían fallos en producción.
- La licencia Apache 2.0 cubre los binarios del runtime, pero no los modelos que ejecuta: cada modelo soportado tiene su propia licencia que debe verificarse por separado antes de uso comercial.
- No se publican resultados de benchmarks de calidad ni evaluaciones de sesgo o alucinación del runtime, porque esos atributos dependen del modelo cargado.
- El soporte de cuantizaciones a 1,74 bpw y 1,93 bpw implica pérdidas de precisión no cuantificadas en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Grawnch/wv-runtime-binaries
- Drafter `IsoWreath-Parallel` citado en la model card: https://huggingface.co/Grawnch/NemoChonk-Nano-95B-A7B-IsoWreath-Parallel
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
