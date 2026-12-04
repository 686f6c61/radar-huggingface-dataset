# gcuomo/stable-diffusion-v1-5

## Resumen

Stable Diffusion v1-5 es un modelo de difusion latente (Latent Diffusion Model, LDM) para generacion texto-a-imagen, desarrollado originalmente por Robin Rombach y Patrick Esser (Runway ML / CompVis) y publicado bajo licencia CreativeML OpenRAIL-M. Esta ficha concreta corresponde al repositorio `gcuomo/stable-diffusion-v1-5`, un espejo sin modificaciones en fp16 del checkpoint oficial `stable-diffusion-v1-5/stable-diffusion-v1-5` (antes `runwayml/stable-diffusion-v1-5`), alojado como material de acompanamiento del libro *Build Your Own AI* (No Starch Press). No existe afiliacion con RunwayML.

El modelo parte de los pesos de Stable Diffusion v1-2 y se afino durante 595.000 pasos a resolucion 512x512 sobre el subconjunto "laion-aesthetics v2 5+", con un 10 % de dropout de la condicion de texto para mejorar el muestreo con classifier-free guidance. Emplea un autoencoder variacional (VAE) que comprime las imagenes a un espacio latente de menor dimension, un UNet como red de denoising y un codificador de texto CLIP ViT-L/14 congelado. Cuenta con aproximadamente 859,5 millones de parametros y un repositorio de 2,7 GB.

Su relevancia actual es principalmente historica y educativa: fue uno de los primeros modelos texto-a-imagen de pesos abiertos ampliamente adoptados y sigue siendo la base de innumerables fine-tunes, LoRAs y flujos de trabajo en ComfyUI, Automatic1111, SD.Next e InvokeAI. No obstante, esta superado en calidad, resolucion y fidelidad de prompt por generaciones posteriores (SDXL, SD3, Flux), por lo que su uso en produccion nueva es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Model (LDM): VAE + UNet + text encoder CLIP ViT-L/14 congelado |
| Parametros totales | 859.520.964 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; limite practico de 77 tokens del tokenizer CLIP) |
| Tipos de cuantizacion | fp16 (checkpoint publicado); fp32 en origen; cuantizaciones GGUF/ONNX disponibles en el ecosistema, no en este repo |
| Idiomas soportados | ingles (segun model card) |
| Licencia | CreativeML OpenRAIL-M |
| Formato de pesos | safetensors (repo diffusers); variantes `v1-5-pruned-emaonly.safetensors` y `v1-5-pruned.safetensors` en el repo oficial |

## Arquitectura y entrenamiento

Stable Diffusion v1-5 es un modelo de difusion latente. Un autoencoder (VAE) comprime imagenes RGB de 512x512 a un espacio latente de 64x64x4, donde opera un UNet con bloques residuales y atencion cruzada que predice el ruido a eliminar en cada paso. La condicion de texto se introduce mediante un codificador CLIP ViT-L/14 congelado que proyecta el prompt a embeddings de 77 tokens. El muestreo se realiza con classifier-free guidance, lo que permite controlar la adherencia al prompt mediante el parametro de escala de guiado.

El entrenamiento consistio en un fine-tuning de 595.000 pasos a 512x512 sobre "laion-aesthetics v2 5+", aplicando un 10 % de dropout sobre la condicion de texto. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La innovacion principal del linaje LDM es la difusion en espacio latente, que reduce drasticamente el coste computacional frente a la difusion en pixeles y permite inferencia en GPU de consumo.

## Capacidades

