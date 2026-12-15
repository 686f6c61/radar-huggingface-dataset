# Nekodeus/neko-tamil5-sd15-v1

## Resumen

`Nekodeus/neko-tamil5-sd15-v1` es un LoRA (Low-Rank Adaptation) de personaje para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango que se carga sobre el checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` para generar imagenes de un personaje concreto denominado Vikram dentro de la serie "Tamil Top-10".

El adaptador se entreno con 79 imagenes curadas del personaje, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil5 person`). El disparador de generacion es el token `tamil5`, que debe incluirse en el prompt junto al nombre del personaje. El entrenamiento se realizo en una GPU de Kaggle, de forma completamente offline, con 1500 pasos a 512 px y dimension de red 8.

Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a la generacion de retratos consistentes de un personaje especifico. Resulta util como ejemplo reproducible de un pipeline de entrenamiento LoRA ligero (kohya-ss, AdamW 8-bit, fp16, gradient checkpointing) y como pieza de la coleccion Tamil Top-10 del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Stable Diffusion 1.5 (UNet + text encoder congelados; adaptadores de bajo rango entrenados) |
| Parametros totales | No disponible (LoRA con network dim/alpha 8; el checkpoint base SD 1.5 ronda los 860 M parametros en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; el prompt se procesa con el text encoder CLIP de SD 1.5, limite de 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos del LoRA en fp16; el checkpoint base admite fp16/fp32 y cuantizaciones de la comunidad) |
| Idiomas soportados | No disponible (los prompts se interpretan con el text encoder CLIP de SD 1.5, predominantemente ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil5.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (network dim 8, alpha 8) entrenado sobre el checkpoint `stable-diffusion-v1-5/stable-diffusion-v1-5`. La arquitectura subyacente es la de Stable Diffusion 1.5: un UNet con atencion cruzada sobre embeddings de texto CLIP, un autoencoder VAE y un text encoder CLIP. El LoRA inyecta matrices de bajo rango en las capas del UNet para especializarlo en la identidad del personaje sin modificar los pesos base.

El entrenamiento se realizo con kohya-ss (`train_network.py`) a 512 px, 1500 pasos, learning rate 1e-4, batch 2, optimizador AdamW 8-bit, precision fp16, gradient checkpointing y atencion sdpa, en una GPU de Kaggle y de forma completamente offline. El dataset consta de 79 imagenes curadas de Vikram, verificadas facialmente con OpenCV y etiquetadas con un caption uniforme (`a photo of tamil5 person`). El dataset publico asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil5/`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales; en un modelo de difusion no aplican en el sentido habitual.

## Capacidades

- Generacion text-to-image de retratos y escenas del personaje Vikram mediante el token disparador `tamil5`.
- Especializacion de identidad facial: el LoRA reproduce la cara y apariencia del personaje entrenado cuando se invoca el trigger.
- Compatibilidad con el ecosistema Stable Diffusion 1.5: funciona con `diffusers`, ComfyUI y, en general, con cualquier pipeline que cargue LoRAs sobre SD 1.5.
- Control de estilo mediante prompt: el LoRA no impone estilo fijo, por lo que admite modificadores como `portrait photo, studio lighting`.
- Resolucion nativa de entrenamiento de 512 px (se puede generar a otras resoluciones con las limitaciones habituales de SD 1.5).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues mas alla del comportamiento del text encoder CLIP de SD 1.5.
- No dispone de modo thinking, vision, audio ni otras modalidades distintas de la generacion de imagen.

## Casos de uso

- Generacion de retratos consistentes de un personaje: usar el trigger `tamil5 Vikram` en el prompt para producir imagenes con la misma identidad facial en distintos encuadres y fondos, gracias a que el LoRA fue entrenado sobre 79 imagenes verificadas facialmente.
- Ilustracion de material editorial o narrativo: generar escenas del personaje para portadas, storyboards o fichas de personaje manteniendo coherencia visual entre imagenes.
- Creacion de avatares y assets para prototipos: producir variantes de retrato con iluminacion y estilo controlados por prompt (`studio lighting`, `portrait photo`) para maquetas de producto.
- Pruebas de concepto de pipelines LoRA: servir como ejemplo reproducible de entrenamiento ligero (1500 pasos, dim 8, Kaggle) para validar flujos de trabajo con kohya-ss antes de escalar a datasets mayores.
- Integracion en ComfyUI para flujos de trabajo de generacion por lotes: cargar `tamil5.safetensors` en un nodo LoRA loader y automatizar la generacion de conjuntos de imagenes del personaje.
- Investigacion sobre sesgo y consistencia de identidad en modelos de difusion: analizar como un LoRA de dim 8 con 79 imagenes afecta a la fidelidad facial y a la deriva de identidad frente a cambios de prompt.
- Base para adaptadores derivados: partir de este LoRA como punto de inicio para entrenar variantes de estilo o vestuario del mismo personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica para el LoRA; el checkpoint base SD 1.5 en fp16 requiere aproximadamente 4-6 GB de VRAM para generacion a 512 px.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para SD 1.5 en fp16 (por ejemplo, RTX 3060 o superiores). El entrenamiento se realizo en una GPU de Kaggle (modelo concreto no disponible).
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM; con cuantizacion del checkpoint base puede ejecutarse en GPUs de 4 GB.
- Opciones de despliegue: `diffusers` (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI (nodo LoRA loader), Automatic1111/Forge y otros frontends compatibles con LoRAs de SD 1.5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros / rango | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Nekodeus/neko-tamil5-sd15-v1 | LoRA de personaje | SD 1.5 | dim/alpha 8 | 77 tokens de prompt (CLIP) | Apache 2.0 | Hugging Face (0 descargas) |
| Otros LoRAs de personaje de la serie Tamil Top-10 del mismo autor | LoRA de personaje | SD 1.5 | no disponible | 77 tokens de prompt (CLIP) | no disponible | Hugging Face (dataset `nekodeus/tamil-top10-v2`) |
| LoRAs de personaje de la comunidad SD 1.5 (p. ej. en Civitai o HF) | LoRA de personaje | SD 1.5 | habitualmente dim 4-128 | 77 tokens de prompt (CLIP) | variable | variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 79 imagenes de una unica persona, el LoRA puede sobrerrepresentar poses, iluminacion y encuadres presentes en el dataset, y mostrar deriva de identidad ante prompts muy alejados de las condiciones de entrenamiento.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar artefactos anatomicos, manos deformes y detalles faciales inconsistentes, especialmente a resoluciones distintas de 512 px.
- Limitaciones de contexto o idioma: el prompt se procesa con CLIP, con un limite de 77 tokens y mejor rendimiento en ingles; los prompts en otros idiomas pueden degradar la calidad.
- Restricciones de licencia: el LoRA se publica bajo Apache 2.0, pero el uso comercial debe respetar tambien la licencia del checkpoint base `stable-diffusion-v1-5/stable-diffusion-v1-5` y los derechos de imagen de la persona representada.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes, y el tamano del repo figura como 0.0 GB, por lo que conviene verificar la integridad de `tamil5.safetensors` antes de desplegarlo; no hay benchmarks ni evaluaciones de calidad publicadas.
- El caption de entrenamiento es uniforme (`a photo of tamil5 person`), lo que limita la capacidad de controlar atributos especificos del personaje mediante texto.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil5-sd15-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Checkpoint base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Repositorio de entrenamiento (kohya-ss): https://github.com/kohya-ss/sd-scripts
