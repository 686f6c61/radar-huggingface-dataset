# hencohen83/talk-face-sd15-litert

## Resumen

Talk face portrait models (LiteRT, CPU) es un paquete de modelos convertidos a formato LiteRT/TFLite pensado para ejecutarse en CPU (ruta XNNPACK) dentro de la aplicación Talk. La pieza principal es un UNet de Stable Diffusion 1.5 obtenido por fusión al 50/50 de Realistic Vision V5.1 y DisneyPixarCartoon768, con LCM-LoRA fusionado para reducir el número de pasos de muestreo e IP-Adapter full-face integrado en las capas de atención para preservar la identidad de la persona. El conjunto se completa con un codificador de imagen OpenCLIP ViT-H/14, el VAE (encoder y decoder en fp16) y un modelo MODNet de matting para generar alfa.

El modelo resuelve una tarea muy concreta: convertir la foto de una persona en un retrato de busto con estética 3D suave y fondo transparente, mediante un pipeline img2img (strength 0.9) desde un lienzo gris tipo "passport canvas", 6 pasos LCM, semilla fija, guía sin clasificador de 1.5 y matting posterior. No es un modelo de propósito general: los embeddings de texto están precalculados para cinco prompts (`man`, `woman`, `man_glasses`, `woman_glasses`, `person`), el ruido de la semilla fija y el schedule LCM se distribuyen como activos en el repositorio, y el repo pesa 2,8 GB.

Su relevancia es de nicho: demuestra cómo empaquetar un pipeline SD 1.5 completo (UNet int8 de rango dinámico, VAE fp16, IP-Adapter y matting) para inferencia on-device en Android sin GPU dedicada. La licencia CreativeML OpenRAIL-M impone restricciones de uso, y el propio autor indica que está hecho para uso no comercial dentro de la app Talk.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | UNet de Stable Diffusion 1.5 (difusión latente, img2img) con LCM-LoRA e IP-Adapter full-face integrados; VAE SD 1.5; codificador de imagen OpenCLIP ViT-H/14; MODNet para matting |
| Parametros totales | no disponible (el repo ocupa 2,8 GB; el UNet se distribuye en int8 de rango dinámico, VAE en fp16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de difusión; entradas de texto fijas de 77 tokens CLIP, embeddings precalculados) |
| Tipos de cuantizacion | UNet y codificador de imagen en int8 de rango dinámico; VAE en fp16; MODNet en float32; embeddings y ruido en float16 crudo |
| Idiomas soportados | no disponible (los prompts de texto son en inglés y están precalculados) |
| Licencia | CreativeML OpenRAIL-M (con restricciones de uso; componentes con Apache-2.0, MIT y OpenRAIL++) |
| Formato de pesos | LiteRT / TFLite (`.tflite`), más activos `.f16` en little-endian row-major y un `manifest.json` con tamaños y sha256 |

## Arquitectura y entrenamiento

El pipeline es de difusión latente sobre SD 1.5. El UNet (`models/unet_dyn_int8.tflite`) es una fusión 50/50 de los pesos de Realistic Vision V5.1 y DisneyPixarCartoon768, con LCM-LoRA fusionado en los pesos y las capas de atención del IP-Adapter full-face integradas. Sus entradas, en orden, son `sample [1,4,64,64]`, `timestep [1]`, `text_embeds [1,77,768]` e `ip_tokens [1,257,768]`; la salida es `noise_pred [1,4,64,64]`. El codificador de imagen (`models/image_encoder_dyn_int8.tflite`) es la torre visual OpenCLIP ViT-H/14 hasta la penúltima capa más la proyección del IP-Adapter full-face, con entrada `pixel_values [1,3,224,224]` y salida `ip_tokens [1,257,768]`.

El VAE se reparte en `vae_encoder.tflite` (imagen `[1,3,512,512]` en [-1,1] a media y desviación `[1,4,64,64]`) y `vae_decoder.tflite` (latentes `[1,4,64,64]` escalados por 0.18215 a imagen `[1,3,512,512]` en [0,1]), ambos en fp16. El matting lo hace `modnet.tflite` en float32, con entrada `[1,3,512,512]` en [-1,1] y salida alfa `[1,1,512,512]`. Todos los modelos exponen entradas y salidas float32 en formato NCHW.

