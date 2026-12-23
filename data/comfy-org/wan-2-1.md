# Comfy-Org/Wan-2.1

## Resumen

Comfy-Org/Wan-2.1 es un repositorio de empaquetado de pesos en formato single-file para ComfyUI de la familia de modelos de generacion de video Wan 2.1, desarrollada originalmente por Wan-AI (Alibaba). No se trata de un modelo de lenguaje, sino de una coleccion de checkpoints de difusion para tareas de texto-a-video, imagen-a-video, control de camara, inpainting de video, first-last-frame-to-video y edicion de video (VACE), junto con sus codificadores de texto (umt5-xxl), VAE, LoRAs y parches de modelo.

El repositorio agrupa variantes de 1.3B y 14B parametros en resoluciones de 480p y 720p, con pesos en fp16, bf16, fp8 e4m3fn e int8, lo que permite elegir entre calidad maxima y requisitos de VRAM reducidos. Su relevancia radica en que simplifica el despliegue de toda la familia Wan 2.1 en ComfyUI con rutas de carpetas y workflows listos para usar, evitando al usuario tener que descargar y renombrar decenas de ficheros de repositorios dispersos.

Con licencia Apache 2.0 y un tamano de repositorio de 549,4 GB, esta pensado para creadores y desarrolladores que necesitan un unico punto de descarga para flujos de generacion y edicion de video en local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de difusion para video (checkpoints single-file para ComfyUI); arquitectura interna del difusor no disponible en la informacion proporcionada |
| Parametros totales | Variantes de 1.3B y 14B segun el checkpoint |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | fp16, bf16, fp8 e4m3fn, fp8 scaled, int8 (convrot para el text encoder) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (single-file) |

## Arquitectura y entrenamiento

La ficha corresponde a un repositorio de redistribucion de pesos, no a un modelo entrenado por Comfy-Org. Los checkpoints incluidos corresponden a la familia Wan 2.1 de Wan-AI y a variantes de terceros (alibaba-pai/Wan2.1-Fun, MAGREF-Video/MAGREF, htdong/Wan-Alpha, MeiGen-AI/InfiniteTalk). Las variantes cubren texto-a-video (T2V), imagen-a-video (I2V en 480p y 720p), first-last-frame-to-video (FLF2V 720p), control de camara y control (Fun V1.1), inpainting de video (InP) y edicion/control de video (VACE).

El pipeline tipico combina un text encoder umt5-xxl (disponible en fp16, fp8 e4m3fn scaled e int8 convrot), un VAE (wan_2.1_vae, ademas de variantes con canal alfa y RGB para Wan-Alpha) y un modelo de vision CLIP (clip_vision_h). Tambien se incluyen un LoRA RGBA para Wan-Alpha y parches de modelo single y multi para InfiniteTalk. No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset ni tecnicas de ajuste como RLHF o DPO, ya que se trata de un modelo de difusion.

## Capacidades

- Generacion de video a partir de texto (T2V) en variantes de 1.3B y 14B.
- Generacion de video a partir de una imagen (I2V) en 480p y 720p.
- Generacion de video entre primer y ultimo fotograma (FLF2V, 14B 720p).
- Control de camara y control condicional (Wan2.1-Fun V1.1 en 1.3B y 14B).
- Inpainting de video (variante InP).
- Edicion y control de video (VACE en 1.3B y 14B), incluyendo control video-a-video e inpainting.
- Salida con canal alfa mediante Wan-Alpha (LoRA RGBA y VAE con canal alfa).
- Animacion de retratos o talking head mediante los parches InfiniteTalk.
- Integracion directa con ComfyUI mediante workflows oficiales.

## Casos de uso

