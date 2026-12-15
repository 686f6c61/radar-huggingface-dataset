# IHaBiS/MOSS-Image-FITQ

## Resumen

MOSS-Image-FITQ es un conjunto de pesos cuantizados del modelo de difusión MOSS-Image (variantes Base y SFT) desarrollado por el usuario IHaBiS a partir de los modelos originales de OpenMOSS-Team y Comfy-Org. Su objetivo es reducir drásticamente el peso del modelo (de 9,47 GiB en BF16 a 3,01-5,04 GiB) para hacer viable la generación de imágenes texto-a-imagen en GPUs de consumo, incluso con tan solo 4 GB de VRAM.

El paquete incluye seis archivos safetensors con distintas estrategias de cuantización: FITQ 1.0 con GPTAQ o LDLQ (4,34 bits por peso), W4A8 nativo de ComfyUI con LDLQ, e INT8-ConvRot con LDLQ. La propuesta más destacada es `moss_image_sft-fitq-balanced-gptaq.safetensors` (3,01 GiB), que según el autor alcanza 24,68 dB PSNR en texto-a-imagen, superando en 3,49 dB a la variante W4A8+LDLQ y manteniendo una velocidad de 4,55 s/it en una RTX 3050 de 4 GB.

Es relevante porque demuestra que es posible ejecutar modelos de difusión de última generación en hardware muy limitado sin sacrificar excesivamente la fidelidad visual, mediante técnicas de cuantización avanzadas (GPTAQ, LDLQ, ConvRot) y compatibilidad total con ComfyUI, incluyendo variantes que no requieren nodos personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (no se especifica el tipo exacto en la información disponible) |
| Parametros totales | No disponible (peso BF16 de referencia: 9,47 GiB) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FITQ 1.0 (GPTAQ α=1.00, LDLQ bloque asimétrico, 4,34 bpw), W4A8 nativo de ComfyUI (`asym_w4a8_int8` + LDLQ), INT8-ConvRot + LDLQ (168 capas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (diffusion-single-file) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo de difusión subyacente (MOSS-Image Base/SFT). Se sabe que el modelo original fue desarrollado por OpenMOSS-Team y adaptado para ComfyUI por Comfy-Org, y que esta versión cuantizada parte de esos pesos. El proceso de cuantización emplea FITQ 1.0, una técnica de cuantización en celosía (trellis) con GPTAQ (cuantización asimétrica por bloques con optimización de α) y LDLQ (cuantización con retroalimentación de error basada en descomposición LDL). También se ofrecen variantes con ConvRot (rotación de Hadamard) y cuantización INT8 para mayor fidelidad.

El entrenamiento original del modelo base y su ajuste fino (SFT) no está documentado en la información proporcionada. Los benchmarks del autor indican que la cuantización W4A8 con LDLQ elimina el colapso brumoso típico de W4A8 RTN (de 16,70 dB a 21,19 dB, con una reducción del 50,2% en MAE), y que FITQ con GPTAQ añade otros 3,49 dB de PSNR a un tamaño menor.

## Capacidades

- Generación de imágenes texto-a-imagen (T2I) a 1024×1024 píxeles.
- Compatibilidad con SnapRef (referencia de instantánea) y SkipLayerGuidance (SLG-22).
- Soporte de LoRAs sobre el modelo cuantizado.
- Integración con ComfyUI mediante el nodo estándar `UNETLoader` (Load Diffusion Model).
- Las variantes W4A8 e INT8-ConvRot funcionan sin nodos personalizados; las variantes FITQ requieren el nodo ComfyUI-FITQ.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni otras modalidades (audio, vídeo) en la información disponible.

## Casos de uso

- **Generación de imágenes en GPUs de gama baja**: el modelo cabe en 4-8 GB de VRAM con las variantes de 3,01-3,10 GiB, permitiendo ejecutar texto-a-imagen en tarjetas como la RTX 3050 de 4 GB a 4,16-4,67 s/it, algo inviable con el modelo BF16 (9,47 GiB y 25,35 GiB de RAM pico).
- **Prototipado rápido en ComfyUI**: la variante `w4a8_ldlq` no requiere nodos personalizados y se carga con el nodo estándar `UNETLoader`, lo que simplifica la instalación en entornos de producción o demostración.
- **Flujos con SnapRef y SkipLayerGuidance**: las variantes FITQ con GPTAQ mantienen la pose, alineación ocular y composición del modelo BF16 (20,35 dB SnapRef SLG-22 frente a 16,89 dB de LDLQ estándar), siendo adecuadas para aplicaciones donde la coherencia con una imagen de referencia es crítica.
- **Generación de imágenes de alta fidelidad con recursos moderados**: la variante INT8-ConvRot+LDLQ (5,04 GiB) alcanza 28,92 dB PSNR en T2I, cercana al BF16, para casos donde la calidad prima sobre el tamaño.
- **Uso con LoRAs**: el modelo es compatible con LoRAs, lo que permite adaptar el estilo o el dominio de generación sin reentrenar el modelo base.
- **Investigación en cuantización de modelos de difusión**: el paquete incluye comparativas detalladas entre RTN, LDLQ, GPTAQ e INT8, útil para estudiar el impacto de distintas técnicas de cuantización en modelos generativos.
- **Despliegue en entornos con RAM limitada**: el modelo BF16 requiere 25,35 GiB de RAM pico en la RTX 3050; las variantes cuantizadas reducen drásticamente este requisito, facilitando el despliegue en máquinas con menos memoria.

## Benchmarks y rendimiento

Datos publicados por el autor (1024×1024, 16 pasos, CFG 2.5, `er_sde`/`simple`; SnapRef a 20 pasos, CFG 4.0, `euler`/`simple`, SLG-22; RTX 3050 4 GB):

| Archivo | Variante | Tamano | s/it | T2I PSNR / SSIM | SnapRef SLG-22 |
|---|---|---:|---:|---|---|
| `moss_image_sft-fitq-balanced-gptaq.safetensors` | FITQ + GPTAQ α=1.00 | 3,01 GiB | 4,55-4,62 | 24,68 dB / 0,8793 | 20,35 dB |
| `moss_image_sft-fitq-balanced-ldlq.safetensors` | FITQ + LDLQ | 3,01 GiB | 4,56 | 23,81 dB / 0,8788 | 16,89 dB |
| `moss_image_sft-w4a8_ldlq.safetensors` | W4A8 + LDLQ nativo | 3,10 GiB | 4,16 | 21,19 dB / 0,7979 | — |
| `moss_image_sft-int8convrot-ldlq.safetensors` | INT8-ConvRot + LDLQ | 5,04 GiB | 4,67 | 28,92 dB / 0,9524 | 22,79 dB |
| BF16 (referencia) | — | 9,47 GiB | 7,24 | — | — |

El autor reporta que W4A8+LDLQ mejora en +4,49 dB PSNR y -50,2% MAE frente a W4A8 RTN estándar (21,19 dB vs 16,70 dB), y que GPTAQ α=1.00 añade +3,46 dB / +0,1282 WinSSIM sobre LDLQ estándar en SnapRef SLG-22. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque el modelo es de difusión, no de lenguaje.

## Requisitos de hardware

- **VRAM estimada**: 4-8 GB para las variantes de 3,01-3,10 GiB; aproximadamente 6-8 GB para la variante INT8 de 5,04 GiB.
- **GPU recomendadas**: RTX 3050 4 GB (probada por el autor), cualquier GPU NVIDIA con soporte CUDA SM80/SM86+ (para ComfyUI-FITQ), y GPUs de gama media/alta (RTX 3060, 4060, 4070, A100, H100) para mayor velocidad.
- **Cabe en GPU de consumo**: sí, en tarjetas de 4 GB o más con las variantes FITQ y W4A8.
- **Opciones de despliegue**: ComfyUI con el nodo `UNETLoader` (Load Diffusion Model); las variantes FITQ requieren el nodo personalizado ComfyUI-FITQ (Linux y Windows, sin necesidad de `nvcc` ni Visual Studio); las variantes W4A8 e INT8-ConvRot funcionan con ComfyUI estándar reciente + `comfy-kitchen`.
- **Latencia y throughput**: 4,16-4,67 s/it en RTX 3050 4 GB (frente a 7,24 s/it del BF16); RAM pico del BF16 en la misma GPU: 25,35 GiB.
- **Componentes adicionales**: text encoder `qwen3.5_9b_w4a8_gptq.safetensors` (o `int8_convrot`/`bf16`) y VAE `flux2-vae.safetensors` (o `flux2-vae_small.safetensors`), ambos de Comfy-Org/MOSS-Image.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS-Image-FITQ (GPTAQ) | 3,01 GiB | No disponible | 24,68 dB T2I, 20,35 dB SnapRef | Apache-2.0 | Hugging Face (IHaBiS) |
| MOSS-Image-FITQ (LDLQ) | 3,01 GiB | No disponible | 23,81 dB T2I, 16,89 dB SnapRef | Apache-2.0 | Hugging Face (IHaBiS) |
| MOSS-Image W4A8+LDLQ | 3,10 GiB | No disponible | 21,19 dB T2I | Apache-2.0 | Hugging Face (IHaBiS) |
| MOSS-Image INT8-ConvRot+LDLQ | 5,04 GiB | No disponible | 28,92 dB T2I, 22,79 dB SnapRef | Apache-2.0 | Hugging Face (IHaBiS) |
| MOSS-Image BF16 (referencia) | 9,47 GiB | No disponible | Referencia | Apache-2.0 | Comfy-Org/MOSS-Image |

No se dispone de datos de otros modelos de difusión comparables en la información proporcionada; la comparativa se limita a las variantes del propio MOSS-Image.

## Limitaciones y advertencias

- Las variantes FITQ requieren instalar el nodo personalizado ComfyUI-FITQ; sin él no se pueden cargar.
- Las variantes W4A8 e INT8-ConvRot requieren una versión reciente de ComfyUI con soporte para `asym_w4a8_int8` (comfy-kitchen).
- La cuantización introduce pérdida de fidelidad respecto al BF16: la variante W4A8+LDLQ obtiene 21,19 dB frente a los 28,92 dB de INT8-ConvRot, una diferencia notable en calidad visual.
- Los benchmarks publicados son del autor y se han medido en una única GPU (RTX 3050 4 GB) con configuraciones concretas (pasos, CFG, samplers); no hay validación independiente.
- No se documentan sesgos, riesgos de alucinación visual ni limitaciones idiomáticas del modelo original en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse la atribución a OpenMOSS-Team, Comfy-Org y al autor de la cuantización (IHaBiS), así como la especificación FITQ 1.0 de Morrowmake.
- El modelo base y el SFT no están documentados en esta ficha; para detalles de entrenamiento, sesgos o limitaciones del modelo original, debe consultarse la documentación de OpenMOSS-Team y Comfy-Org.
- El repositorio tiene un tamaño de 23,9 GB, aunque cada archivo individual pesa entre 3,01 y 5,04 GiB.

## Enlaces

- Hugging Face: https://huggingface.co/IHaBiS/MOSS-Image-FITQ
- Modelo base (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo SFT (OpenMOSS-Team): https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- Modelo Comfy-Org: https://huggingface.co/Comfy-Org/MOSS-Image
- Nodo ComfyUI-FITQ: https://github.com/IHaBiS02/ComfyUI-FITQ
- ComfyUI: https://github.com/Comfy-Org/ComfyUI
