# Nekodeus/neko-tamil6-sd15-v1

## Resumen

`neko-tamil6-sd15-v1` es un LoRA de personaje para Stable Diffusion 1.5, publicado por el usuario Nekodeus, que reproduce el rostro del actor indio Dhanush. Se entrenó sobre el checkpoint oficial `stable-diffusion-v1-5/stable-diffusion-v1-5` a 512 px durante 1500 pasos, con dimensión y alpha de red 8, tasa de aprendizaje 1e-4 y optimizador AdamW de 8 bits. El activador es el token `tamil6`.

El modelo resuelve un caso muy concreto: generar retratos e imágenes del actor con identidad consistente sin reentrenar el modelo base completo. Forma parte del conjunto "Tamil Top-10", una colección de LoRAs de personajes tamil publicada por el mismo autor, y el dataset de entrenamiento está disponible de forma pública en el repositorio `nekodeus/tamil-top10-v2` (subcarpeta `tamil6/`).

Es relevante porque demuestra un flujo de entrenamiento reproducible, offline y sin coste de tokens (Kaggle GPU, kohya-ss `train_network.py`), con un dataset pequeño y verificado mediante OpenCV. No es un modelo de lenguaje: es un adaptador de difusión de texto a imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + text encoder congelados, adaptadores de bajo rango) |
| Parametros totales | No disponible (LoRA con network dim 8 y alpha 8; el número exacto de parámetros del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; resolución de entrenamiento 512x512) |
| Tipos de cuantizacion | No disponible (los pesos LoRA se cargan en fp16 sobre el base; el base admite fp16/fp32) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil6.safetensors`) |
| Modelo base | stable-diffusion-v1-5/stable-diffusion-v1-5 |
| Libreria | diffusers |
| Pipeline | text-to-image |
| Trigger token | `tamil6` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango bajo (dim 8, alpha 8) inyectado en el UNet de Stable Diffusion 1.5. El entrenamiento se realizó con kohya-ss `train_network.py` a resolución 512, 1500 pasos, learning rate 1e-4, batch 2, optimizador AdamW de 8 bits, precisión fp16, gradient checkpointing y atención SDPA. Todo el proceso se ejecutó en una GPU de Kaggle, de forma offline y sin tokens.

El dataset consta de 62 imágenes curadas de Dhanush, con verificación facial mediante OpenCV y un pie de foto uniforme (`a photo of tamil6 person`). El dataset público está en `nekodeus/tamil-top10-v2`, subcarpeta `tamil6/`. No se menciona uso de RLHF, DPO ni técnicas de regularización adicionales; el único mecanismo de condicionamiento de identidad es el token `tamil6`.

## Capacidades

- Generación de imágenes de texto a imagen (text-to-image) con Stable Diffusion 1.5 a 512x512.
- Reproducción de identidad de un personaje concreto (Dhanush) mediante el token `tamil6`.
- Integración con `diffusers` mediante `load_lora_weights` y con ComfyUI como nodo LoRA.
- Composición con otros LoRAs o checkpoints derivados de SD 1.5 (no verificado en la información disponible).
- Control de estilo mediante prompts de texto estándar (iluminación, encuadre, etc.).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües verificadas.

## Casos de uso

- Retratos de personaje consistentes: usar `tamil6 Dhanush, portrait photo, studio lighting` para generar retratos con la identidad del actor en distintas poses e iluminaciones, aprovechando el LoRA para mantener el rostro estable.
- Storyboards y previsualización de escenas: generar fotogramas de prueba con el personaje en contextos variados antes de rodar o producir, gracias a la resolución 512 de SD 1.5.
- Creación de fan art y contenido editorial: ilustraciones o portadas con el personaje, combinando el LoRA con prompts de estilo.
- Prototipado de personajes en pipelines de difusión: integrar el LoRA en un pipeline `diffusers` existente para añadir un personaje concreto sin reentrenar el base.
- Flujos en ComfyUI: cargar `tamil6.safetensors` en `models/loras/` y encadenar nodos de upscaling o postprocesado para producción de imágenes.
- Investigación sobre LoRA de personajes: reproducir el entrenamiento con el dataset público `nekodeus/tamil-top10-v2` para estudiar el efecto de dim/alpha, pasos y tamaño de dataset en la fidelidad de identidad.
- Generación de variaciones de vestuario y expresión: al estar el LoRA entrenado con un caption uniforme, el prompt controla el resto de atributos sin interferir con el token de identidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, similitud facial, etc.) ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el LoRA en sí ocupa muy poco (dim 8, archivo safetensors pequeño); el consumo lo determina el checkpoint base SD 1.5, aproximadamente 4-6 GB en fp16 a 512x512.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para SD 1.5 en fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). En GPUs de 4 GB puede requerirse fp16 con optimizaciones o resolución reducida.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en GPUs Apple Silicon mediante MPS.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline + `load_lora_weights`), ComfyUI (nodo LoRA loader), y en general cualquier frontend compatible con LoRAs de SD 1.5 (AUTOMATIC1111, Forge, InvokeAI), aunque la model card solo documenta `diffusers` y ComfyUI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| neko-tamil6-sd15-v1 | LoRA de personaje | SD 1.5 | dim 8 / alpha 8 (total no disponible) | 512x512 | Apache 2.0 | Hugging Face |
| Otros LoRAs de "Tamil Top-10" (Nekodeus) | LoRA de personaje | SD 1.5 | No disponible | 512x512 | No disponible | Hugging Face |
| LoRAs de personaje SD 1.5 de la comunidad | LoRA de personaje | SD 1.5 | Variable | 512x512 | Variable | Civitai / Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al tratarse de un LoRA de una persona real, puede reproducir sesgos del dataset de 62 imágenes y del checkpoint base.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede generar artefactos anatómicos o de identidad propios de SD 1.5, especialmente con prompts fuera de distribución.
- Limitaciones de contexto o idioma: los prompts de ejemplo están en inglés; no hay evidencia de soporte multilingüe. La resolución nativa es 512x512, con las limitaciones de detalle de SD 1.5.
- Restricciones de licencia: Apache 2.0 en el LoRA, pero el uso debe respetar también la licencia del checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` y los derechos de imagen de la persona representada (Dhanush). La generación de imágenes de una persona real puede tener implicaciones legales y éticas según la jurisdicción.
- Caveats para producción: el entrenamiento con 62 imágenes y 1500 pasos puede producir sobreajuste o rigidez de identidad; el caption uniforme limita el control fino sobre atributos del personaje. No hay métricas publicadas que respalden la calidad en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil6-sd15-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2 (subcarpeta `tamil6/`)
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio de muestras del autor: https://huggingface.co/Nekodeus/neko-tamil6-sd15-v1/tree/main/samples