- Generacion de clips publicitarios a partir de prompts de texto: usar wan2.1_t2v_14B en fp8 para producir clips 720p con calidad maxima cuando hay VRAM suficiente, o la variante 1.3B en bf16 para prototipado rapido en GPUs consumer.
- Animacion de imagenes fijas para redes sociales: con wan2.1_i2v_720p_14B se convierte una fotografia en un clip de varios segundos manteniendo la identidad visual de la imagen de entrada.
- Interpolacion entre dos fotogramas clave: la variante FLF2V 720p permite generar la transicion entre una imagen inicial y una final, util en montaje y storyboards.
- Edicion de video existente: los modelos VACE permiten sustituir objetos o regiones concretas (inpainting de video) y aplicar control de movimiento video-a-video sin regenerar todo el metraje.
- Control de movimiento de camara en planos generados: las variantes Fun V1.1 Control-Camera permiten especificar trayectorias de camara, adecuadas para previsualizacion de planos cinematograficos.
- Creacion de contenido con transparencia: Wan-Alpha, con su LoRA RGBA y VAE de canal alfa, sirve para generar elementos de video con fondo transparente para composicion posterior.
- Animacion de retratos para avatares: los parches InfiniteTalk permiten animar caras a partir de una imagen y una pista de audio en flujos de talking head.
- Prototipado en estaciones de trabajo modestas: los checkpoints 1.3B en bf16 o fp16 permiten iterar rapidamente antes de lanzar la generacion final con los modelos 14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa por tamano de pesos, los checkpoints 14B en fp16 ocupan aproximadamente 28 GB, en fp8 alrededor de 14 GB y en bf16 unos 28 GB; los 1.3B en bf16 ocupan aproximadamente 2,6 GB. A estas cifras hay que sumar el text encoder umt5-xxl (varios GB segun cuantizacion) y el VAE.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano de pesos, los modelos 14B en fp16 requieren GPUs de datacenter tipo A100/H100 de 80 GB o configuraciones multi-GPU; en fp8 pueden caber en GPUs de 24 GB como la RTX 4090 con margen ajustado.
- Cabe en GPU consumer: las variantes 1.3B si caben en GPUs consumer de 8-12 GB; las 14B en fp8 pueden ejecutarse en RTX 4090 de 24 GB con optimizaciones.
- Opciones de despliegue: ComfyUI (destino principal del repositorio, con workflows oficiales); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion de video.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Comfy-Org/Wan-2.1 | 1.3B y 14B (varias variantes) | No aplica (video) | No disponible | Apache 2.0 | Hugging Face, empaquetado para ComfyUI |
| Wan-AI/Wan2.1-T2V-14B | 14B | No aplica (video) | No disponible | Apache 2.0 | Hugging Face, repositorio original |
| Wan-AI/Wan2.1-T2V-1.3B | 1.3B | No aplica (video) | No disponible | Apache 2.0 | Hugging Face, repositorio original |
| alibaba-pai/Wan2.1-Fun-V1.1-14B-Control | 14B | No aplica (video) | No disponible | No disponible | Hugging Face |

La diferencia principal frente a los repositorios originales es que Comfy-Org/Wan-2.1 reempaqueta todos los checkpoints en ficheros single-file con nombres y estructura de carpetas esperados por ComfyUI, e incluye text encoder, VAE, LoRAs y parches en un unico lugar.

## Limitaciones y advertencias

- Este repositorio no es un modelo original: es un reempaquetado de pesos de terceros; los meritos tecnicos y posibles sesgos corresponden a los modelos base de Wan-AI, alibaba-pai, MAGREF-Video, htdong y MeiGen-AI.
- No se dispone de informacion sobre sesgos, tasas de alucinacion visual ni limitaciones de idioma en la informacion proporcionada.
- El tamano del repositorio (549,4 GB) implica requisitos de almacenamiento considerables; conviene descargar solo los checkpoints necesarios.
- La licencia Apache 2.0 figura en la model card, pero las licencias de los modelos base de terceros incluidos deberian verificarse individualmente antes de uso comercial.
- Los modelos de difusion de video pueden generar contenido visual no fiel al prompt; no hay datos publicados en esta ficha sobre calidad o fidelidad.
- El uso de checkpoints 14B en fp16 exige hardware de gama alta; en GPUs consumer solo son viables las variantes cuantizadas o los modelos 1.3B.
- No se proporcionan datos de benchmarks ni comparativas de rendimiento en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Comfy-Org/Wan-2.1
- Wan-AI/Wan2.1-FLF2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-FLF2V-14B-720P
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control-Camera
- alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-14B-Control-Camera
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-Control
- alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP
- Wan-AI/Wan2.1-I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Wan-AI/Wan2.1-I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- MAGREF-Video/MAGREF: https://huggingface.co/MAGREF-Video/MAGREF
- Wan-AI/Wan2.1-T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan-AI/Wan2.1-T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Wan-AI/Wan2.1-VACE-1.3B: https://huggingface.co/Wan-AI/Wan2.1-VACE-1.3B
- Wan-AI/Wan2.1-VACE-14B: https://huggingface.co/Wan-AI/Wan2.1-VACE-14B
- htdong/Wan-Alpha: https://huggingface.co/htdong/Wan-Alpha
- MeiGen-AI/InfiniteTalk: https://huggingface.co/MeiGen-AI/InfiniteTalk
- ComfyUI (GitHub): https://github.com/Comfy-Org/ComfyUI
- Workflows oficiales de ComfyUI: https://github.com/Comfy-Org/workflow_templates
