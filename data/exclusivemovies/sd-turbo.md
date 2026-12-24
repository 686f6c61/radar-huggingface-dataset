# ExclusiveMovies/sd-turbo

## Resumen
ExclusiveMovies/sd-turbo es un repositorio de 13,0 GB publicado en Hugging Face que empaqueta una model card de SD-Turbo, el modelo generativo de texto a imagen de Stability AI obtenido por destilacion de Stable Diffusion 2.1. Se trata de un modelo de difusion latente capaz de sintetizar imagenes fotorrealistas a 512x512 pixeles en una sola evaluacion de red, mediante el metodo Adversarial Diffusion Distillation (ADD), que combina destilacion por puntuacion con una perdida adversaria.

El problema que resuelve es el coste computacional de la difusion clasica: frente a los 25-50 pasos habituales de un modelo difusor estandar, SD-Turbo trabaja con 1 a 4 pasos, lo que habilita aplicaciones interactivas en tiempo real sobre hardware consumer. El repositorio es una copia de terceros (autor "ExclusiveMovies") del modelo original de Stability AI, no un desarrollo propio, y arrastra la misma licencia restrictiva.

El modelo es relevante para evaluar la familia de difusion destilada de baja latencia, pero debe tenerse en cuenta que la model card original recomienda SDXL-Turbo para mayor calidad y comprension de prompts, y que la licencia de comunidad de Stability AI condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet de Stable Diffusion 2.1 destilada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; generacion condicionada por prompt de texto) |
| Tipos de cuantizacion | no especificados en la informacion; el ejemplo de la model card usa torch_dtype=torch.float16 con variante fp16 |
| Idiomas soportados | no disponibles (prompts de texto; no se declara cobertura linguistica) |
| Licencia | stability-ai-community-license (tag license:other en el repo) |
| Formato de pesos | safetensors (libreria diffusers) |

Datos adicionales del repositorio: pipeline text-to-image, libreria diffusers, clase diffusers:StableDiffusionPipeline, 68 descargas, 0 likes, creado el 2026-12-05 y actualizado el 2026-12-23. Tamano del repo: 13,0 GB. El recuento de parametros no ha sido verificado y no se infiere tamano de pesos ni VRAM a partir de el.

## Arquitectura y entrenamiento
SD-Turbo es una version destilada de Stable Diffusion 2.1 (modelo de difusion latente, con UNet y autoencoder latente, condicionado por un codificador de texto). El entrenamiento emplea Adversarial Diffusion Distillation (ADD), que combina destilacion por puntuacion usando el difusor maestro de gran escala como senal de profesor y una perdida adversaria para preservar la fidelidad de imagen en el regimen de uno o dos pasos. Segun la model card, SD-Turbo evaluado a un solo paso es preferido por votantes humanos en calidad de imagen y seguimiento de prompt frente a LCM-LoRA XL y LCM-LoRA 1.5.

No se proporcionan en la informacion disponible detalles de numero de tokens de entrenamiento, composicion del dataset ni de etapas de RLHF o DPO, aunque en difusion no son aplicables en el mismo sentido que en modelos de lenguaje. Como innovacion tecnica destacable, el metodo ADD permite reducir la muestra a 1-4 evaluaciones de red, y la model card especifica que el modelo no usa guidance_scale ni negative_prompt (se desactiva con guidance_scale=0.0).

## Capacidades
- Generacion de imagenes a partir de prompt de texto en un solo paso (text-to-image), con resolucion preferente de 512x512 pixeles.
- Generacion imagen a imagen (image-to-image) mediante la pipeline de diffusers, con la restriccion de que num_inference_steps * strength debe ser mayor o igual que 1.
- Sintesis rapida para flujos interactivos y de tiempo real gracias a la evaluacion en 1-4 pasos.
- Generacion de arte, ilustraciones y contenido visual para diseno y procesos creativos.
- Capacidad de ser usado como objeto de investigacion en modelos generativos y en estudios de despliegue seguro.
- No dispone de: tool calling, function calling, soporte de agentes, razonamiento multi-paso, vision de entrada, audio ni capacidad de renderizar texto legible.
- Multilingue: no disponible; no se declara cobertura de idiomas para los prompts.

