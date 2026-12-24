# CorEvilMorty/stable-diffusion-v1-5

## Resumen

Stable Diffusion v1-5 es un modelo de difusion latente (latent diffusion model) para generacion de imagenes a partir de texto, desarrollado originalmente por Robin Rombach y Patrick Esser (CompVis, Universidad de Ludwigshafen y colaboradores). Este repositorio concreto, `CorEvilMorty/stable-diffusion-v1-5`, es un espejo no oficial del checkpoint original `runwayml/stable-diffusion-v1-5`, que fue deprecado y migrado a `sd-legacy/stable-diffusion-v1-5`. El autor del repositorio no tiene relacion con RunwayML ni con CompVis.

El modelo combina un autoencoder variacional (VAE) que comprime las imagenes a un espacio latente de menor dimension, un modelo de difusion U-Net que opera en ese espacio latente y un codificador de texto fijo CLIP ViT-L/14 que condiciona la generacion. El checkpoint v1-5 se inicializo con los pesos de Stable Diffusion v1-2 y se ajusto finamente durante 595.000 pasos a resolucion 512x512 sobre el subconjunto "laion-aesthetics v2 5+", con un 10% de dropout en el condicionamiento de texto para mejorar el muestreo con classifier-free guidance.

Sigue siendo relevante como referencia historica y como base para fine-tuning, aunque su calidad ha sido superada ampliamente por modelos posteriores (SDXL, SD 3, Flux). Su licencia CreativeML OpenRAIL-M permite uso comercial con restricciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model (VAE + U-Net + CLIP ViT-L/14 text encoder) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion; el prompt de texto se trunca a 77 tokens CLIP) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (soporta fp16 y fp32; existen cuantizaciones comunitarias de terceros no documentadas aqui) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (tambien diffusers); variantes `v1-5-pruned-emaonly.safetensors` y `v1-5-pruned.safetensors` |

## Arquitectura y entrenamiento

Stable Diffusion v1-5 es un modelo de difusion latente. Un VAE comprime las imagenes de 512x512x3 a un espacio latente de 64x64x4, donde opera una U-Net con bloques de atencion cruzada que incorpora el condicionamiento de texto. El texto se procesa con un codificador CLIP ViT-L/14 congelado, siguiendo el enfoque propuesto en el paper de Imagen. La generacion se realiza mediante muestreo iterativo con classifier-free guidance, que permite controlar la fidelidad al prompt.

El entrenamiento partio de los pesos de Stable Diffusion v1-2 y consistio en 595.000 pasos de ajuste fino a 512x512 sobre "laion-aesthetics v2 5+" (un filtrado por puntuacion estetica del dataset LAION-5B), con un 10% de dropout en el condicionamiento de texto. No se documenta en la informacion disponible el uso de RLHF ni DPO (no aplica a modelos de difusion de esta generacion). Como innovacion tecnica destacable, el enfoque de difusion latente reduce drasticamente el coste computacional frente a la difusion en espacio de pixeles, permitiendo inferencia en GPUs de consumo.

## Capacidades

- Generacion de imagenes fotorrealistas e ilustraciones a partir de prompts de texto en ingles.
- Edicion y modificacion de imagenes (image-to-image, inpainting) mediante pipelines de Diffusers.
- Control de la generacion mediante classifier-free guidance (escala de guidance ajustable).
- Integracion con ecosistemas de terceros: Diffusers, ComfyUI, Automatic1111, SD.Next, InvokeAI.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni capacidades de agente.
- Capacidades multilingues limitadas al ingles en el prompt (el codificador CLIP ViT-L/14 esta entrenado principalmente en ingles).
- No soporta vision, audio ni otras modalidades de entrada.

## Casos de uso

