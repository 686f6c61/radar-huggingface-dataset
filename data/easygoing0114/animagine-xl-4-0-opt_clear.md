# easygoing0114/animagine-xl-4.0-opt_clear

## Resumen

Animagine XL 4.0 Opt_clear es un ajuste fino (fine-tune) del modelo de difusion de imagenes Animagine XL 4.0 Opt, desarrollado por el usuario easygoing0114 sobre la base cagliostrolab/animagine-xl-4.0. Su proposito es generar ilustraciones de estilo anime con mayor contraste, colores mas saturados y detalles mas refinados que el modelo original. No es un modelo de lenguaje: es un modelo de difusion texto-a-imagen basado en la arquitectura Stable Diffusion XL (SDXL).

El modelo se publica en dos variantes: los pesos completos en precision original (un repositorio de 16,4 GB) y una version ligera denominada INT8_ConvRot_HQ, en la que solo las capas intermedias de la UNet se convierten a formato INT8_ConvRot mientras CLIP y VAE permanecen inalterados. Esta variante comprimida esta pensada para entornos con poca VRAM (4-6 GB) y es compatible con ComfyUI y Stable Diffusion webUI Forge NEO.

Su relevancia actual radica en que ofrece una alternativa especializada en ilustracion anime sobre SDXL con licencia OpenRAIL++, sin datos de benchmarks publicados y con un despliegue sencillo en herramientas de generacion de imagenes ampliamente usadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion XL (SDXL): UNet + encoder de texto CLIP + VAE, modelo de difusion texto-a-imagen |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | Pesos completos y variante ligera INT8_ConvRot_HQ (UNet en INT8_ConvRot, CLIP y VAE sin cambios) |
| Idiomas soportados | no disponible |
| Licencia | openrail++ (CreativeML Open RAIL++-M) |
| Formato de pesos | safetensors (repositorio de 16,4 GB) |

## Arquitectura y entrenamiento

Se trata de un modelo de difusion de imagenes basado en SDXL, compuesto por una UNet, un encoder de texto CLIP y un VAE. El modelo parte de cagliostrolab/animagine-xl-4.0 (etiquetado como base_model:finetune) y fue ajustado para incrementar el contraste, la riqueza de color y el nivel de detalle de las ilustraciones respecto a la variante Animagine-XL 4.0 Opt original.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF/DPO (no aplica en difusion) u otras tecnicas como DreamBooth o LoRA. La innovacion tecnica destacable documentada es la variante INT8_ConvRot_HQ: una cuantizacion INT8 con rotacion de canales aplicada exclusivamente a las capas intermedias de la UNet, que reduce el consumo de VRAM manteniendo CLIP y VAE en precision original. La calidad de imagen es ligeramente inferior a la version original, pero permite generacion rapida en GPUs de 4-6 GB.

La model card recomienda CFG 4-6, sampler DPM++ 2M SDE (o Euler a), scheduler beta y 15-25 pasos (en torno a 20). Las etiquetas de mejora de calidad son `masterpiece, high score, great score, absurdres`, y se proporciona un prompt negativo recomendado estandar para anime.

## Capacidades

- Generacion de imagenes de ilustracion de estilo anime a partir de prompts de texto (texto-a-imagen), tanto en resolucion base SDXL como en proceso de img2img y upscaling via herramientas externas.
- Mayor contraste, saturacion de color y detalle fino en comparacion con Animagine XL 4.0 Opt original, segun comparativas de la model card.
- Generacion en entornos de baja VRAM (4-6 GB) mediante la variante ligera INT8_ConvRot_HQ.
- Compatible con ComfyUI y Stable Diffusion webUI Forge NEO para la variante INT8_ConvRot; el modelo completo es compatible con los pipelines SDXL habituales.
- No dispone de capacidades de lenguaje, razonamiento, codigo, tool calling, agentes ni multimodalidad de texto, al no ser un modelo de lenguaje.
- Compatible con prompts negativos, CFG, schedulers y detailers/upscalers externos (RealESRGAN_x4Plus Anime 6B, IllustrationJaNai_V1_ESRGAN).

## Casos de uso

- Generacion de ilustraciones anime para proyectos personales: usar el modelo con el prompt negativo y tags de calidad recomendados para obtener personajes y escenas con mayor contraste y detalle que el original.
- Creacion de portadas y arte conceptual en estudios de animacion o videojuegos indie: el ajuste mejora el detalle fino en close-ups, util para bocetos y referencias visuales de produccion.
- Generacion en equipos con VRAM limitada: la variante INT8_ConvRot_HQ permite iterar en GPUs de 4-6 GB, adecuada para prototipado rapido en portatiles con GPU consumer.
- Integracion en flujos de ComfyUI: con nodos personalizados (los "easygoing nodes" citados en la model card) se puede mejorar la codificacion de prompts en SDXL y automatizar pipelines de generacion.
- Upscaling y refinado: combinando el modelo con detailers y upscalers externos (RealESRGAN_x4Plus Anime 6B) se obtienen ilustraciones de mayor resolucion, utiles para impresion o fondos de pantalla.
- Fine-tuning adicional y LoRA: al heredar la base Animagine XL 4.0, el modelo puede usarse como punto de partida para ajustes especificos de estilo o personaje.
- Generacion de assets para redes y contenido de fans: produccion de imagenes estilo anime con coherencia estetica para ilustracion editorial o promocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye comparativas visuales cualitativas frente a Animagine-XL_4.0_Opt original, sin metricas numericas (FID, CLIP score u otras).

