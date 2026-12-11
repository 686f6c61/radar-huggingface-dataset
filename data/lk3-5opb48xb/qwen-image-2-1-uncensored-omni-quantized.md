# lk3-5opb48xb/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario lk3-5opb48xb bajo la marca ChatR Labs. Se trata de un adaptador LoRA de rango 128 (denominado Omni) fusionado en el modelo base a fuerza 1.0 y posteriormente cuantizado en múltiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El resultado es un modelo text-to-image e image-editing de aproximadamente 7.100 millones de parámetros en el transformador.

La relevancia de esta ficha reside en que ofrece un único repositorio con builds cuantizados listos para ComfyUI y Diffusers, desde BF16 (14,23 GB) hasta NF4 (3,67 GB), lo que permite desplegar generación y edición de imágenes en GPUs de consumo. Incluye además LoRAs Turbo para reducir la inferencia de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0.

El modelo se distribuye con la licencia qwen-research y la etiqueta "uncensored", lo que implica que el adaptador ha sido entrenado para reducir los filtros de contenido del modelo base. Esta circunstancia condiciona su uso comercial y su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (modelo base Qwen-Image-2.1) con adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiqueta "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un transformer de difusión para generación y edición de imágenes. Sobre él se ha entrenado un adaptador LoRA de rango 128 (Omni) que, según la model card, se fusiona a fuerza 1.0 antes de cuantizar. El repositorio solo incluye los pesos del transformador cuantizados; el text encoder, el processor y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO.

La innovación principal del repositorio es la variedad de builds cuantizados y las LoRAs Turbo. La LoRA Turbo de 8 pasos (CFG 1.0) acelera la inferencia entre 6 y 7 veces respecto a los 35 pasos con CFG 5.0; la LoRA Turbo de 4 pasos (CFG 1.0) reduce aún más el coste. Los checkpoints publicados corresponden al paso 90.000 de entrenamiento (existen también resultados para el paso 32.000). Se han publicado workflows de ComfyUI para 8 pasos Turbo, 35 pasos text-to-image y edición de imágenes.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes (image-editing) sobre imágenes de entrada.
- Modo "uncensored": el adaptador reduce las restricciones de contenido del modelo base.
- Cuantizaciones optimizadas para ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y para Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, BF16).
- LoRAs Turbo para inferencia en 8 o 4 pasos con CFG 1.0.
- Integración con ComfyUI mediante workflows publicados.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de audio o visión más allá de la generación/edición de imágenes: no disponible.

## Casos de uso

- Generación de imágenes en GPU de consumo: el build NF4 (3,67 GB) o Q4_0 GGUF (4,20 GB) permite ejecutar el modelo en GPUs con 8-12 GB de VRAM, adecuado para prototipado local.
- Edición de imágenes por lotes: el build INT8 (bitsandbytes) está indicado específicamente para image editing en Diffusers, útil en pipelines de retoque automatizado.
- Producción con ComfyUI: los builds GGUF y FP8 E4M3 se cargan en un único fichero y sirven tanto para text-to-image como para edición, simplificando el despliegue en nodos de inferencia.
- Iteración rápida con LoRA Turbo de 8 pasos: reduce el tiempo de generación 6-7 veces frente a 35 pasos, adecuado para entornos interactivos o demos en vivo.
- Investigación sobre alineación y contenido: al ser una variante "uncensored", sirve para estudiar el comportamiento de modelos de difusión sin filtros, siempre dentro de los límites legales y éticos.
- Evaluación reproducible: el repositorio enlaza el código de evaluación y el estándar de benchmark (omni-eval), lo que permite reproducir las puntuaciones General SFW, GEdit-Bench e identidad.
- Fine-tuning posterior: al incluir BF16 safetensors (14,23 GB), puede usarse como punto de partida para nuevos adaptadores o para experimentar con la fusión de LoRAs.

## Benchmarks y rendimiento

La model card menciona la publicación de resultados de benchmark para los pasos 32.000 y 90.000, una leaderboard comparativa y un método de benchmark (BENCHMARK_METHOD.md), pero no se incluyen cifras concretas en la información proporcionada. Por tanto:

No se han publicado resultados numéricos de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo transformador, sin text encoder ni VAE): BF16 ~14,23 GB; FP8/INT8 ~7,1-7,3 GB; Q8_0 ~7,69 GB; Q6_K ~6,00 GB; Q5_K_M ~5,21 GB; Q4_K_M ~4,47 GB; Q4_0 ~4,20 GB; NVFP4 ~4,20 GB; NF4 ~3,67 GB.
- GPU recomendadas: A100 o H100 para BF16 y para entrenamiento; RTX 4090 (24 GB) para BF16 o FP8; RTX 4080/4070 Ti (16 GB) para FP8, INT8 o Q8_0; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q6_K, Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo: sí, con los builds Q4_0, Q4_K_M, Q5_K_M, Q6_K, NF4 y NVFP4 en GPUs de 8-12 GB, siempre sumando la memoria del text encoder y el VAE.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4, BF16), Diffusers (FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16, GGUF).
- Latencia y throughput: no disponibles de forma numérica; la model card indica que la LoRA Turbo de 8 pasos es aproximadamente 6-7 veces más rápida que 35 pasos con CFG 5.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized (este) | 7.115 M (transformador) | no disponible | qwen-research | safetensors, GGUF, FP8, INT8, NVFP4, NF4 | Variante uncensored con LoRAs Turbo |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | qwen-research | safetensors | Modelo original sin adaptador ni cuantizar |
| Otros modelos open de text-to-image + editing | no disponible | no disponible | no disponible | no disponible | La leaderboard del autor compara con otros modelos open, pero no se aportan cifras en la información disponible |

## Limitaciones y advertencias

- La licencia qwen-research puede restringir el uso comercial; es necesario revisar el fichero LICENSE del repositorio base antes de desplegar en producción.
- La variante "uncensored" elimina filtros de contenido del modelo base, lo que puede generar material no apto para todos los públicos y plantea riesgos legales y reputacionales.
- El repositorio solo contiene los pesos del transformador; el text encoder, processor y VAE deben descargarse por separado del modelo base, lo que añade complejidad al despliegue.
- El build NVFP4 presenta menor calidad según la propia model card; el build INT8 (bitsandbytes) está limitado a edición de imágenes.
- No se dispone de información sobre sesgos, tasas de alucinación visual ni limitaciones idiomáticas.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria del rendimiento real.
- Al ser una fusión de LoRA a fuerza 1.0, el comportamiento puede diferir del modelo base en estilos y composiciones; conviene evaluar con prompts propios antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/lk3-5opb48xb/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR Labs: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard: LEADERBOARD.md (en el repositorio)
- Método de benchmark: BENCHMARK_METHOD.md (en el repositorio)
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
