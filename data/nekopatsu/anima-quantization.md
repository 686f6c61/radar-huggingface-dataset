# NekoPatsu/Anima-Quantization

## Resumen

Anima-Quantization es un repositorio de cuantizaciones personalizadas de precisión mixta para la familia de modelos de generación de imágenes **Anima** (desarrollada por circlestone-labs), publicadas por el usuario NekoPatsu. El paquete cubre las variantes oficiales Base V1.0, Aesthetic V1.1 y Turbo V1.2b (todas de aproximadamente 2.000 millones de parámetros) más una variante no oficial de 2,9B en estado de preview. El objetivo es reducir la huella de memoria y acelerar la inferencia en GPU de consumo sin perder fidelidad visual apreciable respecto a los pesos en BF16.

La propuesta técnica combina rotación Hadamard (ConvRot-256), GPTQ con calibración de activaciones, asignación de precisión mixta guiada por análisis de sensibilidad extremo a extremo y diseños nativos de `comfy-kitchen`. Se ofrecen cuatro niveles: `int-quality`, `int-balanced` (recomendado), `int-compact` e `int-fast`, que reducen el tamaño entre un 35 % y un 62 % respecto a los pesos BF16 y mantienen el flujo de trabajo estándar en ComfyUI y Forge-Neo sin plugins adicionales más allá de `comfy-kitchen >= 0.2.43`.

La relevancia actual reside en que permite ejecutar un modelo de difusión texto-a-imagen de 2B/2.9B en GPU NVIDIA Turing o superiores con 6-8 GB de VRAM efectivos, algo poco común en cuantizaciones de modelos de difusión que suelen degradar la calidad por debajo de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen (no se especifica la arquitectura interna; el modelo base es circlestone-labs/Anima) |
| Parametros totales | 2B (Base/Aesthetic/Turbo) y 2.9B (preview) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, INT8 (ConvRot-GPTQ), W6A8 (g=64), W5A8 (g=64), W4A8 (g=32), W4A4 (ConvRot), precisiones mixtas |
| Idiomas soportados | no disponible (los prompts se gestionan mediante el codificador Qwen3-0.6B/4B del modelo base) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con layouts nativos de comfy-kitchen) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo, sino que cuantiza el modelo base `circlestone-labs/Anima`, un modelo de difusión texto-a-imagen de aproximadamente 2.000 millones de parámetros (y una variante no oficial de 2,9B). El procedimiento de cuantización aplica una rotación Hadamard de bloque denominada **ConvRot-256**, seguida de calibración de activaciones mediante GPTQ (variante SafeD008) y una asignación de precisión mixta por capa guiada por un análisis de sensibilidad extremo a extremo (DP, *dynamic programming*). El resultado se serializa en layouts propios del proyecto `comfy-kitchen`, por lo que no requiere plugins externos como `bitsandbytes`.

Cada nivel de cuantización aplica una mezcla distinta. `int-quality` mantiene capas BF16 y bloques INT8 (ConvRot-GPTQ), sin pesos por debajo de 8 bits. `int-balanced` incorpora también bloques W6A8 con grupo 64 pero evita W4 y W5. `int-compact` introduce W4A8 con grupo 32 y W5/W6A8 con grupo 64, manteniendo anclas BF16. `int-fast` incorpora W4A4 (precisión ternaria pura en Tensor Cores) pensado para minimizar latencia. El codificador de texto puede ser el `qwen_3_06b_base.safetensors` oficial o un puente Qwen3-0.6B a 4B publicado por el mismo autor, y el VAE puede ser el `qwen_image_vae.safetensors` o un decodificador rápido QwenVAE-to-PixelDecoder.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline `text-to-image`).
- Cuantización en precisión mixta (BF16, INT8, W6A8, W5A8, W4A8, W4A4) con calibración de activaciones.
- Ejecución en ComfyUI y Forge-Neo mediante layouts nativos de `comfy-kitchen` sin plugins adicionales.
- Compatibilidad con LoRA (a través del nodo integrado de ComfyUI o de la extensión `sd-forge-neo-BetterLoRAforQuantized`).
- Variantes de estilo específicas: Base V1.0, Aesthetic V1.1 y Turbo V1.2b (esta última optimizada para pasos reducidos de muestreo).
- Soporte para modelos de 2,9B en preview.
- Inferencia optimizada mediante GPU NVIDIA CUDA (Turing, RTX 20-series o posterior).

