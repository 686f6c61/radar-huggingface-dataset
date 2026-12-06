# ExclusiveMoviesOfficial/sd-turbo

## Resumen

SD-Turbo es un modelo generativo de texto a imagen desarrollado por Stability AI, distribuido en Hugging Face bajo el identificador ExclusiveMoviesOfficial/sd-turbo. Se trata de una destilación de Stable Diffusion 2.1 entrenada para síntesis en tiempo real: es capaz de generar imágenes fotorrealistas a partir de un prompt de texto en una sola evaluación de red, frente a las decenas de pasos que requieren los modelos de difusión convencionales.

El modelo emplea la técnica Adversarial Diffusion Distillation (ADD), que combina destilación de puntuación (score distillation) usando un modelo de difusión grande como profesor, con una pérdida adversaria que preserva la fidelidad de imagen en el régimen de uno o dos pasos de muestreo. La arquitectura subyacente es la de Stable Diffusion 2.1 (UNet con autoencoder latente y codificador de texto CLIP), con 865.910.724 parámetros en los pesos safetensors.

Su relevancia actual reside en la latencia: al necesitar un único paso de inferencia y desactivar la escala de guiado (guidance_scale=0.0), permite aplicaciones interactivas y de tiempo real que serían inviables con modelos de difusión estándar. Stability AI lo publica como artefacto de investigación y recomienda SDXL-Turbo para mayor calidad y comprensión de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de difusion latente (destilada de Stable Diffusion 2.1) con autoencoder y codificador de texto CLIP |
| Parametros totales | 865.910.724 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo texto-imagen; sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | fp16 (variante oficial); no se documentan otras en la model card |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | no disponible en el repo; uso comercial sujeto a https://stability.ai/license y https://stability.ai/membership |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

SD-Turbo es una destilacion de Stable Diffusion 2.1, un modelo de difusion latente con UNet, autoencoder variacional y codificador de texto CLIP. El entrenamiento utiliza Adversarial Diffusion Distillation (ADD), un metodo que emplea destilacion de puntuacion para aprovechar un modelo de difusion de gran escala preentrenado como senal de profesor, y lo combina con una perdida adversaria que garantiza alta fidelidad de imagen incluso con uno o dos pasos de muestreo. El resultado es un modelo que sintetiza imagenes de 512x512 en una sola evaluacion de red.

La innovacion tecnica principal es precisamente ese regimen de pocos pasos: el modelo no utiliza guidance_scale ni negative_prompt (se desactivan con guidance_scale=0.0), lo que simplifica el pipeline de inferencia. Para image-to-image, el numero de pasos efectivos es int(num_inference_steps * strength), y se recomienda que el producto sea mayor o igual a 1. No se detallan en la model card el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto a imagen fotorrealista en un unico paso de inferencia.
- Generacion imagen a imagen (image-to-image) con control de fuerza y pasos.
- Sintesis rapida orientada a aplicaciones en tiempo real.
- Resolucion nativa de 512x512, con soporte para tamanos mayores (aunque la model card recomienda 512x512).
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision de entrada ni audio.
- Capacidades multilingues: no documentadas; los ejemplos de la model card estan en ingles.

## Casos de uso

- Prototipado rapido de interfaces creativas: al generar en un solo paso, permite previsualizaciones instantaneas mientras el usuario escribe el prompt, con latencia muy inferior a la de un modelo de difusion estandar.
- Herramientas de diseno y arte generativo: util para explorar variaciones de concepto en sesiones interactivas donde el usuario itera sobre imagenes de 512x512 sin esperas largas.
- Investigacion sobre modelos generativos en tiempo real: el modelo esta pensado explicitamente como artefacto de investigacion para estudiar modelos destilados pequenos y su despliegue seguro.
- Edicion imagen a imagen ligera: con num_inference_steps=2 y strength=0.5 se obtiene una transformacion de una imagen inicial en un solo paso efectivo, adecuada para filtros o estilizaciones rapidas.
- Generacion de assets para videojuegos o prototipos: imagenes de 512x512 generadas en lote con bajo coste computacional para placeholders y moodboards.
- Estudio de sesgos y seguridad en modelos generativos: la model card incluye entre sus usos previstos el sondeo de limitaciones y sesgos y el despliegue seguro frente a contenido danino.
- Educacion y herramientas creativas: integracion en entornos docentes donde se necesita generacion de imagenes con recursos de GPU modestos.

