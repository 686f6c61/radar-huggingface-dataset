# Nekodeus/neko-tamil1-sd15-v1

## Resumen

`Nekodeus/neko-tamil1-sd15-v1` es una LoRA de personaje para Stable Diffusion 1.5 entrenada por el usuario Nekodeus (cuenta de Hugging Face) para generar imagenes del actor indio Rajinikanth. No es un modelo base, sino un adaptador de bajo rango que se carga sobre `stable-diffusion-v1-5/stable-diffusion-v1-5` y se activa mediante el token disparador `tamil1`. El repositorio forma parte del conjunto "Tamil Top-10" del mismo autor, una coleccion de LoRAs de personajes tamil.

El modelo resuelve un problema muy concreto: la generacion fotorrealista de un rostro especifico que no aparece de forma fiable en el modelo base. Se entreno con 38 imagenes curadas y verificadas facialmente con OpenCV, a 512 px y durante 1500 pasos, con un rango de red de 8 y alpha 8. El resultado es un adaptador ligero (dimension de red 8) pensado para integrarse en pipelines de `diffusers` o ComfyUI.

La relevancia es limitada y muy de nicho: se trata de un artefacto de investigacion/aficion con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0. No hay informacion sobre evaluacion cuantitativa ni sobre calidad subjetiva mas alla de las muestras incluidas en el repositorio. Es util como ejemplo de flujo de entrenamiento de LoRA de personaje con kohya-ss, no como componente de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB segun Hugging Face; dimension de red 8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion texto-a-imagen; el prompt de texto se trunca a 77 tokens en SD 1.5) |
| Tipos de cuantizacion | no disponible de forma explicita; los pesos se distribuyen en safetensors fp16 (entrenamiento en fp16) |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil1.safetensors`) |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Resolucion de entrenamiento | 512 px |
| Pasos de entrenamiento | 1500 |
| Network dim / alpha | 8 / 8 |
| Learning rate | 1e-4 |
| Optimizador | AdamW 8-bit, batch 2 |
| Precision | fp16, gradient checkpointing, sdpa |
| Herramienta de entrenamiento | kohya-ss `train_network.py` |
| Token disparador | `tamil1` |

## Arquitectura y entrenamiento

El adaptador es una LoRA de rango bajo (dim 8, alpha 8) inyectada en las capas del UNet de Stable Diffusion 1.5. No modifica el VAE ni el text encoder de forma explicita segun la model card; el entrenamiento se realizo con kohya-ss `train_network.py`, la herramienta de referencia para LoRAs de SD, en una GPU de Kaggle, de forma totalmente offline y sin tokens de API. Se uso precision fp16 con gradient checkpointing y atencion sdpa para reducir el consumo de memoria.

El dataset consta de 38 imagenes curadas de Rajinikanth, verificadas facialmente con OpenCV y etiquetadas con un stub uniforme (`a photo of tamil1 person`). El entrenamiento se hizo a 512 px, 1500 pasos, batch 2 y learning rate 1e-4 con AdamW 8-bit. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, algo esperable en un adaptador de difusion de este tipo. El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil1/`.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por el token `tamil1` para producir representaciones del rostro de Rajinikanth.
- Integracion con el ecosistema `diffusers` mediante `pipe.load_lora_weights(...)`.
- Compatibilidad con ComfyUI colocando `tamil1.safetensors` en `models/loras/` y usando un nodo LoRA loader.
- Funciona como adaptador sobre SD 1.5, por lo que hereda las capacidades del modelo base: generacion 512x512, img2img, inpainting (segun pipeline), control mediante prompts negativos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de difusion, no un LLM.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue limitada al text encoder CLIP de SD 1.5 (ingles predominantemente).
- No se documentan capacidades de estilo mas alla del personaje; el trigger esta pensado para retratos y fotografia de estudio.

## Casos de uso