No hay información sobre datos de entrenamiento propio: el autor no entrena desde cero, sino que combina checkpoints publicados (Realistic Vision V5.1, DisneyPixarCartoon768, LCM-LoRA SD 1.5, IP-Adapter full-face, OpenCLIP ViT-H/14 y MODNet). El pipeline usa img2img con strength 0.9, 6 pasos LCM, semilla fija, CFG 1.5 e IP-Adapter a escala 1.0; los pasos y coeficientes del scheduler LCM están en `assets/scheduler.json`, y el ruido de la semilla fija se reparte en siete tensores `[1,4,64,64]` en `assets/noise/*.f16`. El codificador de texto CLIP se usó una sola vez, offline, para generar los embeddings almacenados.

## Capacidades

- Generación de imagen por difusión latente en modo img2img a partir de una foto de la persona (lienzo gris de tipo "passport canvas").
- Retratos de busto con estética 3D suave y fondo transparente mediante matting MODNet.
- Preservación de identidad mediante IP-Adapter full-face a escala 1.0, con tokens de imagen de 257 posiciones.
- Muestreo rápido con LCM-LoRA fusionado: 6 pasos con CFG 1.5 y semilla fija.
- Prompts cerrados en inglés precalculados: `man`, `woman`, `man_glasses`, `woman_glasses`, `person`, con sus embeddings negativos.
- Ejecución on-device en CPU mediante LiteRT/TFLite y XNNPACK, sin GPU dedicada.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto; no hay modo "thinking" ni capacidades de audio o vídeo.
- No hay soporte multilingüe: los embeddings de texto están fijados y no se recalcula CLIP en el dispositivo.

## Casos de uso

- Avatares de perfil en la app Talk: el pipeline convierte la foto del usuario en un retrato 3D con fondo transparente en 6 pasos LCM, lo que permite generar el avatar en el propio dispositivo sin subir la imagen a un servidor.
- Edición de retrato con gafas: los prompts `man_glasses` y `woman_glasses` permiten generar variantes con gafas manteniendo la identidad gracias al IP-Adapter full-face a escala 1.0.
- Composición de stickers y fondos transparentes: la salida alfa de MODNet (`[1,1,512,512]`) se puede usar directamente para superponer el retrato sobre cualquier fondo en la interfaz de la app.
- Prototipado de pipelines de difusión on-device: el repositorio incluye `litert_pipeline.py`, layouts de tensores, constantes y `manifest.json` con sha256, lo que sirve como referencia para portar SD 1.5 a LiteRT en Android.
- Evaluación de cuantización int8 de rango dinámico en UNet y codificador de imagen: permite medir la pérdida de calidad frente a fp16 en un caso de uso acotado (retrato 512x512) antes de aplicar la técnica a otros modelos.
- Demostración de reducción de pasos con LCM-LoRA fusionado: útil para comparar latencia y fidelidad de 6 pasos frente a schedules DDIM más largos en CPU.
- Integración en flujos de generación de retratos por lotes en CPU: al tener semilla fija y embeddings precalculados, la inferencia es determinista y adecuada para pruebas de regresión visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita. El repo pesa 2,8 GB; el UNet y el codificador de imagen están en int8 de rango dinámico, el VAE en fp16 y MODNet en float32. Como orientación, el conjunto de pesos ronda los 2-3 GB, por lo que la inferencia en CPU requiere al menos esa cantidad de memoria más los búferes de activaciones.
- GPU recomendadas: no aplica; el paquete está orientado a la ruta CPU XNNPACK de LiteRT. Existe un conjunto NPU para Snapdragon 8 Elite en `hencohen83/talk-face-sd15-qnn-sm8750`.
- Cabe en GPU de consumo: no disponible (no se distribuyen pesos en formatos pensados para GPU como safetensors o GGUF).
- Opciones de despliegue: LiteRT/TFLite con XNNPACK en Android; el repositorio incluye `litert_pipeline.py` para ejecutar el pipeline paso a paso. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. El pipeline usa 6 pasos LCM a 512x512, lo que reduce el coste frente a schedules de 20-50 pasos, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hencohen83/talk-face-sd15-litert | Pipeline SD 1.5 img2img + IP-Adapter + MODNet en LiteRT (CPU) | no disponible (repo 2,8 GB) | 512x512, 6 pasos LCM, embeddings de 77 tokens fijos | CreativeML OpenRAIL-M | Hugging Face, 0 descargas, 0 likes |
| hencohen83/talk-face-sd15-qnn-sm8750 | Mismo pipeline para NPU Snapdragon 8 Elite | no disponible | no disponible | no disponible | Hugging Face (enlazado desde la model card) |
| SG161222/Realistic_Vision_V5.1_noVAE | Checkpoint SD 1.5 fotorrealista | no disponible | 512x512 (SD 1.5) | CreativeML OpenRAIL-M | Hugging Face |
| Yntec/DisneyPixarCartoon768 | Checkpoint SD 1.5 estilizado | no disponible | 512x512 (SD 1.5) | CreativeML OpenRAIL-M | Hugging Face |

