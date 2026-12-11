# Nekodeus/neko-korean5-sd15-v1

## Resumen

neko-korean5-sd15-v1 es un LoRA de personaje entrenado sobre Stable Diffusion 1.5 que reproduce el rostro del actor surcoreano Song Joong-ki. Lo desarrolla el usuario Nekodeus como parte de un conjunto denominado Korean Top-10, una coleccion de adaptadores de personajes surcoreanos. El modelo resuelve un problema muy concreto: generar retratos consistentes de una identidad facial especifica sin necesidad de reentrenar el modelo base completo, mediante un adaptador de bajo rango que se carga sobre el checkpoint original.

Tecnicamente es un LoRA de dimension de red 8 y alpha 8, entrenado a 512 px durante 1500 pasos con el script `train_network.py` de kohya-ss sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`. El repositorio pesa 0.0 GB segun los metadatos de Hugging Face y no registra descargas ni likes en el momento de la consulta, lo que lo situa como un artefacto experimental de publicacion reciente.

Su relevancia es limitada fuera del nicho de generacion de personajes: se apoya en un modelo base de 2022 (SD 1.5) y no incorpora ninguna innovacion arquitectonica. Resulta util como ejemplo de flujo de entrenamiento LoRA ligero y como recurso para quien necesite generar imagenes de este actor concreto bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | no disponible (el LoRA usa dimension de red 8; el modelo base SD 1.5 tiene aproximadamente 860 M en el UNet) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image; el prompt se trunca a 77 tokens en el text encoder CLIP de SD 1.5) |
| Tipos de cuantizacion | no disponible (el LoRA se distribuye en safetensors fp16; el modelo base admite fp16, fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | no disponible (los prompts funcionan mejor en ingles, como en SD 1.5) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`korean5.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA clasico aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con un UNet convolutional y un text encoder CLIP. El LoRA inyecta matrices de bajo rango en las capas del UNet con dimension 8 y alpha 8, de modo que el numero de parametros entrenables es una fraccion minima del modelo base. La atencion usa sdpa (scaled dot-product attention) y el entrenamiento se realizo en fp16 con gradient checkpointing.

El dataset consta de 30 imagenes curadas de Song Joong-ki, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of korean5 person`). El entrenamiento se ejecuto en una GPU de Kaggle, de forma completamente offline y sin tokens, durante 1500 pasos a 512 px, con learning rate 1e-4, optimizador AdamW de 8 bits y batch de 2. No se menciona uso de RLHF, DPO ni tecnicas de preferencia; es un entrenamiento supervisado de difusion estandar. El dataset publico asociado es `nekodeus/korean-top10-v2`, en la subcarpeta `korean5/`.

## Capacidades

- Generacion text-to-image de retratos y escenas con la identidad facial de Song Joong-ki mediante el token disparador `korean5`.
- Control de estilo y composicion a traves del prompt de texto, heredado de las capacidades de SD 1.5.
- Compatible con el ecosistema diffusers mediante `load_lora_weights` y con ComfyUI mediante nodo LoRA loader.
- Permite ajustar el peso del adaptador (scale) para mezclar la identidad con el estilo del checkpoint base.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente generativo de imagen.
- No dispone de modo thinking, vision de entrada, audio ni capacidades multimodales mas alla de texto a imagen.
- Capacidad multilingue de prompts no documentada; se recomienda usar ingles como en el modelo base.

## Casos de uso

- Generacion de retratos de personaje consistentes: usar el token `korean5` junto con descripciones de iluminacion y encuadre para obtener variaciones del mismo rostro en distintas poses, util para prototipado de arte conceptual.
- Creacion de storyboards y ficcion visual: generar escenas con el personaje en multiples contextos manteniendo la identidad facial, adecuado para equipos que necesiten previsualizar narrativas sin coste de produccion.
- Pruebas de pipelines LoRA: sirve como caso de referencia para validar flujos de entrenamiento con kohya-ss, verificacion facial con OpenCV y carga en diffusers o ComfyUI.
- Integracion en herramientas de diseno: cargar el adaptador en ComfyUI dentro de un grafo de generacion para producir variaciones controladas por seed y prompt en un estudio de diseno.
- Investigacion sobre sesgos en modelos de difusion: permite estudiar como SD 1.5 representa rostros de celebridades asiaticas y que sesgos emergen al entrenar con 30 imagenes.
- Educacion y demostraciones: ejemplo didactico de como un LoRA de bajo rango con 1500 pasos puede capturar una identidad concreta, util en talleres de generacion de imagen.
- Prototipado de merchandising o contenido editorial: generar bocetos de ilustraciones con el personaje antes de encargar arte final a un ilustrador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA anade un coste despreciable al modelo base; SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM para generar a 512x512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. El entrenamiento original se realizo en una GPU de Kaggle (T4 o P100, no especificado).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: diffusers (Python), ComfyUI, Automatic1111 WebUI, Forge, InvokeAI. El LoRA en safetensors es compatible con todas ellas.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; dependen del modelo base y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-korean5-sd15-v1 | LoRA de personaje | SD 1.5 | dim 8 | no aplica | Apache 2.0 | Hugging Face |
| Otros LoRA de Korean Top-10 (Nekodeus) | LoRA de personaje | SD 1.5 | dim 8 (probable) | no aplica | Apache 2.0 (probable) | Hugging Face |
| LoRA de celebridades de la comunidad SD 1.5 | LoRA de personaje | SD 1.5 | variable | no aplica | variable | Civitai / Hugging Face |
| SDXL + LoRA de personaje | LoRA de personaje | SDXL | variable | no aplica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos adaptadores en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado con solo 30 imagenes y 1500 pasos: la generalizacion de la identidad fuera de los encuadres y condiciones de luz del dataset puede ser fragil.
- Riesgo de sobreajuste al caption uniforme (`a photo of korean5 person`), lo que puede reducir la capacidad de responder a prompts complejos.
- Al ser un LoRA de celebridad, existe riesgo de sesgo en la representacion del rostro y de generar imagenes no autorizadas del actor; el uso comercial debe evaluarse legalmente ademas de la licencia Apache 2.0.
- Licencia Apache 2.0 declarada por el autor, pero el modelo base SD 1.5 tiene su propia licencia (CreativeML Open RAIL-M) que impone restricciones de uso adicionales; conviene revisarlas.
- No hay garantia de calidad ni evaluacion publicada; cero descargas y cero likes en el momento de la consulta implican ausencia de validacion por la comunidad.
- Los prompts en idiomas distintos del ingles pueden degradar el resultado, ya que el text encoder CLIP de SD 1.5 esta entrenado principalmente en ingles.
- Riesgo de alucinacion visual: el modelo puede generar rasgos faciales inconsistentes en poses extremas o con pesos de LoRA bajos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nekodeus/neko-korean5-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/korean-top10-v2
- Repositorio de kohya-ss (herramienta de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Diffusers (libreria de inferencia): https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
