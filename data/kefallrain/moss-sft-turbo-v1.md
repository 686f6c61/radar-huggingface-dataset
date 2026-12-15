# kefallrain/moss-sft-turbo-v1

## Resumen

MOSS SFT Turbo v1 es una LoRA de aceleración para el modelo de difusión de texto a imagen `OpenMOSS-Team/MOSS-Image-SFT`, un diffusion transformer de 5.000 millones de parámetros desarrollado por OpenMOSS Team. La LoRA, publicada por el usuario kefallrain, permite reducir el número de pasos de inferencia de 25 (o 50 en BF16) a 8 o 10 pasos sin clasificador (CFG-free), manteniendo una fidelidad visual razonable respecto al modelo profesor.

El modelo resuelve el cuello de botella de latencia en generación de imágenes de alta resolución: en una NVIDIA RTX 5080 a 1024x1024, consigue 2,81 s en frío y 1,64 s en caliente con nodos estándar de ComfyUI, lo que supone una aceleración de 3,55x en frío y 5,50x en caliente frente al profesor INT8 de 25 pasos. Combinada con un codificador de texto Qwen3.5-9B en cuantización W4A8 Slim, la latencia en frío baja a 2,09 s y el pico de VRAM a 11,79 GiB.

Es relevante ahora porque demuestra que una LoRA de destilación de bajo rango (rank 256) puede acelerar de forma sustancial un diffusion transformer moderno con flow matching sin requerir nodos personalizados en ComfyUI, y porque incluye una auditoría de cuantización que justifica distribuir únicamente LoRAs sin fusionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 256) sobre diffusion transformer con flow matching (MOSS-Image-SFT, 5B) |
| Parametros totales | No disponible (la LoRA tiene 256 adaptadores; el modelo base es de 5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de texto a imagen; no aplica ventana de contexto) |
| Tipos de cuantizacion | Base recomendada en INT8 ConvRot o BF16; codificador de texto opcional W4A8 Slim |
| Idiomas soportados | No disponible (prompts en texto; el modelo card no detalla idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos variantes: fused QKV para ComfyUI y split QKV para Diffusers/PEFT) |

## Arquitectura y entrenamiento

La LoRA se aplica sobre `OpenMOSS-Team/MOSS-Image-SFT`, un diffusion transformer de 5B parámetros entrenado con flow matching. La adaptación utiliza rank 256 y se distribuye en dos variantes: una con QKV fusionado (rank 256/768 en bloque diagonal, 1,48 GiB) pensada para `LoraLoaderModelOnly` de ComfyUI, y otra con QKV separado (256 adaptadores, rank 256, 1,11 GiB) para Diffusers/PEFT nativo.

El entrenamiento es de destilación (distillation) para acelerar la inferencia a 8 o 10 pasos sin CFG (cfg=1.0). El autor realizó una auditoría de cuantización sobre 42 bloques que mostró que el error de cuantización INT8 ConvRot (0,876%) es 8,01 veces mayor que el delta de pesos de la LoRA (0,119%), por lo que el 99,91% de las actualizaciones rotadas quedan por debajo de 0,5 LSB. Por ese motivo se distribuyen solo LoRAs sin fusionar, ya que los checkpoints pre-fusionados en INT8 o BF16 introducirían varianza de redondeo ortogonal (delta_cos = 0,570). No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de imágenes de texto a imagen a 1024x1024 con 8 o 10 pasos de muestreo.
- Aceleración CFG-free (cfg=1.0), sin necesidad de prompt negativo ni SkipLayerGuidance.
- Compatible con nodos estándar de ComfyUI (sin nodos personalizados): `UNETLoader`, `LoraLoaderModelOnly`, `ModelSamplingAuraFlow`, `CFGGuider`, `SamplerCustomAdvanced` y `VAEDecode`.
- Apilamiento de LoRAs de estilo de la comunidad (hasta 3 LoRAs totales) sin penalización de latencia en caliente en RTX 5080.
- Integración con Diffusers/PEFT mediante la variante split QKV.
- Soporte de sampler `euler` con scheduler `simple` y flow shift de 5.0.
- No dispone de capacidades de texto, visión, audio, tool calling ni razonamiento; es exclusivamente un adaptador de generación de imágenes.

## Casos de uso

- Generación de imágenes en producción con baja latencia: el modelo permite renderizar a 1024x1024 en 1,64 s en caliente en una RTX 5080, adecuado para servicios interactivos donde el usuario espera la imagen en pocos segundos.
- Prototipado rápido de prompts en ComfyUI: al usar nodos estándar y 8 pasos, se pueden iterar prompts y estilos sin necesidad de infraestructura personalizada.
- Estilización con LoRAs de la comunidad: se pueden apilar LoRAs de estilo SFT (por ejemplo, Niji Sweet Spot v2 o Realism Enhancer v1) después de Turbo v1 sin coste adicional en caliente, útil para pipelines de generación con identidad visual consistente.
- Despliegue en GPU de 16 GB: combinando la base en INT8 ConvRot con el codificador de texto W4A8 Slim, el pico de VRAM baja a 11,79 GiB, lo que permite ejecutar el pipeline en tarjetas de gama consumer de 16 GB.
- Generación de imágenes en entornos con restricciones de cómputo: la reducción de 25 a 8 pasos disminuye el coste por imagen en aproximadamente 3,55x en frío, relevante para granjas de inferencia o lotes grandes.
- Integración en pipelines de Diffusers: la variante split QKV permite cargar la LoRA con PEFT en código Python, útil para servicios backend que no usan ComfyUI.
- Superresolución combinada: el autor publica `comfyui-moss-sr` para superresolución de 1K a 4K, que puede encadenarse tras la generación con Turbo v1.