- Generacion de retratos de fan art: usar el prompt `tamil1 Rajinikanth, portrait photo, studio lighting` para obtener imagenes del actor en distintos estilos fotograficos, aprovechando que el LoRA esta entrenado especificamente sobre su rostro.
- Prototipado de ilustraciones editoriales: generar bocetos de personaje para articulos o piezas divulgativas sobre cine tamil, con control de composicion mediante prompt y resolucion 512.
- Creacion de avatares y assets para comunidades de fans: producir variaciones de retrato para foros, wikis o redes, siempre que se respeten derechos de imagen del personaje real.
- Experimentacion en investigacion sobre LoRAs de personaje: usar el repositorio como caso de estudio reproducible (38 imagenes, 1500 pasos, dim 8) para comparar tecnicas de entrenamiento de adaptadores de bajo rango.
- Integracion en pipelines de ComfyUI para generacion por lotes: cargar el LoRA con un nodo loader y combinarlo con otros nodos (upscalers, controlnet) para producir series de imagenes coherentes del personaje.
- Docencia y demos de difusion: ilustrar en talleres como un trigger token y un dataset pequeno y verificado permiten especializar un modelo base sin reentrenarlo.
- Pruebas de concepto de personalizacion de marca: adaptar el flujo (mismo pipeline kohya-ss) a otros rostros o personajes con licencia adecuada, usando este repositorio como plantilla de configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones numericas con otras LoRAs. Solo se aportan muestras cualitativas en la carpeta `samples/` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser una LoRA sobre SD 1.5, el coste es el del modelo base. SD 1.5 en fp16 ocupa aproximadamente 4-5 GB de VRAM para el pipeline completo; la LoRA anade una cantidad marginal (dim 8).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM. Funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100; en estas ultimas el rendimiento esta limitado por el modelo base, no por el adaptador.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB). En GPUs con menos VRAM puede requerir `enable_attention_slicing` o `enable_model_cpu_offload`.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline + load_lora_weights), ComfyUI (nodo LoRA loader), Automatic1111/Forge (carpeta `models/Lora`), InvokeAI. No se documenta soporte para vLLM, llama.cpp ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del modelo base y del hardware; en una RTX 4090 se esperan ordenes de magnitud de pocos segundos por imagen a 512x512 con 20-30 pasos, pero no hay dato medido en la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-tamil1-sd15-v1 | LoRA de personaje | SD 1.5 | dim 8 (no disponible en total) | no aplica (77 tokens de prompt) | Apache 2.0 | Hugging Face, 0 descargas |
| Otras LoRAs de personaje SD 1.5 | LoRA de personaje | SD 1.5 | tipicamente dim 4-128 | no aplica | variable | amplia en Civitai/Hugging Face |
| SDXL + LoRA de personaje | LoRA sobre SDXL | SDXL | mayor que SD 1.5 | no aplica | variable | amplia |
| Stable Diffusion 1.5 base | Modelo de difusion completo | - | ~860 M (UNet) | 77 tokens de prompt | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID, similitud facial, CLIP score) para situar esta LoRA frente a alternativas. La comparacion se limita a parametros estructurales y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 38 imagenes de una persona concreta, el LoRA puede reproducir sesgos de iluminacion, encuadre y estilo presentes en el dataset; no se documenta analisis de sesgo.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar rasgos faciales inexactos o mezclas con otras identidades, especialmente con prompts fuera de distribucion o con pesos de LoRA altos.
- Limitaciones de contexto e idioma: el prompt de texto se trunca a 77 tokens (CLIP de SD 1.5); el modelo no entiende instrucciones largas ni conversacionales. El soporte multilingue no esta documentado y el text encoder esta orientado a ingles.
- Restricciones de licencia: la licencia del adaptador es Apache 2.0, pero el modelo base SD 1.5 tiene su propia licencia (CreativeML OpenRAIL-M) que impone restricciones de uso; ademas, la generacion de imagenes de una persona real (Rajinikanth) puede vulnerar derechos de imagen y personalidad en muchas jurisdicciones, con independencia de la licencia del software.
- Caveat para produccion: cero descargas y cero likes en el momento de la consulta; no hay evidencia de validacion externa ni de calidad consistente. No se recomienda su uso en produccion sin una evaluacion propia de fidelidad facial y de sesgos.
- El repositorio ocupa 0.0 GB segun Hugging Face, lo que sugiere que el peso `tamil1.safetensors` puede no estar subido o ser de tamano despreciable; conviene verificar la integridad del archivo antes de usarlo.
- No se documentan pasos de inferencia recomendados, escala CFG ni pesos de LoRA optimos; el usuario debe calibrarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil1-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset asociado: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Muestras de entrenamiento: https://huggingface.co/Nekodeus/neko-tamil1-sd15-v1/tree/main/samples
- Herramienta de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
