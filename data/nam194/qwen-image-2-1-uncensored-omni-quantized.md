# nam194/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario nam194 bajo la marca ChatR Labs. Se trata de un adaptador LoRA de rango 128 (denominado "Omni") fusionado sobre el modelo base a fuerza 1.0 y posteriormente cuantizado en múltiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El resultado es un modelo de texto-a-imagen y edición de imágenes de aproximadamente 7.115 millones de parámetros en el transformador, con la particularidad de haber sido entrenado sin filtros de contenido (uncensored).

El modelo resuelve el problema de desplegar un generador de imágenes de gran tamaño en hardware limitado, ofreciendo variantes que van desde 3,67 GB (NF4) hasta 14,23 GB (BF16), lo que permite ejecución en GPU de consumo. Es relevante ahora porque incluye LoRAs Turbo que reducen la generación a 8 o 4 pasos con CFG 1.0, acelerando la inferencia entre 6 y 7 veces respecto a los 35 pasos estándar con CFG 5.0.

La arquitectura subyacente es un transformer de difusión (no un LLM), por lo que las métricas habituales de lenguaje como MMLU o HumanEval no aplican. El repositorio solo incluye los pesos del transformador; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image / edicion de imagen), basado en Qwen-Image-2.1 |
| Parametros totales | 7.115.124.736 (transformador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (licencia "other", uso restringido a investigacion) |
| Formato de pesos | safetensors, GGUF |
| Tamano del repo | 93,2 GB |
| Pasos de inferencia | 35 pasos con CFG 5.0 (estandar); 8 o 4 pasos con LoRA Turbo y CFG 1.0 |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión para generación y edición de imágenes, derivado de Qwen-Image-2.1. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 ("Omni") a fuerza 1.0, y el resultado se ha cuantizado en los formatos listados. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de difusión y no de lenguaje.

La innovación técnica destacable son los LoRAs Turbo publicados por separado: uno de 8 pasos (CFG 1.0, aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0) y otro de 4 pasos (CFG 1.0). También se incluyen flujos de trabajo para ComfyUI y código de evaluación abierto en github.com/chatrlabs/omni-eval, con un estándar de benchmark reproducible para puntuaciones General SFW, GEdit-Bench de edición e identidad.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image) con el pipeline de difusión de Qwen-Image-2.1.
- Edición de imágenes (image-editing), incluyendo tareas evaluadas con GEdit-Bench.
- Generación acelerada mediante LoRA Turbo en 8 o 4 pasos con CFG 1.0.
- Ejecución en ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y en Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16).
- Variante "uncensored": sin los filtros de contenido del modelo base, orientada a generación sin restricciones temáticas.
- Conservación de identidad en edición de imágenes (según el benchmark de identidad del autor).
- No incluye capacidades de texto, razonamiento, código ni tool calling, al ser un modelo de difusión.

## Casos de uso

- Generación de imágenes en estaciones de trabajo con GPU de consumo: las variantes GGUF Q4_0 (4,20 GB) y NF4 (3,67 GB) permiten ejecutar el modelo en tarjetas de 8-12 GB de VRAM, algo inviable con los 14,23 GB en BF16.
- Edición de imágenes por lotes en pipelines de producción: la variante INT8 ConvRot o FP8 permite procesar ediciones con menor huella de memoria, integrándose en flujos de ComfyUI automatizados.
- Prototipado rápido de conceptos visuales: con el LoRA Turbo de 4 pasos y CFG 1.0 se obtienen borradores en una fracción del tiempo de los 35 pasos estándar, adecuado para iteración creativa.
- Investigación sobre modelos sin censura: útil para estudiar sesgos, seguridad y comportamiento de generadores de imágenes sin filtros, con la cautela de la licencia qwen-research.
- Evaluación comparativa de modelos de difusión: el código de omni-eval permite reproducir puntuaciones General SFW, GEdit-Bench e identidad sobre prompts propios.
- Despliegue en entornos con VRAM limitada mediante cuantización NVFP4 (4,20 GB) en ComfyUI, aceptando la menor calidad indicada por el autor.
- Fine-tuning o experimentación sobre el modelo base: al ser pesos cuantizados del transformador, sirve como punto de partida para estudiar el efecto de la cuantización en la calidad de generación.

## Benchmarks y rendimiento

El autor publica resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, así como una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos que hacen texto-a-imagen y edición. Sin embargo, los valores numéricos concretos no están incluidos en la información proporcionada. El método de evaluación está descrito en BENCHMARK_METHOD.md y el estándar en github.com/chatrlabs/omni-eval/blob/main/STANDARD.md.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 14,23 GB para el transformador; FP8 e INT8 en torno a 7,1-7,3 GB; GGUF Q8_0 7,69 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 y NVFP4 4,20 GB; NF4 3,67 GB. Hay que sumar la memoria del codificador de texto, el VAE y el procesador, que no se incluyen en este repositorio.
- GPU recomendadas: A100 o H100 para BF16 sin restricciones; RTX 4090 (24 GB) para BF16 o FP8; RTX 4080/4070 Ti (12-16 GB) para FP8, INT8 o GGUF Q6/Q5; RTX 3060/4060 (8-12 GB) para GGUF Q4 o NF4.
- Cabe en GPU de consumo: sí, en las variantes GGUF Q4_0, Q4_K_M, Q5_K_M y NF4, siempre que se añada la memoria del codificador de texto y el VAE.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16). Los GGUF también cargan en Diffusers según el autor.
- Latencia y throughput: no disponible de forma numérica; el autor indica que el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0, y que el de 4 pasos reduce aún más el coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformador) | no disponible | Si | qwen-research | Hugging Face (este repo) |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | Si | qwen-research | Hugging Face |
| Otros modelos abiertos de texto-a-imagen y edicion | no disponible | no disponible | Si | variable | segun el autor, en LEADERBOARD.md |

La información proporcionada no incluye cifras de rendimiento de los modelos comparables, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso, especialmente el comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue en producción.
- Variante "uncensored": elimina los filtros de contenido del modelo base, lo que implica riesgo de generar contenido inapropiado, ilegal o dañino; requiere moderación externa en producción.
- La cuantización NVFP4 tiene menor calidad según el propio autor (nota de calidad); la variante INT8 bitsandbytes solo es válida para edición de imágenes, no para texto-a-imagen.
- El repositorio solo contiene los pesos del transformador; sin el codificador de texto, el procesador y el VAE del modelo base, el modelo no es funcional.
- Riesgo de alucinación visual y de artefactos propios de los modelos de difusión, no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de Qwen-Image-2.1 y estar sin censura, los sesgos del modelo base pueden amplificarse.
- Idiomas soportados: no disponibles; el comportamiento multilingüe de los prompts no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni evidencia de uso en producción.
- El tamaño total del repo (93,2 GB) exige espacio de almacenamiento considerable si se descargan todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/nam194/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground de ChatR Labs: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: ./chatrlabs-omni-turbo-4step-fp32.safetensors (dentro del repositorio)