## Casos de uso
- Prototipado visual interactivo: el modelo genera una imagen 512x512 en 1 paso, lo que permite a disenadores iterar prompts y ver resultados casi instantaneos en lugar de esperar decenas de pasos de difusion.
- Generacion de imagenes en imagen-a-imagen para retoque rapido: con num_inference_steps=2 y strength=0.5 se aplica un paso efectivo de transformacion sobre una imagen inicial, util para variaciones estilisticas de bocetos.
- Investigacion sobre difusion destilada: el modelo es un artefacto de investigacion de Stability AI optimizado para estudiar modelos pequenos y destilados, adecuado para experimentos comparativos de destilacion adversarial.
- Estudio de sesgos y seguridad de modelos generativos: el repositorio permite sondear las limitaciones y sesgos de un difusor destilado y evaluar tecnicas de despliegue seguro.
- Herramientas educativas y creativas: por su baja latencia y facilidad de ejecucion con diffusers, es util en aulas y demos donde el presupuesto de computo es limitado.
- Generacion de material de inspiracion en pipelines de diseno: como generador de candidatos rapidos que luego se refinan con SDXL-Turbo o con un modelo de diferencial de mayor calidad.
- Evaluacion de licencias de IA: sirve como caso practico para revisar las implicaciones de la Stability AI Community License en productos propios.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card incluye graficas de preferencia humana (image_quality_one_step.png y prompt_alignment_one_step.png) que indican que SD-Turbo a un solo paso es preferido sobre LCM-LoRA XL y LCM-LoRA 1.5 en calidad de imagen y seguimiento de prompt, pero no se proporcionan cifras concretas en el texto disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio de 13,0 GB sugiere pesos en varios formatos; el ejemplo de la model card carga la variante fp16 en CUDA, por lo que esta variante es la referencia practica.
- GPU recomendadas: no se indican modelos concretos en la informacion; el ejemplo usa pipe.to("cuda") sin especificar GPU. No se puede confirmar el ajuste en tarjetas concretas como A100, H100 o RTX 4090 sin datos de VRAM.
- Ajuste en GPU consumer: no disponible de forma verificada; la model card no declara requisitos minimos.
- Opciones de despliegue: Diffusers (AutoPipelineForText2Image y AutoPipelineForImage2Image) con pip install diffusers transformers accelerate --upgrade. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a un difusor).
- Latencia y throughput estimados: no disponibles; el modelo esta disenado para 1-4 pasos, pero no se aportan medidas de milisegundos por imagen.

## Comparativa con modelos similares

| Modelo | Arquitectura | Pasos de inferencia | Resolucion | Contexto / prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SD-Turbo | Difusion latente destilada (ADD) | 1-4 | 512x512 | Prompt en texto | stability-ai-community-license | Repo original y copia ExclusiveMovies |
| SDXL-Turbo | Difusion latente destilada (ADD) | 1-4 | Mayor que 512x512 (segun la model card) | Prompt en texto | stability-ai-community-license | Repo stabilityai/sdxl-turbo |
| Stable Diffusion 2.1 | Difusion latente | 25-50 (tipico) | 512x512 | Prompt en texto | Licencia de Stability AI | Repo stabilityai/stable-diffusion-2-1 |
| LCM-LoRA XL | LoRA de destilacion sobre SDXL | 4-8 | Base SDXL | Prompt en texto | Segun modelo base | Repositorios de LoRA |

Criterios de comparacion: SDXL-Turbo ofrece mayor calidad y comprension de prompts segun la propia model card de SD-Turbo; SD 2.1 es el modelo padre, significativamente mas lento; LCM-LoRA XL y LCM-LoRA 1.5 son los comparadores usados en el estudio de preferencia humana, y SD-Turbo a un paso queda por delante de ambos en ese estudio.

## Limitaciones y advertencias
- La calidad y el alineamiento con el prompt son inferiores a los de SDXL-Turbo, segun la model card original.
- Las imagenes generadas tienen resolucion fija de 512x512 pixeles y no alcanzan un fotorrealismo perfecto.
- El modelo no puede renderizar texto legible.
- Las caras y las personas en general pueden no generarse correctamente.
- La parte de autoencoding del modelo es con perdida, lo que afecta a la fidelidad de reconstruccion.
- El modelo no fue entrenado para representaciones factuales o veraces de personas o eventos; usarlo para ello queda fuera de alcance.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible, pero la model card remite a su uso para sondear limitaciones y sesgos.
- Licencia: el uso comercial no esta garantizado por defecto; la model card indica que para uso comercial se consulte https://stability.ai/license y https://stability.ai/membership, y el uso debe respetar la Acceptable Use Policy de Stability AI.
- En el propio repositorio figura el campo inference: false, lo que sugiere que la inferencia gestionada en Hugging Face no esta habilitada para esta copia.
- Es una copia de terceros (autor ExclusiveMovies, 68 descargas, 0 likes) creada el 2026-12-05; no hay verificacion de integridad de los pesos frente al repositorio oficial de Stability AI.
- El recuento de parametros del repositorio no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- No se declaran idiomas soportados, por lo que el comportamiento con prompts en castellano no esta documentado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMovies/sd-turbo
- Modelo original SD-Turbo: https://huggingface.co/stabilityai/sd-turbo
- SDXL-Turbo: https://huggingface.co/stabilityai/sdxl-turbo
- Stable Diffusion 2.1: https://huggingface.co/stabilityai/stable-diffusion-2-1
- Licencia: https://huggingface.co/stabilityai/sd-turbo/blob/main/LICENSE.md
- Repositorio GitHub de Stability AI: https://github.com/Stability-AI/generative-models
- Informe tecnico ADD: https://stability.ai/research/adversarial-diffusion-distillation
- Demo de SDXL-Turbo: http://clipdrop.co/stable-diffusion-turbo
- Licencia y membresia para uso comercial: https://stability.ai/license y https://stability.ai/membership
- Politica de uso aceptable: https://stability.ai/use-policy
