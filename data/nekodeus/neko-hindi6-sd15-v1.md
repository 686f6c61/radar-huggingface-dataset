# Nekodeus/neko-hindi6-sd15-v1

## Resumen

neko-hindi6-sd15-v1 es un LoRA (Low-Rank Adaptation) de tipo character para modelos de difusion de texto a imagen, entrenado por el usuario Nekodeus sobre la base Stable Diffusion 1.5 (stable-diffusion-v1-5/stable-diffusion-v1-5). Su proposito concreto es reproducir el rostro de la actriz Priyanka Chopra en imagenes generadas, activandose mediante el token disparador `hindi6`. Forma parte del conjunto "Hindi Top-10" del autor, junto con otros LoRA de personajes indios.

El adaptador se entrena a 512 px durante 1500 pasos con dimension y alpha de red de 8, tasa de aprendizaje 1e-4, batch 2 y optimizador AdamW de 8 bits, empleando kohya-ss `train_network.py` sobre GPU de Kaggle en modo offline. El dataset consta de 28 imagenes curadas de la actriz, verificadas facialmente con OpenCV y etiquetadas con un pie uniforme (`a photo of hindi6 person`).

Es relevante como ejemplo de adaptacion ligera de un modelo base de difusion: el LoRA pesa muy poco frente al modelo base y permite incorporar una identidad concreta sin reentrenar Stable Diffusion 1.5. Su licencia es Apache 2.0, aunque el uso comercial de la imagen de una persona real plantea consideraciones adicionales de derechos de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet de difusion latente, text-to-image) |
| Parametros totales | no disponible (LoRA con network dim/alpha 8; el modelo base SD1.5 tiene ~860M en UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusion; no procesa contexto textual de forma autoregresiva) |
| Tipos de cuantizacion | no disponible (pesos del LoRA en safetensors; el modelo base admite fp16 y cuantizaciones de terceros) |
| Idiomas soportados | no disponible (las prompts se interpretan en ingles por el codificador de texto CLIP de SD1.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi6.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de bajo rango aplicado sobre el UNet de Stable Diffusion 1.5. La arquitectura subyacente es un modelo de difusion latente con codificador de texto CLIP y decodificador VAE, que genera imagenes de 512x512 a partir de una descripcion textual. El LoRA introduce matrices de bajo rango con dimension 8 y alpha 8, lo que limita el numero de parametros entrenables y reduce el riesgo de sobreajuste sobre un dataset pequeno.

El entrenamiento se realizo con kohya-ss `train_network.py` durante 1500 pasos a 512 px, con tasa de aprendizaje 1e-4, batch 2, optimizador AdamW de 8 bits, precision fp16, gradient checkpointing y atencion sdpa, sobre GPU de Kaggle en modo completamente offline. El dataset son 28 imagenes de Priyanka Chopra verificadas con OpenCV y etiquetadas con el pie uniforme `a photo of hindi6 person`, parte del conjunto publico `nekodeus/hindi-top10-v2` (subcarpeta `hindi6/`). No se documenta uso de RLHF, DPO ni decodificacion especulativa, al no tratarse de un modelo generativo autoregresivo.

## Capacidades

- Generacion de imagenes de texto a imagen (text-to-image) a 512x512 sobre Stable Diffusion 1.5.
- Reproduccion de la identidad facial de Priyanka Chopra mediante el token disparador `hindi6`.
- Integracion como adaptador ligero en pipelines `diffusers` y en ComfyUI.
- Compatible con el ecosistema de LoRA de SD1.5: puede combinarse con otros LoRA y con prompts de estilo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento (es un modelo de difusion, no un LLM).
- No dispone de capacidades de vision, audio ni multilingues mas alla del codificador CLIP de SD1.5.

## Casos de uso

- Generacion de retratos de personaje: usar el prompt `hindi6 Priyanka Chopra, portrait photo, studio lighting` para producir retratos consistentes de la actriz en distintos estilos fotograficos.
- Creacion de material editorial o ilustrativo: generar imagenes de referencia para articulos, moodboards o conceptos visuales donde se requiera una identidad concreta.
- Prototipado de personajes en produccion creativa: integrar el LoRA en ComfyUI para iterar rapidamente sobre variaciones de vestuario, iluminacion y encuadre.
- Investigacion sobre adaptacion de identidades con LoRA: usar el adaptador como caso de estudio reproducible de entrenamiento de character LoRA con dataset pequeno (28 imagenes) y configuracion documentada.
- Pruebas de pipelines de difusion: validar la carga de LoRA en `diffusers` y ComfyUI con un adaptador ligero antes de desplegar adaptadores mayores.
- Generacion de variaciones controladas: combinar el LoRA con otros adaptadores de estilo para explorar estilos visuales manteniendo la identidad del personaje.
- Docencia y demostraciones: ilustrar el flujo completo de entrenamiento offline en Kaggle con kohya-ss y verificacion facial con OpenCV.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base SD1.5 requiere aproximadamente 4-6 GB en fp16 para generar a 512x512; el LoRA anade una sobrecarga minima (dimension 8).
- GPU recomendadas: NVIDIA RTX 3060 (12 GB) o superior para comodidad; RTX 4090, A100 o H100 para mayor velocidad y batch.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM (por ejemplo RTX 3060, RTX 4060 Ti, RTX 4070).
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline con `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otros frontends compatibles con LoRA de SD1.5.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi6-sd15-v1 | LoRA character | SD1.5 | dim/alpha 8 | no aplica | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros LoRA del set Hindi Top-10 (nekodeus/hindi-top10-v2) | LoRA character | SD1.5 | no disponible | no aplica | no disponible | Hugging Face |
| LoRA de personaje genericos de SD1.5 en la comunidad | LoRA character | SD1.5 | variable (dim 4-128) | no aplica | variable | Hugging Face / Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy pequeno (28 imagenes): riesgo elevado de sobreajuste y de limitada generalizacion a poses, angulos o iluminaciones no vistas.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes o artefactos propios de SD1.5 a 512 px.
- El token disparador `hindi6` es obligatorio; sin el, el LoRA puede no activarse o mezclarse de forma impredecible.
- Licencia Apache 2.0 en el adaptador, pero el uso comercial de la imagen de una persona real (Priyanka Chopra) puede estar sujeto a derechos de imagen y publicidad; se recomienda revision legal antes de uso comercial.
- El modelo base SD1.5 tiene limitaciones conocidas en manos, texto en imagen y composiciones complejas.
- Idiomas: las prompts se interpretan en ingles a traves de CLIP; el soporte multilingue no esta documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por la comunidad.
- Tamano del repo de 0.0 GB segun la metadata, lo que sugiere que los pesos pueden no estar subidos o la metadata no refleja el contenido real.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi6-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset publico: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Repositorio de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
