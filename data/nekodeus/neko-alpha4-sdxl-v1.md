# Nekodeus/neko-alpha4-sdxl-v1

## Resumen

Neko Alpha4 SDXL v1 es un adaptador LoRA de tipo character para Stable Diffusion XL, desarrollado por el usuario Nekodeus bajo el identificador `Nekodeus/neko-alpha4-sdxl-v1`. No es un modelo de lenguaje ni un modelo de difusion completo: es un conjunto de pesos de bajo rango (0,2 GB) que se carga sobre `stabilityai/stable-diffusion-xl-base-1.0` para especializar la generacion text-to-image en un personaje concreto. Segun la model card, el personaje entrenado es el actor Brad Pitt, activado mediante el token disparador `alpha4`.

El adaptador se entreno con aproximadamente 100 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas de forma uniforme con la cadena `a photo of alpha4 person`. El entrenamiento se realizo en una GPU NVIDIA P100 de Kaggle, de forma completamente offline, durante 1500 pasos a 1024 px con dimension de red y alpha de 8 (en algunos conjuntos 16), learning rate 1e-4, optimizador Adafactor y batch 2. Es relevante para desarrolladores que necesiten generar retratos consistentes de una identidad concreta sobre SDXL sin reentrenar el modelo base y con un coste de almacenamiento minimo.