- Generacion de arte conceptual y prototipado visual: el modelo permite crear bocetos e ilustraciones a partir de descripciones textuales, util en fases tempranas de diseno donde se necesita explorar rapidamente variaciones esteticas.
- Fine-tuning con LoRA o DreamBooth para estilos o personajes concretos: al ser un checkpoint pequeno y bien documentado, es una base habitual para adaptaciones personalizadas con datasets reducidos.
- Investigacion sobre sesgos y limitaciones de modelos generativos: la model card lo orienta explicitamente a estudiar sesgos y comportamientos problematicos en modelos de difusion.
- Herramientas educativas y creativas: generacion de ilustraciones para materiales didacticos o proyectos artisticos donde se requiere un modelo ligero y con licencia permisiva.
- Integracion en pipelines de edicion de imagen (img2img, inpainting): permite retocar o rellenar regiones de imagenes existentes mediante mascaras y prompts.
- Benchmarking y comparacion historica: util como linea base para medir la evolucion de modelos de difusion posteriores en tareas de generacion texto-imagen.
- Prototipado de interfaces de generacion de imagen en local: al caber en GPUs de consumo, permite desarrollar demos y pruebas de concepto sin infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 a resolucion 512x512 (estimacion basada en el tamano tipico del checkpoint v1-5; el recuento de parametros del repo no esta verificado).
- GPU recomendadas: NVIDIA RTX 3060 (12 GB), RTX 4070, RTX 4090, A100, H100. Cualquier GPU con al menos 6 GB de VRAM en fp16 es suficiente para inferencia a 512x512.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM (RTX 2060 6 GB en adelante). Con cuantizaciones comunitarias de terceros puede reducirse aun mas, aunque no estan documentadas en este repositorio.
- Opciones de despliegue: Diffusers (StableDiffusionPipeline), ComfyUI, Automatic1111, SD.Next, InvokeAI. El repositorio original de RunwayML esta deprecado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion v1-5 (este repo) | No disponible | 512x512 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face (espejo no oficial) |
| Stable Diffusion v1-2 | No disponible | 512x512 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face (CompVis) |
| Stable Diffusion v2-1 | No disponible | 512x512 / 768x768 | 77 tokens OpenCLIP | CreativeML OpenRAIL++-M | Hugging Face (Stability AI) |
| SDXL 1.0 | No disponible | 1024x1024 | 77 tokens (doble encoder) | CreativeML OpenRAIL++-M | Hugging Face (Stability AI) |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entreno sobre LAION-5B filtrado por estetica, por lo que hereda sesgos de representacion y estereotipos del dataset. La model card advierte explicitamente contra generar contenido que propague estereotipos historicos o actuales.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero el modelo no fue entrenado para representar hechos o personas reales; generar contenido factual es out-of-scope.
- Limitaciones de contexto o idioma: el prompt se limita a 77 tokens CLIP y funciona principalmente en ingles; prompts en otros idiomas degradan la calidad.
- Restricciones de licencia: CreativeML OpenRAIL-M permite uso comercial, pero incluye restricciones de uso responsable (prohibicion de usos maliciosos, daninos o discriminatorios). Es necesario revisar los terminos completos antes de uso en produccion.
- Caveats para produccion: este repositorio es un espejo no oficial de un checkpoint deprecado; se recomienda usar `sd-legacy/stable-diffusion-v1-5` o `stable-diffusion-v1-5/stable-diffusion-v1-5` como fuentes mantenidas. El autor del repo no tiene afiliacion con los creadores originales.
- La model card indica que el modelo esta destinado a investigacion; el uso comercial esta permitido por licencia pero debe evaluarse con cautela.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CorEvilMorty/stable-diffusion-v1-5
- Repositorio legacy mantenido: https://huggingface.co/sd-legacy/stable-diffusion-v1-5
- Repositorio original deprecado: https://huggingface.co/runwayml/stable-diffusion-v1-5
- Blog de Stable Diffusion en Hugging Face: https://huggingface.co/blog/stable_diffusion
- Paper de Latent Diffusion Models: https://arxiv.org/abs/2112.10752
- Paper de classifier-free guidance: https://arxiv.org/abs/2207.12598
- Paper de CLIP: https://arxiv.org/abs/2103.00020
- Paper de Imagen: https://arxiv.org/abs/2205.11487
- Paper de LAION-5B: https://arxiv.org/abs/1910.09700
- Repositorio GitHub de CompVis: https://github.com/CompVis/stable-diffusion
- Repositorio GitHub de RunwayML (deprecado): https://github.com/runwayml/stable-diffusion
- Libreria Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Automatic1111: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- SD.Next: https://github.com/vladmandic/automatic
- InvokeAI: https://github.com/invoke-ai/InvokeAI
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
