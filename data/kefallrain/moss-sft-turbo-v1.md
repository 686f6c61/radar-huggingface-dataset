# kefallrain/moss-sft-turbo-v1

## Resumen
MOSS SFT Turbo v1 es una LoRA de aceleración para el modelo de difusión de texto a imagen MOSS-Image-SFT (5B parámetros, transformer de difusión con flow matching). La desarrolla el usuario kefallrain y se publica bajo licencia Apache-2.0 como adaptador sobre el checkpoint oficial OpenMOSS-Team/MOSS-Image-SFT. Resuelve el problema de la latencia de inferencia: permite generar imágenes de 1024×1024 en 8 pasos sin CFG (55 NFE a 50 NFE del profesor, según la model card) con tiempos de 2,81 s en frío y 1,64 s en caliente en una RTX 5080, frente a los 9,99 s / 9,01 s del modelo original a 25 pasos en INT8.

La LoRA se distribuye en dos variantes: una fusionada para ComfyUI (`LoraLoaderModelOnly`) y otra con QKV separado para Diffusers/PEFT. Está pensada para funcionar con nodos estándar de ComfyUI sin requisitos personalizados, y mantiene compatibilidad con checkpoints comunitarios derivados de SFT (Dirty-Moss V3, MOSS-Image 2.5D Anime, Moody Moss Mix, Realism By Stable Yogi).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (flow matching), LoRA sobre MOSS-Image-SFT (5B) |
| Parámetros totales | LoRA: no disponible (2 ficheros de 1,48 GiB y 1,11 GiB); modelo base: ~5B |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica en el sentido de LLM) |
| Tipos de cuantización | No aplica a la LoRA; el checkpoint base se recomienda en INT8 ConvRot (GPU 16 GB) o BF16 (24 GB+) |
| Idiomas soportados | no disponible (prompts en texto; no se detallan idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos ficheros: fused QKV para ComfyUI y split QKV para Diffusers/PEFT) |

## Arquitectura y entrenamiento
MOSS SFT Turbo v1 es una LoRA de destilación aplicada sobre el transformer de difusión MOSS-Image-SFT. Emplea flow matching y está entrenada para reducir el número de pasos de muestreo a 8 (o 10) y fijar CFG a 1,0, eliminando la need de pasar el prompt negativo. El nodo recomendado `ModelSamplingAuraFlow` con `shift=5.0` sugiere que la base usa un sampler tipo AuraFlow con desplazamiento de flujo configurable.

Los datos de entrenamiento (número de muestras, composición del dataset y procedimiento exacto de destilación) no están disponibles en la información proporcionada. La model card indica que es una LoRA de distilación y que el resultado es un modelo CFG-free de 8 pasos, pero no detalla hiperparámetros, número de iteraciones ni origen de las imágenes.

## Capacidades
- Generación de texto a imagen en 8 o 10 pasos de muestreo, sin CFG (cfg=1.0).
- Compatible con nodos estándar de ComfyUI (`LoraLoaderModelOnly`, `ModelSamplingAuraFlow`, `CFGGuider`, `SamplerCustomAdvanced`).
- Compatible con Diffusers/PEFT mediante la variante split QKV.
- Apilamiento con LoRAs de estilo entrenadas sobre SFT sin incremento de tiempo en caliente (1,63 s con hasta 3 LoRAs en RTX 5080).
- Funciona sobre checkpoints comunitarios derivados de SFT en formatos INT8 ConvRot, FP8-scaled y clean-FP8.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- Capacidades multilingües: no disponible.

