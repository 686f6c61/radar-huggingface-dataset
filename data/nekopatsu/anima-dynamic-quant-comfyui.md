# NekoPatsu/Anima-Dynamic-Quant-ComfyUI

## Resumen

Anima Dynamic Quant V2 es una colección de cuantizaciones de precisión mixta calibradas con activaciones para los modelos de generación de imágenes Anima (base oficial de 2B en sus variantes Base V1.0, Aesthetic V1.1 y Turbo V1.2b, más un preview no oficial de 2,9B). La desarrolla el usuario NekoPatsu y se distribuye a través de Hugging Face como pesos `.safetensors` listos para cargar en ComfyUI o Forge-Neo con el plugin nativo `comfy-kitchen`.

El problema que resuelve es el de ejecutar modelos de difusión de texto-a-imagen de 2 a 2,9B de parámetros en GPU de consumo con VRAM limitada sin sacrificar fidelidad visual ni velocidad. En lugar de una cuantización uniforme, ofrece cuatro niveles (`int-quality`, `int-balanced`, `int-compact` e `int-fast`) que reducen el peso entre un 65 % y un 38 % respecto a BF16, con mezclas de precisión específicas (BF16 + INT8, W6A8, W5A8, W4A8 o W4A4) según el compromiso calidad/velocidad deseado.

Es relevante ahora porque la cuantización personalizada mediante rotación Hadamard y GPTQ permite que modelos de difusión con text encoder Qwen3 de 0,6B (ampliables a 4B) se ejecuten en GPUs Turing o posteriores de 6 a 8 GB, sin plugins de compresión externos ni `bitsandbytes`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen (pipeline text-to-image) con text encoder Qwen3 y VAE Qwen Image; cuantizacion GPTQ con rotacion Hadamard ConvRot-256 y asignacion DP por sensibilidad |
| Parametros totales | 2B (Base V1.0, Aesthetic V1.1, Turbo V1.2b) y 2,9B (preview no oficial) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8, W6A8, W5A8, W4A8, W4A4, GPTQ, ConvRot-256; mezclas BF16 + INT8 + W6A8 (`int-balanced`), W4A8 g=32 + W5/W6A8 g=64 + INT8 (`int-compact`), BF16 + INT8 + W4A4 (`int-fast`) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (layouts nativos `comfy-kitchen`) |

## Arquitectura y entrenamiento

Los modelos base Anima son modelos de difusión texto-a-imagen de 2B o 2,9B de parámetros que emplean un text encoder Qwen3 (`qwen_3_06b_base.safetensors`, ampliable a 4B mediante un puente de NekoPatsu) y un VAE Qwen Image (`qwen_image_vae.safetensors`, sustituible por un decodificador rápido QwenVAE-to-PixelDecoder). Sobre esa base, NekoPatsu aplica una cuantización dinámica de precisión mixta calibrada con activaciones: rotación Hadamard ConvRot-256 para reducir valores atípicos, GPTQ "SafeD008" para la cuantización post-entrenamiento y asignación de precisión por capas guiada por análisis de sensibilidad extremo a extremo (DP allocation).

El resultado se empaqueta en layouts nativos de `comfy-kitchen` que no requieren nodos personalizados, plugin de compresor ni `bitsandbytes`. La colección se organiza en cuatro niveles: `int-quality` (menos de 65 % del tamaño BF16, sin capas por debajo de 8 bits), `int-balanced` (menos de 50 %, sin capas de 4 ni 5 bits, mezcla BF16 + INT8 + W6A8), `int-compact` (38-40 %, sin W3 ni W4A4, con W4A8 g=32 y W5/W6A8 g=64) e `int-fast` (menos de 50 %, con W4A4 para mínima latencia). Los pesos ocupan entre 1,47 y 3,45 GiB según variante y nivel; el repo completo pesa 62,1 GB.

## Capacidades

- Generación de imágenes texto-a-imagen mediante tres variantes de la familia Anima: Base V1.0, Aesthetic V1.1 y Turbo V1.2b (esta última orientada a inferencia rápida).
- Cuantización de precisión mixta seleccionable por nivel (calidad, equilibrado, compacto, rápido) para ajustar el consumo de VRAM.
- Inferencia en ComfyUI (nodo `Load Diffusion Model` con `weight_dtype = default` y `Shift = 3.0`) y Forge-Neo.
- Compatibilidad con LoRA mediante nodos de bypass nativos (`Load LoRA (Bypass, Model Only)` en ComfyUI) o la extensión `sd-forge-neo-BetterLoRAforQuantized` en Forge-Neo, sin pérdida sub-LSB ni ralentización de 1,7×.
- Text encoder Qwen3 de 0,6B, con puente comunitario para ampliar a 4B.
- Decodificación VAE opcional acelerada mediante `QwenVAE-to-PixelDecoder`.
- No dispone de soporte para CPU, MPS ni XPU en los kernels INT8/INT4: solo GPU CUDA NVIDIA (Turing o posterior recomendada).

## Casos de uso

- Generación de ilustraciones en GPU de consumo de 6 a 8 GB: cargando `int-balanced` o `int-compact` en ComfyUI con `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024`, se reduce la VRAM pico hasta unos 100 MB y se obtiene una fidelidad de 20-22 dB en las variantes de 2B.
- Prototipado de personajes y estilos: Aesthetic V1.1 `int-compact` permite iterar prompts artísticos con menos de 1,55 GiB de pesos y sin capas W3.
- Producción con baja latencia: Turbo V1.2b `int-fast` con W4A4 ofrece la menor latencia (hasta un 31 % menos en el preview de 2,9B) para pipelines de generación masiva por lotes.
- Integración con LoRA de personajes o estilo: usando `Load LoRA (Bypass, Model Only)` en ComfyUI o la extensión BetterLoRA para Forge-Neo se mantiene la velocidad de cuantización completa sin truncado BF16.
- Despliegue en entornos con plugin mínimo: `comfy-kitchen >= 0.2.43` es la única dependencia, sin `bitsandbytes` ni nodos personalizados, lo que simplifica imágenes Docker o servidores de inferencia.
- Evaluación comparativa de cuantizaciones: los niveles quality/balanced/compact/fast permiten medir el compromiso PSNR/MAE frente a velocidad en un mismo checkpoint base con un simple cambio de archivo.

