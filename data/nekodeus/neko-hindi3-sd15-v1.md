# Nekodeus/neko-hindi3-sd15-v1

## Resumen

`neko-hindi3-sd15-v1` es un LoRA de personaje (character LoRA) para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus, que permite generar imagenes fotorrealistas del actor indio Aamir Khan mediante el token activador `hindi3`. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango (rank 8) que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para transferir la identidad facial del actor al proceso de generacion texto-a-imagen.

El adaptador se entrena con 38 imagenes curadas y verificadas facialmente con OpenCV, a 512 px de resolucion y durante 1500 pasos, empleando kohya-ss `train_network.py` sobre una GPU de Kaggle en modo offline. Forma parte de un conjunto mayor denominado "Hindi Top-10", cuyo dataset publico es `nekodeus/hindi-top10-v2` (subcarpeta `hindi3/`).

Su relevancia es acotada pero practica: demuestra un flujo reproducible y de bajo coste para crear LoRAs de identidad con muy pocos datos (38 imagenes) y sin servicios de pago, util para quienes necesitan generar retratos consistentes de una persona concreta dentro de pipelines de difusion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar subidos o que el repo solo contiene la model card y las muestras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5 (UNet + text encoder congelados) |
| Parametros totales | No disponible (adaptador de rango 8; el checkpoint base SD 1.5 tiene ~860 M en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusion texto-a-imagen) |
| Tipos de cuantizacion | No disponible (pesos del LoRA en fp16; el base admite fp16/fp32) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi3.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 con alpha 8, entrenado sobre el UNet de Stable Diffusion 1.5 con el script `train_network.py` de kohya-ss. El entrenamiento se realizo a resolucion 512x512, durante 1500 pasos, con learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precision fp16, gradient checkpointing y atencion sdpa, todo sobre una GPU de Kaggle en modo offline y sin tokens de acceso.

El dataset consta de 38 imagenes de Aamir Khan verificadas con OpenCV para asegurar la deteccion facial y etiquetadas con un caption uniforme (`a photo of hindi3 person`). Este enfoque de caption corto y repetitivo concentra el aprendizaje en la identidad facial y delega el resto de la variabilidad (iluminacion, pose, estilo) al checkpoint base. No se menciona el uso de RLHF, DPO ni tecnicas de refinamiento por preferencias, algo esperable en un adaptador de difusion.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos del actor Aamir Khan mediante el token activador `hindi3`.
- Transferencia de identidad facial sobre el checkpoint base SD 1.5, manteniendo el estilo fotorrealista cuando se pide en el prompt ("portrait photo, studio lighting").
- Integracion con la libreria `diffusers` mediante `load_lora_weights` y con ComfyUI colocando el archivo en `models/loras/`.
- Composicion con otros LoRAs y con el ecosistema SD 1.5 (ControlNet, IP-Adapter, etc.), aunque no se documenta explicitamente.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de pensamiento, vision de entrada, audio ni otras modalidades distintas de la generacion de imagen.

## Casos de uso

