# NekoPatsu/Anima-Dynamic-Quant-ComfyUI

## Resumen

Anima Dynamic Quant V2 es un conjunto de cuantizaciones dinámicas de precisión mixta para la familia de modelos de generación de imágenes Anima (base oficial `circlestone-labs/Anima`), publicadas por el usuario NekoPatsu. Cubre las variantes oficiales Base V1.0 (2B), Aesthetic V1.1 (2B) y Turbo V1.2b (2B), además de una variante no oficial Anima 2.9B Preview V1, con el objetivo de reducir el peso en VRAM entre un 35 % y un 62 % respecto a BF16 sin perder fidelidad visual perceptible.

El paquete se compone de ficheros `safetensors` cuantizados con GPTQ y rotación Hadamard ConvRot-256, calibrados con activaciones y asignación de precisión por sensibilidad (DP). Incluye además una edición EXL3 Trellis pensada para Forge-Neo mediante un cargador externo. Es relevante porque permite ejecutar modelos de difusión de texto a imagen de 2 a 2,9 mil millones de parámetros en GPUs de consumo de 6 a 8 GB de VRAM con kernels INT8/INT4 nativos de `comfy-kitchen`, sin plugins de compresión adicionales.

El repositorio ocupa 65,9 GB e incluye múltiples variantes por familia y nivel de compresión. La model card está disponible en inglés y chino simplificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto a imagen (base `circlestone-labs/Anima`); detalles internos no disponibles |
| Parametros totales | 2B (variantes Base V1.0, Aesthetic V1.1, Turbo V1.2b) y 2,9B (Preview V1 no oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, ConvRot-GPTQ INT8, W6A8 (grupo 64), W5A8 (grupo 64), W4A8 (grupo 32), W4A4 (ternario TensorCore), EXL3 Trellis |
| Idiomas soportados | No disponibles (el pipeline es texto a imagen; la model card está en inglés y chino) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` |
| Tamano de fichero | ~2,52 GiB (quality, 2B) / ~1,94 GiB (balanced y fast, 2B) / ~1,47–1,55 GiB (compact, 2B) / ~3,45 GiB (quality, 2,9B) / ~2,71 GiB (balanced y fast, 2,9B) / ~2,06 GiB (compact, 2,9B) |
| Edicion EXL3 | `anima-turbo-v1.2b-WQ-EXL-Compact.safetensors` (1,45 GiB) y `Anima-2.9B-preview-v1-WQ-EXL-Compact.safetensors` (2,05 GiB) |
| Repositorio | 65,9 GB |
| Fecha | Creado el 2026-12-08; actualizado el 2026-12-30 |

## Arquitectura y entrenamiento

No se describen en detalle la arquitectura interna ni los datos de entrenamiento de la base Anima en la información disponible. Lo que sí detalla la model card es el método de cuantización aplicado: rotación Hadamard ConvRot-256, GPTQ con calibración de activaciones (variante SafeD008) y asignación de precisión por sensibilidad mediante programación dinámica (DP) de extremo a extremo. Los layouts son nativos de `comfy-kitchen`, de forma que no hace falta instalar compresores ni `bitsandbytes`.

Los niveles se distribuyen por cuota de tamaño frente al BF16 original: `int-quality` (<65 %) mantiene capas BF16 y ConvRot-GPTQ INT8 sin capas sub-8bit; `int-balanced` (<50 %) añade W6A8 con grupo 64 pero evita pesos de 4 y 5 bits; `int-compact` (38–40 %) combina W4A8 (grupo 32), W5/W6A8 (grupo 64) y anclas BF16, sin W3 ni W4A4; `int-fast` (<50 %) usa ConvRot-W4A4 ternario sobre TensorCore. La edición EXL3 Trellis requiere el plugin `sd-forge-neo-EXL-Loader`. No consta si hubo RLHF o DPO, ni el número de tokens o imágenes de entrenamiento.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`) con las familias Base, Aesthetic y Turbo de Anima.
- Ejecución de kernels INT8/INT4 en GPUs NVIDIA con arquitectura Turing o superior mediante `comfy-kitchen >= 0.2.43`.
- Compatibilidad con ComfyUI y Forge-Neo sin nodos personalizados de compresión.
- Compatibilidad con LoRA: en Forge-Neo mediante la extensión `sd-forge-neo-BetterLoRAforQuantized` con el modo `Automatic (Bypassed LoRA)`; en ComfyUI con el nodo `Load LoRA (Bypass, Model Only)`.
- Cuantización en varios niveles de tamaño y calidad para ajustar VRAM frente a fidelidad visual.
- No dispone de tool calling, razonamiento de múltiples pasos ni capacidades de audio o vídeo (no aplica a este tipo de modelo).

## Casos de uso

