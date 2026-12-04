# LlamaPal/Stable-Diffusion-1.5-MNN

## Resumen

Stable-Diffusion-1.5-MNN es un espejo (mirror) del modelo de difusion Stable Diffusion 1.5 empaquetado en formato MNN para su ejecucion en dispositivo (on-device) en Android. Lo publica el usuario LlamaPal como parte de su proyecto LlamaPal Studio, y deriva del repositorio original taobao-mnn/stable-diffusion-v1-5-mnn-opencl (commit 0dc4a5dbcee5), con un tokenizer.mtok de MNN 3.6.2 y un vae_encoder.mnn cuantizado a INT8 convertido desde onnx-community/stable-diffusion-v1-5-ONNX.

El modelo resuelve el problema de ejecutar generacion texto-a-imagen de forma totalmente offline en telefonos Android, sin depender de servicios en la nube ni de GPUs de escritorio. Al estar basado en Stable Diffusion 1.5, emplea una arquitectura de difusion latente (UNet + VAE + text encoder CLIP) con aproximadamente 860 millones de parametros en el UNet, un contexto de texto de 77 tokens y resolucion nativa de 512x512 pixeles.

Es relevante para desarrolladores que quieran integrar generacion de imagenes o restilizado fotografico dentro de aplicaciones moviles con el runtime MNN, que ofrece aceleracion via OpenCL y CPU. El repositorio ocupa 2,1 GB y se distribuye bajo licencia Apache-2.0 segun la model card, aunque el modelo original arrastra tambien la CreativeML Open RAIL-M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion latente (UNet + VAE + text encoder CLIP), empaquetada en MNN |
| Parametros totales | no disponible (SD 1.5 ronda los 860 M en el UNet; el total no se detalla en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 77 tokens de texto (limite del text encoder CLIP de SD 1.5) |
| Tipos de cuantizacion | INT8 para vae_encoder.mnn; el resto de componentes segun el mirror original (no detallado) |
| Idiomas soportados | no disponible (prompts en ingles por herencia de CLIP) |
| Licencia | apache-2.0 (model card); el modelo original es Apache-2.0 / CreativeML Open RAIL-M |
| Formato de pesos | .mnn (runtime MNN), tokenizer.mtok |
| Tamano del repositorio | 2,1 GB |
| Resolucion de salida | 512x512 (nativa de SD 1.5) |
| Plataforma objetivo | Android (OpenCL / CPU) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de inferencia de Stable Diffusion 1.5, un modelo de difusion latente compuesto por un autoencoder variational (VAE) que comprime imagenes a un espacio latente de 4 canales y 64x64, una UNet que aplica el proceso de denoising condicionado por texto, y un text encoder CLIP ViT-L/14 que proyecta los prompts a embeddings de 77 tokens. En este repositorio los componentes se han convertido al formato MNN del runtime de Alibaba para permitir inferencia en Android, con el encoder del VAE cuantizado a INT8 y un tokenizer propio (tokenizer.mtok) generado con MNN 3.6.2.

No se detalla en la informacion proporcionada el proceso de entrenamiento original (numero de tokens, composicion del dataset, uso de RLHF o fine-tuning). El modelo base SD 1.5 fue entrenado por RunwayML y Stability AI sobre el dataset LAION, pero esos datos no se reproducen en esta ficha porque no aparecen en la model card consultada. La innovacion tecnica destacable aqui no es el entrenamiento sino el empaquetado: conversion a MNN, cuantizacion INT8 del VAE y soporte de OpenCL para acelerar la inferencia en GPUs moviles.

## Capacidades

- Generacion de imagenes texto-a-imagen a partir de prompts en lenguaje natural, con resolucion nativa de 512x512.
- Restilizado fotografico (photo restyle): transformacion de imagenes existentes mediante el pipeline de image-to-image.
- Ejecucion totalmente offline en dispositivo, sin llamadas a API externas.
- Aceleracion por OpenCL en GPUs moviles compatibles, con fallback a CPU.
- Integracion con el runtime MNN 3.6.2 y su tokenizer propio.
- No se documenta soporte de tool calling, agentes, vision multimodal de entrada, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada por el text encoder CLIP: los prompts efectivos son en ingles.

## Casos de uso

- Generacion de avatares en apps de mensajeria: el modelo puede producir imagenes de 512x512 a partir de un prompt del usuario directamente en el telefono, sin subir datos a la nube, lo que reduce latencia y mejora la privacidad.
- Restilizado de fotos en apps de edicion: usando el pipeline image-to-image con el VAE encoder INT8, se puede aplicar un estilo artistico a una foto tomada con la camara del dispositivo de forma local.
- Prototipado rapido de assets para juegos moviles: desarrolladores indie pueden generar iconos, texturas o bocetos en el propio dispositivo durante sesiones de ideacion.
- Demos educativas de IA generativa: al ser offline y de tamano contenido, permite ensenar difusion latente en talleres sin infraestructura de servidores.
- Funcionalidad premium en apps sin conectividad: aplicaciones de notas o diarios pueden ofrecer ilustraciones generadas en modo avion.
- Filtros creativos en redes sociales: generacion de fondos o variaciones de imagen en tiempo de captura, aprovechando la aceleracion OpenCL del telefono.
- Integracion en el ecosistema LlamaPal Studio: como modulo de generacion visual dentro de un asistente local en Android.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: telefonos Android con runtime MNN 3.6.2 o superior.
- VRAM/RAM estimada: el repositorio pesa 2,1 GB; la inferencia en dispositivo requiere previsiblemente entre 2 y 4 GB de RAM libre segun la cuantizacion efectiva de cada componente (no confirmado en la model card).
- GPU recomendadas: GPUs moviles Adreno y Mali con soporte OpenCL; el mirror original esta orientado a OpenCL.
- No esta pensado para GPUs de escritorio (A100, H100, RTX 4090); para esos entornos conviene usar el SD 1.5 original en formato safetensors o ONNX.
- Opciones de despliegue: runtime MNN (Android), con posible uso del conversor MNN para otros backends; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (son runtimes para LLMs, no para difusion).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Resolucion | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|---|
| Stable-Diffusion-1.5-MNN (este) | ~860 M UNet | 77 tokens | 512x512 | .mnn | Apache-2.0 / Open RAIL-M | On-device Android |
| Stable Diffusion 1.5 (original) | ~860 M UNet | 77 tokens | 512x512 | safetensors | CreativeML Open RAIL-M | Servidor / GPU |
| taobao-mnn/stable-diffusion-v1-5-mnn-opencl | ~860 M UNet | 77 tokens | 512x512 | .mnn | Apache-2.0 / Open RAIL-M | On-device Android (origen del mirror) |
| onnx-community/stable-diffusion-v1-5-ONNX | ~860 M UNet | 77 tokens | 512x512 | ONNX | CreativeML Open RAIL-M | Portabilidad ONNX |

La diferencia principal frente a las alternativas es el empaquetado especifico para MNN con tokenizer propio y VAE INT8, orientado a despliegue movil; en calidad de generacion es equivalente a SD 1.5, ya que no se ha reentrenado el modelo.

## Limitaciones y advertencias

- Es un mirror, no un modelo nuevo: la calidad de imagen es la de SD 1.5, inferior a modelos mas recientes como SDXL o Flux.
- Riesgo de sesgos y estereotipos heredados del dataset de entrenamiento original de SD 1.5.
- Posibilidad de generar contenido inapropiado o alucinaciones visuales (anatomia incorrecta, texto ilegible en la imagen).
- Prompts efectivos solo en ingles por las limitaciones del text encoder CLIP.
- Resolucion fija de 512x512 y contexto de texto de 77 tokens; no admite prompts largos.
- La licencia declarada es Apache-2.0, pero el modelo original tambien esta sujeto a CreativeML Open RAIL-M, que impone restricciones de uso (prohibicion de usos daninos y obligacion de compartir las restricciones en redistribuciones). Conviene revisar ambas antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad sobre su correcto funcionamiento.
- No se documentan pruebas de latencia ni de estabilidad en dispositivos concretos.
- El VAE encoder esta cuantizado a INT8, lo que puede degradar ligeramente la fidelidad en tareas de image-to-image.

## Enlaces

- Hugging Face: https://huggingface.co/LlamaPal/Stable-Diffusion-1.5-MNN
- Repositorio original (taobao-mnn): https://huggingface.co/taobao-mnn/stable-diffusion-v1-5-mnn-opencl/tree/0dc4a5dbcee59a83bbc9694d13b10b4a7de4adc2
- Fuente ONNX del VAE encoder: https://huggingface.co/onnx-community/stable-diffusion-v1-5-ONNX
- Runtime MNN: https://github.com/alibaba/MNN
