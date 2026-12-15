# IHaBiS/MiniMax-H3-Image-FITQ

## Resumen

IHaBiS/MiniMax-H3-Image-FITQ es un repositorio de checkpoints cuantizados en un solo archivo para ComfyUI, derivados de MiniMax-H3-Image (modelo base de MiniMaxAI, convertido por Comfy-Org). El autor, IHaBiS, aplica su propia herramienta ComfyUI-FITQ para generar variantes de cuantizacion de alta fidelidad orientadas a inferencia local de generacion texto-a-imagen en resolucion 2048×2048.

El repositorio ofrece dos presets principales: un checkpoint INT8-ConvRot con GPTAQ de 20,26 GiB (reduccion del 45,9 % respecto a BF16) y un checkpoint FITQ `compact` de 10,99 GiB (reduccion del 70,7 %). La innovacion clave es la cuantizacion secuencial por bloques con LDLQ asimetrico (GPTAQ), que propaga trayectorias de activacion de referencia BF16 y cuantizadas a lo largo de los 50 bloques del transformer para compensar el error acumulado aguas arriba.

La relevancia actual es practica: permite ejecutar un modelo de difusion de gran tamano en GPUs de consumo (probado en RTX 5090) con un pico de VRAM de 11,55 GiB en el preset compacto, manteniendo una calidad medida de 23,49 dB de PSNR frente a la referencia BF16. El repo ocupa 33,6 GB y acumula 1064 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (50 bloques) con AdaLN; cuantizacion secuencial por bloques |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8-ConvRot (8 bits por fila, `convrot=256`), FITQ (Trellis Viterbi, `t4` en atencion y `t3p5` en MLP); bloques de borde en BF16 |
| Idiomas soportados | no disponible (modelo texto-a-imagen; el codificador de texto asociado es Qwen3-VL 32B) |
| Licencia | minimax-h3-image-community-license-agreement |
| Formato de pesos | safetensors (un solo archivo por checkpoint) |

## Arquitectura y entrenamiento

El modelo base es un transformer de difusion para texto-a-imagen con 50 bloques y modulacion AdaLN (tabla temporal `adaln_t_table`). Los checkpoints se construyen a partir de las variantes `pruned` de Comfy-Org en BF16, preservando islas en FP32 (`video_patch_proj`, `final_layer.video_out`, `adaln_t_table`, `rope.inv_freq`) y metadatos de cabecera PDD (`config` / `pdd_steps`). Los bloques primero (`blocks.0`) y ultimo (`blocks.49`) se mantienen en BF16 exacto en ambos presets, lo que protege las etapas de entrada y salida de la red.

La innovacion tecnica principal es el esquema Asymmetric Block LDLQ (GPTAQ): se propagan de forma secuencial trayectorias de activacion emparejadas, una de referencia BF16 (`X`) y otra cuantizada (`X_hat`), a lo largo de los 50 bloques. Antes de la codificacion en base rotada (LDLQ / Trellis Viterbi) se desplazan los pesos objetivo segun `W* = W + alpha * W * C * (H_hat + lambda * I)^(-1)` para cancelar el error de cuantizacion acumulado aguas arriba. Los parametros de cuantizacion empleados son `alpha=0.5`, `damp=0.01`, `gptaq_damp=0.05`, `max_rel_shift=0.35`, `beam=32` y `protect_edges=True` (192 capas cuantizadas). El proceso se ejecuto en una NVIDIA GeForce RTX 5090, con un tiempo de cuantizacion de 21 minutos 20 segundos (INT8-ConvRot) y 21 minutos 40 segundos (FITQ compact). No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de imagenes a partir de texto (pipeline text-to-image) en resoluciones de hasta 2048×2048.
- Inferencia en pasos reducidos: los benchmarks usan 6 pasos con sampler `euler`/`simple` y CFG 1.0.
- Decodificacion de tiles Trellis 16×16 a trozos INT8 y ejecucion mediante GEMM de Tensor Cores INT8 (CUTLASS, via `comfy-kitchen`) en Ampere y posteriores.
- Compatibilidad nativa con ComfyUI 0.31.0+ para el preset INT8-ConvRot; el preset FITQ requiere el nodo personalizado ComfyUI-FITQ.
- Soporte de Linux y Windows nativo con CUDA, sin necesidad de Visual Studio, `cl.exe`, `g++` ni `ptxas`.
- No dispone de tool calling, modo thinking, vision ni audio: es un modelo de difusion puro para imagen.

