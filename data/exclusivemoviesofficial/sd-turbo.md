# ExclusiveMoviesOfficial/sd-turbo

## Resumen

SD-Turbo es un modelo generativo de texto a imagen desarrollado por Stability AI, destilado a partir de Stable Diffusion 2.1 mediante una técnica denominada Adversarial Diffusion Distillation (ADD). Su principal particularidad es que puede sintetizar imágenes fotorrealistas en una sola evaluación de red (1 a 4 pasos de muestreo), lo que lo convierte en una herramienta adecuada para aplicaciones en tiempo real. La resolución nativa de generación es de 512x512 píxeles.

La ficha corresponde al repositorio `ExclusiveMoviesOfficial/sd-turbo`, que es una copia de los pesos de `stabilityai/sd-turbo` (revisión `b261bac6fd2cf515557d5d0707481eafa0485ec2`) republicada por EXCLUSIVE MOVIES LTD. Según la propia model card, todos los archivos compartidos con el repositorio original son idénticos byte a byte (20 archivos verificados por sha256), y este repositorio no ha entrenado, ajustado ni evaluado el modelo. La licencia es la Stability AI Community License, que no es una licencia de código abierto ni openrail++.

El modelo es relevante porque demuestra que es posible reducir drásticamente el número de pasos de difusión (de decenas a uno o dos) manteniendo una calidad de imagen competitiva, lo que abre la puerta a pipelines de generación de imágenes con latencias compatibles con interfaces interactivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion model (UNet) destilado de Stable Diffusion 2.1 mediante Adversarial Diffusion Distillation (ADD) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | no disponible (el repositorio incluye variante fp16) |
| Idiomas soportados | no disponible (prompts en texto; el modelo no declara lista de idiomas) |
| Licencia | stability-ai-community-license (Stability AI Community License Agreement) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

SD-Turbo es un modelo de difusión basado en UNet, derivado de Stable Diffusion 2.1. Se entrenó con Adversarial Diffusion Distillation (ADD), un método que combina destilación por puntuación (score distillation) para aprovechar un modelo de difusión profesor de gran escala, junto con una pérdida adversarial que garantiza alta fidelidad de imagen incluso en el régimen de uno o dos pasos de muestreo. El resultado es un modelo capaz de generar imágenes en 1 a 4 pasos, frente a los 20-50 pasos típicos de los modelos de difusión convencionales.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card original indica que el modelo se publica como artefacto de investigación para estudiar modelos de texto a imagen pequeños y destilados. Para mayor calidad y comprensión de prompts, Stability AI recomienda SDXL-Turbo.

## Capacidades

- Generación de texto a imagen fotorrealista en 1 a 4 pasos de inferencia.
- Generación de imagen a imagen (image-to-image), con la restricción de que `num_inference_steps * strength` debe ser mayor o igual a 1.
- No utiliza `guidance_scale` ni `negative_prompt`; se recomienda `guidance_scale=0.0`.
- Resolución nativa de 512x512 píxeles, aunque admite resoluciones mayores.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusión).
- Capacidades multilingües no declaradas explícitamente; el modelo procesa prompts de texto sin lista de idiomas publicada.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.

## Casos de uso

- Generación de imágenes en tiempo real para interfaces interactivas: gracias a que requiere un solo paso de inferencia, el modelo puede integrarse en aplicaciones donde el usuario ve la imagen generada casi instantáneamente tras escribir el prompt.
- Prototipado rápido de conceptos visuales en diseño: permite iterar sobre ideas de ilustración o composición en segundos, con 512x512 píxeles, antes de pasar a un modelo de mayor calidad como SDXL-Turbo.
- Investigación sobre modelos de difusión destilados: el modelo sirve como referencia para estudiar el régimen de pocos pasos y comparar con LCM-LoRA u otras técnicas de aceleración.
- Generación de imagen a imagen para edición ligera: con la restricción de que `num_inference_steps * strength >= 1`, puede usarse para variaciones rápidas de una imagen de entrada.
- Herramientas educativas y creativas: aplicaciones de demostración para enseñar conceptos de difusión y destilación adversarial en entornos académicos.
- Estudio de sesgos y seguridad en modelos generativos: al ser un artefacto de investigación, puede emplearse para analizar limitaciones y sesgos de modelos de difusión pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card original incluye gráficas de preferencia humana que indican que SD-Turbo evaluado en un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento de prompt frente a LCM-LoRA XL y LCM-LoRA 1.5, pero no se proporcionan cifras concretas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 13.0 GB y se ofrece variante fp16, pero no se confirma el tamaño exacto de pesos.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se confirma qué tarjetas consumer pueden ejecutarlo.
- Opciones de despliegue: librería `diffusers` (con `AutoPipelineForText2Image` y `AutoPipelineForImage2Image`), `transformers` y `accelerate`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusión).
- Latencia y throughput estimados: no disponible; la model card destaca la generación en un solo paso como ventaja de velocidad, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SD-Turbo | no disponible | no aplica | Preferido en 1 paso frente a LCM-LoRA XL y LCM-LoRA 1.5 (estudio de preferencia humana) | Stability AI Community License | Hugging Face (stabilityai/sd-turbo y copia ExclusiveMoviesOfficial/sd-turbo) |
| SDXL-Turbo | no disponible | no aplica | Recomendado por Stability AI para mayor calidad y comprensión de prompts | Stability AI Community License | Hugging Face (stabilityai/sdxl-turbo) |
| LCM-LoRA (XL y 1.5) | no disponible | no aplica | Inferior a SD-Turbo en preferencia humana a un paso según la model card | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia Stability AI Community License no es de código abierto ni openrail++; el uso comercial requiere consultar https://stability.ai/license o https://stability.ai/membership.
- El repositorio `ExclusiveMoviesOfficial/sd-turbo` es una copia no modificada de `stabilityai/sd-turbo`; no ha sido entrenado ni evaluado por el republicador, y las afirmaciones de entrenamiento y benchmarks son responsabilidad de Stability AI.
- Riesgo de alucinación y sesgos: no se dispone de información específica sobre sesgos conocidos en la documentación proporcionada.
- Limitaciones de contexto o idioma: no se declara lista de idiomas soportados ni límites de longitud de prompt.
- Restricciones de uso: la model card excluye usos descritos en la licencia; no se detallan en la información disponible.
- Para producción, la model card recomienda SDXL-Turbo si se necesita mayor calidad y comprensión de prompts.
- El modelo no usa `guidance_scale` ni `negative_prompt`; intentar usarlos puede degradar el resultado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo
- Repositorio original: https://huggingface.co/stabilityai/sd-turbo
- Licencia: https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Licencia comercial: https://stability.ai/license
- Membresía comercial: https://stability.ai/membership
- Repositorio de código: https://github.com/Stability-AI/generative-models
- Informe técnico (ADD): https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Provenance file by file: https://huggingface.co/ExclusiveMoviesOfficial/sd-turbo/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md
