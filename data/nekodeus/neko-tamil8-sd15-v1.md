# Nekodeus/neko-tamil8-sd15-v1

## Resumen

`neko-tamil8-sd15-v1` es un LoRA de personaje para Stable Diffusion 1.5, entrenado por el usuario Nekodeus para generar retratos de la actriz india Trisha Krishnan a partir de la etiqueta disparadora `tamil8`. No es un modelo de lenguaje ni un modelo fundacional: es un adaptador de bajo rango (rank 8) que se carga sobre los pesos originales de `stable-diffusion-v1-5/stable-diffusion-v1-5` y modifica únicamente la representación de ese personaje concreto.

El adaptador se entrenó con 59 imágenes curadas y verificadas facialmente con OpenCV, a 512 px, durante 1500 pasos, con un learning rate de 1e-4, batch 2, optimizador AdamW de 8 bits y atención sdpa, usando el script `train_network.py` de kohya-ss en una GPU de Kaggle en modo completamente offline. Forma parte del conjunto "Tamil Top-10" del autor, cuyo dataset público es `nekodeus/tamil-top10-v2` (subcarpeta `tamil8/`).

Su relevancia es acotada: se trata de un adaptador de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para flujos de generación de imagen con diffusers o ComfyUI. Su interés técnico está en servir como ejemplo reproducible de un pipeline de entrenamiento de LoRA de personaje de bajo coste y con verificación facial del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + VAE + text encoder CLIP) |
| Parametros totales | No disponible (el LoRA usa network dim/alpha 8; el recuento exacto de parámetros del adaptador no se publica) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; la ventana efectiva la fija el text encoder CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en fp16/safetensors; no se documentan cuantizaciones del LoRA) |
| Idiomas soportados | No disponible (los prompts se escriben en inglés; el modelo no es multilingüe en sentido estricto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`tamil8.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un LoRA de Stable Diffusion 1.5. La arquitectura subyacente es la de SD 1.5: un UNet con bloques de atención cruzada, un VAE para el espacio latente y un text encoder CLIP. El adaptador inyecta matrices de bajo rango en las capas de atención del UNet con dimensión de red 8 y alpha 8, lo que mantiene el número de parámetros entrenables muy reducido y permite cargarlo sobre los pesos base sin reentrenar el modelo completo.

El entrenamiento se realizó sobre 59 imágenes de Trisha Krishnan, filtradas con verificación facial mediante OpenCV y etiquetadas con un caption uniforme (`a photo of tamil8 person`). Se usó resolución 512, 1500 pasos, learning rate 1e-4, batch 2, optimizador AdamW de 8 bits, precisión fp16, gradient checkpointing y atención sdpa, con el script `train_network.py` de kohya-ss sobre una GPU de Kaggle en modo offline. No se documenta uso de RLHF, DPO ni técnicas de alineación, algo esperable en un adaptador de imagen. La innovación destacable es de proceso, no de arquitectura: la verificación facial automática del dataset y el pipeline offline sin tokens de API.

## Capacidades

- Generación de imágenes text-to-image de retratos del personaje Trisha Krishnan mediante la etiqueta disparadora `tamil8`.
- Integración con el pipeline `StableDiffusionPipeline` de diffusers mediante `load_lora_weights`.
- Integración con ComfyUI como nodo LoRA loader.
- Control de composición, iluminación y estilo mediante el prompt de texto (por ejemplo, "portrait photo, studio lighting").
- Generación a 512x512 píxeles, resolución nativa de SD 1.5.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: no es un modelo de lenguaje.
- Capacidad multilingüe no disponible: los prompts se documentan en inglés.

## Casos de uso

- Generación de retratos de personaje en proyectos creativos: el LoRA permite obtener caras consistentes de Trisha Krishnan a 512x512 cargándolo sobre SD 1.5 con la etiqueta `tamil8`, útil para storyboards, fan art o pruebas de concepto visuales.
- Prototipado de pipelines de difusión en diffusers: sirve como ejemplo mínimo y reproducible de cómo cargar un LoRA de personaje con `load_lora_weights` y `weight_name="tamil8.safetensors"`.
- Flujos de trabajo en ComfyUI: se copia `tamil8.safetensors` a `models/loras/`, se añade un nodo LoRA loader y se introduce `tamil8` en el prompt, lo que permite combinarlo con otros nodos de control (ControlNet, upscalers) del ecosistema.
- Estudio de metodología de entrenamiento de LoRA: el repositorio documenta hiperparámetros completos (rank 8, alpha 8, lr 1e-4, 1500 pasos, AdamW 8-bit) y el uso de verificación facial con OpenCV, lo que lo convierte en referencia para replicar el pipeline en Kaggle sin coste de API.
- Generación de variaciones de estilo sobre un mismo personaje: al mantener el token `tamil8` fijo y variar el resto del prompt se pueden explorar iluminaciones, encuadres y ambientaciones distintas manteniendo la identidad.
- Base para experimentos de comparación de adaptadores: al ser un LoRA de bajo rango sobre SD 1.5, se puede combinar o comparar con otros LoRA del mismo conjunto "Tamil Top-10" del autor para evaluar consistencia entre personajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta. Como referencia del modelo base SD 1.5 en fp16 a 512x512, el pipeline completo (UNet + VAE + CLIP) suele requerir del orden de 4-6 GB de VRAM; el LoRA añade una sobrecarga mínima por su rango 8.
- GPU recomendadas: no disponibles en la documentación. El entrenamiento se realizó en una GPU de Kaggle, cuyo modelo exacto no se especifica.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 6-8 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090), aunque el autor no lo confirma.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`) y ComfyUI, ambas documentadas en la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-tamil8-sd15-v1 | LoRA de personaje | SD 1.5 | 512x512 | apache-2.0 | Hugging Face (0 descargas) |
| Otros LoRA del conjunto Tamil Top-10 (Nekodeus) | LoRA de personaje | SD 1.5 | 512x512 | no disponible | Dataset público `nekodeus/tamil-top10-v2` |
| LoRA de personaje genéricos sobre SD 1.5 | LoRA de personaje | SD 1.5 | 512x512 | variable según autor | Hugging Face / Civitai |

