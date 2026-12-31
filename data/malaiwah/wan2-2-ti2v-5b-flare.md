# malaiwah/Wan2.2-TI2V-5B-FLARE

## Resumen

Wan2.2-TI2V-5B-FLARE es un paquete de pesos y runtime empaquetado por el usuario malaiwah sobre el modelo Wan-AI/Wan2.2-TI2V-5B-Diffusers. No se trata de un modelo entrenado desde cero, sino de una adaptacion optimizada del modelo base: un modelo de difusion DiT de aproximadamente 5B de parametros, orientado a generacion de video texto-a-video (T2V) e imagen-a-video (I2V), con licencia Apache 2.0 y formato de pesos especifico para el runtime `flare` de NVIDIA.

La relevancia practica de esta ficha radica en que el modelo se distribuye en dos ramas compiladas y firmadas criptograficamente por el publicador, pensadas para ejecutarse exclusivamente en GPUs NVIDIA Blackwell SM120 (RTX PRO 6000 de 96 GB y RTX 5090 de 32 GB). Estas ramas reducen la huella de memoria: la variante BF16 ocupa 21.32 GiB en disco con 39.51 GiB de VRAM pico, mientras que la variante MXFP8 se queda en 12.87 GiB de almacenamiento y un maximo de 19.13 GiB en GPU. El contexto aproximado, la longitud de los prompts y la resolucion de salida son limitados y no se declaran de forma numerica en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion DiT 3D (Wan2.2-TI2V-5B) con VAE 3D causal 16x16x4 de 48 canales y patchifier `[1, 2, 2]` |
| Parametros totales | Aproximadamente 5B (indicado por el nombre del modelo; no disponible el detalle oficial) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (rama `gb202`) y MXFP8 blockscaled `b12x` con VAE 3D en BF16 tileado (rama `gb202-compact`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Payloads serializados del runtime `flare` (`NVIDIA/hyperflare-inference`), no safetensors/GGUF convencionales |
| Libreria | `flare` |
| Repositorio | 33.0 GB |
| Modelo base | Wan-AI/Wan2.2-TI2V-5B-Diffusers (commit b8fff7315c768468a5333511427288870b2e9635) |
| Resoluciones soportadas | 832x480, 480x832, 1280x704 y 704x1280 (49 frames, 24 fps, 2.04 s) |

## Arquitectura y entrenamiento

El modelo subyacente es Wan2.2-TI2V-5B, un modelo de difusion 3D con un transformer DiT y un VAE 3D causal de 16x16x4. El patchifier aplica un stride espacial de 32 px con un grid temporal de 4k + 1 frames, lo que restringe los videos a 49 frames en la configuracion activa. La rama `gb202` mantiene los pesos en BF16 con time embedding y latentes en FP32. La rama `gb202-compact` usa bloques cuantizados en MXFP8 para UMT5 y WanDiT, con decodificacion de VAE 3D en BF16 con tiling, manteniendo un pico de 19.13 GiB de VRAM.

El proceso de inferencia se ejecuta con 12 CUDA graphs sin sincronizacion con host, subdivididos en etapas VISION, DIFFUSION_ENCODE, DIFFUSION_DENOISE (con UniPC-BH2, flow matching de segundo orden, flow_shift=5.0) y DIFFUSION_DECODE, que produce frames NV12 U8 en rango limitado BT.709. El muxing final a H.264 High Profile fast-start se realiza en hardware mediante NVENC en la propia GPU. No se dispone de informacion sobre los datos de entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) en el repositorio de la FLARE.

## Capacidades

- Generacion de video texto-a-video (T2V) mediante `POST /v1/videos`, compatible con la API de OpenAI.
- Generacion de video imagen-a-video (I2V) con `input_reference` multipart (PNG), fijando el latente del primer frame en t=0.
- Resoluciones de salida 480p (832x480, 480x832) y 720p (1280x704, 704x1280), siempre con 49 frames a 24 fps (2.04 s).
- Decodificacion de video a H.264 High Profile con conversión BT.709 NV12 en GPU y muxing NVENC con fast-start.
- Ejecucion sobre servidores NVIDIA Blackwell SM120 con memoria gestionada por CUDA graphs sin sincronizacion con el host.
- Control de inferencia con parametros `num_inference_steps`, `seed` y `guidance_scale` dentro de `core_parameters`.
- Idioma del prompt: no declarado; el modelo base suele ser multilingue pero el repo no lo confirma.
- Tool calling y agentes: no disponible.
- Capacidades de vision, audio o thinking: no disponibles.

## Casos de uso

