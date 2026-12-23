# FlopSterStudios/RadiSalt-MMAScout

## Resumen

RadiSalt-MMAScout es un repositorio unificado de packs cuantizados publicado por FlopSter Studios en Hugging Face. No contiene un unico modelo, sino un conjunto de 10 packs listos para ejecutar (11 archivos, 901,00 GiB en total) que cubren 5 familias de modelos, 3 formatos de contenedor (`.basalt`, `.rad` y `.gguf`) y 4 arquitecturas de GPU: NVIDIA Blackwell (`sm_120a`), Ampere (`sm_86`), Pascal (`sm_61`) y AMD Strix Halo (`gfx1151`). El modelo base declarado es Qwen/Qwen4-35B-A3B, un MoE de 35B parametros totales con 3B activos, y el pack GGUF que inspecciona el widget de Hugging Face corresponde a NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos).

La propuesta tecnica combina cuantizacion de expertos en NVFP4, MXFP8, MXFP4, w4nl (g64, FWHT128), INT8 y IQ2_XXS con transmision por niveles de VRAM a RAM fijada a NVMe DirectIO, cabeceras de borrador especulativo DFlash2 de 2 bits y memoria KV cuantizada (`k8v4`, `fp8`, `int8`). Esto permite ejecutar modelos MoE de decenas o cientos de miles de millones de parametros en equipos con 8-24 GB de VRAM y 32-64 GB de RAM, a costa de depender de un motor propio (RadiSalt CUDA/HIP, MMAScout Studio) y no solo de `llama.cpp`.

