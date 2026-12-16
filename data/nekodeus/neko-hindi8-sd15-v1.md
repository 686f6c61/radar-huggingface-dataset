# Nekodeus/neko-hindi8-sd15-v1

## Resumen

neko-hindi8-sd15-v1 es un adaptador LoRA de tipo character para Stable Diffusion 1.5, desarrollado por Nekodeus, que permite generar imagenes consistentes de un actor hindi concreto a partir de un token disparador (`hindi8`). No es un modelo de lenguaje ni un modelo fundacional: es un peso adicional que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para especializar la generacion text-to-image en un unico sujeto.

El adaptador se entrena sobre 35 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of hindi8 person`). El entrenamiento se realizo en una GPU de Kaggle, de forma totalmente offline y sin tokens, durante 1500 pasos a 512 px con dimension de red y alpha de 8, learning rate 1e-4, batch 2 y optimizador AdamW de 8 bits.

Su relevancia es acotada pero practica: demuestra un flujo reproducible de entrenamiento de LoRA de personaje con recursos muy limitados (una sola GPU consumer, dataset minimo de 35 imagenes) y publica el dataset de entrenamiento asociado (`nekodeus/hindi-top10-v2`, subcarpeta `hindi8/`), lo que facilita la auditoria y la replicacion del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | No disponible (el LoRA tiene dimension de red 8 y alpha 8; no se indica el numero exacto de parametros entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el prompt se trunca a la ventana del text encoder CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos en fp16; compatible con los formatos habituales del ecosistema diffusers/ComfyUI) |
| Idiomas soportados | No disponible (los prompts se procesan con el text encoder CLIP de SD 1.5, orientado a ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi8.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango (dim/alpha 8/8) aplicado sobre el UNet del checkpoint base Stable Diffusion 1.5. La arquitectura subyacente es la de SD 1.5: un UNet con bloques de atencion cruzada condicionados por un text encoder CLIP, un VAE para codificar y decodificar latentes, y un scheduler de difusion. El LoRA no modifica el VAE ni el text encoder de forma explicita en la informacion disponible; especializa el UNet para asociar el token `hindi8` con la identidad facial del actor.

El entrenamiento se realizo con la herramienta `train_network.py` de kohya-ss, sobre 35 imagenes a 512 px, durante 1500 pasos, con learning rate 1e-4, batch 2, AdamW de 8 bits, precision fp16, gradient checkpointing y atencion sdpa. El dataset se captiono con una plantilla uniforme (`a photo of hindi8 person`) y las caras se verificaron con OpenCV antes de entrenar. No se reporta el numero total de tokens de imagen procesados ni si hubo tecnicas adicionales como regularizacion por clase, flip horizontal o augmentacion, por lo que esos detalles quedan como no disponibles.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad del actor hindi asociado al token `hindi8`.
- Control de estilo y composicion mediante prompts en ingles (fotografia de estudio, iluminacion, encuadre, vestuario, etc.).
- Integracion con el ecosistema diffusers mediante `load_lora_weights` y con ComfyUI mediante un nodo LoRA loader.
- Compatibilidad con el resto de LoRA y checkpoints derivados de SD 1.5, lo que permite combinarlo con otros adaptadores de estilo.
- No dispone de tool calling, function calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente generativo de imagen.
- No dispone de modo thinking, vision de entrada, audio ni capacidades multimodales mas alla del condicionamiento por texto.
- Capacidad multilingue no documentada; el text encoder de SD 1.5 esta orientado a ingles y el autor no reporta evaluacion en otros idiomas.

## Casos de uso

- Generacion de retratos de estudio para pruebas de concepto: cargando el LoRA sobre SD 1.5 y usando el prompt `hindi8 Hindi actor, portrait photo, studio lighting` se obtienen imagenes 512x512 coherentes con la identidad entrenada, util para validar el flujo antes de escalar a datasets mayores.
- Creacion de storyboards y material de previsualizacion: al fijar la identidad del personaje con el token `hindi8`, un equipo de produccion puede generar variaciones de escena, vestuario y encuadre manteniendo consistencia facial entre planos.
- Prototipado de personajes para proyectos creativos: el LoRA sirve como base para generar hojas de personaje (turnarounds, expresiones, iluminaciones) que luego se refinan en un pipeline de edicion o inpainting.
- Pruebas de investigacion sobre LoRA de bajo rango: con dimension 8 y solo 35 imagenes, es un caso de estudio util para medir cuanto puede especializarse un adaptador con recursos minimos y comparar con configuraciones de mayor rango.
- Generacion de imagenes para demos y portfolios: al ser Apache 2.0 y estar publicado en Hugging Face, se puede integrar en notebooks de demostracion o en aplicaciones de prueba sin restricciones de licencia adicionales.
- Automatizacion de datasets sinteticos: combinado con un pipeline de diffusers, permite generar variaciones etiquetadas del personaje para aumentar datos de entrenamiento de clasificadores faciales o de deteccion, siempre que se respeten las consideraciones legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas como FID, CLIP score, similitud facial (ArcFace, cosine similarity) ni evaluaciones comparativas con otros LoRA de personaje. Tampoco se reportan tiempos de inferencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un LoRA sobre SD 1.5 a 512x512, el requisito es el del checkpoint base, aproximadamente 4-6 GB en fp16 con el pipeline estandar de diffusers; el LoRA anade una sobrecarga marginal (dimension 8).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100 o H100. En GPUs de datacenter el modelo queda sobredimensionado para la tarea.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas; con tecnicas de offload o atencion eficiente puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otros frontends compatibles con SD 1.5; no aplica llama.cpp, Ollama, vLLM ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen de la GPU y del numero de pasos del scheduler.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi8-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8/8 (numero exacto no disponible) | 512 px, prompt CLIP 77 tokens | Apache 2.0 | Hugging Face, 0 descargas |
| Cualquier LoRA de personaje SD 1.5 de la comunidad | LoRA de personaje | SD 1.5 | variable (dim 4-128) | 512 px | variable | Hugging Face / Civitai |
| DreamBooth completo sobre SD 1.5 | Fine-tuning completo | SD 1.5 | cientos de millones | 512 px | Apache 2.0 (base) | Requiere entrenamiento propio |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este LoRA con alternativas concretas; la comparativa se limita a caracteristicas estructurales. Frente a un DreamBooth completo, el LoRA es mucho mas ligero (pesos de pocos MB frente a varios GB) y mas facil de combinar, a costa de una especializacion potencialmente menor. Frente a otros LoRA de personaje de la comunidad, la diferencia principal es el rango muy bajo (8) y el dataset minimo (35 imagenes), lo que reduce el riesgo de sobreajuste pero tambien la fidelidad en poses o expresiones no vistas.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento con 35 imagenes de una unica persona concentra la representacion en la distribucion de ese dataset (iluminacion, angulos, edad aparente); el modelo puede reproducir sesgos de genero, edad o etnia presentes en las imagenes de entrenamiento.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar artefactos anatomicos, manos deformes o rostros inconsistentes cuando el prompt se aleja de las condiciones vistas en entrenamiento.
- Limitaciones de contexto e idioma: el prompt esta limitado a la ventana de 77 tokens del text encoder CLIP de SD 1.5 y el autor no documenta soporte multilingue; los prompts en hindi o castellano pueden degradar la calidad.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el checkpoint base SD 1.5 tiene su propia licencia CreativeML OpenRAIL-M con restricciones de uso; es necesario verificar el cumplimiento de ambas al desplegar en produccion.
- Caveat legal sobre imagen de personas reales: el adaptador reproduce la identidad de un actor real; su uso comercial, difusion o generacion de contenido sensible puede infringir derechos de imagen y normativa aplicable, con independencia de la licencia del peso.
- Caveat de produccion: el repositorio tiene 0 descargas y 0 likes y un tamano reportado de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repositorio es muy reciente; conviene verificar la disponibilidad real de `hindi8.safetensors` antes de integrarlo en un pipeline.
- El rango bajo (dim 8) y las 35 imagenes limitan la generalizacion a poses, expresiones y condiciones de iluminacion no presentes en el dataset; para produccion seria recomendable ampliar el dataset y evaluar fidelidad facial con metricas objetivas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi8-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2 (subcarpeta `hindi8/`)
- Repositorio de tooling de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- Libreria diffusers: https://github.com/huggingface/diffusers
