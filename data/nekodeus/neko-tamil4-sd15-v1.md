# Nekodeus/neko-tamil4-sd15-v1

## Resumen

Neko-tamil4-sd15-v1 es un adaptador LoRA de tipo personaje entrenado por Nekodeus sobre Stable Diffusion 1.5. Su proposito concreto es reproducir el rostro del actor tamil Suriya a partir de un token de activacion (`tamil4`) en el prompt. No es un modelo de lenguaje ni un modelo fundacional: es un pequeno conjunto de pesos que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para condicionar la generacion de imagenes hacia una identidad facial concreta.

El entrenamiento se realizo sobre 75 imagenes curadas del actor, verificadas con OpenCV y etiquetadas con una caption uniforme (`a photo of tamil4 person`). Se uso Kohya `train_network.py` a 512 px, 1500 pasos, dimension de red y alpha de 8, learning rate 1e-4, batch 2, optimizador AdamW de 8 bits y atencion sdpa. Forma parte del conjunto "Tamil Top-10", con dataset publico en `nekodeus/tamil-top10-v2`.

Su relevancia es limitada y muy especifica: sirve para generar retratos consistentes de una celebridad del cine tamil en flujos de Stable Diffusion 1.5, con la ventaja de una licencia Apache 2.0 y un formato safetensors ligero. No aporta capacidades nuevas al modelo base; solo especializa la distribucion de salida hacia una cara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5; UNet con atencion sdpa |
| Parametros totales | no disponible (adaptador de rango bajo; dim 8, alpha 8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; no hay ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos fp16 en entrenamiento; el adaptador se distribuye en safetensors) |
| Idiomas soportados | no disponible (prompts en ingles en la model card; el modelo base entiende principalmente ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`tamil4.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (network dim 8, alpha 8) inyectado en las capas del UNet de Stable Diffusion 1.5. El modelo base es un diffusion model latente con UNet, VAE y text encoder CLIP; el LoRA modifica los pesos del UNet para asociar el token `tamil4` con la identidad facial de Suriya. La atencion usa sdpa y el entrenamiento se hizo en fp16 con gradient checkpointing.

El dataset consta de 75 imagenes curadas del actor, verificadas con OpenCV y etiquetadas con una caption uniforme (`a photo of tamil4 person`). Se entrenaron 1500 pasos a 512 px con learning rate 1e-4, batch 2 y AdamW de 8 bits, usando Kohya `train_network.py` en una GPU de Kaggle, de forma totalmente offline. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado puro sobre pares imagen-caption.

## Capacidades

- Generacion text-to-image condicionada a un token de activacion (`tamil4`) para producir imagenes del rostro de Suriya.
- Reproduccion de identidad facial consistente en retratos y escenas generadas.
- Compatible con el ecosistema diffusers y con ComfyUI mediante nodo LoRA loader.
- Se puede combinar con otros LoRA y con prompts de estilo para controlar iluminacion, encuadre y estetica.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues propias; hereda el entendimiento de prompts en ingles del checkpoint base.
- No dispone de modo thinking, vision de entrada, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de retratos de personaje: usar `tamil4 Suriya, portrait photo, studio lighting` para obtener retratos consistentes del actor, util para pruebas de concepto o maquetas visuales.
- Ilustracion de fan art y contenido creativo: el LoRA permite producir variaciones del personaje en distintos estilos y escenarios manteniendo el parecido facial.
- Prototipado de personajes para narrativa visual: combinar el token con prompts de escena para generar storyboards o bocetos de secuencias.
- Pruebas de pipeline de difusion: sirve como ejemplo de LoRA de personaje para validar flujos de carga en diffusers o ComfyUI antes de escalar a otros adaptadores.
- Experimentacion con control de identidad: util en investigacion sobre sesgos y fidelidad de LoRA de celebridades en modelos de difusion pequenos.
- Base para fine-tuning adicional: al ser Apache 2.0, puede servir de punto de partida para adaptaciones propias sobre SD 1.5 en entornos con requisitos de licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade un coste minimo sobre SD 1.5; el checkpoint base en fp16 requiere aproximadamente 4-6 GB de VRAM para 512x512.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente; en A100 o H100 sobra capacidad y se puede aumentar la resolucion o el batch.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 6 GB o mas.
- Opciones de despliegue: diffusers (`load_lora_weights`), ComfyUI (nodo LoRA loader). No se documenta soporte para vLLM, TGI ni llama.cpp, que no aplican a difusion.
- Latencia y throughput estimados: no disponibles; dependen del checkpoint base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-tamil4-sd15-v1 | LoRA de personaje | SD 1.5 | no disponible (dim 8) | no aplica | apache-2.0 | Hugging Face |
| LoRA de personaje genericos sobre SD 1.5 | LoRA de personaje | SD 1.5 | variable | no aplica | variable | Hugging Face / Civitai |
| LoRA de personaje sobre SDXL | LoRA de personaje | SDXL | variable | no aplica | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 75 imagenes y 1500 pasos: la fidelidad facial puede ser limitada y sensible a prompts fuera de la distribucion de entrenamiento.
- Riesgo de sobreajuste al estilo de las imagenes de entrenamiento; puede reproducir encuadres o iluminaciones similares a las del dataset.
- Posibles sesgos derivados del dataset curado: predominio de ciertos angulos, edades o expresiones del actor.
- Al ser un LoRA de celebridad, su uso puede plantear cuestiones de derechos de imagen y privacidad, aunque la licencia del adaptador sea Apache 2.0.
- El modelo base SD 1.5 tiene limitaciones conocidas en anatomia, manos y texto en imagen; el LoRA no las corrige.
- No hay garantia de calidad multilingue en prompts; el checkpoint base funciona mejor en ingles.
- Uso comercial permitido por la licencia Apache 2.0 del adaptador, pero conviene revisar la licencia del checkpoint base y los derechos de imagen del personaje.
- No se documentan evaluaciones cuantitativas de fidelidad ni de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil4-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Kohya ss (herramienta de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
