# Input-title/Anima_Turbo_V1.1_ACDM

## Resumen

Anima Turbo V1.1 (ACDM) es un checkpoint de difusion de imagenes (DiT, Diffusion Transformer) publicado por el usuario `Input-title` en Hugging Face bajo el identificador `Input-title/Anima_Turbo_V1.1_ACDM`. El modelo se presenta como un DiT de generacion texto-a-imagen orientado a inferencia rapida ("Turbo"), pensado para ejecutarse en GPUs de consumo con VRAM limitada. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el peso principal referenciado en la model card es `anima_turboV11.safetensors` con un tamano de 3,90 GB.

La model card no describe el modelo en si, sino el sistema de inferencia que lo acompana: ACDM V3 (Async Compressed DiT Memory), un proyecto de investigacion experimental que implementa descomposicion INT8 por bloques de 32 y offloading asincrono RAM-VRAM mediante kernels CUDA auto-compilados (NVRTC) para GPUs NVIDIA Ampere (sm_80/sm_86) y Ada Lovelace (sm_89). El sistema funciona tanto con checkpoints `.safetensors` estandar como con GGUF nativos cuantizados (`Q4_0`, `Q5_0`, `Q8_0`, `Q4_K`, `Q5_K`, `Q6_K`), y se integra en ComfyUI mediante un nodo personalizado (`Load High-Accuracy DiT (ACDM Offload)`).

