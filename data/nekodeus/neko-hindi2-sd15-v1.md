# Nekodeus/neko-hindi2-sd15-v1

## Resumen

`Nekodeus/neko-hindi2-sd15-v1` es un adaptador LoRA de tipo personaje (character LoRA) para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. Su funcion es incorporar el rostro de la celebridad india Salman Khan al modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` mediante el token disparador `hindi2`. No es un modelo de lenguaje ni un modelo de difusion completo: es un conjunto de pesos de bajo rango que se carga sobre el checkpoint base de SD 1.5.

El adaptador se entrena a 512 px durante 1500 pasos con dimension y alpha de red de 8, tasa de aprendizaje 1e-4, batch 2 y optimizador AdamW de 8 bits, usando `kohya-ss/train_network.py` en una GPU de Kaggle en modo offline. El conjunto de datos son 51 imagenes curadas de Salman Khan verificadas facialmente con OpenCV y etiquetadas con una plantilla uniforme (`a photo of hindi2 person`), parte del conjunto Hindi Top-10 publicado como `nekodeus/hindi-top10-v2`.

Su relevancia es acotada: se trata de un adaptador pequeno y de publicacion muy reciente (diciembre de 2026), con cero descargas y cero likes en el momento de la consulta, orientado a generar retratos fotorrealistas de una identidad concreta dentro de flujos de Stable Diffusion 1.5, ComfyUI o diffusers. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | No disponible (adaptador LoRA con dim/alpha 8; el modelo base SD 1.5 tiene ~860 M en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusion texto-a-imagen; sin ventana de contexto) |
| Tipos de cuantizacion | No disponible (pesos del LoRA en fp16; el base admite fp16/fp32) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi2.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de tipo personaje aplicado sobre Stable Diffusion 1.5, un modelo de difusion latente con UNet, VAE y codificador de texto CLIP. La red LoRA tiene dimension y alpha de 8, lo que implica un rango muy bajo y un adaptador de tamano reducido. El entrenamiento se realizo a resolucion 512, durante 1500 pasos, con tasa de aprendizaje 1e-4, batch de 2, optimizador AdamW de 8 bits, precision fp16, gradient checkpointing y atencion sdpa, usando la herramienta `kohya-ss/train_network.py` en una GPU de Kaggle en modo offline sin tokens.

El conjunto de datos consta de 51 imagenes de Salman Khan verificadas con OpenCV y etiquetadas con la plantilla uniforme `a photo of hindi2 person`. El token disparador es `hindi2`. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni procesos de RLHF/DPO, que no aplican a este tipo de modelo. La model card incluye imagenes de muestra del conjunto de entrenamiento en la carpeta `samples/` del repositorio.

## Capacidades

- Generacion de imagenes texto-a-imagen de retratos y escenas con la identidad de Salman Khan al incluir el token `hindi2` en el prompt.
- Integracion con el pipeline `StableDiffusionPipeline` de diffusers mediante `load_lora_weights`.
- Integracion con ComfyUI colocando `hindi2.safetensors` en `models/loras/` y anadiendo un nodo LoRA loader.
- Estilo fotorrealista de retrato, segun los ejemplos de la model card (`portrait photo, studio lighting`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues documentadas.
- No dispone de modo de pensamiento, vision, audio ni otras capacidades especiales.

## Casos de uso

- Retratos de personaje en proyectos creativos: generar imagenes de Salman Khan en distintos escenarios y estilos combinando el token `hindi2` con prompts descriptivos, aprovechando que el LoRA se aplica sobre SD 1.5 a 512 px.
- Prototipado rapido en ComfyUI: cargar el LoRA en un flujo de trabajo existente de SD 1.5 para iterar variaciones de retrato sin reentrenar el modelo base.
- Generacion de material para fan art y contenido editorial no comercial: usar el adaptador como capa de identidad sobre el checkpoint base en pipelines de diffusers.
- Experimentacion academica sobre LoRA de personajes: el repositorio documenta hiperparametros completos (dim/alpha 8, 1500 pasos, lr 1e-4) y publica el dataset `nekodeus/hindi-top10-v2`, lo que permite reproducir o comparar el entrenamiento.
- Pruebas de integracion de adaptadores en pipelines de difusion: validar la carga de `hindi2.safetensors` con `load_lora_weights` y medir el impacto en la generacion respecto al modelo base.
- Base para adaptadores de la misma serie Hindi Top-10: el LoRA forma parte de un conjunto de diez adaptadores de personajes, util para construir una biblioteca de identidades sobre SD 1.5 con el mismo esquema de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un LoRA sobre SD 1.5 a 512 px, el requisito viene determinado por el modelo base (tipicamente 4-8 GB en fp16 con optimizaciones).
- GPU recomendadas: no disponible en la model card; el entrenamiento se realizo en una GPU de Kaggle.
- Cabe en GPU de consumo: si, siempre que el modelo base SD 1.5 quepa en la GPU; el adaptador anade una carga minima por su rango 8.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI (nodo LoRA loader). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-hindi2-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8 (no disponible el total) | No aplica | Apache 2.0 | Hugging Face, 0 descargas |
| Otros LoRA de la serie Hindi Top-10 (`nekodeus/hindi-top10-v2`) | LoRA de personaje | SD 1.5 | No disponible | No aplica | No disponible | Hugging Face |
| Stable Diffusion 1.5 base | Modelo de difusion completo | — | ~860 M (UNet) | No aplica | CreativeML OpenRAIL-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al tratarse de un LoRA de una persona real, puede reproducir sesgos presentes en las 51 imagenes de entrenamiento.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero la generacion puede producir artefactos o identidades imprecisas por el reducido conjunto de datos (51 imagenes) y el bajo rango del adaptador.
- Limitaciones de contexto o idioma: no hay ventana de contexto; los prompts de ejemplo estan en ingles y no se documenta soporte multilingue.
- Restricciones de licencia: el adaptador declara Apache 2.0, pero el modelo base SD 1.5 tiene su propia licencia (CreativeML OpenRAIL-M) que debe respetarse al combinarlos; el uso de la imagen de una persona real puede estar sujeto a derechos de imagen y publicidad.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay validacion comunitaria; el tamano del repo es 0.0 GB en la metadata, lo que puede indicar que los pesos no estan subidos o que la metadata no se ha actualizado; conviene verificar la presencia real de `hindi2.safetensors` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi2-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset publico de entrenamiento: `nekodeus/hindi-top10-v2` (subcarpeta `hindi2/`)
- Repositorio de muestras: carpeta `samples/` dentro del repositorio del modelo
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