- Generacion de clips publicitarios cortos (2 segundos): usar T2V a 832x480 con 30 steps, aprovechando la latencia de aproximadamente 17.3 s para iterar rapidamente en prototipos creativos.
- Previsualizacion de storyboards: convertir una imagen fija (por ejemplo, un fotograma clave) en un clip de 2.04 s mediante I2V con `input_reference`, util para validar continuidad visual antes de una produccion completa.
- Creacion de contenido para redes sociales: clips 720p (1280x704) con 20 steps y latencia de aproximadamente 32-34 s, adecuados para animar ilustraciones o generar transiciones.
- Integracion en pipelines de backend con API compatible OpenAI: el endpoint `POST /v1/videos` permite sustituir servicios externos de generacion de video en prototipos sin reescribir clientes.
- Pruebas de rendimiento de inferencia en Blackwell: la rama compacta MXFP8 permite evaluar modelos de difusion de video en una RTX 5090 de 32 GB con margen superior a 13 GiB.
- Investigacion sobre cuantizacion MXFP8 en modelos de difusion 3D: comparar visualmente las salidas BF16 vs MXFP8 con los contact sheets incluidos en el repo.
- Renderizado de b-roll sintetico bajo demanda: generar planos cortos controlables por seed para automatizar la seleccion de tomas en un flujo editorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FVD, VBench, MMLU, etc.) en la informacion disponible. Si se publican mediciones de latencia y memoria en hardware Blackwell.

| Workload | Resolucion y frames | Steps | `gb202` BF16 (96 GB) | `gb202-compact` MXFP8 (32 GB) |
|---|---|---:|---:|---:|
| T2V | 832x480, 49 f | 30 | 17.33 s | 17.32 s |
| I2V (`input_reference`) | 832x480, 49 f | 30 | 17.46 s | 17.47 s |
| T2V 720p | 1280x704, 49 f | 20 | 31.92 s | 33.73 s |

## Requisitos de hardware

- GPU exclusiva NVIDIA Blackwell SM120; las ramas publicadas no estan pensadas para generaciones anteriores.
- Rama `gb202`: RTX PRO 6000 Blackwell de 96 GB con peso BF16; 21.32 GiB en disco y 39.51 GiB de VRAM pico.
- Rama `gb202-compact`: RTX 5090 de 32 GB con MXFP8; 12.87 GiB en disco y 19.13 GiB de VRAM pico (mas de 13 GiB libres).
- No cabe en GPUs consumer de arquitecturas anteriores (RTX 4090, etc.) segun la informacion disponible.
- Despliegue mediante `flare run` del binario oficial de NVIDIA (`NVIDIA/hyperflare-inference`, revision `457614a1`), con el modelo descargado de Hugging Face por revision (`gb202` o `gb202-compact`).
- Se requiere confiar antes en la clave de publicador del modelo mediante `flare trust add`.
- Latencia end-to-end observada: 17.3 s para 480p/49f y 32-34 s para 720p/49f (incluye codificacion de texto, denoising y NVENC).
- Throughput y latencia por token no aplican: es un modelo de difusion, no autoregresivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B-FLARE (esta ficha) | aprox. 5B | 49 frames, 24 fps (2.04 s) | BF16 y MXFP8 | Apache-2.0 | RTX PRO 6000 Blackwell / RTX 5090 |
| Wan-AI/Wan2.2-TI2V-5B-Diffusers (base) | aprox. 5B | no disponible en este repo | BF16 (formato Diffusers) | Apache-2.0 | GPUs genericas con VRAM suficiente |
| Alternativas de la categoria T2V/I2V | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa queda limitada al modelo base; no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de hardware severa: las ramas solo se ejecutan en GPU Blackwell SM120; no funciona en A100, H100, RTX 4090 ni arquitecturas anteriores.
- Duracion maxima fija de 49 frames (2.04 s a 24 fps); no se documenta generacion de clips mas largos.
- No se declara soporte multilingue ni idiomas concretos; la calidad en prompts no ingleses no esta verificada.
- Riesgo de alucinacion visual y artefactos propio de los modelos de difusion, agravado por la cuantizacion MXFP8 en la rama compacta.
- No hay benchmarks de calidad publicados; no se puede comparar objetivamente frente a otros modelos.
- La licencia Apache-2.0 cubre el modelo base, pero el runtime `flare` es un binario firmado de NVIDIA con sus propios terminos; revisar antes de uso comercial.
- Las firmas de las ramas requieren verificacion: aceptar la clave del publicador `malaiwah` es un paso manual en el despliegue.
- El repositorio tiene muy pocas descargas y likes, lo que sugiere un grado bajo de validacion comunitaria; no usar en produccion sin pruebas propias.
- El peso del repositorio (33 GB) obliga a descargar por rama con `--revision` para evitar descargar todo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/malaiwah/Wan2.2-TI2V-5B-FLARE
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
- Clave de publicador (rama `gb202`): https://huggingface.co/malaiwah/Wan2.2-TI2V-5B-FLARE/raw/gb202/publisher.json
- Runtime `NVIDIA/hyperflare-inference`: no disponible enlace directo en la informacion proporcionada
- Contact sheets de ejemplo: `assets/rtx6000_bf16_t2v_832x480_sheet.png`, `assets/rtx6000_bf16_i2v_832x480_sheet.png`, `assets/rtx6000_bf16_t2v_1280x704_sheet.png`, `assets/rtx5090_mxfp8_t2v_832x480_sheet.png`, `assets/rtx5090_mxfp8_i2v_832x480_sheet.png`, `assets/rtx5090_mxfp8_t2v_1280x704_sheet.png` (rutas dentro del repositorio)
- Paper y blog oficial del modelo: no disponibles en la informacion proporcionada