La relevancia actual del proyecto radica en que permite ejecutar DiTs de varios gigabytes (por ejemplo, `Krea-2-Turbo Q5_K_M` de 8,26 GB) en GPUs con solo 6 GB de VRAM, reduciendo el pico de memoria hasta un 54,2 % y acelerando la generacion entre 1,11x y 2,09x frente a las rutas estandar de ComfyUI, con una fidelidad de imagen medida en similitud coseno de 96,63-99,44 % respecto a la referencia. No se dispone de informacion sobre el autor, la licencia, los idiomas ni la arquitectura interna del checkpoint Anima Turbo V1.1 en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con 24 bloques segun la model card; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de generacion de imagen, no de texto) |
| Tipos de cuantizacion | safetensors BF16/FP16 sin comprimir; INT8 por bloques de 32 (ACDM); GGUF nativo `Q4_0`, `Q5_0`, `Q8_0`, `Q4_K`, `Q5_K`, `Q6_K` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.safetensors` (3,90 GB) y `.gguf` (via `krea2_turbo-Q5_K_M.gguf`, 8,26 GB, como ejemplo de checkpoint compatible) |
| Tamano del repositorio | 0,0 GB (repo vacio o sin pesos subidos en el momento de la consulta) |
| Text encoder compatible | `qwen_3_06b_base.safetensors` y `qwen3vl_4b_fp8_scaled.safetensors` |
| VAE compatible | `qwen_image_vae.safetensors` |
| Pasos de muestreo | 8 pasos Turbo (CFG 1,0-4,0), sampler `er_sde` / `simple` |
| Precisión de anclas compartidas | BF16/FP16 sin perdida (264,0 MB en Anima) |
| Residuos INT8 | rango [-127, 127], 1.542,8 MB fijados en RAM del sistema |

## Arquitectura y entrenamiento

La informacion disponible no describe el proceso de entrenamiento del checkpoint Anima Turbo V1.1: no se indican numero de tokens, composicion del dataset, tecnicas de RLHF/DPO ni detalles del preentrenamiento. La model card se centra exclusivamente en el sistema de inferencia ACDM V3. Por los datos tecnicos se deduce que se trata de un DiT de 24 bloques con proyecciones lineales (QKV fusionada, MLP up, core linear) cuyas dimensiones internas aparecen en los micro-benchmarks de kernels: `[4096, 2048, 2048]`, `[4096, 2048, 6144]` y `[4096, 2048, 8192]`, lo que sugiere un modelo con dimension oculta de 2048 y proyecciones QKV de 6144 y MLP de 8192.

La innovacion tecnica destacable no esta en el modelo sino en el runtime ACDM V3. El sistema detecta fases de profundidad del transformer mediante similitud coseno consecutiva y separa los pesos en dos componentes: anclas de fase compartidas (X*) que permanecen fijas en VRAM en BF16/FP16 sin perdida, y residuos INT8 por bloques de 32 que viven en RAM del sistema fijada con `cudaHostAlloc`. Esto reduce a la mitad el trafico PCIe con un error relativo medio por capa del 0,636 %, muy inferior al 9,57 % de los prototipos INT4 anteriores. Para GGUF, el sistema transmite los bloques GGML empaquetados por PCIe (aproximadamente 3x mas pequenos que BF16) a un anillo de staging en VRAM de 2 ranuras, ejecuta dequantizacion CUDA via NVRTC en un scratchpad compartido de hasta 256 MB y realiza la GEMM con cuBLAS nativo. La carga de esqueletos `meta` de PyTorch evita picos de RAM del host al instanciar los state dicts.

## Capacidades

- Generacion de imagenes texto-a-imagen en resolucion 768x768 con 8 pasos de muestreo Turbo (sampler `er_sde` / `simple`).
- Generacion fotorrealista y estilo anime, segun los ejemplos de la model card ("Photorealistic Dancer", "Anime Mage Library").
- Ejecucion en GPUs de consumo con VRAM limitada (probado en RTX 4050 Laptop con 6,00 GB).
- Compatibilidad con checkpoints `.safetensors` BF16/FP16 sin comprimir y con GGUF cuantizados nativos (`Q4_0`, `Q5_0`, `Q8_0`, `Q4_K`, `Q5_K`, `Q6_K`).
- Offloading asincrono RAM-VRAM con anillo DMA de 2 ranuras y kernels CUDA auto-compilados via NVRTC.
- Modo `lossless_bf16_offload` opcional que transmite pesos BF16/FP16 crudos con error de peso 0,0.
- Integracion con ComfyUI mediante el nodo `Load High-Accuracy DiT (ACDM Offload)`.
- Soporte de text encoders Qwen (`qwen_3_06b_base`, `qwen3vl_4b_fp8_scaled`) y VAE `qwen_image_vae`.
- Tool calling, function calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponibles (es un modelo de generacion de imagen, no de texto).

## Casos de uso

- Generacion de imagenes en portatiles con GPU de 6 GB: el sistema ACDM V3 permite ejecutar un DiT de 3,90 GB (o incluso un GGUF de 8,26 GB) en una RTX 4050 Laptop, reduciendo el pico de memoria de 4.241,6 MB a 2.369,6 MB en modo INT8, lo que hace viable la generacion local en hardware modesto.
- Prototipado rapido de pipelines texto-a-imagen en ComfyUI: el nodo `Load High-Accuracy DiT (ACDM Offload)` se conecta directamente a checkpoints `.safetensors` o `.gguf` sin necesidad de conversion previa, agilizando la experimentacion con distintos modelos.
- Generacion fotorrealista de retratos y figuras humanas: los ejemplos de la model card (bailarin fotorrealista) muestran que el modelo mantiene paridad visual del 99,44 % de similitud coseno respecto a la referencia BF16, adecuado para pruebas de concepto visuales.
- Ilustracion estilo anime: el ejemplo "Anime Mage Library" alcanza 96,63 % de similitud coseno con aceleracion 2,07x, util para generar ilustraciones de personajes en flujos de trabajo de produccion artistica.
- Evaluacion de tecnicas de cuantizacion y offloading: el proyecto incluye benchmarks reproducibles de kernels (WMMA fusionado, `dequant_add` + cuBLAS) que sirven para comparar estrategias de compresion INT8 frente a INT4 en DiTs.
- Despliegue en entornos con VRAM muy restringida: el modo GGUF nativo permite cargar checkpoints de 8,26 GB en 6 GB de VRAM con un pico real de 2.507,6 MB medido por NVML, lo que habilita servir modelos grandes en GPUs de gama baja.
- Investigacion sobre transferencia PCIe y memoria fijada: la separacion en anclas BF16 en VRAM y residuos INT8 en RAM paginada sirve como banco de pruebas para estudiar el equilibrio entre ancho de banda y precision en inferencia de DiTs.

## Benchmarks y rendimiento

Los datos proceden de la model card y se midieron en una `NVIDIA GeForce RTX 4050 Laptop GPU` con 6,00 GB de VRAM en BF16.

Generacion en ComfyUI con `Anima Turbo V11` (768x768, 8 pasos Turbo, `er_sde` / `simple`, CFG 4,0):

| Modo de pipeline | Tiempo de muestreo | Velocidad por paso | Pico PyTorch | Pico real NVML |
|---|---|---|---|---|
| ComfyUI `UNETLoader` estandar (BF16) | 8,40 s | 1,05 s/it | 3.778,2 MB | 4.241,6 MB |
| `DualStreamDiTLoader` (ACDM V3 INT8 offload) | 7,56 s (1,11x mas rapido) | 0,95 s/it | 1.932,5 MB | 2.369,6 MB (44,1 % menos) |

Generacion en ComfyUI con `Krea-2-Turbo Q5_K_M` (8,26 GB en 6,00 GB de VRAM, 768x768, 8 pasos, CFG 1,0):

| Prompt | Modo | Tiempo | Velocidad por paso | Pico PyTorch | Pico NVML | Paridad de imagen |
|---|---|---|---|---|---|---|
| Photorealistic Dancer | `ComfyUI-GGUF` estandar | 62,46 s | 7,81 s/it | 4.587,6 MB | 5.479,6 MB | Referencia |
| Photorealistic Dancer | ACDM V3 GGUF offload | 29,93 s (2,09x) | 3,74 s/it | 1.751,8 MB | 2.507,6 MB (-54,2 %) | 99,44 % CosSim (22,05 dB) |
| Anime Mage Library | `ComfyUI-GGUF` estandar | 60,91 s | 7,61 s/it | 4.589,4 MB | 5.479,6 MB | Referencia |
| Anime Mage Library | ACDM V3 GGUF offload | 29,48 s (2,07x) | 3,69 s/it | 1.753,2 MB | 2.507,6 MB (-54,2 %) | 96,63 % CosSim (18,91 dB) |

Paso forward completo de 24 bloques con `anima_turboV11.safetensors` (M=1024, 10 proyecciones por bloque):

| Modo de ejecucion | Pico VRAM | Latencia 24 bloques | Retencion de velocidad | CosSim extremo a extremo |
|---|---|---|---|---|
| BF16 en VRAM completa (cuBLAS) | 3.629,5 MB | 132,73 ms | 100,0 % | 100,000 % |
| ACDM INT8 async RAM-offload (anillo de 2 ranuras) | 1.474,1 MB (59,4 % ahorrado) | 180,43 ms | 73,6 % | 99,9877 % |

Precision por capa (12 capas muestreadas de fases 2/3): 99,9980 % de similitud coseno media, 0,636 % de error relativo medio (frente al 9,57 % de los prototipos INT4 anteriores).

Micro-benchmark de kernels (M=4096, BF16):

| Forma | cuBLAS base | INT8 Python naive | WMMA fusionado ACDM V3 | ACDM V3 Fast (`dequant_add` + cuBLAS) |
|---|---|---|---|---|
| `[4096, 2048, 2048]` (core linear) | 1,307 ms | 2,236 ms | 2,753 ms | 1,447 ms (1,55x vs naive) |
| `[4096, 2048, 6144]` (QKV fusionado) | 3,815 ms | 7,239 ms | 8,158 ms | 4,209 ms (1,72x vs naive) |
| `[4096, 2048, 8192]` (MLP up) | 5,075 ms | 9,625 ms | 10,800 ms | 5,540 ms (1,74x vs naive) |

## Requisitos de hardware

- VRAM estimada para inferencia: 2.369,6 MB de pico real (NVML) en modo INT8 offload con Anima Turbo V11; 2.507,6 MB en modo GGUF offload con Krea-2-Turbo Q5_K_M; 4.241,6 MB en modo BF16 estandar sin offload.
- RAM del sistema: 1.542,8 MB de memoria fijada para residuos INT8 en el caso de Anima; se requiere RAM suficiente para alojar los residuos y los buffers de bounce.
- GPUs recomendadas: NVIDIA RTX 30-series (Ampere, `sm_80`/`sm_86`) y RTX 40-series (Ada Lovelace, `sm_89`). Probado en RTX 4050 Laptop con 6,00 GB.
- Cabe en GPU de consumo: si, en GPUs de 6 GB o mas con arquitectura Ampere o Ada; el modo GGUF permite cargar checkpoints de 8,26 GB en 6 GB de VRAM.
- GPUs no soportadas: no se mencionan kernels para arquitecturas anteriores a Ampere ni para GPUs AMD/Intel; los kernels CUDA se auto-compilan via NVRTC, por lo que se requiere toolchain CUDA funcional.
- Opciones de despliegue: ComfyUI con el nodo personalizado `Load High-Accuracy DiT (ACDM Offload)`; el proyecto incluye kernels, tests y node pack en el repositorio GitHub `Chronos-MK8-Mainframe/ACDM-V3-Offload`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un DiT de imagen).
- Latencia y throughput: 0,95 s/paso en Anima Turbo V11 INT8 offload (7,56 s para 8 pasos); 3,69-3,74 s/paso en Krea-2-Turbo Q5_K_M GGUF offload (29,5-29,9 s para 8 pasos); 180,43 ms por forward de 24 bloques con M=1024 en modo INT8 offload.
- Text encoder y VAE: requieren VRAM adicional; los benchmarks usan `qwen_3_06b_base.safetensors` o `qwen3vl_4b_fp8_scaled.safetensors` junto con `qwen_image_vae.safetensors`.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. La model card no incluye comparaciones con otros DiTs de generacion de imagen (como SDXL, FLUX, Krea-2 u otros) mas alla de las rutas de ejecucion estandar de ComfyUI (`UNETLoader` BF16 y `ComfyUI-GGUF`), que se usan como linea base de rendimiento y no como alternativas de modelo.

| Criterio | Anima Turbo V1.1 (ACDM V3) | ComfyUI `UNETLoader` BF16 (linea base) | `ComfyUI-GGUF` estandar (linea base) |
|---|---|---|---|
| Parametros | no disponible | no disponible | no disponible |
| Contexto | no aplica (imagen) | no aplica | no aplica |
| Pico de VRAM (768x768, 8 pasos) | 2.369,6 MB | 4.241,6 MB | 5.479,6 MB |
| Tiempo de muestreo | 7,56 s | 8,40 s | 60,91-62,46 s |
| Licencia | no disponible | no disponible | no disponible |
| Disponibilidad | repo con 0 descargas | integrado en ComfyUI | plugin de terceros |

## Limitaciones y advertencias

- Proyecto experimental y en desarrollo ("EXPERIMENTAL RESEARCH PROJECT — WORK IN PROGRESS"): no apto para produccion sin validacion exhaustiva.
- El repositorio tiene 0,0 GB de tamano y 0 descargas, por lo que los pesos pueden no estar disponibles o haber sido retirados; la model card referencia `anima_turboV11.safetensors` (3,90 GB) pero no se confirma su presencia en el repo.
- Licencia no disponible: no se puede verificar si el uso comercial esta permitido. Contactar con el autor antes de cualquier uso en produccion.
- Idiomas no disponibles: no se especifica el vocabulario del text encoder ni la cobertura linguistica de los prompts.
- Sesgos conocidos: no documentados en la model card; los modelos de generacion de imagen suelen heredar sesgos de sus datasets de entrenamiento, pero no hay informacion especifica.
- Riesgo de alucinacion visual: no cuantificado; la paridad medida es de 96,63-99,44 % de similitud coseno frente a la referencia BF16, lo que implica diferencias perceptibles en algunos casos (18,91-22,05 dB de PSNR aproximado).
- Dependencia de hardware: los kernels CUDA solo cubren Ampere (`sm_80`/`sm_86`) y Ada Lovelace (`sm_89`); no hay soporte documentado para GPUs anteriores, AMD, Intel ni Apple Silicon.
- Requiere toolchain CUDA y compilacion NVRTC en tiempo de ejecucion, lo que puede fallar en entornos sin drivers o compiladores adecuados.
- El modo INT8 introduce un error relativo medio por capa del 0,636 %; el modo `lossless_bf16_offload` elimina ese error pero reduce el ahorro de ancho de banda.
- Los benchmarks se midieron en una unica GPU (RTX 4050 Laptop, 6 GB) y en condiciones "clean uncontended"; el rendimiento en otros sistemas puede variar.
- No se proporcionan datos sobre el proceso de entrenamiento, dataset, sesgos o evaluaciones de seguridad del checkpoint Anima Turbo V1.1.

## Enlaces

- Hugging Face: https://huggingface.co/Input-title/Anima_Turbo_V1.1_ACDM
- GitHub del proyecto ACDM V3: https://github.com/Chronos-MK8-Mainframe/ACDM-V3-Offload
- Paper: no disponible
- Blog: no disponible
- Demo: no disponible
- Repositorios adicionales: no disponibles