## Casos de uso

- **Despliegue en GPU de consumo con VRAM limitada**: utilizar `int-compact` (~1,47-1,55 GiB en 2B) o `int-balanced` (~1,94 GiB) permite ejecutar Anima en tarjetas de 6-8 GB sin necesidad de técnicas de offloading pesadas, manteniendo calidad visual en el rango de 18,9-21,9 dB de PSNR (medido en las tablas del autor).
- **Generación interactiva en ComfyUI**: gracias al layout nativo de `comfy-kitchen`, el modelo se carga con el nodo `Load Diffusion Model` estándar (`weight_dtype = default`, `Shift = 3.0`) y sin plugins adicionales, lo que reduce la fricción en flujos de trabajo ya existentes.
- **Prototipado rápido con Turbo V1.2b**: la variante Turbo combinada con `int-quality` o `int-balanced` permite generar imágenes con menos pasos de muestreo manteniendo calidad (`20,04 dB` en `int-compact` para Turbo, según el autor).
- **Producción con Forge-Neo**: integración mediante la extensión `sd-forge-neo-BetterLoRAforQuantized` que evita el slowdown de 1,7× típico de LoRA en fp16 sobre checkpoints cuantizados.
- **Ajuste de estilo con LoRA de personaje**: el soporte de `Load LoRA (Bypass, Model Only)` en ComfyUI permite mantener velocidad cuantizada INT8 sin truncar pesos BF16 ni introducir pérdida sub-LSB.
- **Ajuste fino de espacio de memoria en GPUs de 6-8 GB**: configurando `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024` o `2048` se reduce el workspace INT8 en hasta ~100 MB, permitiendo encajar variantes `int-balanced` o `int-compact` en equipos con VRAM muy justa.
- **Evaluación comparativa de métodos de cuantización**: el repositorio incluye múltiples variantes (`quality`, `balanced`, `compact`, `fast`) sobre las mismas bases, lo que permite medir empíricamente el compromiso entre fidelidad y velocidad.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (PSNR en dB en 2B y 2.9B, y MAE para el 2.9B):

| Variante | Tamano 2B | Tamano 2.9B | 2B (metricas) | 2.9B (metricas) |
|---|---|---|---|---|
| `int-quality` | ~2,52 GiB | ~3,45 GiB | 22,2-24,3 dB | 23,55 dB / MAE 7,45 |
| `int-balanced` | ~1,94 GiB | ~2,71 GiB | 20,82-21,20 dB | 21,94 dB (Unseen 23,40 dB) |
| `int-compact` | ~1,47-1,55 GiB | ~2,06 GiB | 20,04 dB (Turbo 1,47G); 18,93 dB (Base 1,55G); U=18,99 (Aesthetic) | 19,30 dB / U=20,39 / Min=16,28 |
| `int-fast` | ~1,94 GiB | ~2,71 GiB | no especificado | -31 % latencia frente a `int-balanced` |