## Benchmarks y rendimiento

Datos publicados por el autor (N=24, RTX 5080, 1024x1024, comparados con el profesor INT8 de 25 pasos):

| Método | Frío / Caliente | DINOv2 CLS | SigLIP-2 Img | OKLab dL | OKLab dE | Lap Ratio |
|---|---:|---:|---:|---:|---:|---:|
| Profesor INT8 25 pasos (50 NFE) | 9,99 s / 9,01 s | 1,0000 | 1,0000 | +0,00 | 0,00 | 1,000 |
| Ours 8 pasos + W4A8 Slim TE | 2,09 s / 1,62 s (11,79 GiB) | 0,8669 | 0,9704 | +1,18 | 11,05 | 0,750 |
| Ours 8 pasos LoRA vanilla | 2,81 s / 1,64 s (14,83 GiB) | 0,8518 | 0,9710 | +1,20 | 10,90 | 0,726 |
| Ours 10 pasos LoRA vanilla | 3,22 s / 2,04 s | No disponible | No disponible | No disponible | No disponible | No disponible |

Aceleraciones declaradas: 3,55x en frío y 5,50x en caliente frente al profesor INT8 de 25 pasos; 17,57x en frío y 29,03x en caliente frente a 50 pasos en BF16 (49,42 s / 47,59 s). Con W4A8 Slim, 4,77x en frío.

## Requisitos de hardware

- VRAM estimada: 11,79 GiB con base INT8 ConvRot y codificador de texto W4A8 Slim; 14,83 GiB con LoRA vanilla y base INT8.
- GPU recomendadas: NVIDIA RTX 5080 (referencia de los benchmarks); base en BF16 requiere 24 GB o más.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB con la configuración INT8 + W4A8 Slim.
- Opciones de despliegue: ComfyUI (0.46.0 probado, nodos estándar), Diffusers/PEFT con la variante split QKV.
- Latencia y throughput: 2,81 s en frío / 1,64 s en caliente con LoRA vanilla; 2,09 s en frío / 1,62 s en caliente con W4A8 Slim (1024x1024, RTX 5080). Con 3 LoRAs apiladas: 1,63 s en caliente y 2,95 s en frío.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de la misma categoría en la información disponible. El propio autor compara únicamente contra el profesor INT8 de 25 pasos y el modelo base en BF16 de 50 pasos, cuyos datos figuran en la tabla de benchmarks.

## Limitaciones y advertencias

- Solo es aplicable a `OpenMOSS-Team/MOSS-Image-SFT` o checkpoints derivados de SFT; no debe aplicarse a `MOSS-Image-Base`.
- Requiere cfg=1.0 y desactivar SkipLayerGuidance; el prompt negativo se ignora.
- La fidelidad respecto al profesor no es completa: DINOv2 CLS de 0,85-0,87 y SigLIP-2 de 0,97 implican pérdida de detalle fino frente a 25 pasos.
- El uso de checkpoints pre-fusionados en INT8 o BF16 está desaconsejado por el propio autor debido a la varianza de redondeo.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación visual (artefactos) más allá de las métricas publicadas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y las LoRAs de estilo de la comunidad pueden tener licencias propias que deben verificarse.
- El modelo es un adaptador de imagen; no debe esperarse comportamiento de modelo de lenguaje ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/kefallrain/moss-sft-turbo-v1
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Image-SFT
- GitHub (workflows e informe técnico): https://github.com/lepetitprince716-prog/moss-sft-turbo-v1
- Galería interactiva: https://moss.zzzoficial.com/
- Envío de benchmarks GPU: https://moss.zzzoficial.com/benchmark-submit
- Civitai (modelo): https://civitai.com/models/3082203
- Civitai (artículo técnico): https://civitai.com/articles/41268
- Vídeo Bilibili: https://www.bilibili.com/video/BV1BFCCz5ETQ
- ModelScope (espejo): https://modelscope.cn/models/mypr1nce/moss-sft-turbo-v1
- Colección HF MOSS Suite: https://huggingface.co/collections/kefallrain/moss-and-fast-image-gen-suite-6b1e1b23429ea80612c70a82
- MOSS-Image-Base Turbo v1: https://huggingface.co/kefallrain/moss-turbo-z3
- comfyui-moss-sr (superresolución 1K→4K): https://huggingface.co/kefallrain/comfyui-moss-sr
