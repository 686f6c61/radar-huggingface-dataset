# ExclusiveMoviesOfficial/sd-turbo

## Resumen

ExclusiveMoviesOfficial/sd-turbo es una republicación de los pesos de Stability AI SD-Turbo, un modelo generativo de texto a imagen destilado a partir de Stable Diffusion 2.1 y entrenado para síntesis en tiempo real. El repositorio lo publica ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) y, según su propia model card, los archivos de pesos son byte a byte idénticos a los del repositorio original `stabilityai/sd-turbo` en la revisión `b261bac6fd2cf515557d5d0707481eafa0485ec2`; la organización no ha entrenado, ajustado ni evaluado nada.

La relevancia del modelo reside en su método de entrenamiento, Adversarial Diffusion Distillation (ADD), que permite muestrear modelos de difusión de gran escala en entre 1 y 4 pasos manteniendo una calidad de imagen alta. El resultado es un generador de imágenes de 512x512 que produce una imagen fotorealista en una única evaluación de red, lo que habilita aplicaciones interactivas y de baja latencia que con modelos de difusión convencionales requerirían decenas de pasos.

El modelo procede de Stability AI, se distribuye bajo la Stability AI Community License Agreement y el autor recomienda SDXL-Turbo cuando se necesita mayor calidad y mejor comprensión de prompts. El repositorio ocupa 13,0 GB y registra 386 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Difusión latente destilada (texto a imagen), destilada de Stable Diffusion 2.1 mediante Adversarial Diffusion Distillation (ADD) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a imagen; tokenizador de prompt con límite no especificado en la información disponible) |
| Tipos de cuantización | no disponible en la model card; los pesos se publican en safetensors con variante fp16 |
| Idiomas soportados | no disponibles |
| Licencia | Stability AI Community License Agreement (`license: other`, `proprietary-exclusive-movies-ltd`), no es open source ni openrail++ |
| Formato de pesos | safetensors (variante fp16), pipeline `diffusers:StableDiffusionPipeline` |
| Entrada / salida | Texto (y texto + imagen en img2img) a imagen; resolución preferente 512x512, tamaños superiores funcionan |
| Pasos de inferencia | 1 a 4 pasos; `guidance_scale=0.0` (sin guidance ni prompt negativo) |
| Pipeline | `text-to-image` |
| Tamaño del repositorio | 13,0 GB |

## Arquitectura y entrenamiento

SD-Turbo es un modelo de difusión latente derivado de Stable Diffusion 2.1 y destilado con Adversarial Diffusion Distillation (ADD), el método descrito en el informe técnico de Stability AI. ADD combina score distillation —usando un modelo de difusión grande preentrenado como señal de profesor— con una pérdida adversarial que preserva la fidelidad de la imagen en el régimen de uno o dos pasos. Esto sustituye la necesidad de muchas iteraciones de muestreo por una única evaluación de red.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el modelo es de generación de imágenes y no de lenguaje. La model card no detalla la arquitectura interna del U-Net ni del codificador de texto más allá de la referencia a Stable Diffusion 2.1. Esta copia del repositorio no modifica nada del modelo: 20 archivos comparados por sha256, LFS object ids de los shards de pesos y hashes de los archivos pequeños resultaron idénticos al repositorio fuente en la comprobación del 9 de diciembre de 2026.

## Capacidades

- Generación de imágenes fotorrealistas a partir de texto en una sola evaluación de red, con opción de 1 a 4 pasos.
- Generación imagen a imagen, requiriendo que `num_inference_steps` × `strength` sea mayor o igual que 1.
- Resolución preferente de 512x512, con soporte para resoluciones superiores.
- Compatible con la librería `diffusers` mediante `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`.
- No utiliza `guidance_scale` ni `negative_prompt` (se desactivan con `guidance_scale=0.0`).
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas: es un modelo puramente generativo de imagen.
- Integración con el ecosistema diffusers, transformers y accelerate.

## Casos de uso

