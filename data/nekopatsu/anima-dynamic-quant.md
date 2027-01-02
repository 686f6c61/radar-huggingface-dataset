# NekoPatsu/Anima-Dynamic-Quant

## Resumen

Anima Dynamic Quant es una coleccion de cuantizaciones de precision mixta del modelo de generacion de imagenes Anima, publicado por el usuario NekoPatsu y construido sobre los checkpoints oficiales de circlestone-labs/Anima (Base V1.0, Aesthetic V1.1 y Turbo V1.2b, de 2B) mas una variante no oficial de 2.9B en preview. El pipeline declarado es text-to-image y el objetivo es reducir el peso en disco y la VRAM necesaria para inferencia en GPUs de consumo sin sacrificar fidelidad visual perceptible.

Tecnicamente combina rotacion Hadamard (ConvRot-256), GPTQ con calibracion de activaciones y asignacion dinamica de precision por sensibilidad (DP allocation) para generar tiers con presupuestos de bits distintos: `int-quality` (<65% del tamano BF16), `int-balanced` (<50%), `int-compact` (38-40%) y `int-fast` (<50%), todos con formatos nativos de `comfy-kitchen`. Ademas se ofrece una edicion EXL3 Trellis para Forge-Neo. Es relevante ahora porque permite ejecutar Anima en GPUs de 6-8 GB con una perdida de calidad acotada, sin plugins adicionales ni bitsandbytes.

El repositorio ocupa 69,2 GB e incluye 16 safetensors principales mas la coleccion EXL3, y la model card reporta metricas de reconstruccion (PSNR/dB, MAE) en lugar de benchmarks de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (familia Anima) con cuantizacion ConvRot-256 + GPTQ; detalles internos de la red no disponibles |
| Parametros totales | Aproximadamente 2B (variantes Base/Aesthetic/Turbo) y 2,9B (variante Preview V1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, INT8 (GPTQ), W6A8 (g=64), W5A8 (g=64), W4A8 (g=32), W4A4 (ConvRot), EXL3 Trellis |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (layouts nativos de comfy-kitchen); EXL3 Trellis para Forge-Neo |
| Tamano en disco por variante | 1,47-1,55 GiB (int-compact 2B), 2,06 GiB (compact 2.9B), 1,94 GiB (balanced/fast 2B), 2,71 GiB (balanced/fast 2.9B), 2,52 GiB (quality 2B), 3,45 GiB (quality 2.9B), 1,45-2,05 GiB (EXL3) |
| Requisitos de hardware | GPU NVIDIA CUDA (Turing / RTX 20-series o superior); sin soporte para CPU, MPS ni XPU en kernels INT8/INT4 |
| Dependencias | `comfy-kitchen >= 0.2.43`; archivos auxiliares `qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors` |

## Arquitectura y entrenamiento

Anima Dynamic Quant no entrena el modelo de difusion: cuantifica los pesos de los checkpoints publicados por circlestone-labs. La pipeline de cuantizacion aplica ConvRot-256 (rotacion Hadamard), GPTQ con calibracion personalizada de activaciones (denominado SafeD008 en la model card) y una asignacion dinamica de precision guiada por sensibilidad por capa, de modo que las capas mas sensibles conservan BF16 o INT8 y las menos sensibles se comprimen a W6A8, W5A8, W4A8 o W4A4 segun el tier.

Los tiers se distinguen por su mezcla de precision: `int-quality` solo usa BF16 e INT8 (sin capas por debajo de 8 bits); `int-balanced` anade W6A8 con grupo 64 evitando W4A4; `int-compact` combina W4A8 (grupo 32), W5A8/W6A8 (grupo 64) e INT8 con anclas BF16, sin W3 ni W4A4; e `int-fast` emplea W4A4 en el camino hardware TensorCore para minimizar latencia. La edicion EXL3 Trellis usa ExLlamaV3 con decodificacion especulativa, que la model card documenta solo de forma parcial.

No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO o refinado) porque el modelo es una derivacion cuantizada y no publica esa informacion.

## Capacidades

- Generacion de imagenes texto-a-imagen con Anima en sus variantes Base, Aesthetic y Turbo (pipeline text-to-image).
- Cuatro perfiles de calidad/tamano intercambiables: `int-quality`, `int-balanced`, `int-compact` e `int-fast`.
- Variante de 2,9B Preview V1 con mayor capacidad que la version oficial de 2B.
- Compatibilidad con LoRA: en Forge-Neo mediante la extension `sd-forge-neo-BetterLoRAforQuantized` con modo "Automatic (Bypassed LoRA)"; en ComfyUI mediante el nodo nativo `Load LoRA (Bypass, Model Only)`.
- Inferencia acelerada con kernels nativos de comfy-kitchen sin plugins externos ni bitsandbytes.
- Edicion EXL3 Trellis con ExLlamaV3 para mayor velocidad y fidelidad en Forge-Neo mediante el plugin `sd-forge-neo-EXL-Loader`.
- No incluye capacidades de lenguaje, tool calling, agentes ni vision.

## Casos de uso