## Casos de uso

- Generacion de imagenes en estacion de trabajo con GPU de consumo: el preset FITQ `compact` (10,99 GiB) cabe en GPUs de 16 GB o superiores con un pico de VRAM medido de 11,55 GiB, lo que permite generar a 2048×2048 sin depender de la nube.
- Flujos de trabajo en ComfyUI: los checkpoints se cargan con el nodo estandar `Load Diffusion Model` y se colocan en `ComfyUI/models/diffusion_models/`, integrándose en pipelines existentes sin cambios de workflow.
- Prototipado de producto visual: con 6 pasos de muestreo y calidad de 23,49 dB de PSNR frente a BF16 en el preset compacto, es adecuado para iterar conceptos y variaciones antes de un render final en BF16.
- Despliegue con restricciones de memoria: el preset INT8-ConvRot (20,26 GiB) ofrece 30,12 dB de PSNR y 0,0435 de LPIPS con un pico de VRAM de 20,81 GiB, indicado para servidores con GPU de 24 GB o mas.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye informes por GPU, metricas JSON y rejillas de comparacion en `benchmarks/`, utiles para investigar el impacto de distintos esquemas de cuantizacion en modelos de difusion.
- Generacion de imagenes de alta resolucion en entornos con RAM limitada: el pico de RAM medido es de 11,90 GiB (compact) y 21,14 GiB (INT8-ConvRot), inferior al de las alternativas W4A8 y NVFP4 de Comfy-Org.

## Benchmarks y rendimiento

Comparativa en NVIDIA GeForce RTX 5090, 2048×2048, 6 pasos, `euler`/`simple`, CFG 1.0, semilla 20261212, frente a la referencia BF16:

| Etiqueta | Cargador | Tamano | KSampler (s/it) | VRAM pico | RAM pico | PSNR vs BF16 | WinSSIM | MAE/255 | LPIPS |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| INT8-ConvRot | native | 20,26 GiB | 6,17 s (1,03 s/it) | 20,81 GiB | 21,14 GiB | 30,12 dB | 0,9572 | 3,80 | 0,0435 |
| FITQ-compact | native | 10,99 GiB | 15,31 s* (2,55 s/it) | 11,55 GiB | 11,90 GiB | 23,49 dB | 0,8874 | 9,19 | 0,1092 |
| ComfyOrg-NVFP4 | native | 11,68 GiB | 3,88 s (0,65 s/it) | 12,36 GiB | 13,74 GiB | 19,22 dB | 0,7194 | 17,16 | 0,2690 |
| ComfyOrg-W4A8 | native | 11,69 GiB | 4,57 s (0,76 s/it) | 12,29 GiB | 13,77 GiB | 20,13 dB | 0,7878 | 14,34 | 0,2087 |
| Unsloth-Q4_K_M | gguf | 11,85 GiB | 9,74 s (1,62 s/it) | 12,73 GiB | 13,52 GiB | 17,52 dB | 0,7544 | 17,60 | 0,2381 |
| Unsloth-Q3_K_M | gguf | 9,71 GiB | 9,97 s (1,66 s/it) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

\* El tiempo de KSampler de FITQ-compact se capturo antes de los commits `9f870f8`/`dc0edb4` de ComfyUI-FITQ: incluia la compilacion JIT de CUDA en frio y aun no tenia activada la ruta rapida CUTLASS INT8 para `t3p5`. En la version actual la inferencia en regimen estable es sustancialmente mas rapida.