- **Generación interactiva en tiempo real**: con una única evaluación de red y 512x512 de salida, el modelo permite prototipos de interfaces donde el usuario ve la imagen generada en el momento del envío del prompt, algo inviable con pipelines de 20 a 50 pasos.
- **Creación de ilustraciones y conceptual art**: la model card cita la generación de artworks y su uso en procesos de diseño y artísticos, aprovechando la baja latencia para iterar rápido sobre ideas visuales.
- **Herramientas educativas y creativas**: aplicaciones que demuestran cómo funciona un modelo generativo en la práctica, con ciclos de prueba y error muy rápidos gracias al muestreo de un paso.
- **Investigación sobre modelos generativos en tiempo real**: el modelo está planteado como artefacto de investigación para estudiar la síntesis de baja latencia y el impacto de este tipo de modelos.
- **Investigación sobre seguridad y sesgos**: la model card lo propone para desplegar de forma segura modelos que pueden generar contenido dañino y para sondear las limitaciones y sesgos de los generadores de imagen.
- **Edición de imagen con img2img**: variaciones y ediciones ligeras de una imagen de entrada fijando `strength` y pasos según la ecuación indicada en la model card.
- **Pipelines de previsualización**: como paso rápido de maquetación en flujos de diseño antes de un render de mayor calidad con SDXL-Turbo u otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card incluye gráficos de preferencia humana (`image_quality_one_step.png` y `prompt_alignment_one_step.png`) que indican que SD-Turbo evaluado en un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento de prompt frente a LCM-LoRA XL y LCM-LoRA 1.5, y remite al informe técnico para el detalle del estudio de usuarios. No hay cifras de MMLU, HumanEval ni similares por tratarse de un modelo de texto a imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 13,0 GB y los pesos se publican en safetensors fp16, pero el recuento de parámetros no está verificado y no debe inferirse del tamaño de los pesos.
- GPU recomendadas: no especificadas en la información disponible. La model card muestra un ejemplo con `torch_dtype=torch.float16` y `pipe.to("cuda")`, sin enumerar GPU concretas.
- Encaje en GPU de consumo: no confirmado con datos; el ejemplo oficial asume CUDA con fp16.
- Opciones de despliegue: `diffusers` (instalación con `pip install diffusers transformers accelerate --upgrade`), el repositorio `generative-models` de Stability AI que implementa los frameworks de difusión más populares, y la etiqueta `endpoints_compatible` del repositorio sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles; el único dato cualitativo es la síntesis en una evaluación de red en 1 a 4 pasos.

## Comparativa con modelos similares

| Modelo | Origen | Contexto / pasos | Resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo (este repo) | Destilado de Stable Diffusion 2.1 con ADD | 1 a 4 pasos, `guidance_scale=0.0` | 512x512 (mayores funcionan) | Stability AI Community License | `ExclusiveMoviesOfficial/sd-turbo` (386 descargas, 0 likes) |
| SDXL-Turbo | Stability AI | 1 a 4 pasos | resolución superior a SD-Turbo | Stability AI Community License | `stabilityai/sdxl-turbo`; recomendado por el autor para mayor calidad y comprensión de prompts |
| LCM-LoRA XL / LCM-LoRA 1.5 | Comunidad (LoRA) | muestreo de pocos pasos | no disponible | no disponible | no disponible |

Según los gráficos de la model card, SD-Turbo en un paso es preferido frente a LCM-LoRA XL y LCM-LoRA 1.5 en calidad de imagen y seguimiento de prompt. Frente a SDXL-Turbo, el propio autor recomienda el modelo mayor cuando se prioriza calidad y comprensión del prompt. No se dispone de datos de parámetros, contexto ni benchmarks numéricos para construir una comparativa cuantitativa más detallada.

## Limitaciones y advertencias

- Este repositorio es una copia no modificada de `stabilityai/sd-turbo`: no ha sido entrenado, ajustado, evaluado ni modificado por ExclusiveMoviesOfficial, y todas las afirmaciones de entrenamiento y evaluación son de los autores originales.
- Licencia restrictiva: la Stability AI Community License Agreement no es open source ni openrail++ y la model card original no incluye campo `license`; para uso comercial remite a https://stability.ai/license y a https://stability.ai/membership.
- El campo de licencia de esta copia es `other` con nombre `proprietary-exclusive-movies-ltd` y enlace al fichero `LICENSE.md` de `stabilityai/sd-turbo`, lo que puede generar ambigüedad en la atribución y en las condiciones aplicables.
- Riesgo de sesgos y de generación de contenido dañino inherente a los modelos generativos de texto a imagen; la propia model card incluye la investigación sobre seguridad y sesgos entre los usos previstos.
- No usa `guidance_scale` ni `negative_prompt`: no se puede guiar ni excluir contenido mediante prompt negativo.
- En img2img es obligatorio que `num_inference_steps` × `strength` sea mayor o igual que 1; de lo contrario el pipeline no ejecuta ningún paso.
- No hay información sobre idiomas soportados; el límite de longitud del prompt no está documentado.
- Calidad y seguimiento de prompt inferiores a SDXL-Turbo según el autor, que recomienda este último para mayor calidad.
- No se dispone de requisitos de VRAM verificados ni de datos de latencia, lo que dificulta dimensionar el despliegue en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Modelo original: https://huggingface.co/stabilityai/sd-turbo
- Modelo original en la revisión citada: https://huggingface.co/stabilityai/sd-turbo/tree/b261bac6fd2cf515557d5d0707481eafa0485ec2
- Fichero de licencia original: https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Repositorio `generative-models`: https://github.com/Stability-AI/generative-models
- Informe técnico de Adversarial Diffusion Distillation: https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia comercial de Stability AI: https://stability.ai/license
- Membresía de Stability AI: https://stability.ai/membership
