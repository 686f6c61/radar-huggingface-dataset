# muquanta-axel-v17/sdxl-pareto-duo

## Resumen

SDXL Pareto Duo es un paquete de dos checkpoints del U-Net de Stable Diffusion XL Base 1.0 cuantizados en precisión mixta por la comunidad (autor muquanta-axel-v17), derivados del modelo original de Stability AI (commit fijado `462165984030d82259a11f4367a4eed129e94a7b`). El objetivo es reducir el peso en disco y el pico de VRAM del U-Net manteniendo una fidelidad visual razonable frente a la referencia FP16, sin recurrir a empaquetado de 5 bits ni a capas `Linear`/`Conv2d` en FP16 residentes en VRAM.

El repositorio incluye dos perfiles: `SDXL-A2Pi-INT8` (U-Net de 2,500 GB, mayor fidelidad) y `SDXL-B2-LM16` (U-Net de 1,871 GB, perfil compacto). Los codificadores de texto (TE1 y TE2 en FP16) y el VAE (FP32) no se modifican y se cargan desde el modelo base, de modo que el pipeline completo pesa 4,470 GB o 3,841 GB frente a los 7,105 GB de la versión FP16 oficial.

La relevancia actual es práctica: permite ejecutar SDXL a 1024x1024 con 30 pasos en GPUs de 24 GB (L4) con una penalización de latencia mínima (1,005x–1,011x en L4) y ahorros de 2,51–3,09 GiB de VRAM pico. Requiere un runtime propio (`sdxl_pareto_runtime v1.2.0`) con kernels Triton, ya que `UNet2DConditionModel.from_pretrained()` no carga directamente los `.safetensors` empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion (SDXL Base 1.0) con cuantizacion mixta int8 / 4-bit empaquetado (uint8), decuantizacion en vuelo a FP16 |
| Parametros totales | No disponible (1.680 tensores originales en el U-Net; conteo de parametros no publicado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | int8 y 4-bit empaquetado en uint8 (W8A16 / W4A16-LUT16, sin empaquetado de 5 bits) |
| Idiomas soportados | No disponible (prompts en ingles en la evaluacion, sin lista oficial de idiomas) |
| Licencia | CreativeML OpenRAIL++-M (`creativeml-openrail-m`) |
| Formato de pesos | `.safetensors` empaquetados (carga personalizada via `sdxl_pareto_runtime.load_pareto_unet_from_config()`) |
| Tamano U-Net en disco | 2,500 GB (`A2Pi-INT8`) / 1,871 GB (`B2-LM16`) |
| Tamano pipeline completo | 4,470 GB (`A2Pi-INT8`) / 3,841 GB (`B2-LM16`); referencia FP16: 7,105 GB |
| Bits efectivos por parametro (bpp) | 7,788 / 7,789 (`A2Pi-INT8`); 5,828 / 5,829 (`B2-LM16`) |
| Libreria | diffusers |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del U-Net de SDXL Base 1.0; no hay reentrenamiento ni fine-tuning. El U-Net conserva su arquitectura original de difusion (bloques ResNet, atencion y down/up-sampling) y solo cambia el almacenamiento de pesos: las capas `nn.Linear` y `nn.Conv2d` se guardan como tensores `int8` o 4-bit empaquetados en `uint8`, sin ninguna capa FP16 residente tras la carga en frio.

Durante la inferencia, cada capa se decuantiza al vuelo a un buffer FP16 transitorio (<= 25,00 MiB para capas Linear y <= 56,25 MiB / ~59 MB para la mayor Conv2d de ResNet) mediante kernels `@triton.jit`, y el calculo se ejecuta en cuBLAS FP16 / cuDNN Tensor Cores. Se trata, por tanto, de computo FP16 con almacenamiento comprimido (W8A16 / W4A16-LUT16), no de aritmetica entera nativa.

El alcance de la cuantizacion es exclusivamente el U-Net (1.680 tensores). TE1 (0,246 GB), TE2 (1,389 GB) en FP16 y el VAE (0,335 GB) en FP32 se cargan sin modificar desde `stabilityai/stable-diffusion-xl-base-1.0`. No se documentan datos de entrenamiento propios, dataset de calibracion ni proceso de RLHF/DPO, porque no hubo entrenamiento.

## Capacidades

- Generacion de imagenes text-to-image a 1024x1024 con el scheduler EulerDiscrete y CFG 7,5 (configuracion evaluada).
- Dos perfiles de compromiso almacenamiento/fidelidad: `A2Pi-INT8` (mayor calidad) y `B2-LM16` (menor huella).
- Carga en frio `meta -> cuda` con runtime propio (`sdxl_pareto_runtime v1.2.0`) y CLI incluida (`infer_sdxl_pareto.py`).
- Compatibilidad con CUDA Graph, que reduce la penalizacion de latencia en A100 (de 1,620x/1,685x en eager a 1,072x con CUDA Graph).
- Ejecucion sin `cpu_offload` con pico de VRAM reducido (8,05 GiB en `A2Pi-INT8`, 7,47 GiB en `B2-LM16` a 1024x1024).
- No soporta tool calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo de difusion de imagenes.
- Capacidades multilingues: no documentadas; la evaluacion usa prompts en ingles de `nateraw/parti-prompts`.

## Casos de uso

- Generacion de imagenes en GPUs de 24 GB: con `B2-LM16` el pipeline completo ocupa 3,841 GB en disco y 7,47 GiB de VRAM pico sin offload, lo que permite ejecutar SDXL a 1024x1024 en una NVIDIA L4 con latencia practicamente identica a FP16 (1,005x).
- Servidores de inferencia con presupuesto de VRAM ajustado: el ahorro de 2,51–3,09 GiB de VRAM pico libera espacio para batching, LoRAs o el VAE en FP32, manteniendo el mismo scheduler y CFG que el modelo base.
- Prototipado y demos en estaciones de trabajo con A100: activando CUDA Graph la penalizacion baja a 1,072x, adecuado para pipelines de generacion por lotes donde el peso en disco importa (4,47 GB frente a 7,105 GB).
- Despliegue en entornos con almacenamiento limitado: el repositorio ocupa 4,4 GB y el U-Net cuantizado 1,871–2,500 GB, util para imagenes de contenedor o cache de modelos en disco.
- Evaluacion comparativa de tecnicas de cuantizacion: los dos perfiles con metricas SSIM, LPIPS-VGG, DINOv2 y CLIP publicadas sirven como referencia reproducible para estudiar el compromiso calidad/tamano en SDXL.
- Generacion de imagenes en investigacion con requisitos de fidelidad controlada: `A2Pi-INT8` ofrece SSIM mediana 0,889 y LPIPS-VGG 0,1255, adecuado cuando se necesita mayor fidelidad que `B2-LM16` (SSIM 0,804, LPIPS-VGG 0,2283).

## Benchmarks y rendimiento

Mediciones sobre checkpoints serializados y recargados en frio (`meta -> cuda`, 1024x1024, 30 pasos EulerDiscreteScheduler, CFG 7,5, VAE FP32, TE1/TE2 FP16, sin `cpu_offload`). Calidad medida sobre 100 prompts no vistos de `nateraw/parti-prompts` (split train, shuffle seed 0, slice [300:400], seeds 4000..4099).

| Perfil | U-Net en disco | Pipeline completo | bpp (residente/disco) | VRAM pico | VRAM ahorrada | Latencia L4 (Eager / CG) | Latencia A100 (Eager / CG) | SSIM (med.) | LPIPS-VGG (med.) | DINOv2 (med.) | CLIP B-16 mean (Delta [95% CI]) |
|---|---:|---:|---:|---:|---:|---|---|---:|---:|---:|---|
| `F_FP16` (ref.) | 5,135 GB | 7,105 GB | 16,000 / 16,000 | 10,56 GiB | 0,00 GiB | 1,000x / 1,000x (12,33 s) | 1,000x / 1,000x (3,40 s / 3,30 s) | 1,0000 | 0,0000 | 0,0000 | 33,271 |
| `SDXL-A2Pi-INT8` | 2,500 GB | 4,470 GB | 7,788 / 7,789 | 8,05 GiB | 2,51 GiB (23,8%) | 1,009x / 1,011x (12,44 s / 12,47 s) | 1,620x / 1,072x (5,50 s / 3,53 s) | 0,8890 | 0,1255 | 0,0231 | 33,212 (-0,059 [-0,216, +0,080]) |
| `SDXL-B2-LM16` | 1,871 GB | 3,841 GB | 5,828 / 5,829 | 7,47 GiB | 3,09 GiB (29,3%) | 1,005x / 1,001x (12,39 s / 12,35 s) | 1,685x / 1,072x (5,72 s / 3,54 s) | 0,8043 | 0,2283 | 0,0616 | 33,221 (-0,050 [-0,274, +0,178]) |

Convencion: ratios > 1,000x indican ejecucion mas lenta que FP16 en el mismo modo (Eager vs Eager, CUDA Graph vs CUDA Graph). El autor no compara con otros metodos de cuantizacion de SDXL.

## Requisitos de hardware

- VRAM pico medida a 1024x1024 sin offload: 8,05 GiB (`A2Pi-INT8`) y 7,47 GiB (`B2-LM16`), frente a 10,56 GiB de la referencia FP16.
- GPUs verificadas: NVIDIA Ampere (A100-SXM4-40GB, sm_80) y Ada Lovelace (L4 24GB, sm_89), en Linux con PyTorch + Triton.
- Cabe en GPU consumer de 12 GB o superior por VRAM pico, aunque no se han publicado pruebas en RTX 4090/3090; solo hay datos en A100 y L4.
- Despliegue: runtime propio `sdxl_pareto_runtime v1.2.0` o CLI `infer_sdxl_pareto.py`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de difusion).
- Latencia medida (30 pasos, 1024x1024, sin offload): en L4, 12,33 s FP16 frente a 12,44 s (`A2Pi-INT8`) y 12,39 s (`B2-LM16`) en eager; en A100, 3,40 s FP16 frente a 5,50 s / 5,72 s en eager y 3,53 s / 3,54 s con CUDA Graph.
- El modo CPU se rechaza por defecto en la CLI y esta pensado solo para tests unitarios (`--device cpu --allow-cpu-test`).

