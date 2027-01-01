# ExclusiveMovies/sd-turbo

## Resumen
`ExclusiveMovies/sd-turbo` es un repositorio de Hugging Face que contiene una copia de SD-Turbo, un modelo generativo texto-a-imagen desarrollado por Stability AI. El modelo original es una destilacion de Stable Diffusion 2.1 entrenada para sintesis en tiempo real mediante Adversarial Diffusion Distillation (ADD), un metodo que permite generar imagenes fotorrealistas en una o cuatro evaluaciones de red. El modelo base es `stabilityai/sd-turbo`, sobre el que se ha hecho un finetune.

El repositorio lo publica el usuario ExclusiveMovies con una licencia propietaria propia (`proprietary-exclusive-movies-ltd`), si bien el enlace de licencia de la model card apunta a la licencia oficial de SD-Turbo de Stability AI. El modelo es relevante sobre todo por su baja latencia: una sola pasada de muestreo basta para la generacion, lo que lo hace adecuado para aplicaciones interactivas en tiempo real pese a la menor calidad frente a SDXL-Turbo.

La model card indica que el modelo no tiene uso de `guidance_scale` ni `negative_prompt` (se desactiva con `guidance_scale=0.0`), y que la resolucion preferida es de 512x512.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen destilado (basado en Stable Diffusion 2.1), pipeline `StableDiffusionPipeline` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (repositorio safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | proprietary-exclusive-movies-ltd (enlace a licencia de Stability AI en la model card) |
| Formato de pesos | safetensors (libreria diffusers) |
| Modelo base | stabilityai/sd-turbo (finetune) |
| Tamano del repositorio | 13,0 GB |
| Descargas | 234 |
| Likes | 0 |

## Arquitectura y entrenamiento
SD-Turbo es una version destilada de Stable Diffusion 2.1 entrenada con Adversarial Diffusion Distillation (ADD). Este metodo combina score distillation para aprovechar modelos de difusion preentrenados como senal de profesor con una perdida adversarial, de modo que la calidad de imagen se mantiene incluso con una o dos pasos de muestreo. El resultado es un modelo capaz de sintetizar imagenes fotorrealistas en una sola evaluacion de red.

El entrenamiento del modelo base lo desarrollo Stability AI y lo publico como artefacto de investigacion. En este repositorio se trata de un finetune del modelo base, del que no se detallan en la informacion proporcionada datos adicionales sobre dataset, numero de tokens ni fases de RLHF/DPO. La model card recomienda SDXL-Turbo para mayor calidad y comprension de prompts.

## Capacidades
- Generacion de texto a imagen fotorrealistas en 1 o 4 pasos de inferencia.
- Generacion imagen a imagen mediante el pipeline correspondiente (con `num_inference_steps * strength >= 1`).
- Inferencia en tiempo real por su regimen de muestreo de muy pocos pasos.
- Sin soporte de `guidance_scale` ni `negative_prompt` (se establece `guidance_scale=0.0`).
- No dispone de tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No se documentan capacidades multilingues ni soporte de video/audio/vision.

## Casos de uso
- Generacion rapida de bocetos y variaciones visuales para procesos de diseno: el modelo permite iterar sobre prompts concretos con una pasada de inferencia, lo que acelera la exploracion creativa dentro de herramientas de diseno.
- Prototipado de aplicaciones interactivas en tiempo real: al generar en un solo paso, puede integrarse en demos donde el usuario cambia el prompt y ve el resultado practicamente al instante.
- Herramientas educativas y creativas: la model card cita aplicaciones en entornos formativos y artisticos, donde el coste computacional bajo por imagen es ventajoso.
- Investigacion sobre modelos de difusion destilados: el repositorio sirve para estudiar tecnicas ADD y comparar frente a SDXL-Turbo o LCM-LoRA.
- Edicion imagen a imagen (img2img) para retoques estilisticos: con `strength=0.5` y dos pasos se obtiene una transformacion rapida de una imagen inicial.
- Generacion de fondos o ilustraciones de baja resolucion en pipelines de contenido: resoluciones de 512x512 son adecuadas para thumbnails o elementos secundarios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base incluye graficas de preferencia humana frente a LCM-LoRA XL y LCM-LoRA 1.5 en calidad de imagen y seguimiento de prompt a un paso, pero no se aportan cifras numericas en la informacion proporcionada.

## Requisitos de hardware
- La informacion proporcionada no incluye estimaciones de VRAM. El repositorio pesa 13,0 GB y la model card muestra inferencia en `cuda` con `torch.float16`.
- El modelo base SD-Turbo se ejecuta comunmente en GPU consumer con `float16`; no obstante, no se confirma en la informacion disponible un requisito minimo de VRAM.
- Opciones de despliegue: libreria `diffusers` (ejemplos oficiales con `AutoPipelineForText2Image` / `AutoPipelineForImage2Image`); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusion).
- Latencia y throughput: la model card describe inferencia en un solo paso, pero no se proporcionan cifras de latencia ni throughput.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ExclusiveMovies/sd-turbo | no disponible | no disponible | no disponible (model card cita preferencia sobre LCM-LoRA 1.5/XL sin cifras) | proprietary-exclusive-movies-ltd | Repositorio HF (234 descargas) |
| stabilityai/sd-turbo | no disponible | no disponible | Modelo base de referencia, un paso de inferencia | Licencia Stability AI (uso comercial sujeto a licencia) | Repositorio HF oficial |
| stabilityai/sdxl-turbo | no disponible | no disponible | Mayor calidad y seguimiento de prompt segun la model card de SD-Turbo | Licencia Stability AI | Repositorio HF oficial |

## Limitaciones y advertencias
- La calidad y el seguimiento de prompt son inferiores a los de SDXL-Turbo.
- Las imagenes generadas tienen una resolucion fija de 512x512 y no alcanzan un fotorrealismo perfecto.
- El modelo no puede renderizar texto legible en las imagenes.
- Las caras y personas en general pueden no generarse correctamente.
- La parte de autoencoder es lossy.
- Riesgo de sesgos y de generacion de contenido no fiel a hechos: la model card indica que el modelo no se entreno para ser factual ni para representar personas o eventos.
- No se documentan sesgos especificos en la informacion disponible.
- Licencia propietaria `proprietary-exclusive-movies-ltd` del publicador, con enlace a la licencia de Stability AI para el modelo base; el uso comercial esta sujeto a la licencia de Stability AI (https://stability.ai/license).
- El repositorio tiene 0 likes y 234 descargas, por lo que la trazabilidad de la licencia y del finetune no esta verificada.
- No usar en violacion de la Acceptable Use Policy de Stability AI.
- `inference: false` en la model card del autor: no hay inferencia alojada.

## Enlaces
- Hugging Face: https://huggingface.co/ExclusiveMovies/sd-turbo
- Licencia de SD-Turbo: https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Modelo base: https://huggingface.co/stabilityai/sd-turbo
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Repositorio generative-models: https://github.com/Stability-AI/generative-models
- Technical report (ADD): https://stability.ai/research/adversarial-diffusion-distillation
- Demo SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia Stability AI: https://stability.ai/license
- Politica de uso: https://stability.ai/use-policy
