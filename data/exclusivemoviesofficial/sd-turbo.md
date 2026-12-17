# ExclusiveMoviesOfficial/sd-turbo

## Resumen

SD-Turbo es un modelo generativo de texto a imagen desarrollado por Stability AI, destilado a partir de Stable Diffusion 2.1 mediante una técnica denominada Adversarial Diffusion Distillation (ADD). Su principal característica es que puede sintetizar imágenes fotorrealistas en una sola evaluación de red (1 a 4 pasos de muestreo), lo que lo convierte en una alternativa de baja latencia frente a los modelos de difusión tradicionales que requieren decenas de pasos.

Este repositorio concreto, `ExclusiveMoviesOfficial/sd-turbo`, es una réplica no oficial publicada por EXCLUSIVE MOVIES LTD. que contiene los pesos de `stabilityai/sd-turbo` (revisión `b261bac6fd2cf515557d5d0707481eafa0485ec2`). Según la propia model card, los archivos son idénticos byte a byte al original (20 archivos verificados por sha256), y la organización publicadora no ha entrenado, ajustado ni evaluado el modelo.

La relevancia de SD-Turbo reside en su capacidad para generar imágenes en tiempo real con un coste computacional muy reducido, lo que habilita aplicaciones interactivas y de exploración creativa. No obstante, la licencia del modelo original no es open source, sino la Stability AI Community License, y el etiquetado `openrail++` de este repositorio no refleja la licencia real del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (UNet) destilado de Stable Diffusion 2.1 mediante Adversarial Diffusion Distillation (ADD) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no se infiere tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de texto a imagen; la entrada es un prompt de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors; la model card usa float16 como variante recomendada) |
| Idiomas soportados | no disponible (prompts en texto; el modelo original no declara lista de idiomas) |
| Licencia | Stability AI Community License (el repositorio etiqueta `openrail++`, pero la model card aclara que no es open source ni openrail++) |
| Formato de pesos | safetensors (libreria diffusers, pipeline `StableDiffusionPipeline`) |

## Arquitectura y entrenamiento

SD-Turbo es una versión destilada de Stable Diffusion 2.1 entrenada para síntesis en tiempo real. La innovación central es Adversarial Diffusion Distillation (ADD), un método que combina score distillation (usando el modelo de difusión grande original como señal maestra) con una pérdida adversarial que garantiza alta fidelidad de imagen incluso en el régimen de uno o dos pasos de muestreo. Esto permite muestrear modelos de difusión a gran escala en 1 a 4 pasos manteniendo calidad visual.

El modelo no utiliza `guidance_scale` ni `negative_prompt` (se desactivan con `guidance_scale=0.0`). Genera preferentemente imágenes de 512x512, aunque tamaños mayores también funcionan. En el repositorio de este autor no se ha realizado ningún entrenamiento, ajuste ni evaluación adicional: es una copia de los pesos originales.

## Capacidades

- Generacion de texto a imagen en 1 a 4 pasos de muestreo (una sola evaluación de red para 1 paso).
- Generacion imagen a imagen (image-to-image), con la restriccion de que `num_inference_steps * strength` sea mayor o igual a 1.
- Sintesis de imagenes fotorrealistas a partir de prompts de texto.
- Integracion nativa con la libreria `diffusers` (pipelines `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles; no se documenta lista de idiomas para los prompts.
- No dispone de modo de razonamiento (thinking), vision de entrada, audio ni otras modalidades.

## Casos de uso

- Generacion rapida de bocetos e ideas visuales: con 1 paso de muestreo el modelo produce una imagen en una sola evaluacion de red, lo que permite iterar sobre prompts en tiempo real en herramientas de diseño.
- Prototipado de interfaces creativas: al integrarse en `diffusers`, se puede incrustar en aplicaciones web o de escritorio para previsualizaciones instantaneas mientras el usuario escribe el prompt.
- Investigacion sobre modelos generativos en tiempo real: el modelo esta pensado como artefacto de investigacion para estudiar la destilacion adversarial y el comportamiento de modelos de difusion de pocos pasos.
- Estudio de sesgos y seguridad: permite analizar las limitaciones y sesgos de modelos generativos de baja latencia y probar mecanismos de despliegue seguro.
- Edicion de imagenes mediante image-to-image: partiendo de una imagen inicial y con un strength adecuado, se puede reestilizar o modificar una imagen en pocos pasos.
- Herramientas educativas y artisticas: generacion de ilustraciones y material creativo en entornos docentes o de exploracion artistica, siempre respetando los terminos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye graficos de preferencia humana que indican que SD-Turbo evaluado en un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento de prompt frente a LCM-Lora XL y LCM-Lora 1.5, pero no se proporcionan cifras concretas en el texto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 13.0 GB, pero el recuento de parametros no esta verificado y no se infiere tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card usa `torch.float16` y `pipe.to("cuda")` en sus ejemplos.
- Cabe en GPU consumer: no disponible; no se especifica.
- Opciones de despliegue: `diffusers` con `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`; el repositorio original recomienda el repositorio `generative-models` de Stability AI para investigacion.
- Latencia y throughput estimados: no disponibles; la model card solo afirma que una sola evaluacion de red basta para generar imagenes de alta calidad con 1 paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo (este repo) | no disponible | no aplica (texto a imagen) | Preferido en 1 paso frente a LCM-Lora XL y LCM-Lora 1.5 segun preferencia humana | Stability AI Community License (etiquetado openrail++ en el repo) | Hugging Face (copia no oficial) |
| SDXL-Turbo | no disponible | no aplica | Recomendado por Stability AI para mayor calidad y comprension de prompt | Stability AI Community License | Hugging Face (`stabilityai/sdxl-turbo`) |
| Stable Diffusion 2.1 | no disponible | no aplica | Modelo base del que se destila SD-Turbo | CreativeML OpenRAIL++-M (segun el modelo original) | Hugging Face (`stabilityai/stable-diffusion-2-1`) |
| LCM-Lora XL / LCM-Lora 1.5 | no disponible | no aplica | Inferiores a SD-Turbo en 1 paso segun preferencia humana | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia real del modelo fuente es la Stability AI Community License, no open source ni openrail++; el etiquetado `openrail++` de este repositorio no refleja la licencia del modelo. Para uso comercial hay que consultar https://stability.ai/license.
- Este repositorio es una copia no oficial: la organizacion publicadora no ha entrenado, ajustado ni evaluado el modelo, y las afirmaciones de entrenamiento y benchmarks son de los autores originales.
- La model card original indica que SD-Turbo se publica como artefacto de investigacion y recomienda SDXL-Turbo para mayor calidad y comprension de prompt.
- No se documentan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de LLM, pero el modelo puede generar imagenes que no se correspondan fielmente con el prompt, especialmente en un solo paso.
- Limitaciones de contexto o idioma: no disponibles; no se documenta lista de idiomas soportados.
- Restricciones de licencia para uso comercial: el uso comercial requiere consultar los terminos de Stability AI; no se garantiza uso comercial libre.
- Caveat para produccion: el modelo no usa `guidance_scale` ni `negative_prompt` (deben fijarse a 0.0), y en image-to-image es necesario que `num_inference_steps * strength` sea mayor o igual a 1.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Modelo original: https://huggingface.co/stabilityai/sd-turbo
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Repositorio de codigo: https://github.com/Stability-AI/generative-models
- Informe tecnico (ADD): https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia comercial: https://stability.ai/license
- Membresia comercial: https://stability.ai/membership
- Procedencia archivo por archivo: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