- Generacion texto-a-imagen fotorrealista e ilustrativa a resolucion nativa 512x512.
- Modificacion de imagenes mediante pipelines derivados (img2img, inpainting, outpainting) usando los mismos pesos.
- Control fino del resultado con prompts negativos, escala de guidance y schedulers de muestreo.
- Base para fine-tuning y para la aplicacion de LoRAs, textual inversion y ControlNet del ecosistema SD 1.5.
- Compatibilidad con herramientas de interfaz grafica: ComfyUI, Automatic1111, SD.Next, InvokeAI.
- Integracion nativa con la libreria `diffusers` (`StableDiffusionPipeline`).
- Capacidad multilingue limitada: el codificador CLIP esta entrenado principalmente en ingles; prompts en otros idiomas rinden peor.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de codigo o texto: es exclusivamente un modelo de imagen.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo permite iterar rapidamente sobre conceptos visuales a 512x512 con coste bajo, adecuado para fases tempranas de diseno.
- Docencia y experimentacion en cursos de IA generativa: al ser un checkpoint pequeno (859 M de parametros) y bien documentado, sirve para explicar difusion latente, classifier-free guidance y fine-tuning, como hace el libro *Build Your Own AI*.
- Base para fine-tuning de estilos: artistas y estudios pueden entrenar LoRAs o Dreambooth sobre SD 1.5 para estilos o personajes concretos, aprovechando su amplio ecosistema de herramientas.
- Generacion de assets para videojuegos y prototipos: texturas, iconos y conceptos de personajes a baja resolucion que luego se retocan o se reescalan.
- Investigacion sobre sesgos y seguridad en modelos generativos: la model card lo orienta explicitamente a estudiar limitaciones y sesgos de modelos generativos.
- Pipelines de img2img e inpainting: edicion localizada de imagenes (borrado de objetos, relleno de regiones) integrada en flujos con ComfyUI o InvokeAI.
- Generacion de variaciones controladas con ControlNet: composicion guiada por pose, profundidad o bordes usando los adaptadores disponibles para SD 1.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones humanas) ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 4 GB para el pipeline completo a 512x512; con `v1-5-pruned-emaonly` y `enable_attention_slicing` puede bajar de 4 GB.
- VRAM estimada para fine-tuning: 16-24 GB en funcion del metodo (Dreambooth, LoRA, full fine-tune).
- GPU recomendadas para inferencia comoda: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas (GTX 1660 6 GB, RTX 3050 8 GB, etc.); en CPU es posible pero lento.
- Opciones de despliegue: `diffusers` (PyTorch), ComfyUI, Automatic1111, SD.Next, InvokeAI, ONNX Runtime, TensorRT; el repositorio oficial de RunwayML esta deprecado.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de la GPU, del scheduler y del numero de pasos (tipicamente 20-50 pasos por imagen a 512x512).

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion nativa | Contexto de prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stable Diffusion v1-5 (este repo) | 859 M | 512x512 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face (espejo) |
| Stable Diffusion v1-4 | ~859 M | 512x512 | 77 tokens CLIP | CreativeML OpenRAIL-M | Hugging Face |
| Stable Diffusion 2-1 | ~865 M (UNet) + encoder OpenCLIP | 768x768 | 77 tokens OpenCLIP | CreativeML OpenRAIL++-M | Hugging Face |
| Stable Diffusion XL | ~2,6 B (UNet) + refiner | 1024x1024 | 77 tokens (doble encoder) | CreativeML OpenRAIL++-M | Hugging Face |

La comparativa se limita a la familia SD por ser los modelos con los que comparte arquitectura y ecosistema de herramientas; no se dispone de datos de rendimiento cuantitativos para comparar calidad de generacion.

## Limitaciones y advertencias

- Modelo orientado exclusivamente a investigacion segun la model card; el uso comercial esta permitido por la licencia OpenRAIL-M pero sujeto a las restricciones de uso responsable de dicha licencia.
- Sesgos conocidos: el entrenamiento sobre LAION puede reproducir sesgos de genero, etnia y cultura; la model card advierte sobre ello.
- Riesgo de alucinacion visual: el modelo puede generar contenido incoherente, anatomia incorrecta o texto ilegible en las imagenes.
- Limitacion de idioma: el codificador CLIP esta entrenado principalmente en ingles; prompts en castellano u otros idiomas producen resultados peores.
- Limite practico de 77 tokens en el prompt; prompts mas largos requieren tecnicas de chunking o weighting.
- Resolucion nativa baja (512x512); para resoluciones mayores se necesita upscaling o modelos posteriores.
- Repositorio espejo sin mantenimiento por parte del autor original; el repo oficial de RunwayML esta deprecado.
- No apto para generacion de texto, codigo, razonamiento ni tareas de agente.
- Riesgo de uso malicioso (deepfakes, contenido danino) explicitamente desaconsejado en la model card.

## Enlaces

- Repositorio Hugging Face (este espejo): https://huggingface.co/gcuomo/stable-diffusion-v1-5
- Repositorio oficial: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio legacy: https://huggingface.co/sd-legacy/stable-diffusion-v1-5
- Paper LDM (Rombach et al., CVPR 2022): https://arxiv.org/abs/2112.10752
- Paper classifier-free guidance: https://arxiv.org/abs/2207.12598
- Paper CLIP: https://arxiv.org/abs/2103.00020
- Paper Imagen: https://arxiv.org/abs/2205.11487
- Paper DDPM: https://arxiv.org/abs/1910.09700
- Blog de Stable Diffusion en Hugging Face: https://huggingface.co/blog/stable_diffusion
- Repositorio GitHub de CompVis: https://github.com/CompVis/stable-diffusion
- Repositorio GitHub de RunwayML (deprecado): https://github.com/runwayml/stable-diffusion
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
- Automatic1111: https://github.com/AUTOMATIC1111/stable-diffusion-webui
- SD.Next: https://github.com/vladmandic/automatic
- InvokeAI: https://github.com/invoke-ai/InvokeAI
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
