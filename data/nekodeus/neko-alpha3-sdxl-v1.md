# Nekodeus/neko-alpha3-sdxl-v1

## Resumen

Neko Alpha3 SDXL v1 es un adaptador LoRA de tipo personaje (character LoRA) entrenado sobre Stable Diffusion XL Base 1.0, publicado por el usuario Nekodeus en Hugging Face. Su funcion es permitir la generacion de imagenes fotorrealistas de una identidad concreta (Ryan Gosling) mediante el token disparador `alpha3` insertado en el prompt. No es un modelo generativo completo, sino un conjunto de pesos de bajo rango que se cargan sobre el UNet de SDXL y modifican su comportamiento para asociar el token a los rasgos faciales del sujeto.

El adaptador se entrena con unas 100 imagenes curadas del sujeto, verificadas facialmente con OpenCV y anotadas con una caption uniforme (`a photo of alpha3 person`). El repositorio ocupa 0,2 GB y contiene los pesos en formato safetensors, ademas de imagenes de muestra del propio set de entrenamiento. La licencia declarada es Apache 2.0, aunque conviene matizar las implicaciones legales de generar la imagen de una persona real.

Su relevancia actual es limitada: se trata de un artefacto de nicho dentro de la serie Hollywood alpha del autor, con 45 descargas y ningun like en el momento de la consulta. Resulta util como ejemplo de pipeline de entrenamiento LoRA de bajo coste (Kaggle, GPU P100, 1500 pasos) y como recurso para quien quiera reproducir la tecnica con otra identidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre UNet de Stable Diffusion XL Base 1.0 |
| Parametros totales | no disponible (el repo pesa 0,2 GB; el modelo base SDXL ronda los 2,6 B en el UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | no disponible explicitamente; el ejemplo de uso emplea `torch.float16` |
| Idiomas soportados | no disponible (los prompts se procesan con el text encoder de SDXL, mayoritariamente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`alpha3.safetensors`) |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA aplicado a los modulos de atencion del UNet de SDXL. Se entrena a resolucion 1024 px durante 1500 pasos, con dimension de red y alpha de 8 (en algunos conjuntos 16), tasa de aprendizaje 1e-4, optimizador Adafactor con batch 2 y atencion sdpa. El entrenamiento se realizo en una GPU NVIDIA P100 de Kaggle, de forma completamente offline y sin tokens de API.

El dataset consta de aproximadamente 100 imagenes de Ryan Gosling, filtradas mediante verificacion facial con OpenCV y anotadas con una caption uniforme y generica (`a photo of alpha3 person`). Esta eleccion de caption minimiza el riesgo de sobreajuste a atributos contextuales, pero tambien limita la capacidad del adaptador de asociar el token a variaciones controladas (pose, ropa, iluminacion). No se documentan etapas de RLHF ni de refinamiento posterior; es un entrenamiento supervisado directo sobre pares imagen-texto.

## Capacidades

- Generacion text-to-image de retratos fotorrealistas de la identidad asociada al token `alpha3`.
- Composicion de la identidad con estilos, iluminacion y encuadres descritos en el prompt (por ejemplo, `studio lighting`).
- Integracion con el pipeline `StableDiffusionXLPipeline` de diffusers mediante `load_lora_weights`.
- Compatibilidad con ComfyUI colocando el safetensors en `models/loras/` y usando un nodo LoRA loader.
- Control del peso del adaptador mediante el parametro de escala del LoRA (no documentado en la model card, pero estandar en diffusers y ComfyUI).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de imagen.

## Casos de uso

- Prototipado de personajes en produccion audiovisual: generar storyboards o frames de referencia con una identidad concreta antes de rodar, usando el token `alpha3` combinado con descripciones de escena en SDXL.
- Pruebas de concepto de pipelines LoRA: servir como referencia reproducible de un entrenamiento de 1500 pasos en Kaggle para validar hiperparametros antes de escalar a un dataset mayor.
- Generacion de material editorial ficticio: ilustraciones para articulos o blogs donde se requiera un rostro consistente a lo largo de varias imagenes, manteniendo el mismo seed y prompt base.
- Investigacion sobre sesgos en modelos de difusion: analizar como SDXL representa una identidad concreta y que atributos se preservan o distorsionan al variar el prompt.
- Demostraciones educativas de fine-tuning: mostrar en talleres como un LoRA de 0,2 GB modifica el comportamiento de un modelo base de 2,6 B sin reentrenarlo.
- Creacion de avatares sinteticos para entornos de prueba: generar caras consistentes para datasets de test de sistemas de reconocimiento facial, siempre que se respeten las consideraciones legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa 0,2 GB, pero requiere cargar SDXL Base 1.0 completo para inferir.
- VRAM estimada para SDXL en fp16: en torno a 8-10 GB para generar a 1024x1024 con optimizaciones; 12 GB o mas recomendable para trabajar con comodidad.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para mayor throughput; una RTX 3060 de 12 GB puede ejecutar el pipeline con atencion eficiente.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando fp16 y `enable_model_cpu_offload` o `enable_vae_slicing` de diffusers.
- Opciones de despliegue: diffusers (pipeline Python), ComfyUI, Automatic1111/Forge con el plugin correspondiente, o cualquier runtime que soporte LoRA sobre SDXL.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen fuertemente de la GPU y del numero de pasos de muestreo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-alpha3-sdxl-v1 | LoRA de personaje | SDXL Base 1.0 | no disponible (repo 0,2 GB) | no aplica | apache-2.0 | Hugging Face, 45 descargas |
| Nekodeus/neko-hollywood-alpha-sdxl-v1 | LoRA de personaje (serie del mismo autor) | SDXL Base 1.0 | no disponible | no aplica | no disponible | Hugging Face |
| Nekodeus/neko-hollywood-alpha-sd15-v1 | LoRA de personaje (serie del mismo autor) | SD 1.5 | no disponible | no aplica | no disponible | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base text-to-image | — | ~3,5 B (UNet + text encoders) | 77 tokens por prompt | openrail++ | Hugging Face, ampliamente extendido |

La comparativa con LoRAs de terceros no es posible con los datos disponibles: no se han publicado metricas objetivas (FID, CLIP score, similitud facial) que permitan un ranking riguroso.

## Limitaciones y advertencias

- El adaptador esta especializado en una unica identidad; no generaliza a otros sujetos ni a estilos fuera del retrato.
- La caption uniforme del dataset puede provocar sobreajuste al contexto de las imagenes de entrenamiento y dificultar el control fino de pose o vestuario.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes con la identidad real, especialmente con prompts alejados del dominio de entrenamiento.
- La licencia Apache 2.0 del repositorio no cubre los derechos de imagen de la persona representada; el uso comercial de la imagen de Ryan Gosling requiere autorizacion expresa y puede infringir derechos de publicidad segun jurisdiccion.
- El modelo base SDXL tiene su propia licencia (openrail++) con restricciones adicionales que se heredan al usar el adaptador.
- No se documentan sesgos especificos, pero al derivar de SDXL hereda los sesgos demograficos y estilisticos del modelo base.
- El repositorio incluye imagenes del set de entrenamiento en `samples/`, lo que puede plantear dudas sobre el consentimiento para su redistribucion.
- No hay garantia de soporte ni actualizaciones; el autor mantiene una serie de artefactos de nicho sin documentacion de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-alpha3-sdxl-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/alpha3-ryan-gosling (referenciado como `nekodeus/alpha3-ryan-gosling`)
- Serie Hollywood alpha SDXL: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sdxl-v1
- Serie Hollywood alpha SD1.5: https://huggingface.co/Nekodeus/neko-hollywood-alpha-sd15-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
