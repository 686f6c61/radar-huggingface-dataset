# Nekodeus/neko-hindi7-sdxl-v1

## Resumen

Neko Hindi7 SDXL v1 es un adaptador LoRA de tipo personaje (character LoRA) entrenado sobre Stable Diffusion XL Base 1.0, el modelo de difusion texto-a-imagen de Stability AI. Lo desarrolla el usuario Nekodeus y su funcion es incorporar en el modelo base la identidad visual de un actor hindi concreto, activable mediante el token disparador `hindi7`. No es un modelo completo, sino un conjunto de pesos de bajo rango (dim/alpha 16) que se cargan sobre el UNet del modelo base.

El adaptador se entreno con 49 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme, durante 1500 pasos a 1024 px sobre GPU de Kaggle. Forma parte de un conjunto mayor denominado Hindi Top-10, cuyo dataset publico es `nekodeus/hindi-top10-v2`. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia es acotada: se trata de un LoRA de nicho con cero descargas y cero likes en el momento de la consulta, orientado a generar retratos consistentes de una persona concreta en pipelines de difusion. Es util como ejemplo de flujo de entrenamiento ligero (kohya-ss, Adafactor, fp16) y como componente reutilizable en ComfyUI o diffusers, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusion latente, transformer) |
| Parametros totales | no disponible (adaptador de bajo rango; dim/alpha 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; prompt de longitud limitada por el text encoder de SDXL) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite fp16 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi7.safetensors`) |

## Arquitectura y entrenamiento

El adaptador aplica Low-Rank Adaptation exclusivamente sobre el UNet de Stable Diffusion XL Base 1.0, con dimension de red y alpha de 16. El entrenamiento se realizo a 1024 px con bucketing entre 256 y 2048, 1500 pasos, learning rate 1e-4, optimizador Adafactor con batch 1, precision fp16, gradient checkpointing y atencion sdpa, usando la herramienta `sdxl_train_network.py` de kohya-ss sobre una GPU de Kaggle en modo completamente offline.

El dataset consta de 49 imagenes del actor, filtradas con verificacion facial OpenCV y etiquetadas con un pie de foto uniforme del tipo "a photo of hindi7 person". No se documenta el uso de RLHF, DPO ni tecnicas de preferencia, algo esperable en un LoRA de difusion. La innovacion tecnica es minima: se trata de un flujo de entrenamiento estandar y reproducible, sin decodificacion especulativa ni mecanismos de atencion alternativos.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos del actor objetivo cuando se incluye el token `hindi7` en el prompt.
- Control de estilo mediante prompt (el ejemplo de la model card usa "portrait photo, studio lighting").
- Integracion con diffusers mediante `load_lora_weights` y con ComfyUI mediante nodo LoRA loader.
- Composicion con otros LoRA y con el modelo base SDXL para modificar escena, iluminacion o encuadre.
- Resolucion nativa de 1024 px, con soporte de bucketing durante el entrenamiento entre 256 y 2048.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de imagen, no de lenguaje.
- Capacidades multilingues: no documentadas; los prompts de ejemplo estan en ingles.

## Casos de uso

- Generacion de retratos consistentes de personaje: usar el token `hindi7` junto con descripciones de encuadre e iluminacion para obtener variaciones del mismo rostro en distintas poses, aprovechando la fidelidad del LoRA al dataset de 49 imagenes.
- Prototipado de storyboards: combinar el LoRA con prompts de escena para generar paneles consecutivos con el mismo personaje, util en preproduccion audiovisual.
- Creacion de avatares y material promocional: generar retratos de estudio a 1024 px para fichas de reparto o material de marketing, integrando el adaptador en un pipeline diffusers.
- Pruebas de concepto en ComfyUI: cargar `hindi7.safetensors` en `models/loras/` y encadenar nodos para experimentar con estilos sin reentrenar.
- Investigacion sobre LoRA de personaje: servir como referencia reproducible de un entrenamiento ligero (1500 pasos, Adafactor, dim 16) para comparar tecnicas de regularizacion y captions.
- Generacion de variaciones de vestuario y ambientacion: mantener la identidad facial del actor mientras se cambia la descripcion textual de ropa o fondo, gracias a que el LoRA solo modifica el UNet y no el text encoder.
- Educacion y demos de difusion: ejemplo minimo de como se entrena y despliega un adaptador SDXL en entornos con recursos limitados (GPU de Kaggle).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de calidad, similitud facial, FID ni comparaciones con otros LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa muy poco (repo de 0,2 GB); el coste real lo determina SDXL Base 1.0, que en fp16 requiere aproximadamente 10-12 GB de VRAM para generar a 1024 px.
- GPU recomendadas: A100 o H100 para lotes grandes y alta resolucion; RTX 4090 (24 GB) para uso comodo en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16 (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090); en 8 GB puede requerir fp16 con offload o cuantizacion del modelo base.
- Opciones de despliegue: diffusers (`StableDiffusionXLPipeline` + `load_lora_weights`), ComfyUI (nodo LoRA loader), y otras interfaces compatibles con SDXL que acepten safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko Hindi7 SDXL v1 | LoRA de personaje | SDXL Base 1.0 | dim/alpha 16 (adaptador) | no aplica | Apache 2.0 | Hugging Face (0 descargas) |
| SDXL Base 1.0 | Modelo completo texto-a-imagen | — | no disponible | no aplica | CreativeML Open RAIL++-M | Hugging Face |
| LoRA de personaje SDXL genericos | LoRA de personaje | SDXL Base 1.0 | variable (habitualmente dim 4-128) | no aplica | variable segun autor | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 49 imagenes de una sola persona, el LoRA puede reproducir sesgos de iluminacion, encuadre o apariencia presentes en ese dataset reducido.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar rasgos faciales inconsistentes o artefactos cuando el prompt se aleja de las condiciones de entrenamiento.
- Limitacion de contexto e idioma: no hay informacion sobre soporte multilingue de prompts; los ejemplos estan en ingles y el text encoder de SDXL esta principalmente orientado al ingles.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo base SDXL se distribuye bajo CreativeML Open RAIL++-M, cuyas restricciones de uso deben respetarse al desplegar el conjunto.
- Caveat de produccion: con cero descargas y cero likes, no hay evidencia de validacion por parte de la comunidad; conviene evaluar la fidelidad del personaje antes de usarlo en entornos productivos.
- Riesgo etico y legal: generar imagenes de una persona real identificable exige consentimiento y cumplimiento de normativa de imagen y proteccion de datos; el uso comercial de la identidad de un actor puede requerir autorizacion expresa.
- El repositorio es muy reciente (creado y actualizado el mismo dia) y no incluye evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi7-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset publico de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