- **Generación de ilustraciones en GPUs de consumo**: las variantes `int-compact` (1,47–2,06 GiB) y `int-balanced` (1,94–2,71 GiB) permiten ejecutar modelos de 2B y 2,9B en tarjetas de 6–8 GB de VRAM, con el ajuste `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024` o `2048` para reducir el área de trabajo hasta ~100 MB.
- **Prototipado en ComfyUI**: el uso de `Load Diffusion Model` con `weight_dtype = default` y `Shift = 3.0` permite integrar los puntos de control en flujos de trabajo ya existentes sin instalar plugins extra.
- **Producción con Forge-Neo y LoRA**: la combinación de `sd-forge-neo-BetterLoRAforQuantized` y el modo `Automatic (Bypassed LoRA)` evita la ralentización de ~1,7× que introduce el uso de LoRA en fp16 sobre modelos cuantizados.
- **Despliegue en equipos con VRAM ajustada**: la opción `int-fast` con W4A4 sobre TensorCore está orientada a latencia mínima; la model card reporta una reducción del 31 % en el modelo de 2,9B.
- **Flujos de turbo y estilización**: las variantes Turbo V1.2b y Aesthetic V1.1 ofrecen puntos de control específicos para generación rápida y resultados estéticos, cuantizados en los mismos cuatro niveles.
- **Integración con codificadores de texto alternativos**: la model card enlaza bridges propios, como `Qwen3-0.6B-to-4B-TextEncoder` y `QwenVAE-to-PixelDecoder`, para sustituir los ficheros auxiliares oficiales `qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, FID, CLIP score u otros) en la información disponible. La model card sí reporta métricas de fidelidad de reconstrucción (dB y MAE) para las variantes cuantizadas:

| Variante | Metrica reportada |
|---|---|
| 2B `int-quality` | 22,2–24,3 dB |
| 2B `int-balanced` | 20,82–21,20 dB |
| 2B `int-compact` Aesthetic | U = 18,99 dB |
| 2B `int-compact` Base | 18,93 dB / U = 19,64 dB |
| 2B `int-compact` Turbo | 20,04 dB (1,47 GiB) |
| 2,9B `int-quality` | 23,55 dB / MAE 7,45 |
| 2,9B `int-balanced` | 21,94 dB / Unseen 23,40 dB |
| 2,9B `int-compact` | 19,30 dB / U = 20,39 / Min = 16,28 |
| EXL3 Trellis Turbo (20 semillas) | 22,14–22,24 dB / floor 16,86–17,65 dB |
| EXL3 Trellis 2,9B (10 semillas) | 22,22–22,74 dB / V4 32,40–32,41 |

## Requisitos de hardware

- **GPU**: NVIDIA con CUDA, arquitectura Turing (RTX 20xx) o superior. La model card indica que INT8/INT4 no funcionan en CPU, MPS ni XPU.
- **VRAM**: los pesos cuantizados van de 1,47 GiB (`int-compact` 2B Turbo) a 3,45 GiB (`int-quality` 2,9B), más el área de trabajo de descompresión INT8 por bloques (valor por defecto 4096) y los ficheros auxiliares (Qwen text encoder y VAE).
- **Tarjetas de 6–8 GB**: la model card sugiere usar `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024` o `2048` para ahorrar hasta ~100 MB de VRAM de área de trabajo con impacto mínimo en velocidad.
- **Despliegue**: ComfyUI y Forge-Neo, ambos con `comfy-kitchen >= 0.2.43`; la edición EXL3 requiere `sd-forge-neo-EXL-Loader`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- **Latencia**: la variante `int-fast` (W4A4) reporta una reducción del 31 % de latencia en el modelo de 2,9B. No hay otros datos de throughput.

## Comparativa con modelos similares

No se dispone de comparaciones con otros modelos de texto a imagen cuantizados en la información proporcionada. La comparación interna entre niveles del propio repositorio es la siguiente:

| Nivel | Tamano 2B | Tamano 2,9B | Precision dominante | Perfil |
|---|---|---|---|---|
| `int-quality` | ~2,52 GiB | ~3,45 GiB | BF16 + INT8 | Fidelidad máxima |
| `int-balanced` | ~1,94 GiB | ~2,71 GiB | INT8 + W6A8 | Uso diario recomendado |
| `int-compact` | ~1,47–1,55 GiB | ~2,06 GiB | INT8 + W4A8 + W5/W6A8 | Menor VRAM |
| `int-fast` | ~1,94 GiB | ~2,71 GiB | INT8 + W4A4 | Latencia mínima |

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; no se puede confirmar el uso comercial sin consultar la licencia del modelo base `circlestone-labs/Anima`.
- No se indican sesgos conocidos ni riesgo de alucinación específicos.
- El modelo requiere ficheros auxiliares externos (`qwen_3_06b_base.safetensors` y `qwen_image_vae.safetensors`, o los bridges propios) para funcionar.
- El soporte INT8/INT4 depende de CUDA; CPU, MPS y XPU no están soportados.
- En ComfyUI se recomienda no forzar `fp8` ni `fp16` en `Load Diffusion Model`; hacerlo puede degradar la calidad.
- Los LoRA en fp16 sobre modelos cuantizados pueden ralentizar hasta 1,7× si no se usa el modo bypass descrito.
- La variante Anima 2.9B Preview V1 es no oficial y no está publicada por el autor del modelo base.
- Los datos de calidad reportados son métricas de reconstrucción (dB, MAE) y no métricas estándar de evaluación de generación de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Cargador EXL3 para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Extensión LoRA para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Bridge Qwen3 0.6B a 4B: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Decodificador rápido QwenVAE: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
