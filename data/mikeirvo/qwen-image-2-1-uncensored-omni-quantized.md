# mikeirvo/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una familia de pesos cuantizados del modelo de difusión Qwen-Image-2.1, publicada por el usuario mikeirvo bajo la marca ChatR Labs. Se trata de un adaptador Omni de rango 128 fusionado en el modelo base Qwen/Qwen-Image-2.1 con fuerza LoRA 1.0 y posteriormente cuantizado en múltiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El resultado es un modelo de generación texto-a-imagen y edición de imágenes, sin el filtrado de contenido del modelo original, orientado a flujos de trabajo en ComfyUI y Diffusers.

El repositorio contiene únicamente los pesos cuantizados del transformer; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base. El modelo cuenta con aproximadamente 7.115 millones de parámetros en el transformer y un tamaño total de repositorio de 93,2 GB, que incluye todas las variantes de cuantización. La licencia es qwen-research, lo que condiciona su uso comercial.

La relevancia de esta ficha radica en que permite ejecutar un modelo de imagen de 7B en hardware de consumo gracias a las cuantizaciones GGUF de 4 bits (desde 4,20 GB) y a los LoRA Turbo que reducen la inferencia a 4 u 8 pasos con CFG 1.0. No obstante, la ausencia de benchmarks independientes y el carácter no oficial de la publicación exigen cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo base Qwen-Image-2.1) con adaptador Omni de rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3 (ComfyUI y torchao); INT8 ConvRot; NVFP4; NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | No disponible (modelo texto-a-imagen; el idioma depende del codificador de texto del modelo base) |
| Licencia | qwen-research (licencia "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del transformer de difusión de Qwen-Image-2.1, sobre el que se ha fusionado un adaptador Omni de rango 128 con fuerza LoRA 1.0. La model card indica que se publicaron resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, y que los pesos publicados corresponden al paso 90.000. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Como innovaciones técnicas destacables, el repositorio incluye LoRA Turbo de 8 pasos y de 4 pasos con CFG 1.0, que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0 estándar (el LoRA de 8 pasos se describe como unas 6-7 veces más rápido). También se publican flujos de trabajo para ComfyUI y código de evaluación en el repositorio omni-eval de GitHub, con un estándar de benchmark reproducible.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el transformer cuantizado.
- Edición de imágenes (image-editing), incluyendo tareas evaluadas en GEdit-Bench según la model card.
- Preservación de identidad en la edición, con métricas de identidad publicadas por el autor.
- Generación sin filtrado de contenido (variante "uncensored").
- Inferencia acelerada mediante LoRA Turbo de 8 pasos y de 4 pasos con CFG 1.0.
- Compatibilidad con ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y con Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, BF16).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio, al tratarse de un modelo de imagen.

## Casos de uso

- Generación de ilustraciones y arte conceptual: el modelo produce imágenes a partir de prompts de texto y puede ejecutarse en ComfyUI con una cuantización GGUF Q4_K_M de 4,47 GB, lo que permite iterar en una GPU de consumo.
- Edición de imágenes por instrucciones: el pipeline de image-editing permite modificar imágenes existentes preservando la identidad del sujeto, adecuado para retoque fotográfico y variaciones de producto.
- Creación de contenido para marketing: generación de banners y composiciones visuales con control de estilo mediante prompts, usando el LoRA Turbo de 8 pasos para reducir el tiempo por imagen.
- Prototipado rápido en investigación: el código de evaluación publicado en omni-eval permite reproducir las métricas General SFW, GEdit-Bench e identidad sobre prompts propios.
- Flujos de trabajo locales sin conexión: las variantes GGUF Q4_0 (4,20 GB) y NF4 (3,67 GB) permiten desplegar el modelo en estaciones de trabajo con VRAM limitada.
- Investigación sobre filtrado de contenido: la variante "uncensored" sirve para estudiar el comportamiento del modelo sin las restricciones del original, siempre dentro de los límites de la licencia qwen-research.
- Automatización de pipelines de imagen en producción: la integración con Diffusers (FP8 torchao, NF4, INT8) facilita el despliegue por lotes en servidores con GPU.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark para los pasos 32.000 y 90.000, una tabla comparativa en LEADERBOARD.md y una descripción del método en BENCHMARK_METHOD.md, pero los valores numéricos no están incluidos en la información proporcionada. Por tanto:

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización del transformer (3,67 GB en NF4 hasta 14,23 GB en BF16), más el codificador de texto y el VAE del modelo base, que no están incluidos en este repositorio.
- GPU recomendadas: no disponible de forma explícita; por tamaño de pesos, una RTX 4090 (24 GB) cubre todas las variantes, y una GPU de 8-12 GB puede ejecutar las variantes GGUF Q4 y NF4.
- Cabe en GPU de consumo: sí, con las variantes GGUF Q4_0 (4,20 GB), Q4_K_M (4,47 GB) y NF4 (3,67 GB), sumando los componentes del modelo base.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4) y Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, BF16).
- Latencia y throughput: el LoRA Turbo de 8 pasos se describe como unas 6-7 veces más rápido que 35 pasos con CFG 5.0; no se proporcionan cifras absolutas de latencia ni de imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformer) | No disponible | Sin cifras publicadas en la información disponible | qwen-research | Hugging Face (mikeirvo) |
| Qwen/Qwen-Image-2.1 (base) | No disponible | No disponible | Referencia del modelo base | qwen-research | Hugging Face (Qwen) |
| Otras variantes cuantizadas de Qwen-Image-2.1 | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- La variante NVFP4 presenta menor calidad según la nota de calidad de la model card.
- La variante INT8 (bitsandbytes) solo es válida para edición de imágenes, no para generación texto-a-imagen.
- El repositorio no incluye codificador de texto, procesador ni VAE; deben obtenerse del modelo base Qwen/Qwen-Image-2.1.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión cuantizados; no se documentan evaluaciones independientes.
- La licencia qwen-research restringe el uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en producción.
- La variante "uncensored" elimina filtros de contenido, lo que implica riesgos legales y éticos en su uso.
- No se documentan sesgos conocidos ni cobertura idiomática; el comportamiento multilingüe depende del codificador de texto del modelo base.
- Publicación no oficial (autor mikeirvo, 0 descargas y 0 likes en el momento de la consulta); no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikeirvo/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR Labs: https://thechatr.ai/playground
- Sitio de ChatR AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: incluido en el repositorio (archivo chatrlabs-omni-turbo-4step-fp32.safetensors); no se proporciona URL directa en la información disponible.
