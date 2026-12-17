# ExclusiveMovies/sd-turbo

## Resumen
SD-Turbo es un modelo de difusion texto-a-imagen destilado por Stability AI a partir de Stable Diffusion 2.1, disenado para sintetizar imagenes fotorrealistas en una unica evaluacion de la red (1 paso de inferencia). Esta alojado en el repositorio de Hugging Face `ExclusiveMovies/sd-turbo`, un espejo o redistribucion del modelo original `stabilityai/sd-turbo`, con 0 descargas y 0 likes en el momento de la consulta y un tamano de repositorio de 13,0 GB.

Su relevancia radica en el metodo de entrenamiento: Adversarial Diffusion Distillation (ADD), que combina destilacion por score con una perdida adversarial para mantener fidelidad en el regimen de uno o dos pasos de muestreo. Esto lo hace adecuado para aplicaciones en tiempo real y para investigacion sobre modelos generativos pequenos y destilados. La model card recomienda SDXL-Turbo para mayor calidad y comprension de prompts.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion generativo texto-a-imagen (destilado de Stable Diffusion 2.1) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; variante fp16 mencionada en la model card) |
| Idiomas soportados | no disponible (prompts en texto; la model card no detalla idiomas) |
| Licencia | stability-ai-community-license (etiquetada como "other" con enlace a https://stability.ai/license) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento
SD-Turbo es una version destilada de Stable Diffusion 2.1 entrenada para sintesis en tiempo real mediante Adversarial Diffusion Distillation (ADD). El metodo utiliza destilacion por score para aprovechar modelos de difusion de gran escala ya entrenados como senal de profesor, y lo combina con una perdida adversarial que garantiza alta fidelidad de imagen incluso en el regimen de uno o dos pasos de muestreo.

El modelo no utiliza `guidance_scale` ni `negative_prompt` (se desactivan con `guidance_scale=0.0`). Genera preferentemente imagenes de 512x512 pixeles, aunque admite tamanos mayores. Un solo paso de inferencia es suficiente para producir imagenes de alta calidad. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card no los detalla.

## Capacidades
- Generacion de texto a imagen en un unico paso de inferencia (1 a 4 pasos).
- Generacion de imagen a imagen (image-to-image), con la condicion de que `num_inference_steps * strength` sea mayor o igual a 1.
- Sintesis fotorrealista de imagenes a resolucion fija de 512x512 pixeles (admite tamanos superiores).
- Integracion con la libreria `diffusers` mediante `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponible.
- No dispone de modo de razonamiento (thinking), vision ni audio.

## Casos de uso
- Investigacion sobre modelos generativos destilados: el modelo sirve como artefacto de investigacion para estudiar modelos texto-a-imagen pequenos y destilados, tal como indica la model card.
- Aplicaciones en tiempo real: gracias a la generacion en un solo paso, es adecuado para prototipos de sintesis de imagen de baja latencia en interfaces interactivas.
- Generacion de arte y diseno: produccion de ilustraciones y material creativo a partir de prompts de texto en flujos artisticos y de diseno.
- Herramientas educativas y creativas: integracion en aplicaciones de ensenanza o creacion que requieran generacion rapida de imagenes.
- Investigacion sobre seguridad y sesgos: el modelo puede emplearse para sondear y comprender limitaciones y sesgos de modelos generativos.
- Edicion de imagenes mediante image-to-image: transformacion de imagenes existentes con prompts de texto, controlando el numero de pasos y la fuerza de la transformacion.
- Estudio del impacto de modelos generativos en tiempo real: analisis de como la generacion instantanea afecta a flujos de trabajo y productos.

## Benchmarks y rendimiento
La model card incluye graficos de evaluacion de preferencia humana que comparan SD-Turbo (evaluado a un paso) frente a LCM-Lora XL y LCM-Lora 1.5, mostrando preferencia por SD-Turbo en calidad de imagen y seguimiento de prompt. No se proporcionan cifras numericas concretas de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el ejemplo de la model card usa `torch_dtype=torch.float16` en CUDA.
- GPU recomendadas: no disponible; la model card no especifica modelos de GPU concretos.
- Compatibilidad con GPU de consumo: no disponible; no se indica si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: `diffusers` con `transformers` y `accelerate` (segun el ejemplo de la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de difusion).
- Latencia y throughput estimados: no disponible; la model card destaca la generacion en un solo paso como caracteristica de tiempo real, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo | no disponible | no aplica | Preferido por votantes humanos frente a LCM-Lora XL y LCM-Lora 1.5 a un paso | stability-ai-community-license | Hugging Face (espejo `ExclusiveMovies/sd-turbo`; original `stabilityai/sd-turbo`) |
| SDXL-Turbo | no disponible | no aplica | Mayor calidad y comprension de prompt que SD-Turbo (segun la model card) | stability-ai-community-license | Hugging Face (`stabilityai/sdxl-turbo`) |
| LCM-Lora XL | no disponible | no aplica | Inferior a SD-Turbo en preferencia humana a un paso | no disponible | no disponible |
| LCM-Lora 1.5 | no disponible | no aplica | Inferior a SD-Turbo en preferencia humana a un paso | no disponible | no disponible |

## Limitaciones y advertencias
- La calidad y el seguimiento de prompt son inferiores a los de SDXL-Turbo.
- Las imagenes generadas tienen resolucion fija de 512x512 pixeles y el modelo no alcanza un fotorrealismo perfecto.
- El modelo no puede renderizar texto legible.
- Las caras y las personas en general pueden no generarse correctamente.
- La parte de autoencoding del modelo es con perdida (lossy).
- El modelo no fue entrenado para representar de forma factual personas o eventos; generar ese contenido queda fuera de alcance.
- Uso comercial sujeto a la Stability AI Community License; para uso comercial debe consultarse https://stability.ai/license y https://stability.ai/membership.
- Debe respetarse la Acceptable Use Policy de Stability AI (https://stability.ai/use-policy).
- El repositorio consultado tiene 0 descargas y 0 likes, y su autor es `ExclusiveMovies`, no Stability AI; conviene verificar la procedencia y la integridad de los pesos frente al modelo original `stabilityai/sd-turbo`.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repositorio (13,0 GB).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/sd-turbo
- Modelo original en Hugging Face: https://huggingface.co/stabilityai/sd-turbo
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo/
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Repositorio GitHub de generative-models: https://github.com/Stability-AI/generative-models
- Informe tecnico (Adversarial Diffusion Distillation): https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia: https://stability.ai/license
- Membresia comercial: https://stability.ai/membership
- Politica de uso aceptable: https://stability.ai/use-policy
