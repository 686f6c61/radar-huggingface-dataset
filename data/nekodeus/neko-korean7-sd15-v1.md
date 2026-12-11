# Nekodeus/neko-korean7-sd15-v1

## Resumen

Neko-korean7-sd15-v1 es un adaptador LoRA (Low-Rank Adaptation) para el modelo de difusion Stable Diffusion 1.5, entrenado por el usuario Nekodeus. Su objetivo concreto es la generacion de imagenes fotorrealistas del rostro de la actriz surcoreana Jun Ji-hyun mediante el token de activacion `korean7`. No es un modelo de lenguaje ni un modelo fundacional: es un peso de ajuste fino de bajo rango que se carga sobre los pesos originales de Stable Diffusion 1.5 y modifica la distribucion de salida del UNet y del text encoder para inducir la identidad visual del personaje.

El modelo forma parte del conjunto "Korean Top-10" del mismo autor, una coleccion de LoRAs de personajes surcoreanos. Se entrena sobre una base de 512 px con 1500 pasos, dimension de red 8 y alpha 8, lo que lo situa en la categoria de LoRAs ligeros y rapidos de aplicar. El repositorio tiene un tamano practicamente nulo (0,0 GB), lo que es coherente con un unico fichero safetensors de LoRA de dimension baja.

Su relevancia es acotada y practica: sirve para quien quiera reproducir la identidad de un personaje concreto en flujos de text-to-image basados en SD1.5, con la ventaja de una licencia Apache 2.0 y un pipeline de entrenamiento documentado y reproducible (kohya-ss, Kaggle GPU, sin dependencia de servicios externos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre UNet y text encoder de Stable Diffusion 1.5 (difusion latente, transformer convolucional) |
| Parametros totales | no disponible (el LoRA tiene dimension de red 8; el recuento exacto de parametros del adaptador no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; resolucion de entrenamiento 512x512) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; la cuantizacion depende del pipeline anfitrion, p. ej. fp16) |
| Idiomas soportados | no disponible (los prompts se procesan en ingles por el text encoder CLIP de SD1.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean7.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusion latente con UNet y text encoder CLIP. La tecnica es LoRA con rango 8 y alpha 8, aplicada mediante `train_network.py` de kohya-ss. El entrenamiento se realizo a 512 px durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch de 2, precision fp16, gradient checkpointing y atencion sdpa, todo en una GPU de Kaggle y de forma totalmente offline.

El dataset consta de 43 imagenes curadas de Jun Ji-hyun, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean7 person`). El conjunto publico de entrenamiento es `nekodeus/korean-top10-v2`, en la subcarpeta `korean7/`. No se documentan tecnicas de regularizacion adicionales, aumentos de datos ni etapas de refinamiento posteriores.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad visual de Jun Ji-hyun mediante el token `korean7`.
- Condicionamiento por prompt textual en ingles a traves del text encoder de SD1.5.
- Compatible con el ecosistema diffusers (`load_lora_weights`) y con ComfyUI (nodo LoRA loader).
- Aplicable sobre cualquier pipeline que use SD1.5 como base, incluidos img2img e inpainting si el pipeline lo soporta.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues propias: el prompt debe ir en ingles para el text encoder CLIP.
- No dispone de modo thinking, vision, audio ni otras modalidades.

## Casos de uso

- Generacion de retratos de personaje: usar `korean7 Jun Ji-hyun, portrait photo, studio lighting` para obtener imagenes fotorrealistas de la actriz en 512x512, aprovechando el ajuste de identidad del LoRA.
- Ilustracion editorial y fan art: integrar el LoRA en un flujo de ComfyUI para producir variaciones de vestuario y escena manteniendo el rostro coherente entre imagenes.
- Prototipado de personajes para narrativa visual: combinar el LoRA con prompts de escena para generar storyboards o fichas de personaje en proyectos creativos.
- Pruebas de pipelines de difusion: usar el adaptador como caso de prueba reproducible para validar carga de LoRAs en diffusers o ComfyUI, dado su tamano minimo y su licencia permisiva.
- Experimentacion academica con LoRA: servir de referencia para estudiar el efecto del rango, el numero de pasos y el dataset reducido (43 imagenes) en la fidelidad de identidad.
- Generacion de variaciones con img2img o inpainting: aplicar el LoRA sobre una imagen base para retocar o completar zonas manteniendo la identidad del personaje, si el pipeline anfitrion lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: la del pipeline SD1.5 anfitrion, tipicamente entre 4 y 8 GB en fp16 a 512x512; el LoRA anade un incremento marginal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y de sobra.
- Cabe en GPU de consumo: si, en la mayoria de GPU consumer con 6 GB o mas en fp16.
- Opciones de despliegue: diffusers (Python), ComfyUI, Automatic1111/Forge y otros frontends que carguen LoRAs de SD1.5.
- Latencia y throughput estimados: no disponibles; dependen del pipeline anfitrion y del hardware.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Neko-korean7-sd15-v1 | SD1.5 | LoRA de personaje | no disponible (rango 8) | no aplica | Apache 2.0 | Hugging Face |
| LoRAs de personaje de la comunidad SD1.5 | SD1.5 | LoRA de personaje | variable | no aplica | variable (a menudo restrictiva) | Civitai, Hugging Face |
| Modelos fundacionales SDXL | SDXL | difusion latente | no disponible | no aplica | CreativeML OpenRAIL++-M | Hugging Face |

No se dispone de datos de rendimiento comparativo publicados para este adaptador concreto.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 43 imagenes de una unica persona, el LoRA puede reproducir sesgos de iluminacion, encuadre y estilo presentes en el dataset.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes o mezclar identidades cuando el prompt es ambiguo o la escena se aleja de las condiciones de entrenamiento.
- Limitaciones de contexto e idioma: el prompt debe formularse en ingles para el text encoder CLIP; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de la imagen de una persona real puede estar sujeto a derechos de imagen y a la legislacion aplicable; la licencia del adaptador no cubre esos derechos.
- Caveat para produccion: el repositorio tiene 0 descargas y 0 likes, y el tamano reportado es 0,0 GB; conviene verificar la integridad del fichero `korean7.safetensors` antes de integrarlo en un pipeline.
- Resolucion limitada: entrenado a 512 px, por lo que la calidad a resoluciones mayores dependera de tecnicas de upscaling externas.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-korean7-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- kohya-ss train_network.py: https://github.com/kohya-ss/sd-scripts
- diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
