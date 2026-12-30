# NekoPatsu/Anima-Dynamic-Quant

## Resumen

Anima Dynamic Quant es una colección de cuantizaciones de precisión mixta y calibradas por activación para la familia de modelos de generación de texto-a-imagen **Anima** (base oficial 2B Base, Aesthetic V1.1 y Turbo V1.2b, además de una versión no oficial de 2,9B en preview). La publica NekoPatsu y se construye sobre el modelo base `circlestone-labs/Anima`, con licencia no especificada en la información disponible.

El problema que resuelve es la huella de memoria y el coste de inferencia en GPU de consumo: parte del peso en BF16 y aplica capas GPTQ INT8, W6A8, W5A8, W4A8 y W4A4 según la sensibilidad de cada capa, con rotación Hadamard (ConvRot-256) y asignación de precisión por programación dinámica. Los distintos niveles reducen el tamaño entre un 35 % y un 60 % respecto a BF16, e incluyen variantes con formato nativo `comfy-kitchen` (ComfyUI) y EXL3 Trellis (Forge-Neo, ExLlamaV3).

Es relevante porque permite ejecutar modelos de difusión de 2B y 2,9B en GPU NVIDIA de gama media con kernels INT8/INT4 en TensorCore, sin plugins de compresión externos, y porque documenta con métricas PSNR/MAE por configuración el compromiso entre fidelidad, tamaño y latencia (por ejemplo, `int-balanced` reduce a menos del 50 % del tamaño manteniendo 20,82-21,20 dB en 2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión texto-a-imagen Anima (arquitectura interna no detallada en la información disponible); text encoder Qwen3 0,6B y VAE Qwen-Image |
| Parametros totales | 2B (Base V1.0, Aesthetic V1.1, Turbo V1.2b); 2,9B (Preview V1, no oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un pipeline texto-a-imagen difusión) |
| Tipos de cuantizacion | BF16 + GPTQ INT8; W6A8 (g=64); W5A8/W6A8 (g=64); W4A8 (g=32); ConvRot-W4A4; EXL3 Trellis; rotación Hadamard ConvRot-256 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (layouts nativos `comfy-kitchen`; variantes EXL3 para Forge-Neo/ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo es un pipeline de difusión texto-a-imagen derivado de `circlestone-labs/Anima`. El trabajo de NekoPatsu no reentrena el modelo, sino que cuantiza los pesos mediante una combinación de GPTQ con rotación Hadamard (ConvRot-256), calibración de activaciones y asignación de sensibilidad por capa mediante programación dinámica de extremo a extremo. El resultado son niveles de precisión por capa (BF16 como anclaje, INT8, W6A8, W5A8, W4A8 y W4A4), con tamaños desde unos 1,47 GiB (`int-compact` en Turbo 2B) hasta 3,45 GiB (`int-quality` en 2,9B).

Las variantes `int-fast` usan mezcla ternaria W4A4 en TensorCore para minimizar la latencia (reportan un -31 % en 2.9B), mientras que `int-balanced` y `int-compact` evitan capas W4A4 y W3 y penalizan menos la fidelidad. La edición EXL3 Trellis añade cuantización de tipo Trellis para Forge-Neo (ExLlamaV3), con tamaños de 1,45 GiB (Turbo) y 2,05 GiB (2.9B). No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni RLHF/DPO.

## Capacidades

- Generación de imágenes a partir de texto (pipeline `text-to-image`) con tres estilos: Base, Aesthetic y Turbo.
- Versiones Turbo pensadas para generación rápida con pocos pasos y `Shift = 3.0`.
- Compatibilidad con LoRA, incluyendo un modo de bypass cuantizado (Forge-Neo con `sd-forge-neo-BetterLoRAforQuantized` y ComfyUI con `Load LoRA (Bypass, Model Only)`).
- Compatibilidad directa con ComfyUI (`Load Diffusion Model`, `weight_dtype = default`) y Forge-Neo sin nodos personalizados ni `bitsandbytes`.
- Carga de EXL3 Trellis en Forge-Neo mediante el plugin `sd-forge-neo-EXL-Loader`.
- Encoders y VAE auxiliares intercambiables: `qwen_3_06b_base.safetensors` o el puente `Qwen3-0.6B-to-4B-TextEncoder`; `qwen_image_vae.safetensors` o `QwenVAE-to-PixelDecoder`.
- Ajuste de memoria para VRAM limitada mediante `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N` (1024 o 2048) para reducir picos de workspace.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo con 6-8 GB de VRAM: usar `int-compact` (1,47-1,55 GiB en 2B) con `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024` para reducir el workspace de decodificación INT8.
- Producción de arte conceptual en equipo con RTX 4090 o similar: `int-balanced` (<50 % de BF16 con 20,82-21,20 dB) como configuración diaria si se busca equilibrio entre velocidad y fidelidad.
- Flujos con LoRA de personaje o estilo sobre checkpoints cuantizados: instalar `BetterLoRAforQuantized` en Forge-Neo o usar `Load LoRA (Bypass, Model Only)` en ComfyUI para evitar la pérdida de precisión sub-LSB y la ralentización de 1,7× de un LoRA en fp16.
- Generación rápida en bucle con Turbo V1.2b: emplear `anima-turbo-v1.2b-int-compact` o la variante EXL3 (`1,45 GiB`, PSNR 22,14-22,24 dB en 20 seeds) para prototipado iterativo.
- Entornos con VAE o encoder Qwen3 propios: sustituir `qwen_image_vae.safetensors` por `QwenVAE-to-PixelDecoder` y `qwen_3_06b_base` por `Qwen3-0.6B-to-4B-TextEncoder` sin re-descargar los 65,9 GB del repo completo.
- Evaluación comparativa de métodos de cuantización en difusión: los archivos permiten reproducir la comparación entre GPTQ INT8, W6A8, W4A8 y W4A4 midiendo PSNR/MAE y latencia en la misma pipeline.

## Benchmarks y rendimiento

| Configuración | Tamaño | Métricas reportadas |
|---|---|---|
| Aesthetic V1.1 `int-balanced` | ~1,94 GiB | mejora del suelo de peor caso de +6,22 dB |
| Turbo V1.2b 20 seeds `int-quality` | ~2,52 GiB | 22,2-24,3 dB |
| Turbo V1.2b EXL3 Trellis | 1,45 GiB | 22,14-22,24 dB (suelo 16,86-17,65 dB) |
| 2.9B Preview `int-quality` | 3,45 GiB | 23,55 dB / MAE 7,45 |
| 2.9B Preview `int-balanced` | ~2,71 GiB | 21,94 dB; conjunto no visto 23,40 dB |
| 2.9B Preview `int-compact` | 2,06 GiB | 19,30 dB; no visto 20,39; mínimo 16,28 |
| 2.9B Preview EXL3 Trellis | 2,05 GiB | 22,22-22,74 dB (V4: 32,40-32,41) |
| Turbo V1.2b `int-compact` | 1,47 GiB | 20,04 dB |
| Base V1.0 `int-compact` | 1,55 GiB | 18,93 dB (no visto 19,64) |
| Aesthetic V1.1 `int-compact` | 1,55 GiB | no visto 18,99 |
| `int-fast` (2.9B) | ~2,71 GiB | -31 % de latencia |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con CUDA; se recomienda RTX 20-series (Turing) o posterior. Los kernels INT8/INT4 no funcionan en CPU, MPS ni XPU.
- VRAM estimada: el checkpoint ocupa entre 1,45 GiB (`int-compact` Turbo) y 3,45 GiB (`int-quality` 2,9B); hay que sumar el text encoder Qwen3 0,6B (o el puente a 4B, mayor), el VAE y el workspace de decodificación INT8 (por defecto 4096, reducible a 1024-2048 con `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N`, con hasta ~100 MB menos de pico).
- Cabe en GPU de consumo de 6-8 GB con `int-compact` y el chunk reducido; en RTX 4090 o superior caben todas las variantes, incluida `int-quality` de 2,9B con margen amplio.
- Despliegue: ComfyUI con `comfy-kitchen >= 0.2.43`; Forge-Neo (con `sd-forge-neo-EXL-Loader` para EXL3); no requiere nodos personalizados ni `bitsandbytes`.
- Latencia y throughput: no disponibles salvo el dato de `int-fast` (-31 % en 2.9B frente a las variantes de calidad).

## Comparativa con modelos similares

| Modelo | Parametros | Tamaño cuantizado | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima Dynamic Quant (`int-balanced`) | 2B / 2,9B | 1,94 / 2,71 GiB | <50 % de BF16 | No disponible | Hugging Face (NekoPatsu) |
| Anima BF16 original (`circlestone-labs/Anima`) | 2B / 2,9B | ~4-6 GiB | 100 % | No disponible | Hugging Face |
| SVDQ r128 (referencia citada por el autor) | 2B | no disponible | comparado con `int-compact` | No disponible | No disponible |

La model card menciona que `int-compact` rivaliza y supera a SVDQ r128 en tamaño y métricas, pero no se han encontrado otros modelos comparables con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está especificada; antes de uso comercial es imprescindible consultar la licencia del modelo base `circlestone-labs/Anima`.
- Solo funciona en GPU NVIDIA con CUDA; no hay soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- Se requiere `comfy-kitchen >= 0.2.43`; no forzar `weight_dtype = fp8` o `fp16` en ComfyUI.
- Los LoRA sobre checkpoints cuantizados pueden degradar la calidad o ralentizar 1,7× si se usan en fp16 sin las herramientas de bypass recomendadas.
- Las variantes `int-fast` (W4A4) tienen menor fidelidad y no son adecuadas cuando la precisión de imagen es crítica.
- Las cifras de PSNR/MAE son autoinformadas por el autor y proceden de seeds específicos (10 o 20 según el caso), no de benchmarks estándar de generación de imagen.
- La versión 2.9B es una preview no oficial; puede haber cambios o retirada del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Plugin EXL3 para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-EXL-Loader
- Extensión LoRA para checkpoints cuantizados: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
- Puente text encoder Qwen3 0,6B a 4B: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- VAE a decoder de píxeles: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- README en chino: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant/blob/main/README_zh.md
