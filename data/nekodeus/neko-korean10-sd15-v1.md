# Nekodeus/neko-korean10-sd15-v1

## Resumen

Neko-korean10-sd15-v1 es un adaptador LoRA de tipo personaje (character LoRA) para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. Su funcion es permitir la generacion de imagenes fotorrealistas de la actriz surcoreana Jung Ho-yeon mediante text-to-image, activando su representacion con el token disparador `korean10`. Se trata de un adaptador ligero que se carga sobre los pesos del modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` y no de un modelo completo.

El modelo se enmarca dentro del conjunto "Korean Top-10" del mismo autor, una coleccion de LoRAs de personajes surcoreanos. El adaptador se entreno con 52 imagenes curadas y verificadas facialmente con OpenCV, a resolucion de 512 px y durante 1500 pasos. Es relevante para quienes necesitan generar retratos consistentes de un sujeto concreto sin reentrenar un modelo completo, reutilizando la infraestructura estandar de SD 1.5 y diffusers.

La ficha tecnica se limita a lo declarado en la model card y en los metadatos de Hugging Face; el repositorio aparece con tamano de 0.0 GB y sin descargas ni likes en el momento de la consulta, por lo que no hay datos de benchmarks ni de rendimiento cualitativo publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (adaptador LoRA con dim/alpha 8; el modelo base SD 1.5 ronda los 860 M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion text-to-image; sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible de forma explicita; el entrenamiento uso fp16 y el adaptador se distribuye en safetensors |
| Idiomas soportados | no disponible (el prompt de entrenamiento usa texto en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`korean10.safetensors`), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 8, alpha 8) aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con UNet, VAE y text encoder CLIP. El entrenamiento se realizo con la herramienta `train_network.py` de kohya-ss, a 512 px, 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch 2, precision fp16, gradient checkpointing y atencion sdpa. Todo el proceso se ejecuto en una GPU de Kaggle, de forma offline y sin tokens.

El dataset consta de 52 imagenes curadas de Jung Ho-yeon, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of korean10 person`). El conjunto publico de entrenamiento es `nekodeus/korean-top10-v2`, en la subcarpeta `korean10/`. No se declaran tecnicas de RLHF, DPO ni innovaciones de decodificacion, ya que no aplican a un LoRA de difusion. El entrenamiento con captions uniformes y token disparador es el patron clasico para fijar identidad facial en SD 1.5.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad de Jung Ho-yeon, activada mediante el token `korean10`.
- Composicion de escenas controlada por prompt: el LoRA condiciona la identidad, mientras el prompt define iluminacion, encuadre y estilo (por ejemplo, "portrait photo, studio lighting").
- Integracion con el ecosistema diffusers mediante `load_lora_weights`.
- Compatibilidad con ComfyUI colocando `korean10.safetensors` en `models/loras/` y usando un nodo LoRA loader.
- Aplicable a resolucion nativa de 512 px; no se declaran capacidades de vision, audio, tool calling, agentes ni modo de razonamiento (no aplican a este tipo de modelo).
- Capacidad multilingue de prompt: no disponible; el entrenamiento uso captions en ingles.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar `korean10` junto con descriptores de encuadre e iluminacion para producir retratos de estudio reproducibles en multiples tomas con la misma identidad.
- Creacion de arte conceptual y storyboards: incorporar el LoRA en flujos de preproduccion para visualizar a un personaje concreto en distintas escenas y vestuarios sin reentrenar.
- Prototipado de personajes para videojuegos o narrativa visual: generar variaciones de un mismo rostro para fichas de personaje y referencias de modelado.
- Pruebas de pipelines de difusion: servir como caso de prueba ligero para validar la carga de LoRAs en diffusers o ComfyUI antes de desplegar adaptadores mas pesados.
- Experimentacion en entornos con recursos limitados: al ser un adaptador pequeno sobre SD 1.5 a 512 px, puede ejecutarse en GPUs de consumo para iterar prompts rapidamente.
- Investigacion sobre sesgos y representacion: analizar como un LoRA de identidad concreta responde a distintos prompts y estilos, util para estudiar consistencia y deriva de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del modelo base SD 1.5 en fp16, tipicamente en torno a 4-6 GB para generacion a 512 px; el LoRA anade una sobrecarga minima.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090 son suficientes para SD 1.5 a 512 px.
- Cabe en GPU de consumo: si, al tratarse de SD 1.5 con un adaptador LoRA de bajo rango.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI; tambien es compatible con otros runners que acepten LoRAs de SD 1.5 (por ejemplo, Automatic1111/Forge), aunque no se declaran explicitamente en la model card.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-korean10-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8 | no aplica | apache-2.0 | Hugging Face |
| Otros LoRAs de "Korean Top-10" del mismo autor | LoRA de personaje | SD 1.5 | no disponible | no aplica | no disponible | Hugging Face (conjunto `nekodeus/korean-top10-v2`) |
| Stable Diffusion 1.5 (base) | Modelo completo text-to-image | — | ~860 M (UNet) | no aplica | CreativeML OpenRAIL-M (segun el modelo base) | Amplia |

No se dispone de datos de rendimiento comparado ni de benchmarks para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Alucinacion y deriva de identidad: al ser un LoRA entrenado con solo 52 imagenes y 1500 pasos, la fidelidad facial puede degradarse fuera de los encuadres o estilos vistos en entrenamiento.
- Sesgo de dataset: las 52 imagenes curadas condicionan apariencia, iluminacion y encuadres; el modelo puede reproducir sesgos de representacion del conjunto.
- Resolucion limitada: entrenado a 512 px, por lo que la generacion a resoluciones mayores puede requerir upscaling externo y perder calidad.
- Idioma: los captions de entrenamiento estan en ingles; el comportamiento con prompts en otros idiomas no esta documentado.
- Licencia: el adaptador declara apache-2.0, pero el uso comercial debe considerarse junto con la licencia del modelo base SD 1.5, que no es apache-2.0; conviene revisar ambas.
- Uso de imagen de persona real: el LoRA reproduce la identidad de una persona publica; su uso para difamacion, suplantacion o contenido no consentido es un riesgo legal y etico relevante en produccion.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no hay evidencia de validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean10-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Herramienta de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
