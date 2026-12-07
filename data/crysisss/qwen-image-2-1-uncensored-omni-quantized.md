# crysisss/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilación de pesos cuantizados del modelo de difusión Qwen-Image-2.1 de Alibaba Qwen, publicada por el usuario crysisss bajo el paraguas de ChatR Labs. No se trata de un modelo entrenado desde cero, sino de un adaptador LoRA de rango 128 (denominado Omni) fusionado sobre los pesos base a fuerza 1.0 y posteriormente cuantizado en múltiples formatos. El resultado es un modelo de texto-a-imagen y edición de imágenes que elimina los filtros de contenido del modelo original.

La relevancia de esta ficha radica en que ofrece, en un único repositorio, un abanico amplio de formatos de cuantización (GGUF de BF16 a Q4_0, FP8 E4M3, INT8 ConvRot, NVFP4, NF4 e INT8 de bitsandbytes) pensados tanto para ComfyUI como para Diffusers, lo que facilita el despliegue en hardware muy diverso. El transformer cuantizado ronda los 7.115 millones de parámetros, con un tamaño de repositorio de 93,2 GB que incluye todas las variantes.

Es importante subrayar que el repositorio solo contiene los pesos del transformer cuantizado: el text encoder, el processor y el VAE no están incluidos y deben tomarse del repositorio base Qwen/Qwen-Image-2.1. La licencia es qwen-research, lo que restringe el uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión (text-to-image e image-editing) basado en Qwen-Image-2.1 con adaptador LoRA Omni rango 128 fusionado |
| Parámetros totales | 7.115.124.736 (transformer) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 (torchao); NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo de difusión para generación y edición de imágenes. Sobre él se ha fusionado un adaptador LoRA de rango 128 (Omni) a fuerza 1.0, y el conjunto resultante se ha cuantizado. El repositorio no documenta el proceso de entrenamiento del adaptador (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que esos datos no están disponibles.

La innovación técnica destacable de esta compilación es la variedad de esquemas de cuantización ofrecidos y la inclusión de LoRAs Turbo que reducen el número de pasos de inferencia: un Turbo LoRA de 8 pasos con CFG 1.0 (aproximadamente 6-7 veces más rápido que 35 pasos con CFG 5.0) y un Turbo LoRA de 4 pasos con CFG 1.0. También se publican flujos de trabajo para ComfyUI y código de evaluación en el repositorio omni-eval de GitHub. Los pesos publicados corresponden al paso de entrenamiento 90.000 (step90000).

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes (image-editing).
- Generación acelerada mediante LoRAs Turbo de 8 y 4 pasos.
- Ejecución en ComfyUI y en Diffusers según el formato elegido.
- Variante "uncensored": elimina los filtros de contenido del modelo base.
- Capacidades multilingües: no disponibles.
- Soporte de tool calling / function calling: no aplica (modelo de imagen).
- Soporte de agentes y razonamiento multi-paso: no aplica.

## Casos de uso

- Generación de ilustraciones conceptuales: el modelo produce imágenes a partir de descripciones textuales, útil para prototipado visual rápido en estudios de diseño.
- Edición y retoque de imágenes existentes: la capacidad de image-editing permite modificar imágenes de partida mediante instrucciones, adecuada para flujos de postproducción.
- Despliegue en hardware de consumo: las variantes GGUF Q4_0 (4,20 GB) y NF4 (3,67 GB) permiten ejecutar el modelo en GPUs con poca VRAM a través de ComfyUI o Diffusers.
- Automatización de pipelines de contenido: con los LoRAs Turbo de 4-8 pasos se puede integrar la generación en procesos por lotes donde la latencia importa.
- Investigación sobre cuantización: el repositorio sirve como banco de pruebas para comparar calidad entre FP8, INT8, NVFP4, NF4 y GGUF en un mismo modelo.
- Creación de contenido sin restricciones de filtro: la variante uncensored está orientada a usos donde el modelo base rechazaría ciertas peticiones, siempre dentro del marco legal aplicable.

## Benchmarks y rendimiento

La model card menciona la publicación de una tabla de clasificación (LEADERBOARD.md) que compara el modelo de 8 pasos con otros modelos abiertos que hacen text-to-image e image-editing, así como una metodología de benchmark (BENCHMARK_METHOD.md) y resultados para los pasos 32.000 y 90.000. Sin embargo, en la información proporcionada no se incluyen las cifras concretas de esos benchmarks.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del formato. BF16 requiere aproximadamente 14,23 GB solo para el transformer; Q8_0 unos 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; FP8 E4M3 7,12 GB; INT8 ConvRot 7,26 GB; NVFP4 4,20 GB; NF4 3,67 GB. Hay que sumar la memoria del text encoder, processor y VAE del repositorio base.
- GPU recomendadas: no disponible de forma explícita; por tamaño, las variantes Q4 y NF4 caben en GPUs de consumo con 8 GB o más, mientras que BF16 requiere GPUs de 24 GB o superiores.
- Cabe en GPU de consumo: sí, con las variantes GGUF Q4/Q5/Q6 y NF4.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4, BF16) y Diffusers (GGUF, FP8 torchao, NF4, INT8 bitsandbytes, BF16).
- Latencia y throughput: los LoRAs Turbo de 8 pasos son aproximadamente 6-7 veces más rápidos que 35 pasos con CFG 5.0; el de 4 pasos es aún más rápido. No se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformer) | no disponible | benchmarks publicados sin cifras en la información | qwen-research | Hugging Face (crysisss) |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | referencia del adaptador | qwen-research | Hugging Face (Qwen) |
| Otros modelos abiertos de text-to-image e image-editing | no disponible | no disponible | comparados en LEADERBOARD.md | no disponible | no disponible |

No se dispone de datos numéricos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- La licencia qwen-research restringe el uso comercial; es necesario revisar el archivo LICENSE antes de cualquier despliegue productivo.
- El repositorio solo incluye los pesos del transformer cuantizado; sin el text encoder, processor y VAE del repositorio base el modelo no es funcional.
- La variante NVFP4 tiene menor calidad según la propia model card.
- La variante INT8 de bitsandbytes está indicada únicamente para edición de imágenes, no para text-to-image.
- La variante "uncensored" elimina los filtros del modelo base, lo que implica riesgo de generar contenido inapropiado o no deseado; el usuario asume la responsabilidad legal y ética.
- Riesgo de sesgos y alucinaciones visuales inherente a los modelos de difusión; no se documentan evaluaciones de sesgo.
- Los benchmarks publicados no incluyen cifras en la información disponible, por lo que no se puede verificar el rendimiento de forma independiente.
- El modelo se publicó con 0 descargas y 0 likes, sin validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/crysisss/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- LoRA Turbo de 4 pasos: ./chatrlabs-omni-turbo-4step-fp32.safetensors (ruta relativa dentro del repositorio)
- Tabla de clasificación: LEADERBOARD.md (dentro del repositorio)
- Metodología de benchmark: BENCHMARK_METHOD.md (dentro del repositorio)