La comparativa directa con otros pipelines on-device de retrato no está disponible en la información proporcionada. Frente a los checkpoints base, este paquete no añade parámetros nuevos: fusiona pesos, integra LCM-LoRA e IP-Adapter y convierte todo a LiteRT para ejecución en CPU.

## Limitaciones y advertencias

- Licencia CreativeML OpenRAIL-M con restricciones de uso: prohíbe, entre otros, usos ilegales, explotación de menores, desinformación, difusión de información personal identificable con ánimo de dañar, difamación, decisiones automatizadas que afecten a derechos legales, discriminación, consejo médico, y usos en procesos judiciales, policiales o de inmigración. Al redistribuir o derivar, hay que propagar las mismas restricciones.
- El autor indica que el paquete está hecho para uso no comercial dentro de la app Talk, lo que restringe su uso comercial aunque la licencia base lo permita con condiciones.
- Prompts cerrados: solo hay embeddings precalculados para cinco textos en inglés; no se puede cambiar el prompt sin recalcular CLIP fuera del dispositivo.
- Semilla fija y schedule fijo: el pipeline es determinista y no ofrece variación aleatoria sin modificar los activos de ruido.
- Sesgos conocidos: no disponibles. Al derivar de checkpoints SD 1.5, hereda los sesgos de sus datos de entrenamiento, no documentados en esta ficha.
- Riesgo de alucinación visual: no disponible; al ser img2img con strength 0.9, la salida puede divergir de la foto original y alterar rasgos de identidad.
- Limitación de resolución: 512x512 tanto en el VAE como en MODNet y el codificador de imagen (224x224 para IP-Adapter).
- Sin información sobre idiomas ni sobre evaluación cuantitativa de calidad; no hay benchmarks publicados.
- El repositorio tiene 0 descargas y 0 likes, y no se ha publicado pipeline en Hugging Face; el soporte y el mantenimiento no están garantizados.
- Los archivos `.f16` son float16 crudo little-endian row-major, lo que exige gestionar manualmente la conversión a float32 en la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hencohen83/talk-face-sd15-litert
- Conjunto NPU para Snapdragon 8 Elite: https://huggingface.co/hencohen83/talk-face-sd15-qnn-sm8750
- Realistic Vision V5.1: https://huggingface.co/SG161222/Realistic_Vision_V5.1_noVAE
- DisneyPixarCartoon768: https://huggingface.co/Yntec/DisneyPixarCartoon768
- LCM-LoRA SD 1.5: https://huggingface.co/latent-consistency/lcm-lora-sdv1-5
- IP-Adapter: https://huggingface.co/h94/IP-Adapter
- OpenCLIP ViT-H/14: https://huggingface.co/laion/CLIP-ViT-H-14-laion2B-s32B-b79K
- MODNet: https://github.com/ZHKKKe/MODNet
- Licencia CreativeML OpenRAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
