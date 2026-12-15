# Nekodeus/neko-hindi4-sd15-v1

## Resumen

`neko-hindi4-sd15-v1` es un LoRA de personaje (character LoRA) entrenado por el usuario Nekodeus sobre el modelo base Stable Diffusion 1.5, orientado a la generación de imágenes fotorrealistas de la figura pública Akshay Kumar mediante el token disparador `hindi4`. El repositorio contiene únicamente el adaptador LoRA en formato safetensors (no los pesos completos del modelo base), con un tamaño de repositorio de 0,0 GB y sin descargas ni likes registrados en el momento de la consulta.

Se trata de un adaptador de bajo rango (network dim/alpha de 8/8) entrenado durante 1500 pasos a resolución 512 px sobre 27 imágenes curadas y verificadas facialmente con OpenCV, con un pie de foto uniforme (`a photo of hindi4 person`). Forma parte del conjunto "Hindi Top-10" del autor, cuyo dataset público de entrenamiento es `nekodeus/hindi-top10-v2` (subcarpeta `hindi4/`).

Su relevancia es limitada y muy específica: no es un modelo de propósito general sino un adaptador de nicho para personalización de identidad facial en pipelines de text-to-image basados en SD 1.5, útil como ejemplo reproducible de entrenamiento LoRA offline y sin tokens de API en GPU de Kaggle.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Stable Diffusion 1.5 (UNet + text encoder CLIP, pipeline text-to-image) |
| Parámetros totales | No disponible (el repo contiene solo el adaptador; network dim/alpha 8/8) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión de imágenes; resolución de entrenamiento 512x512 px) |
| Tipos de cuantización | No disponible (fp16 durante el entrenamiento; el adaptador safetensors puede cargarse en fp16/fp32) |
| Idiomas soportados | No disponible (prompts en inglés según los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`hindi4.safetensors`), compatible con diffusers y ComfyUI |

## Arquitectura y entrenamiento

El adaptador se entrena sobre `stable-diffusion-v1-5/stable-diffusion-v1-5`, un modelo de difusión latente con UNet y encoder de texto CLIP, a resolución 512 px. El LoRA emplea una dimensión de red y alpha de 8, learning rate de 1e-4, optimizador AdamW de 8 bits con batch size 2, precisión fp16, gradient checkpointing y atención sdpa, ejecutado con `train_network.py` de kohya-ss en una GPU de Kaggle de forma totalmente offline y sin tokens.

El dataset consta de 27 imágenes seleccionadas de Akshay Kumar, verificadas facialmente con OpenCV y etiquetadas con un pie de foto uniforme (`a photo of hindi4 person`). No se documenta el número total de tokens de entrenamiento ni si hubo etapas de refinamiento adicionales; el entrenamiento se limita a 1500 pasos sobre el conjunto citado.

## Capacidades

- Generación de imágenes text-to-image de retratos y escenas con la identidad facial de Akshay Kumar al incluir el token `hindi4`.
- Personalización de personaje mediante LoRA cargable en pipelines diffusers y ComfyUI.
- Integración con el modelo base SD 1.5, heredando sus capacidades generales de generación de imágenes (composición, iluminación, estilo fotográfico).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusión, no un LLM).
- Capacidad multilingüe no documentada; los ejemplos de prompt están en inglés.
- No dispone de modo de pensamiento, visión de entrada ni audio.

## Casos de uso

- Generación de retratos fotorrealistas de Akshay Kumar para proyectos de fan art o mockups: el LoRA reproduce la identidad facial al usar el token `hindi4` junto con descriptores de escena e iluminación.
- Prototipado de personajes en pipelines de difusión: sirve como ejemplo reproducible de entrenamiento LoRA offline en GPU de Kaggle sin dependencias de API.
- Experimentación académica con adaptadores de bajo rango: permite estudiar el efecto de dim/alpha 8 y 1500 pasos sobre la fidelidad de identidad facial con datasets pequeños (27 imágenes).
- Integración en ComfyUI para flujos de trabajo de generación de imágenes personalizadas: basta con colocar `hindi4.safetensors` en `models/loras/` y añadir un nodo LoRA loader.
- Evaluación de técnicas de verificación facial en datasets de entrenamiento: el uso de OpenCV para filtrar rostros es un caso práctico de control de calidad de datos.
- Base para experimentos de transferencia de estilo o composición sobre SD 1.5: al ser un adaptador ligero, puede combinarse con otros LoRA o controlnets en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un LoRA sobre SD 1.5, la inferencia en fp16 requiere aproximadamente 4-6 GB de VRAM para el modelo base más el adaptador (estimación estándar de SD 1.5, no confirmada en la model card).
- GPU recomendadas: no especificadas; el entrenamiento se realizó en una GPU de Kaggle (modelo no indicado).
- Compatibilidad con GPU de consumo: SD 1.5 en fp16 cabe en GPUs consumer con 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060), aunque la model card no lo confirma.
- Opciones de despliegue: diffusers (`StableDiffusionPipeline` + `load_lora_weights`) y ComfyUI (nodo LoRA loader); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a modelos de difusión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (LoRA de personaje sobre SD 1.5) con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al tratarse de un LoRA de una figura pública entrenado con 27 imágenes, puede reproducir sesgos de iluminación, pose o encuadre presentes en el dataset.
- Riesgo de alucinación: no aplica en el sentido de LLM, pero el modelo puede generar rasgos faciales inconsistentes o poco fieles fuera de las condiciones de entrenamiento (512 px, prompts en inglés).
- Limitaciones de contexto o idioma: resolución de entrenamiento fija a 512 px; no se documenta soporte multilingüe en prompts.
- Restricciones de licencia: Apache 2.0 en el adaptador; el uso comercial debe verificar además la licencia del modelo base SD 1.5 y los derechos de imagen de la persona representada.
- Caveats para producción: repositorio con 0 descargas y 0 likes, tamaño de repo 0,0 GB (posible ausencia de pesos en el momento de la consulta), entrenamiento con solo 27 imágenes y 1500 pasos, y ausencia de benchmarks o evaluación cuantitativa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Nekodeus/neko-hindi4-sd15-v1
- Modelo base: https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5
- Dataset público de entrenamiento: `nekodeus/hindi-top10-v2` (subcarpeta `hindi4/`)