- Generacion de imagenes en equipos de consumo: usar los tiers `int-compact` (1,47-1,55 GiB en 2B) permite cargar Anima en GPUs de 6-8 GB ajustando `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N` para reducir el workspace de VRAM en hasta unos 100 MB.
- Prototipado rapido de prompts: con `int-fast` y la variante Turbo V1.2b se obtiene menor latencia por imagen, util para iterar sobre prompts antes de decidir la renderizacion final.
- Produccion de contenido estetico: la variante Aesthetic V1.1 en `int-balanced` reporta 20,82-21,20 dB y un suelo de calidad de +6,22 dB en el peor caso, adecuado para catalogos de arte digital con control de coste de hardware.
- Pipelines de ComfyUI: los safetensors se cargan con `Load Diffusion Model` y `weight_dtype = default` sin instalar custom nodes adicionales, lo que simplifica el despliegue reproducible.
- Integracion con LoRA de personaje: en Forge-Neo y ComfyUI se pueden aplicar LoRA manteniendo la velocidad cuantizada mediante los modos de bypass documentados.
- Investigacion sobre cuantizacion de modelos de difusion: la coleccion de tiers y la edicion EXL3 permiten comparar precision mixta frente a fidelidad de reconstruccion (PSNR/MAE) en un mismo conjunto de checkpoints.
- Despliegue en servidores Forge-Neo: la edicion EXL3 Trellis ofrece un punto intermedio entre compactacion y calidad (1,45-2,05 GiB) para servidores con VRAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de generacion (FID, CLIP score, MMLU, HumanEval, GSM8K) en la informacion disponible. La model card reporta metricas de fidelidad de reconstruccion de las cuantizaciones:

| Variante | Tier | Tamano | Metricas reportadas |
|---|---|---|---|
| Anima 2B (Base/Aesthetic/Turbo) | int-quality | 2,52 GiB | 22,2-24,3 dB |
| Anima 2B | int-balanced | 1,94 GiB | 20,82-21,20 dB; +6,22 dB peor caso en Aesthetic V1.1 |
| Anima Base V1.0 2B | int-compact | 1,55 GiB | 18,93 dB / U=19,64 |
| Anima Aesthetic V1.1 2B | int-compact | 1,55 GiB | U=18,99; EXL3: 23,34 dB / Min 20,56 dB / V4 34,47 |
| Anima Turbo V1.2b 2B | int-compact | 1,47 GiB | 20,04 dB |
| Anima 2.9B Preview V1 | int-quality | 3,45 GiB | 23,55 dB / MAE 7,45 |
| Anima 2.9B Preview V1 | int-balanced | 2,71 GiB | 21,94 dB / Unseen 23,40 dB |
| Anima 2.9B Preview V1 | int-compact | 2,06 GiB | 19,30 dB / U=20,39 / Min=16,28 |
| EXL3 Trellis (Base/Aesthetic/Turbo/2.9B) | EXL3 | 1,54 / 1,54 / 1,45 / 2,05 GiB | Aesthetic: 23,34 dB; resto no detallado |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; segun el tamano de los ficheros (1,47-3,45 GiB para los safetensors) mas el espacio de trabajo de decodificacion INT8 (por defecto 4096, ajustable a 1024-2048) y los auxiliares Qwen3 0.6B y VAE.
- GPU recomendadas: CUDA con arquitectura Turing (RTX 20-series) o superior; la model card no detalla modelos concretos como A100, H100 o RTX 4090.
- Caben en GPUs de consumo de 6-8 GB con los tiers `int-compact` y `int-fast` y el ajuste de `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N`.
- CPU, MPS y XPU no estan soportados para los kernels INT8/INT4.
- Opciones de despliegue: ComfyUI con `comfy-kitchen >= 0.2.43` y Forge-Neo con `sd-forge-neo-EXL-Loader`; el nodo de carga es `Load Diffusion Model` con `weight_dtype = default` y `Shift = 3.0`.
- Latencia y throughput: la model card indica -31% de latencia en la variante 2.9B para `int-fast`; no se aportan imagenes por segundo ni tiempos por paso.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La comparativa interna entre tiers de esta misma familia es la siguiente:

| Criterio | int-quality | int-balanced | int-compact | int-fast |
|---|---|---|---|---|
| Tamano 2B | 2,52 GiB | 1,94 GiB | 1,47-1,55 GiB | 1,94 GiB |
| Tamano 2.9B | 3,45 GiB | 2,71 GiB | 2,06 GiB | 2,71 GiB |
| Mezcla | BF16 + INT8 | BF16 + INT8 + W6A8 | W4A8 + W5/W6A8 + INT8 | BF16 + INT8 + W4A4 |
| Fidelidad | Maxima | Alta | Media-alta | Menor |
| Velocidad | Base | Base | Base | Hasta -31% latencia en 2.9B |

Frente a alternativas externas como cuantizaciones GGUF o FP8 de Anima no hay datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificarla antes de produccion.
- Idiomas no disponibles: no se documenta el soporte multilingue de los prompts.
- Sesgos: no se publica informacion sobre sesgos del modelo base ni de las cuantizaciones.
- Riesgo de alucinacion visual y de artefactos propios de la cuantizacion, especialmente en `int-compact` e `int-fast` (suelo de calidad de 16,28 dB en 2.9B compact).
- Los kernels INT8/INT4 no funcionan en CPU, MPS ni XPU.
- Requiere versiones concretas: `comfy-kitchen >= 0.2.43` y una version actualizada de ComfyUI o Forge-Neo.
- En ComfyUI, forzar `weight_dtype` a fp8 o fp16 degrada el resultado; debe dejarse en `default`.
- Los LoRA deben aplicarse con modo bypass o la extension especifica; el camino estandar de LoRA en fp16 provoca ralentizacion de hasta 1,7 veces y truncamiento BF16.
- La variante de 2.9B es una preview no oficial, con posible inestabilidad.
- La asignacion de pesos depende de calibracion por activaciones, por lo que cambios de prompts o estilos muy alejados del conjunto de calibracion podrian degradar la fidelidad mas de lo reportado.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Plugin Forge-Neo EXL: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Extension LoRA para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Puente de text encoder Qwen3 0.6B a 4B: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Decodificador QwenVAE to Pixel: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