## Requisitos de hardware

- VRAM estimada: la version completa de SDXL requiere del orden de 8-12 GB de VRAM en inferencia a resolucion base; la variante INT8_ConvRot_HQ esta disenada para entornos de 4-6 GB.
- GPU recomendadas: para la version completa, GPUs de gama alta con 12 GB o mas (RTX 3080/4070 Ti, RTX 4090, A100, H100); para la variante INT8_ConvRot, GPUs consumer de 4-6 GB (RTX 3050, GTX 1660, portatiles con GPU dedicada).
- Cabe en GPU consumer: si, gracias a la variante INT8_ConvRot_HQ; la version completa cabe en GPUs consumer con 12 GB o mas.
- Opciones de despliegue: ComfyUI y Stable Diffusion webUI Forge NEO (soporte confirmado de INT8_ConvRot); cualquier pipeline SDXL estandar (Diffusers, A1111) para los pesos completos.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card indica que la variante ligera es "especialmente adecuada para generacion rapida" en baja VRAM, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Animagine XL 4.0 Opt_clear (este) | no disponible (SDXL) | no aplica | Sin benchmarks; mayor contraste y detalle que el original segun la card | OpenRAIL++ | Hugging Face, Civitai |
| Animagine XL 4.0 Opt (original) | no disponible (SDXL) | no aplica | Referencia base; sin benchmarks | OpenRAIL++ | Hugging Face |
| Animagine XL 3.0_clear | no disponible (SDXL) | no aplica | Version previa de la familia clear | no disponible | Hugging Face |
| Stable Diffusion XL base | ~3,5 B (UNet + CLIP + VAE aproximados, dato no confirmado en la fuente) | no aplica | Sin benchmarks en la fuente | CreativeML OpenRAIL++-M | Hugging Face, amplio ecosistema |

## Limitaciones y advertencias

- Al ser un modelo de difusion, no procesa lenguaje ni contexto; no puede usarse para tareas de texto, codigo o razonamiento.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; los modelos anime suelen arrastrar sesgos de los datasets de ilustracion de origen.
- Riesgo de artefactos y anatomia incorrecta en manos, dedos y texto, mitigable parcialmente con el prompt negativo recomendado.
- La variante INT8_ConvRot_HQ reduce la calidad de imagen respecto a la version completa; no es adecuada si se prioriza maxima fidelidad.
- Licencia OpenRAIL++ (CreativeML Open RAIL++-M): permite uso comercial pero impone restricciones de uso responsable y redistribucion; conviene revisar el archivo LICENSE.md antes de desplegar en produccion.
- No hay benchmarks publicados, por lo que las afirmaciones de mejora son cualitativas y visuales.
- El repositorio tiene 0 descargas registradas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.
- La compatibilidad de INT8_ConvRot esta limitada a ComfyUI y Forge NEO; otros runners pueden no soportar ese formato.

## Enlaces

- Hugging Face: https://huggingface.co/easygoing0114/animagine-xl-4.0-opt_clear
- Modelo base: https://huggingface.co/cagliostrolab/animagine-xl-4.0
- Version previa: https://huggingface.co/easygoing0114/animagine-xl-3.0_clear
- Civitai: https://civitai.com/models/2110148?modelVersionId=2387208
- Guia (ingles): https://www.ai-image-journey.com/2025/11/animagine-xl-40-opt-clear.html
- Guia (japones): https://note.com/ai_image_journey/n/nd047fab3192f
- Tips sobre pasos y schedulers: https://www.ai-image-journey.com/2025/06/step-schedulers.html
- Tips sobre upscalers: https://www.ai-image-journey.com/2025/04/ai-upscale-hires-fix.html
- Tips sobre prompt negativo: https://www.ai-image-journey.com/2024/12/negative-prompt.html
- Mejora de codificacion de prompts en SDXL: https://www.ai-image-journey.com/2025/09/comfyui-easygoing-nodes.html
- Upscaler RealESRGAN_x4Plus Anime 6B: https://openmodeldb.info/models/4x-realesrgan-x4plus-anime-6b
- Upscaler IllustrationJaNai_V1_ESRGAN: https://openmodeldb.info/models/4x-IllustrationJaNai-V1-ESRGAN
