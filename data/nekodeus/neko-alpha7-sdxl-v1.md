# Nekodeus/neko-alpha7-sdxl-v1

## Resumen

Neko alpha7 SDXL v1 es un LoRA (Low-Rank Adaptation) de personaje entrenado sobre Stable Diffusion XL Base 1.0, publicado por el usuario Nekodeus. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se carga sobre el checkpoint base de SDXL para especializar la generacion de imagenes hacia un sujeto concreto, en este caso el actor Chris Evans, activado mediante el token de disparo `alpha7`.

El adaptador resuelve un problema acotado y muy comun en el ecosistema de difusion: conseguir consistencia visual de una identidad facial concreta a lo largo de multiples generaciones sin reentrenar el modelo completo. Con un repositorio de apenas 0,2 GB y unas 40 descargas en el momento de la consulta, se trata de un artefacto de nicho, orientado a experimentacion y a la generacion de retratos fotorrealistas a 1024 px.

La relevancia tecnica es limitada pero ilustrativa: documenta un flujo de entrenamiento completamente offline sobre GPUs gratuitas de Kaggle (NVIDIA P100), con un dataset pequeno y curado, lo que lo convierte en un ejemplo reproducible de como construir LoRAs de personaje con recursos minimos. Su licencia Apache 2.0 y su integracion directa con diffusers y ComfyUI facilitan su evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL Base 1.0 (UNet con atencion cruzada, VAE y dos text encoders) |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB; el adaptador se distribuye como `alpha7.safetensors`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; la ventana efectiva la determina el limite de 77 tokens por bloque del text encoder de SDXL) |
| Tipos de cuantizacion | No disponible de forma explicita; el ejemplo oficial usa `torch.float16`. El ecosistema SDXL admite fp16, fp32 y cuantizaciones de UNet para VRAM reducida |
| Idiomas soportados | No disponible (las prompts del ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`alpha7.safetensors`), cargable via `diffusers` y ComfyUI |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stabilityai/stable-diffusion-xl-base-1.0`, un modelo de difusion latente con UNet y atencion cruzada que opera a 1024 px. El LoRA inyecta matrices de bajo rango en las capas del UNet, con una dimension de red y alpha de 8/8 en la mayoria de conjuntos y 16/16 en algunos, lo que mantiene el numero de parametros entrenables muy bajo respecto al checkpoint base.

El entrenamiento se realizo con 1500 pasos, resolucion 1024, learning rate 1e-4, optimizador Adafactor con batch 2 y atencion sdpa, sobre una NVIDIA P100 de Kaggle en modo completamente offline y sin tokens de API. El dataset consta de aproximadamente 100 imagenes curadas de Chris Evans, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme del tipo "a photo of alpha7 person". El dataset publico asociado es `nekodeus/alpha7-chris-evans`. No se documenta uso de RLHF, DPO ni tecnicas de destilacion; el pipeline es el clasico de fine-tuning supervisado de LoRA para difusion.

## Capacidades

- Generacion text-to-image de retratos y escenas del sujeto `alpha7` a 1024x1024 px sobre SDXL Base 1.0.
- Control de identidad facial mediante el token de disparo `alpha7`, combinable con modificadores de estilo, iluminacion y encuadre en la prompt.
- Integracion con el ecosistema diffusers mediante `load_lora_weights` y con ComfyUI mediante nodo LoRA loader.
- Composicion con otros LoRAs y con el checkpoint base, al ser un adaptador independiente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking: es un modelo generativo de imagenes, no de lenguaje.
- No dispone de capacidades de vision de entrada, audio ni video.
- Capacidades multilingues no documentadas; los ejemplos oficiales usan prompts en ingles.

## Casos de uso

- Generacion de retratos fotorrealistas de personaje: cargando el LoRA sobre SDXL Base a 1024 px con el token `alpha7` se obtienen retratos con identidad consistente, util para pruebas de concepto de character design.
- Storyboarding y previsualizacion: generar multiples encuadres del mismo sujeto para secuencias narrativas o mockups, apoyandose en la consistencia que aporta el token de disparo.
- Prototipado de assets para videojuegos o medios interactivos: variaciones de un personaje concreto antes de encargar arte final, con coste de computo bajo al ser un adaptador de 0,2 GB.
- Investigacion sobre LoRA de identidad: servir como caso reproducible de entrenamiento offline en GPUs gratuitas para estudiar el efecto de la dimension de red (8 vs 16) y del numero de pasos en la fidelidad facial.
- Evaluacion comparativa de pipelines de difusion: probar el mismo LoRA en diffusers, ComfyUI y otras herramientas para medir diferencias de calidad y latencia.
- Fines educativos y demos de text-to-image: ejemplo didactico de como un adaptador de bajo rango modifica el comportamiento de un checkpoint base sin reentrenarlo.
- Composicion con otros adaptadores: combinar con LoRAs de estilo o iluminacion para explorar variaciones esteticas manteniendo la identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, similitud facial) ni comparaciones numericas con otros LoRAs de personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint base SDXL en fp16 requiere aproximadamente 8-10 GB de VRAM; el LoRA anade un consumo marginal (el repositorio ocupa 0,2 GB).
- GPU recomendadas: NVIDIA A100, H100 o RTX 4090 para generacion rapida a 1024 px; RTX 3090 y RTX 4080 tambien son adecuadas.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16; con 6 GB puede requerir cuantizacion del UNet u offloading.
- Opciones de despliegue: diffusers (ejemplo oficial), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otras interfaces compatibles con SDXL y LoRA.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una NVIDIA P100 de Kaggle, pero no se documentan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko alpha7 SDXL v1 | LoRA de personaje | SDXL Base 1.0 | No disponible (repo 0,2 GB) | No aplica | Apache 2.0 | Hugging Face, 40 descargas |
| Nekodeus/neko-hollywood-alpha-sdxl-v1 | LoRA de personaje (serie Hollywood) | SDXL | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| Nekodeus/neko-hollywood-alpha-sd15-v1 | LoRA de personaje (serie Hollywood) | SD 1.5 | No disponible | No aplica | No disponible en la informacion | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base text-to-image | — | No disponible | No aplica | OpenRAIL++-M | Hugging Face |

No se dispone de datos de rendimiento comparado ni de benchmarks que permitan una comparacion cuantitativa con otros LoRAs de personaje.

## Limitaciones y advertencias

- Dataset muy pequeno (~100 imagenes) y caption uniforme, lo que puede limitar la variedad de poses, expresiones e iluminaciones y favorecer el sobreajuste a los encuadres del set de entrenamiento.
- Riesgo de sesgo hacia la apariencia concreta del sujeto y hacia las condiciones de las imagenes de entrenamiento; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes o artefactos en angulos no vistos durante el entrenamiento.
- Limitacion de idioma: los ejemplos oficiales usan prompts en ingles; el comportamiento con prompts en castellano no esta documentado.
- El uso de la identidad de una persona real plantea consideraciones de derechos de imagen y de consentimiento que la licencia Apache 2.0 no resuelve por si sola; conviene revisar la normativa aplicable antes de un uso comercial.
- La licencia Apache 2.0 del adaptador no exime de cumplir la licencia del modelo base (OpenRAIL++-M de SDXL), que impone restricciones de uso adicionales.
- Al ser un LoRA, la calidad final depende del checkpoint base y de la configuracion del sampler, los pasos y el CFG; no se documentan ajustes recomendados.
- No apto para tareas de lenguaje, razonamiento, codigo o agentes: es exclusivamente un modelo de generacion de imagenes.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Nekodeus/neko-alpha7-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/alpha7-chris-evans
- Serie Hollywood SDXL: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sdxl-v1
- Serie Hollywood SD1.5: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sd15-v1
