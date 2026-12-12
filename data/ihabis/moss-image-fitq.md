# IHaBiS/MOSS-Image-FITQ

## Resumen

MOSS-Image-FITQ es una colección de versiones cuantizadas del modelo de difusión MOSS-Image, publicada por el usuario IHaBiS. El objetivo es reducir el peso del modelo original (9,47 GiB en BF16) para que pueda ejecutarse en GPUs de consumo con VRAM limitada, manteniendo la mayor fidelidad visual posible. Se ofrecen dos variantes de cuantización: FITQ 1.0 (trellis quantization con Block LDLQ, 4,34 bpw) e INT8-ConvRot + LDLQ sobre 168 capas.

El paquete incluye las variantes SFT (afinada) y Base del modelo original OpenMOSS-Team/MOSS-Image, empaquetadas como archivos `safetensors` de un solo fichero para su uso directo en ComfyUI. La variante FITQ reduce el tamaño a unos 3,01 GiB (31,7 % del original), mientras que la INT8-ConvRot LDLQ ocupa 5,04 GiB (53,2 %). Ambas están pensadas para el nodo `UNETLoader` de ComfyUI, con la salvedad de que la FITQ requiere el nodo personalizado ComfyUI-FITQ.

La relevancia de esta ficha radica en que permite desplegar un modelo de difusión de imagen de gama alta en hardware modesto (se reportan pruebas en una RTX 3050 de 4 GB) sin renunciar por completo a la calidad, a costa de una pérdida medible en PSNR y SSIM respecto al BF16. La licencia Apache-2.0 del modelo base y de la herramienta de cuantización facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (no se detalla la arquitectura interna en la información disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen) |
| Tipos de cuantizacion | FITQ 1.0 (trellis, Block LDLQ, 4,34 bpw); INT8-ConvRot + LDLQ (168 capas) |
| Idiomas soportados | No disponible (modelo texto-a-imagen; el text encoder es Qwen3.5 9B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (single-file, `diffusion-single-file`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo de difusión MOSS-Image original; solo se indica que es un modelo de difusión para generación de imágenes y que el codificador de texto asociado es `qwen3.5_9b_w4a8_gptq` (con alternativas `int8_convrot` y `bf16`), junto con el VAE `flux2-vae` (o su variante `flux2-vae_small`). El modelo base procede de OpenMOSS-Team (variantes Base y SFT) y de Comfy-Org/MOSS-Image.

El trabajo de este repositorio no consiste en entrenar, sino en cuantizar. Se aplican dos esquemas: FITQ 1.0, que usa trellis quantization con Block LDLQ a 4,34 bits por peso, e INT8-ConvRot + LDLQ, que combina rotación Hadamard regular con cuantización INT8 y LDLQ en 168 capas. La herramienta de cuantización es ComfyUI-FITQ, que implementa la especificación FITQ 1.0 de Morrowmake. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o DPO, ya que el modelo es de difusión y no de lenguaje.

## Capacidades

- Generación de imágenes texto-a-imagen a partir de prompts, usando el pipeline de difusión de MOSS-Image.
- Dos variantes de fidelidad: SFT (afinada) y Base, cada una en formato FITQ 1.0 e INT8-ConvRot LDLQ.
- Integración nativa con ComfyUI mediante el nodo `UNETLoader` para los archivos `safetensors`.
- Compatibilidad con SnapRef Moss (`ComfyUI-SnapRef-Moss`) y con LoRAs en la variante FITQ.
- Compatibilidad con `SkipLayerGuidanceDiTSimple` (verificado en ambas variantes).
- Ejecución en GPUs de consumo con poca VRAM (reportado en RTX 3050 de 4 GB).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo, al tratarse de un modelo de imagen.

## Casos de uso

- Generación de imágenes en equipos con GPU de 4-8 GB: la variante FITQ (3,01 GiB) permite ejecutar MOSS-Image en una RTX 3050 de 4 GB, algo inviable con el BF16 de 9,47 GiB. Adecuado para prototipado local sin cloud.
- Flujos de trabajo en ComfyUI con LoRAs y SnapRef: la variante FITQ es compatible con LoRAs y con SnapRef Moss, lo que permite personalizar estilos y composiciones manteniendo la reducción de memoria.
- Producción con requisitos de fidelidad alta: la variante INT8-ConvRot LDLQ (5,04 GiB, 28,92 dB PSNR) ofrece mayor calidad que FITQ (23,81 dB) a cambio de más VRAM, adecuada cuando la fidelidad visual es prioritaria.
- Despliegue en estaciones de trabajo con RTX 30/40/50: la FITQ requiere GPU SM80/SM86 o superior y el nodo ComfyUI-FITQ, sin necesidad de `nvcc`, lo que simplifica la instalación en entornos de desarrollo.
- Ahorro de RAM en pipelines de imagen a 1024×1024: con `SkipLayerGuidanceDiTSimple(22)` se reportan 9,27 GiB menos de RAM frente a BF16, útil en servidores con memoria limitada.
- Iteración rápida en investigación de difusión: al reducir el peso y el tiempo por paso (5,161 s/it en FITQ, 4,669 s/it en INT8 en RTX 3050), facilita barridos de hiperparámetros y comparativas de prompts.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (SFT, 1024×1024, 16 pasos, CFG 2,5, sampler `er_sde`/`simple`, en RTX 3050 4 GB):

| Variante | Tamano | vs BF16 (9,47 GiB) | KSampler | RAM pico | PSNR / WinSSIM vs BF16 |
|---|---:|---:|---:|---:|---|
| SFT FITQ 1.0 (balanced, Block LDLQ, 4,34 bpw) | 3,01 GiB | 31,7 % | 5,161 s/it (84,91 s) | 11,38 GiB | 23,81 dB / 0,8788 |
| SFT INT8-ConvRot + LDLQ (168 capas) | 5,04 GiB | 53,2 % | 4,669 s/it (78,08 s) | 13,24 GiB | 28,92 dB / 0,9524 |
| Base FITQ 1.0 | ~3,01 GiB | ~31,7 % | No disponible (en subida) | No disponible | No disponible |
| Base INT8-ConvRot + LDLQ | ~5,04 GiB | ~53,2 % | No disponible (en subida) | No disponible | No disponible |

No se han publicado resultados de benchmarks estándar (FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: la variante FITQ (3,01 GiB de pesos) se ha ejecutado en una RTX 3050 de 4 GB; la INT8-ConvRot LDLQ (5,04 GiB) requiere algo más de VRAM. El pico de RAM del sistema reportado es de 11,38 GiB (FITQ) y 13,24 GiB (INT8).
- GPU recomendadas: RTX 30/40/50 series (SM80/SM86 o superior) para la variante FITQ, que requiere el nodo ComfyUI-FITQ. La INT8-ConvRot LDLQ es formato nativo de ComfyUI y no exige nodo extra.
- Cabe en GPU de consumo: sí, se reporta funcionamiento en RTX 3050 de 4 GB con la variante FITQ.
- Opciones de despliegue: ComfyUI (nodo `UNETLoader`), con text encoder Qwen3.5 9B (`w4a8_gptq`, `int8_convrot` o `bf16`) y VAE `flux2-vae` o `flux2-vae_small`.
- Latencia y throughput: 5,161 s/it (FITQ) y 4,669 s/it (INT8) en RTX 3050 a 1024×1024 con 16 pasos; tiempos totales de 84,91 s y 78,08 s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-FITQ (SFT, FITQ 1.0) | No disponible | No aplica | 23,81 dB PSNR / 0,8788 WinSSIM vs BF16 | Apache-2.0 | Hugging Face, ComfyUI |
| MOSS-Image-FITQ (SFT, INT8-ConvRot LDLQ) | No disponible | No aplica | 28,92 dB PSNR / 0,9524 WinSSIM vs BF16 | Apache-2.0 | Hugging Face, ComfyUI |
| MOSS-Image original BF16 | No disponible | No aplica | Referencia (9,47 GiB) | Apache-2.0 | OpenMOSS-Team / Comfy-Org |

No se dispone de datos de otros modelos de difusión cuantizados comparables en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de calidad respecto al BF16: la variante FITQ presenta 23,81 dB PSNR y 0,8788 WinSSIM, lo que implica diferencias visuales perceptibles; la INT8-ConvRot LDLQ es más fiel (28,92 dB / 0,9524) pero ocupa más.
- La variante FITQ requiere instalar el nodo personalizado ComfyUI-FITQ y una GPU SM80/SM86 o superior; no funciona en GPUs más antiguas.
- Las variantes Base estaban aún en proceso de subida en el momento de la información, por lo que no hay benchmarks ni datos de rendimiento para ellas.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo original en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base OpenMOSS-Team/MOSS-Image y del VAE/text encoder asociados.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente de los resultados reportados.
- No se detalla la arquitectura interna ni el número de parámetros del modelo de difusión, lo que limita la comparación técnica con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/IHaBiS/MOSS-Image-FITQ
- Modelo base OpenMOSS-Team/MOSS-Image-Base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo Comfy-Org/MOSS-Image: https://huggingface.co/Comfy-Org/MOSS-Image
- Repositorio ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- Benchmarks ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ/blob/main/docs/BENCHMARKS.md
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