- Generacion de retratos de personaje para proyectos creativos: el LoRA permite producir imagenes consistentes de Aamir Khan a 512x512 con el token `hindi3`, util para ilustraciones, storyboards o fan art controlado.
- Creacion de avatares y personajes para juegos o narrativa interactiva: al fijar la identidad facial, se pueden generar variaciones de pose, vestuario e iluminacion manteniendo el mismo rostro entre escenas.
- Prototipado rapido de conceptos visuales en pipelines de diseno: con `diffusers` se integra en scripts Python que generan lotes de imagenes para revision humana antes de pasar a produccion.
- Experimentacion academica sobre LoRA con datos escasos: el caso de 38 imagenes y 1500 pasos sirve como referencia reproducible para estudiar el sobreajuste y la fidelidad de identidad en adaptadores de bajo rango.
- Flujos de trabajo en ComfyUI: al ser un safetensors estandar, se puede encadenar con nodos de upscaling, ControlNet o inpainting para refinar retratos generados.
- Demostraciones de entrenamiento offline y sin coste: el flujo completo (Kaggle, kohya-ss, OpenCV para verificacion facial) es replicable para quienes quieren entrenar LoRAs de personaje sin infraestructura de pago.
- Generacion de material de referencia para doblaje o casting virtual: util para visualizar variaciones de un personaje antes de decidir una produccion, siempre con las cautelas legales sobre imagen de personas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un LoRA de personaje, las metricas habituales (MMLU, HumanEval, GSM8K) no aplican; no se reportan medidas cuantitativas de fidelidad facial, CLIP score ni FID.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en si ocupa unos pocos MB, pero requiere cargar el checkpoint base SD 1.5. En fp16, la inferencia a 512x512 consume aproximadamente 4-6 GB de VRAM; en fp32, alrededor de 8-10 GB.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM, como RTX 3060, RTX 4060, RTX 4070 o superiores; en entornos de servidor, A100, H100 o L4 son validas pero sobredimensionadas para SD 1.5.
- Cabe en GPU de consumo: si, en tarjetas consumer con 6 GB o mas (RTX 2060 6GB, RTX 3060 12GB, RTX 4090, etc.).
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline + `load_lora_weights`), ComfyUI, Automatic1111/Forge, y en general cualquier frontend compatible con LoRAs de SD 1.5 en formato safetensors.
- Latencia y throughput estimados: no disponible en la informacion proporcionada; dependera de la GPU y del sampler empleado.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-hindi3-sd15-v1 | LoRA de personaje | SD 1.5 | Rango 8 (no disponible el total) | No aplica | Apache 2.0 | Hugging Face (0 descargas) |
| Otros LoRAs de personaje SD 1.5 (p. ej. en Civitai) | LoRA de personaje | SD 1.5 | Rango variable (4-128) | No aplica | Variable segun autor | Civitai / HF |
| LoRAs de personaje SDXL | LoRA de personaje | SDXL | Rango variable | No aplica | Variable | Civitai / HF |

No se dispone de datos comparativos de rendimiento cuantitativo entre estos modelos en la informacion proporcionada. La diferencia principal frente a alternativas es el tamano del dataset (38 imagenes) y el caracter offline del entrenamiento, que lo hace reproducible pero potencialmente menos robusto que LoRAs entrenados con cientos de imagenes.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 38 imagenes de una unica persona, el LoRA puede reproducir sesgos de edad, iluminacion y encuadre presentes en el dataset; no se documenta analisis de sesgo.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar rasgos faciales inexactos o mezclar identidades cuando el prompt es ambiguo o cuando se combina con otros LoRAs.
- Limitaciones de contexto o idioma: los prompts de ejemplo estan en ingles; no se documenta soporte para prompts en hindi u otros idiomas. La resolucion nativa es 512x512, por lo que detalles finos pueden degradarse.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso de la imagen de una persona real (Aamir Khan) puede estar sujeto a derechos de imagen y a legislacion sobre deepfakes; la licencia no cubre esos aspectos.
- Caveat para produccion: el repositorio reporta 0.0 GB de tamano y 0 descargas, lo que sugiere que los pesos pueden no estar disponibles o que el repo solo contiene documentacion y muestras; conviene verificar la presencia de `hindi3.safetensors` antes de integrarlo.
- El caption uniforme (`a photo of hindi3 person`) limita la capacidad de control fino sobre atributos como vestuario o expresion, que dependen casi por completo del checkpoint base y del prompt.
- No se documenta el uso de tecnicas de regularizacion (prior preservation, dreambooth) que mitiguen el sobreajuste con datasets tan pequenos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-hindi3-sd15-v1
- Checkpoint base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/hindi-top10-v2
- Libreria diffusers: https://github.com/huggingface/diffusers
- kohya-ss sd-scripts: https://github.com/kohya-ss/sd-scripts
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