## Benchmarks y rendimiento

La model card incluye graficos de preferencia humana (image_quality_one_step.png y prompt_alignment_one_step.png) que indican que SD-Turbo evaluado en un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento del prompt frente a LCM-Lora XL y LCM-Lora 1.5. No se proporcionan valores numericos de benchmarks estandar (MMLU, HumanEval, GSM8K no aplican a un modelo texto-imagen; FID, CLIP score u otros no se detallan).

| Comparacion | Resultado declarado |
|---|---|
| SD-Turbo (1 paso) vs LCM-Lora XL | Preferido por votantes humanos en calidad de imagen y seguimiento del prompt |
| SD-Turbo (1 paso) vs LCM-Lora 1.5 | Preferido por votantes humanos en calidad de imagen y seguimiento del prompt |
| SD-Turbo vs SDXL-Turbo | SDXL-Turbo ofrece mayor calidad y comprension de prompts (segun la model card) |

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 865,9 M de parametros; en fp16 los pesos ocupan aproximadamente 1,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4-6 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 4 GB de VRAM; el ejemplo oficial usa torch.float16 y pipe.to("cuda"). Para lotes grandes o resoluciones superiores a 512x512 se recomienda 8 GB o mas.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060 y superiores; tambien en GPUs integradas con suficiente memoria compartida, aunque con mayor latencia.
- Opciones de despliegue: diffusers (AutoPipelineForText2Image y AutoPipelineForImage2Image), con transformers y accelerate. No se documentan en la model card integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de difusion).
- Latencia y throughput estimados: no disponibles de forma numerica; la propuesta del modelo es la generacion en un unico paso, lo que reduce drasticamente el coste frente a pipelines multi-paso.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Pasos tipicos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo | 865,9 M | 512x512 | 1-4 | no disponible en el repo; uso comercial via stability.ai/license | Hugging Face (diffusers) |
| SDXL-Turbo | no disponible en la informacion | no disponible | 1-4 | sujeta a licencia de Stability AI | Hugging Face (stabilityai/sdxl-turbo) |
| LCM-Lora 1.5 | no disponible en la informacion | no disponible | multi-paso con LoRA | no disponible | referenciado en la model card |
| LCM-Lora XL | no disponible en la informacion | no disponible | multi-paso con LoRA | no disponible | referenciado en la model card |

Segun la model card, SD-Turbo en un paso es preferido por votantes humanos frente a LCM-Lora XL y LCM-Lora 1.5 en calidad y seguimiento del prompt, mientras que SDXL-Turbo ofrece mayor calidad y comprension de prompts que SD-Turbo.

## Limitaciones y advertencias

- La calidad y el alineamiento con el prompt son inferiores a los de SDXL-Turbo.
- Las imagenes generadas tienen resolucion fija de 512x512 y el modelo no alcanza un fotorrealismo perfecto.
- El modelo no puede renderizar texto legible.
- Las caras y las personas en general pueden no generarse correctamente.
- La parte de autoencoder del modelo es con perdida (lossy), lo que afecta a la fidelidad de reconstruccion.
- El modelo no fue entrenado para representar hechos o personas reales; generar contenido factual o de personas reales queda fuera de su alcance.
- Riesgo de sesgos: la model card no detalla sesgos especificos, pero advierte de que el modelo puede generar contenido danino y recomienda su estudio y despliegue seguro.
- Restricciones de licencia: el uso comercial requiere consultar https://stability.ai/license y https://stability.ai/membership; el repo no declara una licencia explicita.
- Uso sujeto a la Acceptable Use Policy de Stability AI (https://stability.ai/use-policy).
- No se documentan idiomas soportados; los ejemplos y la evaluacion estan en ingles.
- El repositorio pertenece a un autor de terceros (ExclusiveMoviesOfficial) que redistribuye el modelo de Stability AI; conviene verificar la procedencia y los pesos antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Modelo original de referencia: https://huggingface.co/stabilityai/sd-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo/
- Repositorio generative-models: https://github.com/Stability-AI/generative-models
- Informe tecnico (Adversarial Diffusion Distillation): https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia comercial: https://stability.ai/license
- Membresia comercial: https://stability.ai/membership
- Politica de uso aceptable: https://stability.ai/use-policy