La relevancia actual es doble: por un lado, muestra una via practica de inferencia de MoE masivos fuera de centros de datos; por otro, el autor advierte explicitamente de que la ejecucion es agresiva para el hardware (comparable a minar criptomonedas) y exime de responsabilidad por danos. El repositorio tiene 1302 descargas y 1 like desde su creacion el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer con atencion y capas GDN; packs multi-modelo con cuantizacion hibrida y streaming por niveles |
| Parametros totales | 95.192.439.439 (metadatos del Hub, pack GGUF NemoChonk-Nano-95B-A7B); Qwen4-35B-A3B: 35B totales |
| Parametros activos | 7B en NemoChonk-Nano-95B-A7B; 3B en Qwen4-35B-A3B |
| Longitud de contexto | Hasta 1,25M tokens en el pack Qwen4-35B-A3B NVFP4-MX8; 262K en el pack NVFP4 y en el `.rad` W4NL; 131K en Inkling-2-Mini |
| Tipos de cuantizacion | NVFP4, MXFP8, MXFP4, w4nl (g64, FWHT128), INT8, Q8, FP8, BF16, UD-IQ2_XXS, IQ1_S (presets bajo demanda), KV en `k8v4`, `int8` y `fp8` |
| Idiomas soportados | No disponible (no declarados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt`, `.rad` (RAD2) y `.gguf` |
| Libreria | radisalt-mmascout |
| Tamano del repo | 1110,5 GB; contenido declarado: 901,00 GiB (10 packs, 11 archivos) |
| Fecha de creacion / actualizacion | 2026-12-20 / 2026-12-23 |

## Arquitectura y entrenamiento

Cada pack parte de un modelo base MoE preentrenado por terceros (Qwen/Qwen4-35B-A3B y Qwen3.8-Flash-Next de 48 capas, Inkling-2-Mini, Inkling-2-Mini-Unbound v3.1, DeepSeek-V4.1-Flash-1214 y NemoChonk-Nano-95B-A7B-Preview). Sobre esos pesos, el autor aplica un pipeline de cuantizacion propia: calibracion con matrices de importancia (`imatrix`), cuantizacion de expertos enrutados a 4 bits (`w4nl` con grupos de 64 y transformada Walsh-Hadamard FWHT128, o NVFP4), precision alta en el tronco de atencion y en las proyecciones GDN, routers en BF16 y "bookends" (capas frontera de la MoE) sustituidos por capas nativas MXFP8 o MXFP4 de 2 bits por peso. Los packs `.gguf` combinan una base UD-IQ2_XXS con 2 capas MXFP4 en `blk.3, 4, 36, 37`.

La innovacion diferencial no esta en el entrenamiento, del que no hay datos publicados (ni numero de tokens, ni composicion del dataset, ni si hubo RLHF o DPO), sino en el motor de inferencia: RadiSalt CUDA (`engines/cuda`) y RadiSalt HIP (`engines/hip`, Radiance) implementan streaming de expertos en tres niveles VRAM, RAM fijada y NVMe DirectIO, con cache KV cuantizada; en AMD Strix Halo, los packs `.rad` anaden una cabeza de borrador especulativo DFlash2 de 2 bits (`K=7`) o un pack de pesos BF16 completos de 104,88 GiB. El pack GGUF se ejecuta con `llama-server` de `llama.cpp` y MMAScout Studio usando `--moe-cache-fit --kv-unified`.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento en modo pensamiento en los modelos base candidatos: la model card menciona la etiqueta `thinking` cuando corresponde.
- Generacion y edicion de codigo, integrada en el repositorio como el propuesto por MMAScout Studio y los ejemplos de flujo con `llama.cpp`.
- Ejecucion de MoE de gran tamano en GPU de consumo y en equipos AMD Strix Halo mediante streaming de expertos y memoria KV cuantizada.
- Contexto extralargo: hasta 1,25M tokens en el pack Qwen4-35B-A3B NVFP4-MX8 y 262K en el resto de packs Qwen4-35B-A3B.
- Decodificacion especulativa con cabeza DFlash2 en los packs AMD `.rad`.
- Portabilidad multiplataforma: CUDA (Blackwell, Ampere, Pascal), ROCm/HIP y Vulkan en AMD, Metal en Apple Silicon y CPU.
- Compatibilidad con endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Soporte de function calling y agentes: no disponible como declaracion explicita en la informacion proporcionada, aunque se puede deducir parcialmente de la libreria `radisalt-mmascout`.

## Casos de uso

- Ejecucion local de un MoE de 35B-95B en una RTX 4090 o 5090 de 24 GB: con el pack GGUF de 29,7 GB y streaming de expertos via `--moe-cache-fit`, el modelo activa 3B-7B parametros por token, de modo que el cuello de botella es el ancho de banda de memoria y no la capacidad de VRAM.
- Estacion de trabajo AMD Ryzen AI Max+ 395 con 128 GB de memoria unificada: cargar el pack `.rad` Qwen4-35B-A3B en BF16 (104,88 GiB) permite inferencia sin cuantizacion de los pesos, algo inviable en GPU discretas de consumo, con la cabeza DFlash2 acelerando la generacion.
- Investigacion en cuantizacion: comparar, en un mismo modelo base, UD-IQ2_XXS + MXFP4, w4nl + INT8 y NVFP4, midiendo el impacto de cada esquema sobre calidad y velocidad con el mismo prompt y semilla.
- Despliegue de contexto largo para analisis de documentacion: el pack NVFP4-MX8 con 262K-1,25M tokens permite procesar repositorios completos o expedientes extensos en una sola ventana sin fragmentar el contexto.
- Servidor local de coding assistant en un nodo con 16 GB de VRAM, 64 GB de RAM y NVMe: el pack DeepSeek-V4.1-Flash-1214 en dos partes con streaming DirectIO actua como backend de un asistente de codigo para un equipo pequeno, evitando costes de API externa.
- Prototipado de agentes con memoria conversacional larga: los packs `.rad` con KV `k8v4` y 262K de contexto reducen el coste de almacenamiento de la cache, lo que abarata mantener conversaciones multi-turno con historiales extensos en un portatil o mini-PC.
- Evaluacion comparativa de motores de inferencia: el mismo GGUF corre en `llama-server`, MMAScout Studio y Metal/CPU, lo que permite medir el rendimiento de `llama.cpp` frente al motor RadiSalt HIP en el mismo conjunto de pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. Los unicos datos cuantitativos del repositorio son de tamano y de configuracion de cuantizacion, resumidos a continuacion.

| Pack | Tamano | Cuantizacion | Hardware objetivo |
|---|---:|---|---|
| Qwen4-35B-A3B NVFP4-MX8 `.basalt` | 35,19 GiB | NVFP4 + MXFP8 en 2L bookends (`0, 1, 38, 39`), KV NVFP4, 262K-1,25M ctx | Blackwell `sm_120a`, Ampere `sm_86`, Pascal `sm_61` |
| Qwen4-35B-A3B NVFP4 `.basalt` | 32,02 GiB | NVFP4 + tronco de atencion en alta precision, KV NVFP4, 262K ctx | Blackwell, Ampere, Pascal |
| Inkling-2-Mini NVFP4-MX8 `.basalt` | 18,26 GiB | NVFP4 + MXFP8, 131K ctx, KV int8 | Blackwell, Ampere, Pascal |
| Inkling-2-Mini-Unbound v3.1 NVFP4-q8 `.basalt` | 18,38 GiB | NVFP4 + Q8, 131K ctx, KV int8 | Blackwell, Ampere, Pascal |
| DeepSeek-V4.1-Flash-1214 `.basalt` x2 | 475,67 GiB | Streaming VRAM/RAM/NVMe DirectIO, KV fp8 | Blackwell 16 GB+ VRAM, 64 GB RAM, NVMe |
| Qwen3.8-Flash-Next (48L MoE) `.rad` | 111,18 GiB | RAD2 hibrido | Strix Halo `gfx1151`, 128 GB |
| Qwen4-35B-A3B BF16-DF2 `.rad` | 104,88 GiB | BF16 + borrador DFlash2 2 bits (K=7) | Strix Halo `gfx1151` |
| Qwen4-35B-A3B DF2 `.rad` | 39,58 GiB | w4nl g64 FWHT128, INT8 atencion/GDN, FP8 N-gram, routers BF16, DFlash2, KV k8v4 | Strix Halo, RDNA3/4, x86 AVX |
| Qwen4-35B-A3B W4NL-I8 `.rad` | 38,12 GiB | w4nl + INT8 + FP8 N-gram (sin borrador) | Strix Halo, RDNA3/4, x86 AVX |
| NemoChonk-Nano-95B-A7B UD-IQ2_XXS-MXFP4-2L `.gguf` | 27,70 GiB (29,7 GB) | UD-IQ2_XXS + 2L MXFP4 en `blk.3,4,36,37` | 8-24 GB VRAM + 32-64 GB RAM, Strix Halo, Metal, CPU |

## Requisitos de hardware

- Packs `.gguf` (27,70 GiB): 8-24 GB de VRAM con 32-64 GB de RAM para el streaming de expertos. Cabe en RTX 3060 12 GB, RTX 4070 Ti 16 GB, RTX 4090 24 GB, RTX 5060 Ti 16 GB y en Apple Silicon con memoria unificada de 32 GB o mas. Funciona tambien en CPU pura y via Metal o Vulkan.
- Pack Qwen4-35B-A3B NVFP4 (32,02 GiB): necesita 32 GB de VRAM como minimo para carga completa, o 16 GB con streaming; permite 262K de contexto.
- Pack Qwen4-35B-A3B NVFP4-MX8 (35,19 GiB): 35 GB de VRAM para carga completa; admite hasta 1,25M de contexto.
- Packs Inkling-2-Mini (18,26-18,38 GiB): compatibles con RTX 4090 24 GB y similares, y con 131K de contexto.
- Packs Qwen4-35B-A3B `.rad` (38,12-39,58 GiB y 104,88 GiB): requieren AMD Strix Halo `gfx1151` con 128 GB de memoria unificada (Ryzen AI Max+ 395) para los formatos mayores; los de 38-39 GiB admiten RDNA3, RDNA4 y CPU x86 con AVX.
- Pack DeepSeek-V4.1-Flash-1214 (475,67 GiB): necesita GPU Blackwell de 16 GB o mas, 64 GB de RAM y NVMe para el streaming DirectIO; el disco debe admitir 475 GiB de lectura secuencial.
- Opciones de despliegue: `llama.cpp` (`llama-server`) para los `.gguf`; MMAScout Studio con `--moe-cache-fit --kv-unified`; motores propios RadiSalt CUDA (`engines/cuda`) y RadiSalt HIP (`engines/hip`, Radiance) para `.basalt` y `.rad`; compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponible; no se han publicado cifras de tokens por segundo en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas contra otros modelos cuantizados de la misma familia (por ejemplo otros packs GGUF de Qwen4-35B-A3B) en la informacion disponible. A continuacion se compara el pack principal con el modelo base sin cuantizar y con el resto de packs del propio repositorio, que es lo unico documentado.

| Criterio | Qwen4-35B-A3B (base, sin cuantizar) | RadiSalt-MMAScout Qwen4-35B-A3B NVFP4 | RadiSalt-MMAScout NemoChonk 95B GGUF |
|---|---|---|---|
| Parametros totales / activos | 35B / 3B | 35B / 3B | 95,19B / 7B |
| Longitud de contexto | no disponible | 262K a 1,25M | no disponible |
| Formato | safetensors (presumible) | `.basalt` | `.gguf` |
| Tamano descargable | no disponible | 32,02-35,19 GiB | 27,70 GiB |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 (repositorio) |
| Motor requerido | transformers y similares | RadiSalt CUDA (propietario) | `llama.cpp` estandar |
| Datos de benchmark | no disponibles | no disponibles | no disponibles |

## Limitaciones y advertencias

- El propio autor advierte de que el software y los packs "son duros para el equipamiento" y pueden reducir la vida util del hardware de forma comparable a la mineria de criptomonedas; la licencia exime a FlopSter Studios de responsabilidad por danos. No es un despliegue adecuado para entornos de produccion criticos ni para HW sin garantia.
- Los packs `.basalt` y `.rad` requieren un motor propietario (RadiSalt CUDA / RadiSalt HIP, MMAScout Studio) publicado en `github.com/matthewhale/RadiSalt-MMAScout`; no son ejecutables con `vLLM`, `TGI` u otros servidores estandar fuera del ecosistema `llama.cpp` para el `.gguf`.
- El repositorio es un agregado de formatos y modelos distintos bajo una misma licencia Apache 2.0; el widget de Hugging Face (95B parametros, 4 bits MXFP4, 29,7 GB) solo refleja el `.gguf` y puede inducir a error sobre el contenido real (901,00 GiB y 10 packs).
- Las cuantizaciones de 2 bits (UD-IQ2_XXS, IQ1_S) y las capas bookend MXFP4 comprimen agresivamente los expertos; es esperable una perdida de calidad no cuantificada, porque el autor no publica benchmarks ni evaluaciones de perplexity.
- Riesgo de alucinacion: inherente a los modelos base; no hay datos especificos de evaluacion.
- Idiomas soportados: no declarados; no se puede confirmar cobertura multilingue mas alla de lo que soporte cada modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Los requisitos de almacenamiento son muy altos (1106,5 GB de repo completo) y el streaming NVMe DirectIO introduce latencia dependiente del disco y de los niveles de cache.
- El pack DeepSeek-V4.1-Flash-1214 va dividido en dos archivos de 268,96 y 206,71 GiB y exige cargar ambos coherentes; no hay documentacion de verificacion de integridad en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlopSterStudios/RadiSalt-MMAScout
- Codigo fuente y motores: https://github.com/matthewhale/RadiSalt-MMAScout
- Descargo de responsabilidad: https://github.com/matthewhale/RadiSalt-MMAScout/blob/main/DISCLAIMER.md
- Ecosistema alojado: https://borrowllm.com
- Servicio de GPU: https://borrowgpu.com
- Modelo base declarado: https://huggingface.co/Qwen/Qwen4-35B-A3B
