# Nekodeus/neko-tamil7-sd15-v1

## Resumen

`neko-tamil7-sd15-v1` es un LoRA de personaje (character LoRA) para Stable Diffusion 1.5, desarrollado por el usuario Nekodeus. Su propósito es reproducir el rostro de la actriz india Nayanthara en imágenes generadas por texto, mediante el token de activación `tamil7`. Se trata de un adaptador de bajo rango (rank 8) que se carga sobre el modelo base `stable-diffusion-v1-5/stable-diffusion-v1-5` sin modificar sus pesos.

El modelo se entrenó con 64 imágenes curadas y verificadas facialmente con OpenCV, etiquetadas con un caption uniforme (`a photo of tamil7 person`), como parte del conjunto "Tamil Top-10". Es relevante para desarrolladores que necesitan generar retratos consistentes de una identidad concreta en pipelines de difusión, con un coste de almacenamiento mínimo (el repositorio ocupa 0.0 GB según Hugging Face, lo que indica que los pesos del adaptador son muy pequeños) y licencia Apache 2.0.

Al ser un adaptador y no un modelo completo, no tiene parámetros totales propios comparables a un LLM: su tamaño efectivo viene definido por la dimensión de red (dim/alpha 8) sobre los bloques de atención del UNet de SD 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre UNet de Stable Diffusion 1.5 (difusión latente, transformer convolucional) |
| Parametros totales | No disponible (adaptador LoRA con dim/alpha 8; el modelo base SD 1.5 tiene ~860 M en UNet) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo text-to-image; la ventana la define el text encoder CLIP de SD 1.5, 77 tokens) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en safetensors fp16; el modelo base admite fp16/fp32) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`tamil7.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 (network dim 8, alpha 8) entrenado sobre el UNet de Stable Diffusion 1.5 con la herramienta `train_network.py` de kohya-ss. El entrenamiento se realizó en una GPU de Kaggle, de forma completamente offline y sin tokens de API, con resolución 512 px, 1500 pasos, learning rate 1e-4, optimizador AdamW de 8 bits, batch size 2, precisión fp16, gradient checkpointing y atención sdpa.

El conjunto de datos consta de 64 imágenes de Nayanthara verificadas con OpenCV para asegurar la presencia del rostro, etiquetadas todas con el mismo caption genérico (`a photo of tamil7 person`). El dataset público asociado es `nekodeus/tamil-top10-v2`, subcarpeta `tamil7/`. No se documenta uso de RLHF, DPO ni técnicas de destilación; el ajuste es puramente supervisado sobre pares imagen-texto.

## Capacidades

- Generación de imágenes text-to-image de retratos de la identidad Nayanthara mediante el token `tamil7`.
- Condicionamiento por prompt textual en inglés (estilo, iluminación, encuadre) combinado con el token de activación.
- Integración con el pipeline `StableDiffusionPipeline` de diffusers y con ComfyUI mediante nodo LoRA loader.
- Compatibilidad con el ecosistema de SD 1.5: puede combinarse con otros LoRA, embeddings y checkpoints derivados de SD 1.5.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá de la generación de imagen.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Generación de retratos consistentes de una identidad concreta: usar `tamil7 Nayanthara, portrait photo, studio lighting` para obtener rostros coherentes en una serie de imágenes, útil en proyectos de fan art o prototipado visual.
- Creación de avatares y material promocional: el LoRA permite generar variaciones de encuadre e iluminación manteniendo la identidad, adecuado para pruebas de concepto de marketing.
- Integración en pipelines de difusión con diffusers: cargar el adaptador con `load_lora_weights` sobre SD 1.5 y generar lotes en 512x512 en entornos con GPU modesta.
- Flujos de trabajo en ComfyUI: insertar el nodo LoRA loader para combinar el adaptador con estilos, upscalers u otros LoRA en un grafo visual.
- Investigación sobre adaptación de bajo rango: el LoRA sirve como caso de estudio reproducible de fine-tuning de personaje con 64 imágenes y 1500 pasos en hardware de consumo.
- Composición con otros adaptadores: al ser un LoRA de rango 8, puede apilarse con LoRA de estilo para explorar combinaciones de identidad y estética en SD 1.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador añade un coste despreciable sobre SD 1.5; el modelo base requiere aproximadamente 4-6 GB en fp16 a 512x512, y puede bajar a ~2-3 GB con cuantización o usando `enable_model_cpu_offload`.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo está pensado para hardware de consumo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo GTX 1660, RTX 3050, RTX 3060).
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`), ComfyUI, y cualquier frontend compatible con LoRA de SD 1.5 (AUTOMATIC1111, Forge). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neko-tamil7-sd15-v1 | LoRA de personaje | SD 1.5 | 512 px | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Otros LoRA de personaje SD 1.5 | LoRA de personaje | SD 1.5 | 512 px | Variable (a menudo CreativeML OpenRAIL-M) | Civitai / Hugging Face |
| SDXL LoRA de personaje | LoRA de personaje | SDXL | 1024 px | CreativeML OpenRAIL++-M | Hugging Face / Civitai |

No se dispone de datos de benchmarks ni de comparativas cuantitativas publicadas para este adaptador; la comparación se limita a categoría, base y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con 64 imágenes de una única persona, el adaptador puede sobreajustar rasgos concretos (peinado, iluminación, ángulo) y reproducir sesgos presentes en el dataset.
- Riesgo de alucinación visual: como todo modelo de difusión, puede generar artefactos anatómicos o faciales, especialmente fuera de la resolución de entrenamiento (512 px) o con prompts alejados del dominio.
- Limitaciones de contexto e idioma: los captions de entrenamiento están en inglés y con un stub uniforme; los prompts en otros idiomas pueden degradar la fidelidad. La ventana del text encoder CLIP de SD 1.5 es de 77 tokens.
- Restricciones de licencia: el adaptador se publica bajo Apache 2.0, pero el modelo base SD 1.5 tiene su propia licencia (CreativeML OpenRAIL-M) con restricciones de uso; el uso comercial debe verificar el cumplimiento de ambas.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, sin validación de la comunidad; el tamaño reportado es 0.0 GB, por lo que conviene verificar que los pesos `tamil7.safetensors` estén realmente presentes antes de integrarlo.
- Uso de imagen de persona real: la generación de imágenes de una persona identificable (Nayanthara) puede tener implicaciones legales y éticas según la jurisdicción; se recomienda revisar derechos de imagen antes de un uso público o comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-tamil7-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset asociado: `nekodeus/tamil-top10-v2` (subcarpeta `tamil7/`)
- Repositorio de entrenamiento referenciado: kohya-ss `train_network.py`
