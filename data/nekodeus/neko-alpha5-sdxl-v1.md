# Nekodeus/neko-alpha5-sdxl-v1

## Resumen

Neko-alpha5-sdxl-v1 es una LoRA de personaje (character LoRA) entrenada por el usuario Nekodeus sobre el modelo base stabilityai/stable-diffusion-xl-base-1.0, orientada a la generacion de imagenes fotorrealistas de la figura publica Tom Cruise mediante text-to-image. No se trata de un modelo de lenguaje ni de un modelo fundacional autonomo: es un adaptador de bajo rango que se carga sobre SDXL y anade un concepto concreto activado por el token de disparo `alpha5`.

El adaptador resuelve el problema clasico de consistencia de identidad en difusion: conseguir que el mismo rostro aparezca de forma reconocible en distintas poses, iluminaciones y encuadres sin reentrenar el modelo base. Para ello se entreno con unas 100 imagenes curadas y verificadas facialmente con OpenCV, a 1024 px de resolucion y 1500 pasos, con dimension de red 8 u 16 segun el conjunto.

Es relevante en el ecosistema actual por su caracter ligero (repo de 0,2 GB), su licencia Apache 2.0 y su integracion directa con diffusers y ComfyUI, lo que lo hace util como ejemplo de pipeline de entrenamiento de LoRA de personaje en hardware modesto (una NVIDIA P100 en Kaggle). Forma parte de la serie "Hollywood alpha" del mismo autor, que incluye variantes para SD1.5 y SDXL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion XL Base 1.0 (UNet + doble text encoder CLIP) |
| Parametros totales | no disponible (adaptador LoRA; dimension de red 8 u 16, alpha 8 u 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; resolucion de entrenamiento 1024 px) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite fp16 y cuantizaciones habituales de SDXL) |
| Idiomas soportados | no disponible (los prompts de entrenamiento estan en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (archivo `alpha5.safetensors`) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA sobre el UNet de Stable Diffusion XL Base 1.0, inyectando matrices de bajo rango en las capas de atencion. El entrenamiento se realizo a 1024 px de resolucion durante 1500 pasos, con learning rate 1e-4, optimizador Adafactor, batch size 2 y atencion sdpa. La dimension de red y alpha fueron 8/8 en la mayoria de conjuntos y 16/16 en algunos, lo que condiciona la intensidad del efecto del concepto.

El dataset consta de aproximadamente 100 imagenes curadas de Tom Cruise, filtradas con verificacion facial mediante OpenCV y etiquetadas con un caption uniforme del tipo "a photo of alpha5 person". El entrenamiento se ejecuto de forma completamente offline en una GPU NVIDIA P100 de Kaggle, sin coste y sin dependencia de servicios externos. El dataset publico asociado es `nekodeus/alpha5-tom-cruise`. No se documenta uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un adaptador de difusion de este tipo.

## Capacidades

- Generacion text-to-image de retratos y escenas fotorrealistas del personaje activado por el token `alpha5`.
- Control de identidad consistente entre generaciones mediante el token de disparo.
- Compatibilidad con el pipeline `StableDiffusionXLPipeline` de diffusers y carga via `load_lora_weights`.
- Integracion con ComfyUI mediante nodo LoRA loader y el archivo `alpha5.safetensors`.
- Composicion con otros LoRA y con prompts de estilo, iluminacion y encuadre propios de SDXL.
- Generacion a 1024x1024 px nativa, con posibilidad de otras resoluciones soportadas por SDXL.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales de entrada; es exclusivamente generativo de imagen.

## Casos de uso

- Creacion de retratos fotorrealistas de personaje: usar el prompt `alpha5 Tom Cruise, portrait photo, studio lighting` para obtener primeros planos consistentes con la identidad entrenada, aprovechando los 1024 px nativos de SDXL.
- Ilustracion de storyboards y previsualizacion cinematografica: generar escenas con el personaje en distintos encuadres para maquetas visuales o pitch decks, combinando el LoRA con prompts de camara y vestuario.
- Prototipado de personajes en videojuegos o animacion: producir hojas de personaje con variaciones de pose e iluminacion para explorar direccion de arte antes de modelado 3D.
- Pruebas de concepto en pipelines de difusion: servir como caso de estudio reproducible de entrenamiento LoRA de personaje en hardware consumer/cloud gratuito (Kaggle P100), util para equipos que quieran replicar el flujo.
- Generacion de material para investigacion sobre sesgos y deepfakes: al ser un adaptador de una persona real, permite estudiar deteccion de imagenes sinteticas y politicas de uso responsable en entornos controlados.
- Composicion creativa por capas: cargar el LoRA junto a otros adaptadores de estilo en ComfyUI para integrar al personaje en esteticas concretas (cine negro, fotografia analogica) manteniendo la identidad.
- Docencia y demos de diffusers: ejemplo minimo de carga de LoRA via `load_lora_weights` para talleres tecnicos sobre SDXL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad (FID, CLIP score, similitud facial) ni comparaciones numericas con otros adaptadores.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa una fraccion minima (repo de 0,2 GB); el coste real lo determina el modelo base SDXL, que en fp16 requiere aproximadamente 8-10 GB de VRAM a 1024 px.
- GPU recomendadas: NVIDIA P100 (usada en entrenamiento), A100, H100 para lotes grandes; RTX 4090, RTX 3090 y RTX 4080 para inferencia comoda a 1024 px.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en fp16 (RTX 3060 Ti/3070 en adelante); con 6 GB puede requerir fp16 con atencion eficiente u offloading.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline` + `load_lora_weights`), ComfyUI, Automatic1111/Forge y otros frontends compatibles con LoRA SDXL.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del hardware y del sampler, tipicamente del orden de segundos por imagen a 1024 px en GPU consumer.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nekodeus/neko-alpha5-sdxl-v1 | LoRA de personaje | SDXL Base 1.0 | 1500 pasos, 1024 px, dim 8/16 | apache-2.0 | Hugging Face, 41 descargas |
| Nekodeus/neko-hollywood-alpha-sdxl-v1 | LoRA de personaje (serie) | SDXL Base 1.0 | no disponible | no disponible | Hugging Face |
| Nekodeus/neko-hollywood-alpha-sd15-v1 | LoRA de personaje (serie) | SD 1.5 | no disponible | no disponible | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base text-to-image | — | no disponible | openrail++ | Hugging Face |

No se dispone de datos cuantitativos de rendimiento para establecer una comparacion numerica con otros adaptadores de personaje de la misma categoria.

## Limitaciones y advertencias

- El adaptador reproduce la imagen de una persona real (Tom Cruise); su uso puede vulnerar derechos de imagen y publicidad, y esta sujeto a la legislacion aplicable sobre deepfakes y suplantacion de identidad.
- Riesgo elevado de generar contenido no consentido o enganoso; debe evitarse cualquier uso que sugiera declaraciones o acciones reales del personaje.
- El dataset de ~100 imagenes es pequeno y con captions uniformes, lo que puede limitar la variedad de expresiones, edades y contextos y provocar sobreajuste a los encuadres de entrenamiento.
- La calidad depende fuertemente del modelo base SDXL y del prompt; el token `alpha5` es obligatorio para activar el concepto.
- No se documentan sesgos especificos ni evaluaciones de robustez; al tratarse de un personaje concreto, los sesgos del dataset se concentran en la representacion del mismo.
- La licencia del adaptador es Apache 2.0, pero el modelo base SDXL se distribuye bajo openrail++ con sus propias restricciones de uso comercial; conviene verificar la compatibilidad antes de un despliegue en produccion.
- No hay informacion sobre idiomas de prompt soportados mas alla del ingles usado en entrenamiento; prompts en otros idiomas pueden degradar el resultado.
- El repo es pequeno y con muy pocas descargas (41) y likes (1): no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-alpha5-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/alpha5-tom-cruise
- Variante SD1.5 de la serie: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sd15-v1
- Variante SDXL de la serie: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sdxl-v1
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
