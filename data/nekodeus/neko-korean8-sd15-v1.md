# Nekodeus/neko-korean8-sd15-v1

## Resumen

Neko-korean8-sd15-v1 es un adaptador LoRA de tipo personaje entrenado sobre Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. Su funcion es incorporar el rostro de la actriz surcoreana Bae Suzy en el pipeline de generacion texto-a-imagen, activandose mediante el token disparador `korean8`. No es un modelo fundacional, sino un peso adicional de bajo rango (dim/alpha 8) que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5`.

El entrenamiento se realizo con 93 imagenes curadas y verificadas facialmente con OpenCV, a 512 px de resolucion, durante 1500 pasos, con optimizador AdamW de 8 bits, learning rate 1e-4, batch 2 y atencion sdpa, empleando el script `train_network.py` de kohya-ss sobre GPU de Kaggle. El resultado es un fichero `korean8.safetensors` compatible con diffusers y ComfyUI.

Su relevancia es acotada: se trata de un LoRA de personaje para la comunidad de generacion de imagenes, con licencia Apache 2.0 y sin descargas ni interacciones registradas en el momento de la ficha. Resulta util para quien necesite reproducir un rostro concreto en el ecosistema SD1.5 sin reentrenar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (adaptador con dim 8; el modelo base SD1.5 ronda 860 M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (prompt de texto; SD1.5 acepta hasta 77 tokens por defecto) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el base admite fp16/fp32) |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos de la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`korean8.safetensors`) |

## Arquitectura y entrenamiento

El adaptador emplea la tecnica LoRA sobre el UNet de Stable Diffusion 1.5, con dimension de red y alpha de 8, lo que introduce un numero reducido de parametros entrenables sobre las capas de atencion del modelo base. El entrenamiento se ejecuto a 512 px, 1500 pasos, learning rate 1e-4, batch 2, precision fp16 con gradient checkpointing y atencion sdpa, usando el optimizador AdamW de 8 bits y el script `train_network.py` de kohya-ss, todo en una GPU de Kaggle en modo offline.

El dataset consta de 93 imagenes de Bae Suzy verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean8 person`). Forma parte del conjunto Korean Top-10, publicado como `nekodeus/korean-top10-v2` en la subcarpeta `korean8/`. No se documentan fases de RLHF ni DPO, ni innovaciones tecnicas adicionales mas alla del pipeline estandar de entrenamiento LoRA.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada al rostro de Bae Suzy mediante el token `korean8`.
- Personalizacion de personaje sobre el checkpoint SD1.5, sin necesidad de reentrenar el modelo base.
- Integracion con diffusers mediante `load_lora_weights` y con ComfyUI mediante nodo LoRA loader.
- Composicion de escenas y estilos variables a traves del prompt (retrato, iluminacion de estudio, etc.).
- Compatibilidad con el resto del ecosistema SD1.5 (ControlNet, upscalers, schedulers).
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o video.

## Casos de uso

- Retratos de personaje consistentes: usar `korean8 Bae Suzy, portrait photo, studio lighting` para obtener imagenes del rostro con variaciones de encuadre e iluminacion controladas por prompt.
- Prototipado de ilustraciones editoriales: generar bocetos de personaje con un rostro fijo para maquetas de revista o portadas, aprovechando la ligereza del adaptador frente a un fine-tuning completo.
- Creacion de avatares y assets para juegos o aplicaciones: producir variantes del personaje en 512 px que luego se integren en pipelines de postprocesado.
- Pruebas de concepto de personalizacion: evaluar la viabilidad de LoRAs de personaje antes de invertir en datasets mayores o entrenamientos mas largos.
- Composicion con otros LoRAs y ControlNet: combinar el adaptador con controles de pose o profundidad en ComfyUI para escenas mas complejas.
- Docencia y demostracion tecnica: ilustrar el flujo completo de entrenamiento LoRA (dataset, captioning, kohya-ss, carga en diffusers) con un caso reproducible y de bajo coste en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SD1.5 en fp16 requiere aproximadamente 4-6 GB; el adaptador LoRA anade un consumo marginal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para lotes grandes; cualquier GPU con al menos 6 GB de VRAM puede ejecutar el pipeline.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas (RTX 2060, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: diffusers (ejemplo oficial de la model card), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otros frontends compatibles con SD1.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-korean8-sd15-v1 | LoRA de personaje | SD1.5 | dim 8 | no aplica | apache-2.0 | Hugging Face |
| Otros LoRAs de personaje SD1.5 | LoRA de personaje | SD1.5 | variable (4-128) | no aplica | variable | Hugging Face / Civitai |
| Fine-tuning completo de SD1.5 | Modelo completo | SD1.5 | ~860 M (UNet) | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 93 imagenes y 1500 pasos, lo que puede limitar la variedad de poses, expresiones y angulos del rostro.
- Riesgo de sobreajuste al dataset y de reproducir sesgos de las imagenes de origen (iluminacion, maquillaje, encuadre).
- Al ser un LoRA de personaje real, existe riesgo de uso indebido (deepfakes, suplantacion); se recomienda verificar el consentimiento y las normas legales aplicables.
- Depende del checkpoint base SD1.5; no funciona con SDXL, SD2.1 ni modelos Flux.
- Resolucion nativa de 512 px; para mayor calidad requiere upscalers externos.
- La model card no documenta idiomas soportados ni evaluaciones de sesgo; el prompt de ejemplo esta en ingles.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base SD1.5 tiene sus propias condiciones que deben respetarse.
- Sin descargas ni validacion comunitaria en el momento de la ficha; la calidad real no esta contrastada por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean8-sd15-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio kohya-ss (herramienta de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Diffusers (libreria): https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