## Casos de uso
- Generación rápida de imágenes en producción: integración en un pipeline de creación de assets visuales donde 8 pasos con CFG=1 y 1,64 s en caliente permiten generar variantes en tiempo real.
- Iteración interactiva en ComfyUI: al bajar de 25 pasos a 8 y eliminar el prompt negativo, los artistas pueden probar prompts sin esperar decenas de segundos por imagen.
- Prototipado de estilos con LoRAs encadenadas: el apilamiento de hasta 3 LoRAs sin coste adicional en caliente permite mezclar estilos (Niji Sweet Spot v2, Wanderer's Sharp Details) manteniendo la latencia.
- Generación de banners y miniaturas a 1024×1024 en un flujo automatizado con checkpoints comunitarios (Dirty-Moss V3, 2.5D Anime, Moody Moss Mix) y la misma LoRA de aceleración.
- Evaluación comparativa de checkpoints: la compatibilidad verificada con INT8 ConvRot, FP8 y SFT INT8 permite sustituir el UNET sin errores de carga y mantener el pipeline.
- Despliegue en GPU de gama consumidora: el checkpoint base en INT8 ConvRot ocupa ~14,8 GiB durante inferencia, por lo que cabe en tarjetas de 16 GB (RTX 5080) a 8 pasos.
- Generación de datos sintéticos etiquetados para entrenamiento de clasificadores o detectores, aprovechando el bajo coste por imagen.

## Benchmarks y rendimiento
Los datos provienen de la evaluación N=24 publicada en la model card sobre RTX 5080 comparando con el profesor de 25 pasos (50 NFE):

| Método | Frío / Caliente (1024×1024) | DINOv2 CLS | SigLIP-2 Img | OKLab dL | OKLab dE | Lap Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Profesor 25 pasos INT8 | 9,99 s / 9,01 s | 1,0000 | 1,0000 | +0,00 | 0,00 | 1,000 |
| Turbo 8 pasos (vanilla) | 2,81 s / 1,64 s (14,83 GiB) | 0,8518 | 0,9710 | +1,20 | 10,90 | 0,726 |
| Turbo 10 pasos (vanilla) | 3,22 s / 2,04 s (14,89 GiB) | 0,8497 | 0,9722 | +1,74 | 11,03 | 0,826 |
| DiffSynth 8 pasos | 2,80 s / 1,63 s | 0,8460 | 0,9719 | +3,77 | 11,27 | 0,726 |
| Lodestones 8 pasos DMD | 2,81 s / 1,64 s | 0,8161 | 0,9593 | -0,47 | 12,34 | 0,382 |

Tiempos de compatibilidad con checkpoints (RTX 5080, 8 pasos / 25 pasos): Dirty-Moss V3 1,75 s / 9,99 s; MOSS-Image 2.5D Anime 1,73 s / 9,94 s; Moody Moss Mix V7.2 2,91 s / 16,49 s (FP8).

## Requisitos de hardware
- VRAM estimada: el checkpoint base a la salida de inferencia medida ronda 14,83 GiB con el formato INT8 ConvRot a 8 pasos (dato de la model card en RTX 5080).
- GPU recomendadas: RTX 5080 (16 GB, mediciones oficiales); se recomienda BF16 solo en GPU de 24 GB o más (A100, H100, RTX 4090).
- Cabe en GPU de gama consumidora de 16 GB siempre que el checkpoint base esté en INT8 ConvRot.
- Opciones de despliegue: ComfyUI (nodos estándar), Diffusers/PEFT (variante split QKV), flujos de ModelScope.
- Latencia y throughput medidos: 2,81 s en frío y 1,64 s en caliente para 1024×1024 a 8 pasos; 3,22 s / 2,04 s a 10 pasos; 1,63 s en caliente con hasta 3 LoRAs apiladas.
- No se proporcionan datos para vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (RTX 5080, 8 pasos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MOSS SFT Turbo v1 | LoRA sobre ~5B | no aplica | 1,64 s caliente; DINOv2 0,8518; SigLIP-2 0,9710 | Apache-2.0 | Hugging Face, Civitai, ModelScope |
| DiffSynth 8st LoRA | LoRA sobre MOSS | no aplica | 1,63 s caliente; DINOv2 0,8460; SigLIP-2 0,9719 | no disponible | según model card |
| Lodestones 8st DMD LoRA | LoRA sobre MOSS | no aplica | 1,64 s caliente; DINOv2 0,8161; SigLIP-2 0,9593 | no disponible | según model card |
| Profesor MOSS-Image-SFT (25 pasos) | ~5B | no aplica | 9,01 s caliente; DINOv2 1,0000; SigLIP-2 1,0000 | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias
- Es una LoRA de aceleración: no debe aplicarse sobre `MOSS-Image-Base`, solo sobre checkpoints derivados de `MOSS-Image-SFT`.
- Con CFG=1.0 el prompt negativo se ignora; no se puede usar guiado negativo convencional ni SkipLayerGuidance.
- El 8 pasos vanilla tiene menor Lap Ratio (0,726) que el 10 pasos (0,826), lo que implica menos detalle fino en textura superficial.
- El impacto en fidelidad al profesor es medible: DINOv2 CLS cae a 0,8518 y OKLab dE sube a 10,90 en el 8 pasos, por lo que no sustituye al profesor en tareas que exijan máxima fidelidad.
- Los idiomas de prompt no están documentados; la card no especifica cobertura más allá del texto en inglés visible en los ejemplos.
- La compatibilidad verificada con checkpoints comunitarios es limitada (N=3) y los tiempos varían según el formato (el FP8 de Moody Moss sube a 2,91 s).
- La licencia Apache-2.0 aplica a la LoRA, pero el uso comercial final depende también de la licencia del checkpoint base y de las LoRAs de estilo apiladas.
- No hay garantías de reproducibilidad de los benchmarks fuera de la configuración descrita (RTX 5080, ComfyUI, `shift=5.0`, sampler `euler/simple`).

## Enlaces
- Hugging Face: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- MOSS-Image-Base Turbo v1: https://huggingface.co/kefallrain/moss-turbo-z3
- Super-resolución comfyui-moss-sr: https://huggingface.co/kefallrain/comfyui-moss-sr
- Colección MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- GitHub (workflows e informe técnico): https://github.com/lepetitprince716-prog/moss-sft-turbo-v1
- Galería interactiva: https://lepetitprince716-prog.github.io/moss-sft-turbo-v1/
- Envío de benchmarks GPU: https://moss.zzzoficial.com/benchmark-submit
- Civitai (modelo): https://civitai.com/models/3082203
- Civitai (artículo técnico): https://civitai.com/articles/41268
- Vídeo Bilibili: https://www.bilibili.com/video/BV1BFCCz5ETQ
- Espejo ModelScope: https://modelscope.cn/models/mypr1nce/moss-sft-turbo-v1
- Dirty-Moss V3: https://civitai.com/models/3015644
- MOSS-Image 2.5D Anime: https://civitai.com/models/3013378
- Moody Moss Mix V7.2: https://civitai.com/models/3007871
- Realism By Stable Yogi v2.5: https://civitai.com/models/30078