El autor indica ademas que `int-balanced` ofrece `+6,22 dB` de suelo en el peor caso sobre Aesthetic V1.1, y que `int-compact` supera a `int-fast` con 380-650 MB menos de peso. Tambien afirma que `int-quality` iguala o supera a FP16 completo con mayor velocidad. El ahorro de memoria frente a BF16 es inferior al 65 % (quality), inferior al 50 % (balanced y fast) y del 38-40 % (compact). No se han publicado resultados de benchmarks estandar (MMLU, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada (2B, sin overhead de runtime)**: ~2,52 GiB (`int-quality`), ~1,94 GiB (`int-balanced`/`int-fast`), ~1,47-1,55 GiB (`int-compact`). Para 2,9B: ~3,45 GiB / ~2,71 GiB / ~2,06 GiB respectivamente.
- **GPU recomendadas**: NVIDIA CUDA con arquitectura Turing (RTX 20-series) o posterior. Los kernels INT8/INT4 no están soportados en CPU, MPS ni XPU.
- **Cabe en GPU consumer**: si, incluidas RTX 2060/3060 de 6-8 GB con `int-compact` o `int-balanced` (con `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024/2048` para reducir el workspace INT8 en hasta ~100 MB).
- **Opciones de despliegue**: ComfyUI (nodo `Load Diffusion Model` con `weight_dtype = default`), Forge-Neo. Requiere `comfy-kitchen >= 0.2.43` (`pip install -U comfy-kitchen`). No requiere `bitsandbytes` ni plugins adicionales.
- **Latencia y throughput**: el autor reporta que `int-fast` consigue un -31 % de latencia en 2.9B respecto a variantes mas conservadoras. No se publican latencias absolutas por imagen ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / formato | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| **Anima-Quantization (este repo)** | 2B / 2.9B cuantizados | safetensors con layout comfy-kitchen; INT8/INT4/W4A4 | no disponible | Hugging Face (NekoPatsu/Anima-Quantization) | Cuantizaciones de Anima para ComfyUI/Forge-Neo |
| **circlestone-labs/Anima (modelo base)** | 2B (oficial) / 2.9B preview | BF16 sin cuantizar | no disponible | Hugging Face | Modelo de referencia sin cuantizar; mayor huella de memoria |
| **SVDQ r128 (referencia citada por el autor)** | 2B | cuantizacion SVD | no disponible | no disponible | Cita el autor como rival de `int-compact`; no se dan mas detalles en la informacion disponible |
| **FP16 completo de Anima** | 2B | FP16 | no disponible | Hugging Face (modelo base) | Referencia de fidelidad; `int-quality` afirma igualarlo o superarlo |

## Limitaciones y advertencias

- **Plataforma**: solo GPU NVIDIA CUDA (Turing o posterior). Sin soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- **Licencia**: no disponible. No se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base `circlestone-labs/Anima` antes de desplegar en produccion.
- **Idiomas**: no se especifican en la model card; la cobertura linguistica depende del codificador Qwen3-0.6B/4B del modelo base, no del cuantizador.
- **Dependencias**: requiere `comfy-kitchen >= 0.2.43`; versiones anteriores pueden no cargar los layouts.
- **LoRA**: los LoRA en fp16 pueden provocar ralentizacion de hasta 1,7× o truncamiento BF16 en `lowvram`; el autor recomienda usar el nodo `Load LoRA (Bypass, Model Only)` en ComfyUI o la extension `sd-forge-neo-BetterLoRAforQuantized` en Forge-Neo.
- **Rendimiento por debajo de 8 bits**: `int-compact` usa W4A8 (grupo 32) y pierde fidelidad medida (`18,93 dB` en Base frente a `20,82-21,20 dB` de `int-balanced`); `int-fast` usa W4A4 y prioriza velocidad sobre calidad.
- **Variante 2.9B**: etiquetada como preview no oficial; no se garantiza estabilidad ni continuidad de soporte.
- **Riesgo de alucinacion visual**: inherente a modelos de difusion texto-a-imagen; el cuantizador no lo mitiga.
- **Metricas del autor**: todos los numeros de PSNR/MAE provienen de mediciones del propio autor; no hay evaluacion independiente publicada en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Anima-Quantization
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Puente Qwen3-0.6B a 4B (codificador de texto): https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Decodificador QwenVAE-to-PixelDecoder: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Extension LoRA para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- README en chino: ./README_zh.md (relativo al repositorio)
- Archivo V1 historico: ./Old_V1 (relativo al repositorio)