La licencia declarada es Apache 2.0, lo que en principio permite uso comercial del adaptador, aunque la naturaleza del contenido (la imagen de una persona real) introduce consideraciones adicionales de derechos de imagen que no cubre la licencia del fichero. El repositorio tiene un tamano de 0,2 GB y, en el momento de la consulta, 27 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion XL (UNet transformer con atencion sdpa) |
| Parametros totales | no disponible (adaptador de bajo rango; el modelo base SDXL tiene 2.600 M en UNet y 817 M en text encoders) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el prompt se tokeniza con el text encoder de SDXL, limite tipico de 77 tokens por bloque) |
| Tipos de cuantizacion | no especificado; el adaptador se distribuye en safetensors y se carga en fp16 junto al base |
| Idiomas soportados | no disponibles (los prompts dependen del text encoder de SDXL, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`alpha4.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA aplicado sobre el UNet de Stable Diffusion XL. SDXL combina un UNet de aproximadamente 2.600 millones de parametros con dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG) y un VAE, y genera imagenes a 1024x1024 px. El LoRA inyecta matrices de bajo rango en las capas de atencion y proyeccion del UNet, con dimension de red 8 y alpha 8 en la mayoria de conjuntos (16/16 en algunos). El entrenamiento uso atencion sdpa, optimizador Adafactor con batch 2, learning rate 1e-4 y 1500 pasos sobre una NVIDIA P100 de Kaggle, en modo offline.

El dataset consta de unas 100 imagenes del actor, filtradas mediante verificacion facial con OpenCV y etiquetadas con una plantilla uniforme, `a photo of alpha4 person`, para asociar la identidad al token `alpha4`. No se documenta uso de RLHF, DPO ni tecnicas de regularizacion por clase. El autor publica ademas el dataset de entrenamiento como `nekodeus/alpha4-brad-pitt` y forma parte de la serie Hollywood alpha, con variantes para SD1.5 (`Nekodeus/neko-hollywood-alpha-sd15-v1`) y SDXL (`Nekodeus/neko-hollywood-alpha-sdxl-v1`).

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad del personaje entrenado, activada mediante el token `alpha4`.
- Control de estilo y composicion a traves del prompt, apoyandose en las capacidades del SDXL base (fotografia, iluminacion, encuadre, vestuario).
- Compatible con el ecosistema diffusers: carga mediante `load_lora_weights` sobre `StableDiffusionXLPipeline`.
- Compatible con ComfyUI mediante el nodo LoRA loader.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de difusion, no un modelo de lenguaje.
- Capacidad multilingue limitada por el text encoder de SDXL, orientado a ingles.
- No incluye modo thinking, vision ni audio.

## Casos de uso

- Generacion de retratos de personaje para previsualizacion de guiones o storyboards: el LoRA mantiene la identidad del actor entre tomas variando solo el prompt de escena, lo que permite construir secuencias coherentes sin reentrenar.
- Creacion de avatares y material promocional ficticio: util para prototipos de campanas donde se necesita una cara consistente y reconocible en multiples formatos a 1024 px.
- Pruebas de concepto en pipelines de difusion: sirve como ejemplo de LoRA de personaje de bajo rango (0,2 GB) para validar flujos de carga en diffusers o ComfyUI antes de escalar a adaptadores propios.
- Data augmentation controlada para experimentos de vision por computador: generar variaciones de una identidad concreta para probar robustez de detectores faciales, siempre con las cautelas legales correspondientes.
- Ilustracion editorial y contenido satirico: combinado con prompts de estilo, permite insertar al personaje en contextos graficos no fotograficos.
- Docencia y talleres de fine-tuning: el repositorio documenta hiperparametros concretos (1500 pasos, lr 1e-4, Adafactor, dim 8) y el dataset publico, lo que lo convierte en un caso reproducible para ensenar entrenamiento de LoRA sobre SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones con otros LoRA de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM; el LoRA anade un coste marginal (0,2 GB de pesos y un incremento minimo de memoria por las matrices de bajo rango).
- GPU recomendadas: NVIDIA A100, H100 o L40S para produccion con concurrencia; RTX 4090 o RTX 3090 para uso individual a 1024 px.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti 16 GB); con 6-8 GB puede requerir `enable_model_cpu_offload` o `enable_vae_slicing`.
- Opciones de despliegue: diffusers (pipeline `StableDiffusionXLPipeline`), ComfyUI, Automatic1111/Forge con soporte SDXL, o servidores de inferencia como `diffusers` con `torch.compile`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y de los pasos de muestreo configurados.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-alpha4-sdxl-v1 | LoRA de personaje | SDXL 1.0 | 0,2 GB | no aplica | Apache 2.0 | Hugging Face |
| Nekodeus/neko-hollywood-alpha-sdxl-v1 | LoRA de personaje (pack) | SDXL 1.0 | no disponible | no aplica | no disponible | Hugging Face |
| Nekodeus/neko-hollywood-alpha-sd15-v1 | LoRA de personaje (pack) | SD 1.5 | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores ni con LoRA de personaje de terceros; la comparativa se limita a formato, base y licencia.

## Limitaciones y advertencias

- El modelo representa a una persona real (Brad Pitt) sin constancia de autorizacion explicita; la licencia Apache 2.0 cubre el fichero de pesos, pero no los derechos de imagen ni de publicidad del individuo.
- Riesgo de sobreajuste a las ~100 imagenes de entrenamiento: puede reproducir poses, iluminaciones o fondos del dataset original.
- El token `alpha4` es imprescindible; sin el, el LoRA puede degradar la generacion o introducir artefactos.
- Sesgos derivados del dataset: composicion demografica y estilistica limitada a las imagenes recopiladas, con posible infrarepresentacion de edades, etnias o contextos.
- Alucinacion visual: el modelo puede generar rasgos faciales inconsistentes o mezclar identidades en prompts complejos, especialmente con multiples personajes.
- Limitacion de idioma: el text encoder de SDXL esta optimizado para ingles; los prompts en castellano pueden rendir peor.
- Sin garantias de calidad ni evaluacion publica: 27 descargas y 0 likes indican poca validacion por parte de la comunidad.
- Uso comercial: permitido por licencia, pero sujeto a las condiciones de la licencia del modelo base SDXL (CreativeML Open RAIL++-M) y a la legislacion aplicable sobre imagen de personas.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Nekodeus/neko-alpha4-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/alpha4-brad-pitt
- Pack Hollywood alpha SD1.5: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sd15-v1
- Pack Hollywood alpha SDXL: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sdxl-v1
