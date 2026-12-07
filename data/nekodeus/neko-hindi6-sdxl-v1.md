# Nekodeus/neko-hindi6-sdxl-v1

## Resumen

Neko-hindi6-sdxl-v1 es un adaptador LoRA de tipo personaje entrenado sobre Stable Diffusion XL Base 1.0 (1024 px) para generar imagenes fotorrealistas de la actriz Priyanka Chopra. Lo desarrolla el usuario Nekodeus como parte de un conjunto denominado "Hindi Top-10", y se publica bajo licencia Apache 2.0 en Hugging Face con la libreria diffusers. No es un modelo de lenguaje ni un modelo fundacional: es un peso adicional de bajo rango (rank 16) que se carga sobre el UNet del modelo base de Stability AI.

El problema que resuelve es acotado pero practico en el ambito de la generacion de imagenes: fijar la identidad visual de un sujeto concreto mediante un token disparador (`hindi6`) para que el pipeline SDXL produzca retratos coherentes de esa persona sin necesidad de describirla con detalle en cada prompt. El repo ocupa apenas 0.2 GB, lo que corresponde a un unico fichero `hindi6.safetensors` mas las muestras de ejemplo.

La relevancia es limitada y de nicho: se trata de un experimento de entrenamiento de personajes con recursos modestos (GPU de Kaggle, 1500 pasos, 28 imagenes), no de una aportacion tecnica novedosa. Su interes para un desarrollador esta en servir como referencia de configuracion de entrenamiento LoRA SDXL y como ejemplo de publicacion de adaptadores de personaje bajo licencia permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL Base 1.0 (difusion latente, transformer de difusion) |
| Parametros totales | no disponible (pesos del adaptador; rank 16 sobre UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento 1024 px, bucketing 256-2048) |
| Tipos de cuantizacion | fp16 (precision de entrenamiento); el adaptador se puede cargar sobre base en fp16 o fp32 |
| Idiomas soportados | no disponibles (los prompts se interpretan con el text encoder de SDXL, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi6.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 16 aplicado exclusivamente al UNet del modelo base SDXL 1.0. Se entreno con la herramienta `sdxl_train_network.py` de kohya-ss, en precision fp16, con gradient checkpointing y atencion sdpa, optimizador Adafactor con batch 1, learning rate 1e-4 y 1500 pasos a resolucion 1024 px con bucketing entre 256 y 2048. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline y sin tokens de autenticacion.

El dataset consta de 28 imagenes curadas de Priyanka Chopra, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme de tipo "a photo of hindi6 person". Forma parte del conjunto publico `nekodeus/hindi-top10-v2`, subcarpeta `hindi6/`. No se documenta el uso de regularizacion por clase, tecnicas de debiasing ni validacion con metricas de similitud facial; el ajuste fino se limita al UNet, sin entrenar el text encoder.

## Capacidades

- Generacion de imagenes text-to-image de retratos de Priyanka Chopra mediante el token disparador `hindi6`.
- Integracion con el pipeline `StableDiffusionXLPipeline` de diffusers mediante `load_lora_weights`.
- Uso en ComfyUI como nodo LoRA loader colocando `hindi6` en el prompt.
- Composicion con otros LoRA de SDXL (estilo, iluminacion) segun el soporte estandar de diffusers.
- Generacion a 1024 px nativos, con posibilidad de resoluciones bucketizadas hasta 2048 px.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o video.
- Capacidad multilingue limitada a lo que entienda el text encoder de SDXL (CLIP), predominantemente ingles.

## Casos de uso

- Prototipado de personajes en produccion audiovisual: generar storyboards o referencias visuales de un personaje concreto antes de rodaje, usando el token `hindi6` para mantener consistencia entre planos.
- Pruebas de pipeline de difusion en investigacion: servir como ejemplo reproducible de LoRA de personaje con configuracion documentada (rank, alpha, lr, pasos) para comparar tecnicas de entrenamiento.
- Generacion de avatares y material promocional ficticio: crear retratos estilizados para maquetas de campanas, siempre que se respeten los derechos de imagen del sujeto real.
- Composicion con LoRA de estilo: combinar `hindi6` con adaptadores de iluminacion o estetica para explorar variaciones visuales en un mismo sujeto.
- Educacion y demos de ComfyUI: ilustrar el flujo de carga de LoRA y uso de tokens disparadores en talleres o tutoriales.
- Benchmarking de calidad de LoRA: medir deriva de identidad y fidelidad facial frente a otros adaptadores de personaje en el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0.2 GB; el modelo base SDXL 1.0 en fp16 requiere aproximadamente 8-10 GB de VRAM para inferencia a 1024 px.
- GPU recomendadas: RTX 3090, RTX 4090, A100 o H100 para generacion rapida; RTX 3060 12 GB o superior para uso basico.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 (con offloading parcial en 6-8 GB).
- Opciones de despliegue: diffusers (pipeline nativo), ComfyUI, Automatic1111/Forge, InvokeAI; no aplica llama.cpp, vLLM ni Ollama por ser modelo de imagen.
- Latencia y throughput: no disponibles; dependen del hardware y del scheduler elegido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neko-hindi6-sdxl-v1 | LoRA de personaje SDXL | rank 16 sobre UNet | 1024 px | Apache 2.0 | Hugging Face |
| Otros LoRA de personaje en SDXL (genericos) | LoRA de personaje SDXL | rank variable (8-64) | 1024 px | variable | Hugging Face / Civitai |
| SDXL Base 1.0 | Modelo base difusion | no disponible | 1024 px | CreativeML Open RAIL++-M | Hugging Face |
| Flux.1 dev (referencia) | Modelo base difusion | 12B | 1024 px | no comercial | Hugging Face |

La comparativa directa con otros LoRA de personaje no puede hacerse con datos numericos porque no se publican metricas de similitud facial ni FID en la informacion disponible. Frente al modelo base SDXL, este adaptador anade especializacion de identidad a costa de menor generalidad.

## Limitaciones y advertencias

- Sesgos: al entrenarse con 28 imagenes de una persona real, el modelo puede reproducir sesgos de iluminacion, encuadre y edad presentes en el dataset, y generaliza mal a poses o contextos no vistos.
- Riesgo de alucinacion visual: la identidad puede derivar hacia otros rostros con prompts ambiguos o al combinar con otros LoRA; el token `hindi6` es necesario para activar el personaje.
- Limitaciones de contexto e idioma: los prompts funcionan mejor en ingles; el caption de entrenamiento es uniforme y pobre ("a photo of hindi6 person"), lo que limita el control fino sobre atributos.
- Restricciones de licencia: Apache 2.0 permite uso comercial del adaptador, pero el modelo base SDXL 1.0 tiene su propia licencia (CreativeML Open RAIL++-M) que impone restricciones adicionales; ademas, el uso de la imagen de una persona real plantea cuestiones de derechos de imagen y consentimiento que la licencia no cubre.
- Caveats para produccion: sin validacion de calidad publicada, sin metricas de similitud facial, sin pruebas de robustez; no recomendable como componente critico sin evaluacion propia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi6-sdxl-v1
- Dataset publico: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Herramienta de entrenamiento: https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