## Benchmarks y rendimiento

| Nivel | Tamano 2B / 2.9B | Precisión | Calidad (dB / MAE) |
|---|---|---|---|
| `int-quality` | ~2,52 / 3,45 GiB | BF16 + ConvRot-GPTQ INT8 | 22,2-24,3 dB (2B); 23,55 dB / MAE 7,45 (2.9B) |
| `int-balanced` | ~1,94 / 2,71 GiB | BF16 + INT8 + W6A8 g=64 | 20,82-21,20 dB (2B); 21,94 dB / no visto 23,40 dB (2.9B); +6,22 dB en peor caso en Aesthetic V1.1 |
| `int-compact` | ~1,47-1,55 / 2,06 GiB | W4A8 g=32 + W5/W6A8 g=64 + INT8 | 20,04 dB en Turbo (1,47G); 18,93 dB / U=19,64 en Base (1,55G); U=18,99 en Aesthetic (1,55G); 19,30 dB / U=20,39 / Min=16,28 en 2.9B (2,06G) |
| `int-fast` | ~1,94 / 2,71 GiB | BF16 + INT8 + W4A4 | No publicado (orientado a velocidad, -31 % de latencia en 2.9B) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto: se trata de un modelo de difusión texto-a-imagen y las métricas aportadas son de reconstrucción/calidad visual.

## Requisitos de hardware

- VRAM estimada para pesos: 1,47-1,55 GiB (`int-compact` en 2B), 1,94 GiB (`int-balanced`/`int-fast` en 2B), 2,52 GiB (`int-quality` en 2B); en 2.9B, 2,06 GiB (`int-compact`), 2,71 GiB (`int-balanced`/`int-fast`) y 3,45 GiB (`int-quality`). Añadir el text encoder Qwen3 de 0,6B y el VAE Qwen Image.
- GPUs recomendadas: cualquier NVIDIA con CUDA de arquitectura Turing (RTX 20) en adelante. En GPU de datacenter, A100, H100 o series equivalentes son adecuadas pero sobredimensionadas para un modelo de 2-2,9B.
- Cabe en GPU de consumo: sí, en 6-8 GB (p. ej. RTX 2060, 3060, 4060) con los niveles compactos y el ajuste `COMFY_KITCHEN_INT4_INT8_WEIGHT_CHUNK_N=1024`; en 8-12 GB (RTX 3070, 4070) con `int-balanced` y el text encoder ampliado.
- Opciones de despliegue: ComfyUI (con `comfy-kitchen >= 0.2.43`) o Forge-Neo. No hay soporte para CPU, MPS ni XPU en los kernels INT8/INT4.
- Latencia y throughput: no se han publicado cifras absolutas; el autor indica una reducción de latencia del 31 % para `int-fast` en el modelo de 2,9B y advierte de una ralentización de 1,7× si se aplican LoRA en fp16 sin el bypass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anima Dynamic Quant V2 (este) | 2B / 2,9B | No disponible | 18,9-24,3 dB según nivel | No disponible | Hugging Face, ComfyUI y Forge-Neo |
| Anima base BF16 (circlestone-labs/Anima) | 2B / 2,9B | No disponible | Referencia (100 % del tamaño) | No disponible | Hugging Face |
| SVDQ r128 (referencia citada por el autor) | No disponible | No disponible | Comparable a `int-compact`, según el autor | No disponible | No disponible |
| Resto de cuantizaciones de comunidades ComfyUI | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible en la ficha: conviene verificar los términos del modelo base `circlestone-labs/Anima` antes de un uso comercial.
- Los kernels INT8/INT4 requieren GPU CUDA NVIDIA Turing o posterior; no funcionan en CPU, MPS ni XPU.
- La variante de 2,9B es un preview no oficial: su calidad y estabilidad no están garantizadas como en las variantes 2B oficiales.
- Riesgo de degradación visual en niveles agresivos (`int-compact` con W4A8/W5A8 y `int-fast` con W4A4), con caídas de hasta 3-4 dB respecto a `int-quality`.
- Aplicar LoRA en fp16 sobre checkpoints cuantizados puede provocar pérdida sub-LSB y truncado BF16; hay que usar los nodos de bypass o la extensión BetterLoRA.
- Forzar `fp8` o `fp16` en el nodo `Load Diffusion Model` puede degradar la salida; debe mantenerse `weight_dtype = default` y `Shift = 3.0`.
- No se han publicado datos de sesgos, idiomas soportados ni evaluación de seguridad del modelo base.
- El repositorio ocupa 62,1 GB: el almacenamiento local necesario es considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI
- README en chino: https://huggingface.co/NekoPatsu/Anima-Dynamic-Quant-ComfyUI/blob/main/README_zh.md
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Puente Qwen3-0.6B-to-4B: https://huggingface.co/NekoPatsu/Qwen3-0.6B-to-4B-TextEncoder
- Decodificador rápido QwenVAE-to-PixelDecoder: https://huggingface.co/NekoPatsu/QwenVAE-to-PixelDecoder
- Extensión LoRA para Forge-Neo: https://huggingface.co/NekoPatsu/sd-forge-neo-BetterLoRAforQuantized