Datos adicionales de calidad del preset compacto: 23,49–23,63 dB de PSNR, 0,887–0,894 de WinSSIM y 0,104–0,109 de LPIPS, lo que supone entre +3,4 y +6,0 dB de PSNR y aproximadamente la mitad de LPIPS frente a W4A8, NVFP4 y los GGUF de Unsloth. SQNR medio: 37,89 dB (INT8-ConvRot) y 17,88 dB (FITQ compact); deriva final: 0,0237 y 0,0862 respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,55 GiB de pico con FITQ `compact` y 20,81 GiB con INT8-ConvRot (medidos en RTX 5090 a 2048×2048).
- RAM del sistema: 11,90 GiB de pico (compact) y 21,14 GiB (INT8-ConvRot).
- GPU recomendadas: RTX 5090 (entorno de referencia); cualquier GPU Ampere o posterior con Tensor Cores INT8.
- Cabe en GPU de consumo: si, el preset compacto en GPUs de 16 GB o mas; INT8-ConvRot requiere 24 GB o mas.
- Opciones de despliegue: ComfyUI 0.31.0+ con `comfy-kitchen` (INT8-ConvRot nativo); ComfyUI con el nodo personalizado ComfyUI-FITQ (Linux y Windows nativo CUDA) para los presets FITQ. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 6,17 s totales de KSampler (1,03 s/it) para INT8-ConvRot y 15,31 s (2,55 s/it) para FITQ compact en la medicion inicial; el rendimiento actual del preset compacto es superior tras la activacion de la ruta CUTLASS INT8.
- Archivos complementarios: codificador de texto Qwen3-VL 32B cuantizado en FITQ (`balanced` 15,81 GiB / `compact` 14,18 GiB) en `IHaBiS/MiniMax-H3-FITQ/text_encoders`, o variantes oficiales `int8_convrot` / `nvfp4_awq` / `bf16` de Comfy-Org; VAE `minimax_h3_image_vae_fp16.safetensors`.

## Comparativa con modelos similares

| Modelo | Tamano | PSNR vs BF16 | LPIPS | VRAM pico | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| IHaBiS FITQ-compact | 10,99 GiB | 23,49 dB | 0,1092 | 11,55 GiB | minimax-h3-image-community-license-agreement | Hugging Face (ComfyUI-FITQ) |
| IHaBiS INT8-ConvRot | 20,26 GiB | 30,12 dB | 0,0435 | 20,81 GiB | minimax-h3-image-community-license-agreement | Hugging Face (ComfyUI nativo) |
| ComfyOrg-NVFP4 | 11,68 GiB | 19,22 dB | 0,2690 | 12,36 GiB | licencia del modelo base | Hugging Face (Comfy-Org) |
| ComfyOrg-W4A8 | 11,69 GiB | 20,13 dB | 0,2087 | 12,29 GiB | licencia del modelo base | Hugging Face (Comfy-Org) |
| Unsloth-Q4_K_M | 11,85 GiB | 17,52 dB | 0,2381 | 12,73 GiB | licencia del modelo base | Hugging Face (Unsloth) |
| Unsloth-Q3_K_M | 9,71 GiB | no disponible | no disponible | no disponible | licencia del modelo base | Hugging Face (Unsloth) |

Todas las alternativas derivan del mismo modelo base MiniMax-H3-Image, por lo que la comparativa mide el efecto del esquema de cuantizacion mas que diferencias de arquitectura.

## Limitaciones y advertencias

- Licencia: `minimax-h3-image-community-license-agreement` (etiqueta `license: other`). Es necesario revisar el texto en el enlace de licencia del modelo base antes de cualquier uso comercial.
- El preset FITQ requiere instalar el nodo personalizado ComfyUI-FITQ; el preset INT8-ConvRot funciona de forma nativa en ComfyUI 0.31.0+.
- El preset compacto pierde calidad de forma medible frente a BF16 (23,49 dB de PSNR, 0,1092 de LPIPS); para salidas finales de alta fidelidad es preferible INT8-ConvRot o BF16.
- Los tiempos de KSampler publicados para FITQ-compact estan desactualizados (incluyen compilacion JIT en frio); no deben usarse como referencia de latencia actual.
- Los benchmarks se limitaron a 2048×2048, 6 pasos, `euler`/`simple` y CFG 1.0; no hay datos sobre otras resoluciones, samplers o numero de pasos.
- No se dispone de informacion sobre sesgos del modelo base, idiomas del codificador de texto ni riesgo de alucinacion en la generacion de imagenes.
- El repositorio ocupa 33,6 GB, por lo que conviene planificar espacio en disco para los dos presets y los archivos complementarios.
- La cuantizacion se valido en una unica GPU (RTX 5090); el comportamiento en otras arquitecturas no esta documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/IHaBiS/MiniMax-H3-Image-FITQ
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Checkpoints BF16 de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3-Image
- Codificadores de texto cuantizados: https://huggingface.co/IHaBiS/MiniMax-H3-FITQ/tree/main/text_encoders
- Herramienta ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- Licencia: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
- Informe de benchmarks en RTX 5090: benchmarks/h3-image_rtx-5090/benchmark_report.md (dentro del repositorio)