No se dispone de datos de benchmarks ni de parámetros comparables publicados para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al entrenarse con 59 imágenes de una única persona el adaptador puede sobreajustar a esa identidad y reproducir sesgos de iluminación, encuadre y edad presentes en el dataset.
- Riesgo de alucinación: no aplica en el sentido de un LLM, pero sí existe riesgo de artefactos faciales y de deriva de identidad cuando el prompt se aleja de las condiciones de entrenamiento (512 px, retrato).
- Limitaciones de contexto o idioma: los prompts se documentan en inglés y el text encoder CLIP de SD 1.5 tiene una ventana de 77 tokens; no hay soporte multilingüe declarado.
- Restricciones de licencia: el adaptador se publica bajo apache-2.0, pero el modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` tiene su propia licencia (CreativeML OpenRAIL-M), que condiciona el uso comercial del conjunto; conviene revisarla antes de producción.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes y un tamaño de 0.0 GB en el momento de la consulta, lo que sugiere que los pesos pueden no estar materializados o que el modelo es muy reciente; verificar la disponibilidad real de `tamil8.safetensors` antes de integrarlo.
- El uso de la imagen de una persona real plantea consideraciones de derechos de imagen y consentimiento que la licencia apache-2.0 no cubre.
- No se documentan métricas de calidad, FID ni evaluaciones cuantitativas del adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil8-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset de entrenamiento: https://huggingface.co/datasets/nekodeus/tamil-top10-v2
- Script de entrenamiento kohya-ss: https://github.com/kohya-ss/sd-scripts
- Diffusers: https://github.com/huggingface/diffusers
- ComfyUI: https://github.com/comfyanonymous/ComfyUI