## Comparativa con modelos similares

| Modelo | U-Net en disco | Pipeline completo | VRAM pico (1024x1024) | Latencia L4 (Eager) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| SDXL Base 1.0 FP16 (referencia) | 5,135 GB | 7,105 GB | 10,56 GiB | 1,000x (12,33 s) | CreativeML OpenRAIL++-M | Hugging Face (stabilityai) |
| SDXL Pareto `A2Pi-INT8` | 2,500 GB | 4,470 GB | 8,05 GiB | 1,009x | CreativeML OpenRAIL++-M | Hugging Face (muquanta-axel-v17) |
| SDXL Pareto `B2-LM16` | 1,871 GB | 3,841 GB | 7,47 GiB | 1,005x | CreativeML OpenRAIL++-M | Hugging Face (muquanta-axel-v17) |

No se dispone de datos comparativos frente a otras cuantizaciones comunitarias de SDXL (por ejemplo, variantes GGUF o int8 de terceros) en la informacion proporcionada.

## Limitaciones y advertencias

- Derivado independiente de terceros: no esta producido, respaldado ni soportado por Stability AI.
- Requiere cargador personalizado: `UNet2DConditionModel.from_pretrained()` no carga los `.safetensors` empaquetados; hay que usar `sdxl_pareto_runtime.load_pareto_unet_from_config()` o la CLI.
- El computo no es entero nativo: es W8A16 / W4A16-LUT16 con decuantizacion en vuelo a FP16; no se obtienen las ganancias de throughput de una aritmetica int8 pura.
- Penalizacion de latencia en A100 sin CUDA Graph: 1,620x (`A2Pi-INT8`) y 1,685x (`B2-LM16`) en modo eager, por lo que en ese hardware conviene activar CUDA Graph.
- Perdida de fidelidad medible: `B2-LM16` baja a SSIM 0,804 y LPIPS-VGG 0,228, con algunos outliers en alineacion CLIP; `A2Pi-INT8` es mas fiel (SSIM 0,889) pero ocupa mas.
- Evaluacion limitada: 100 prompts en ingles de `nateraw/parti-prompts`, sin cobertura multilingue ni de dominios especializados; riesgo de alucinacion y sesgos heredados del modelo base SDXL.
- Licencia CreativeML OpenRAIL++-M: impone restricciones de uso (uso comercial permitido con condiciones de la licencia OpenRAIL, incluida la prohibicion de usos daninos listados en el anexo); revisar `LICENSE.md` antes de produccion.
- Solo se ha verificado en A100 y L4 con Linux, PyTorch y Triton; no hay pruebas publicadas en GPUs consumer ni en otros backends.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/muquanta-axel-v17/sdxl-pareto-duo
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- CLI de inferencia incluida en el repo: `infer_sdxl_pareto.py` (relativo al repositorio)
- Licencia: `LICENSE.md` (relativo al repositorio)
- Dataset de evaluacion: `nateraw/parti-prompts` (Hugging Face)
