# hisk-ai/stable-diffusion-v1-5

## Resumen

Stable Diffusion v1-5 es un modelo de difusion latente (latent diffusion model, LDM) para generacion de imagenes a partir de texto, desarrollado originalmente por Robin Rombach y Patrick Esser (RunwayML / LMU Munich) y publicado en 2022. El checkpoint v1-5 se inicializo con los pesos de Stable Diffusion v1-2 y se ajusto finamente durante 595.000 pasos a resolucion 512x512 sobre el subconjunto "laion-aesthetics v2 5+", con un 10% de dropout del condicionamiento textual para mejorar el muestreo con classifier-free guidance.

La ficha que nos ocupa corresponde al repositorio `hisk-ai/stable-diffusion-v1-5`, un espejo (mirror) del repositorio original `ruwnayml/stable-diffusion-v1-5`, ya deprecado. El autor del espejo no tiene afiliacion con RunwayML. El repositorio conserva los pesos originales en formato safetensors y la licencia CreativeML OpenRAIL-M.

Se trata de un modelo historico y ampliamente utilizado como base para fine-tunings (LoRA, DreamBooth, textual inversion) y para pipelines de generacion de imagenes. Aunque ha sido superado en calidad por generaciones posteriores (SDXL, SD3, Flux), sigue siendo relevante por su bajo coste computacional, su enorme ecosistema de herramientas (ComfyUI, Automatic1111, Diffusers) y su licencia permisiva con restricciones de uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model (UNet + VAE + text encoder CLIP ViT-L/14) |
| Parametros totales | no disponible (repo de 2,7 GB en safetensors fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (prompt de texto, sin limite formal publicado; en la practica 77 tokens CLIP) |
| Tipos de cuantizacion | fp16 (ema-only y ema+non-ema en safetensors); fp32; cuantizaciones de la comunidad no documentadas en la model card |
| Idiomas soportados | ingles (segun model card) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (`v1-5-pruned-emaonly.safetensors`, `v1-5-pruned.safetensors`) |

## Arquitectura y entrenamiento

Stable Diffusion v1-5 es un modelo de difusion latente: un autoencoder variacional (VAE) comprime las imagenes a un espacio latente de menor dimension, una UNet aprende a eliminar ruido en ese espacio latente condicionada por embeddings de texto, y un text encoder CLIP ViT-L/14 fijo (congelado) produce dichos embeddings a partir del prompt. Esta separacion permite entrenar y ejecutar el modelo con un coste computacional muy inferior al de un modelo de difusion en pixeles.

El entrenamiento consistio en inicializar desde los pesos de Stable Diffusion v1-2 y ajustar finamente 595.000 pasos a 512x512 sobre "laion-aesthetics v2 5+", aplicando un 10% de dropout al condicionamiento textual para habilitar classifier-free guidance. No se documenta en la model card el numero total de tokens de entrenamiento, la composicion exacta del dataset ni el uso de RLHF o DPO (no aplica a un modelo de difusion de esta generacion). La innovacion principal es la propia formulacion de difusion latente descrita en el paper de LDM (Rombach et al., CVPR 2022).

## Capacidades

- Generacion de imagenes fotorrealistas e ilustraciones a partir de prompts de texto en ingles.
- Modificacion de imagenes e inpainting/outpainting mediante pipelines derivados (no incluidos en el checkpoint base, pero soportados por el ecosistema Diffusers).
- Condicionamiento por texto con classifier-free guidance, ajustable mediante escala de guidance.
- Base para fine-tuning: LoRA, DreamBooth, textual inversion y ajuste completo.
- Integracion con Diffusers (`StableDiffusionPipeline`), ComfyUI, Automatic1111, SD.Next e InvokeAI.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de audio o video.
- Capacidad multilingue limitada al ingles segun la model card.

## Casos de uso

- Generacion de arte conceptual y bocetos de diseno: el modelo produce imagenes 512x512 a partir de descripciones textuales, adecuado para exploracion rapida de ideas en estudios de diseno.
- Creacion de assets para videojuegos y prototipos: texturas, personajes e iconos generados de forma iterativa con bajo coste de inferencia en GPUs consumer.
- Fine-tuning con LoRA sobre estilos o personajes concretos: el checkpoint sirve como base estable para entrenamientos ligeros con datasets pequenos.
- Investigacion sobre sesgos y seguridad en modelos generativos: la model card lo declara apto para estudiar limitaciones y sesgos de modelos de difusion.
- Herramientas educativas y creativas: generacion de ilustraciones para materiales docentes o talleres de IA generativa.
- Pipelines de aumento de datos sinteticos: generacion de imagenes de relleno para pruebas de sistemas de vision por computador.
- Integracion en flujos de trabajo con ComfyUI o Automatic1111 para produccion artistica asistida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 con el checkpoint ema-only a 512x512; el checkpoint ema+non-ema requiere algo mas de VRAM.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas modernas con 6 GB o mas (RTX 2060 en adelante).
- Opciones de despliegue: Diffusers (`StableDiffusionPipeline`), ComfyUI, Automatic1111, SD.Next, InvokeAI. El repositorio original de RunwayML esta deprecado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stable Diffusion v1-5 | no disponible (repo 2,7 GB) | 512x512 | CreativeML OpenRAIL-M | Hugging Face (espejo) |
| Stable Diffusion v1-2 | no disponible | 512x512 | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion XL | no disponible | 1024x1024 | CreativeML OpenRAIL++-M | Hugging Face |
| Stable Diffusion 3 | no disponible | variable | Stability AI Community License | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros, resolucion y licencia.

## Limitaciones y advertencias

- El modelo esta pensado exclusivamente para fines de investigacion segun la model card; el uso comercial esta sujeto a las restricciones de la licencia CreativeML OpenRAIL-M.
- Sesgos conocidos: el entrenamiento sobre LAION puede reproducir estereotipos historicos y actuales; la model card advierte explicitamente contra la generacion de contenido que perpetue estereotipos.
- Riesgo de alucinacion visual: el modelo no fue entrenado para representar hechos o personas de forma fiel, por lo que no debe usarse para contenido factual.
- Limitacion idiomatica: solo ingles segun la model card; los prompts en otros idiomas pueden degradar la calidad.
- Resolucion nativa limitada a 512x512; resoluciones superiores requieren upscalers externos.
- El repositorio es un espejo no oficial y el repositorio original de RunwayML esta deprecado; conviene verificar la integridad de los pesos.
- No debe usarse para crear entornos hostiles, contenido perturbador u ofensivo, ni para difundir desinformacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hisk-ai/stable-diffusion-v1-5
- Repositorio original (deprecado): https://huggingface.co/ruwnayml/stable-diffusion-v1-5
- Checkpoint legacy: https://huggingface.co/sd-legacy/stable-diffusion-v1-5
- Paper LDM: https://arxiv.org/abs/2112.10752
- Paper classifier-free guidance: https://arxiv.org/abs/2207.12598
- Paper CLIP: https://arxiv.org/abs/2103.00020
- Paper Imagen: https://arxiv.org/abs/2205.11487
- Paper evaluacion de modelos generativos: https://arxiv.org/abs/1910.09700
- Blog de Stable Diffusion en Hugging Face: https://huggingface.co/blog/stable_diffusion
- Repositorio GitHub de CompVis: https://github.com/CompVis/stable-diffusion
- Repositorio GitHub de RunwayML (deprecado): https://github.com/runwayml/stable-diffusion
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Automatic1111: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- SD.Next: https://github.com/vladmandic/automatic
- InvokeAI: https://github.com/invoke-ai/InvokeAI
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
