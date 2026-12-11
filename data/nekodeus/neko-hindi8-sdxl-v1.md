# Nekodeus/neko-hindi8-sdxl-v1

## Resumen

neko-hindi8-sdxl-v1 es un adaptador LoRA de tipo personaje (character LoRA) para Stable Diffusion XL, desarrollado por el usuario Nekodeus. No se trata de un modelo generativo completo, sino de un conjunto de pesos de bajo rango que se cargan sobre el checkpoint base `stabilityai/stable-diffusion-xl-base-1.0` para especializarlo en la generacion de imagenes de un actor hindi concreto. El repositorio ocupa 0,2 GB y contiene un unico archivo de pesos en formato safetensors junto con imagenes de muestra del conjunto de entrenamiento.

El modelo resuelve un problema muy acotado: la reproduccion fiable del rostro de un personaje especifico a partir de un token disparador (`hindi8`). Se entrena sobre 35 imagenes curadas, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme, lo que lo convierte en una herramienta de nicho orientada a ilustracion, fan art o generacion de retratos consistentes de ese personaje, no a tareas generales de sintesis de imagen.

Su relevancia es limitada fuera de ese caso de uso: es un LoRA pequeno (dim/alpha 16, solo UNet), entrenado en una GPU de Kaggle con 1500 pasos, y publicado bajo licencia Apache 2.0. Resulta util como ejemplo de flujo de entrenamiento LoRA para SDXL y como recurso listo para usar en ComfyUI o diffusers por quien necesite generar imagenes de ese actor concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet de Stable Diffusion XL (difusion latente, text-to-image) |
| Parametros totales | no disponible (adaptador de bajo rango, dim/alpha 16, solo UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento 1024 px, bucketing 256-2048) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite fp16) |
| Idiomas soportados | no disponible (los prompts se redactan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi8.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stabilityai/stable-diffusion-xl-base-1.0`, un modelo de difusion latente con doble text encoder y arquitectura UNet, a resolucion de 1024 px con bucketing entre 256 y 2048. El LoRA se aplica exclusivamente al UNet, con dimension de red y alpha de 16, learning rate 1e-4, optimizador Adafactor con batch 1, precision fp16, gradient checkpointing y atencion sdpa. El entrenamiento se realizo con la herramienta `kohya-ss` (`sdxl_train_network.py`) en una GPU de Kaggle, de forma totalmente offline.

El conjunto de datos consta de 35 imagenes curadas del actor, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme del tipo "a photo of hindi8 person". Forma parte del conjunto Hindi Top-10, con dataset publico en `nekodeus/hindi-top10-v2` (subcarpeta `hindi8/`). No se documenta el numero de tokens de entrenamiento (no aplica en difusion) ni el uso de RLHF/DPO; el entrenamiento se limita a 1500 pasos y no se mencionan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de imagenes text-to-image de un personaje concreto (actor hindi) mediante el token disparador `hindi8`.
- Reproduccion consistente del rostro del personaje en distintos encuadres y estilos, gracias al entrenamiento sobre imagenes verificadas facialmente.
- Generacion de retratos fotorrealistas con iluminacion de estudio y prompts descriptivos en ingles.
- Integracion con pipelines de diffusers y con ComfyUI mediante nodo LoRA loader.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues no documentadas; los captions y prompts de ejemplo estan en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Retratos de personaje consistentes: usar el prompt `hindi8 Hindi actor, portrait photo, studio lighting` para generar retratos del actor con iluminacion controlada, aprovechando que el LoRA fija su identidad facial.
- Fan art e ilustracion: combinar el token `hindi8` con estilos artisticos (acuarela, comic, cinematografico) para producir variaciones creativas manteniendo el parecido del personaje.
- Prototipado de personajes en produccion audiovisual: generar hojas de personaje o keyframes de referencia antes de un rodaje o de una campana, con coste computacional bajo al ser un adaptador pequeno.
- Pruebas de flujo LoRA en SDXL: servir como ejemplo reproducible de entrenamiento con kohya-ss y Adafactor para quien quiera replicar el pipeline en Kaggle.
- Generacion de material para redes sociales: crear imagenes promocionales o posts tematicos del actor con el token disparador y prompts descriptivos.
- Integracion en ComfyUI para pipelines de generacion por lotes: cargar `hindi8.safetensors` en `models/loras/` y encadenar nodos de upscaling o estilizado sobre la salida del LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,2 GB; el modelo base SDXL en fp16 requiere aproximadamente 10-12 GB de VRAM para generar a 1024 px.
- GPU recomendadas: NVIDIA RTX 4090, A100 o H100 para generacion rapida a 1024 px; RTX 3090 o RTX 4080 tambien suficientes en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) usando fp16; con cuantizacion o CPU offloading puede ejecutarse en GPUs de 8 GB.
- Opciones de despliegue: diffusers (`load_lora_weights`), ComfyUI (nodo LoRA loader), y potencialmente Automatic1111/Forge u otras interfaces compatibles con LoRA SDXL.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi8-sdxl-v1 | LoRA de personaje | SDXL base 1.0 | dim/alpha 16 (UNet) | 1024 px (bucket 256-2048) | Apache 2.0 | Hugging Face |
| stabilityai/stable-diffusion-xl-base-1.0 | Modelo base text-to-image | — | no disponible | 1024 px | CreativeML Open RAIL++-M | Hugging Face |
| LoRA de personaje generico SDXL | LoRA de personaje | SDXL base 1.0 | variable | 1024 px | variable segun autor | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 35 imagenes y 1500 pasos: la fidelidad del rostro puede ser limitada y sensible al prompt; requiere el token `hindi8` para activarse.
- Riesgo de sobreajuste al conjunto de entrenamiento y de reproducir sesgos presentes en las 35 imagenes (pose, iluminacion, encuadre).
- Posible alucinacion de rasgos faciales o mezcla con otros personajes si el prompt no es preciso.
- Los prompts de ejemplo estan en ingles; el comportamiento con prompts en castellano no esta documentado.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial debe verificar tambien los terminos del modelo base SDXL (CreativeML Open RAIL++-M) y los derechos de imagen del actor representado.
- El uso del rostro de una persona real plantea consideraciones de derechos de imagen y consentimiento que el autor no documenta.
- Sin benchmarks publicados ni validacion cuantitativa de calidad; descargas y likes nulos en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi8-sdxl-v1
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Herramienta de entrenamiento: https://github.com/kohya-ss/sd-scripts
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
