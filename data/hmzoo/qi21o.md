# hmzoo/QI21O

## Resumen

QI21O es una versión cuantizada del adaptador "Omni" (rank-128) desarrollado por ChatR Labs, fusionado sobre el modelo base Qwen/Qwen-Image-2.1 con fuerza de LoRA 1.0 y posteriormente cuantizado en múltiples formatos. Se trata de un modelo de difusión para generación de imágenes a partir de texto (text-to-image) y edición de imágenes, orientado a su uso en ComfyUI y Diffusers. El repositorio distribuye únicamente los pesos del transformer cuantizados; el codificador de texto, el procesador y el VAE deben tomarse del repositorio base.

El modelo cuenta con aproximadamente 7.115 millones de parámetros en los pesos completos según los metadatos del Hub, y el repositorio ocupa 93,2 GB debido a la inclusión de numerosas variantes de cuantización (GGUF de BF16 a Q4_0, FP8, INT8 ConvRot, NVFP4, NF4 e INT8 bitsandbytes). La licencia es "other" con nombre "qwen-research", lo que restringe el uso comercial. El modelo se presenta como "uncensored", es decir, sin filtros de contenido aplicados.

La relevancia actual radica en que ofrece variantes ligeras (desde 3,67 GB en NF4 hasta 14,23 GB en BF16) que permiten ejecutar un modelo de generación y edición de imágenes de alta calidad en GPUs de consumo, además de incluir LoRAs Turbo de 8 y 4 pasos que aceleran la inferencia entre 6 y 7 veces respecto a la configuración estándar de 35 pasos con CFG 5.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion tipo transformer (base Qwen-Image-2.1); pesos del transformer con adaptador Omni rank-128 fusionado |
| Parametros totales | 7.115.124.736 (pesos completos segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponibles |
| Licencia | other (qwen-research) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen-Image-2.1, un modelo de difusión para generación y edición de imágenes. Sobre el modelo base se ha fusionado un adaptador Omni de rango 128 (LoRA) a fuerza 1.0, y el resultado se ha cuantizado en múltiples formatos. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO, ya que la model card no los especifica.

Como innovaciones técnicas destacables, el repositorio incluye LoRAs Turbo de 8 pasos y 4 pasos (CFG 1.0) que reducen el número de pasos de inferencia de 35 (con CFG 5.0) a 8 o 4, logrando una aceleración de aproximadamente 6 a 7 veces. También se proporcionan flujos de trabajo para ComfyUI y carpetas específicas para Diffusers. El modelo se describe como "uncensored", lo que implica que no se han aplicado filtros de contenido en el ajuste.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes (image-editing).
- Ejecución en ComfyUI y Diffusers.
- Variantes cuantizadas para reducir requisitos de memoria (GGUF, FP8, INT8, NVFP4, NF4).
- LoRAs Turbo para inferencia rápida en 8 o 4 pasos.
- Modelo "uncensored": sin filtros de contenido aplicados.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Generación de imágenes en local con GPU de consumo: las variantes GGUF Q4_0 (4,20 GB) o NF4 (3,67 GB) permiten ejecutar el modelo en GPUs con 8 GB de VRAM, ideal para prototipado y creación artística sin depender de servicios en la nube.
- Edición de imágenes en flujos de trabajo de ComfyUI: el modelo soporta image-editing y se integra con los flujos de trabajo proporcionados, permitiendo modificar imágenes existentes mediante instrucciones de texto.
- Aceleración de pipelines de generación: los LoRAs Turbo de 8 y 4 pasos reducen el tiempo de inferencia entre 6 y 7 veces, adecuados para aplicaciones interactivas donde la latencia es crítica.
- Investigación en modelos de difusión sin censura: al ser "uncensored", es útil para estudiar sesgos y comportamientos de modelos de generación de imágenes sin restricciones de contenido, aunque con las advertencias legales y éticas correspondientes.
- Despliegue en entornos con memoria limitada: las variantes cuantizadas permiten ejecutar el modelo en hardware modesto, facilitando la experimentación en investigación académica.
- Integración en aplicaciones de diseño asistido: mediante Diffusers, se puede incorporar la generación y edición de imágenes en herramientas de diseño, con control sobre el número de pasos y la cuantización según los recursos disponibles.

## Benchmarks y rendimiento

La model card menciona la publicación de resultados de benchmarks para los pasos de entrenamiento 32.000 y 90.000, así como una leaderboard que compara el modelo de 8 pasos con otros modelos abiertos que realizan text-to-image e image-editing. Sin embargo, no se proporcionan los valores numéricos concretos en la información disponible. El código de evaluación y el estándar de benchmark están disponibles en github.com/chatrlabs/omni-eval.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: varía según la cuantización. BF16 requiere aproximadamente 14,23 GB solo para los pesos del transformer; FP8 e INT8 alrededor de 7,12 GB; GGUF Q4_0 y NVFP4 alrededor de 4,20 GB; NF4 alrededor de 3,67 GB. A esto hay que añadir la memoria del codificador de texto, el VAE y las activaciones, que deben obtenerse del repositorio base.
- GPU recomendadas: para BF16, GPU con 24 GB o más (RTX 4090, A100, H100). Para cuantizaciones de 4 bits, GPUs con 8-12 GB de VRAM (RTX 3060, RTX 4070, etc.) pueden ser suficientes para el transformer, aunque el codificador de texto y el VAE añaden requisitos.
- Cabe en GPU de consumo: sí, en configuraciones cuantizadas (GGUF Q4_0, NF4, NVFP4) en GPUs con 8 GB o más de VRAM.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16, GGUF).
- Latencia y throughput estimados: no se proporcionan cifras concretas, pero los LoRAs Turbo de 8 y 4 pasos ofrecen una aceleración de 6 a 7 veces respecto a 35 pasos con CFG 5.0.

## Comparativa con modelos similares

No se dispone de información suficiente para realizar una comparativa con modelos similares, ya que no se han proporcionado datos de rendimiento ni de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se dispone de información específica, pero al ser un modelo "uncensored" puede generar contenido sensible o inapropiado sin filtros.
- Riesgo de alucinación: no aplica directamente a modelos de difusión, pero puede generar imágenes que no se correspondan fielmente con el prompt.
- Limitaciones de contexto o idioma: no se dispone de información sobre idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia "qwen-research" (other) restringe el uso comercial; es necesario revisar los términos exactos en el archivo LICENSE del repositorio.
- Caveats para producción: el repositorio solo incluye los pesos del transformer cuantizados; es necesario obtener el codificador de texto, el procesador y el VAE del repositorio base Qwen/Qwen-Image-2.1. Algunas variantes (NVFP4, INT8 bitsandbytes) tienen notas de calidad que indican menor calidad o limitaciones (INT8 bitsandbytes solo para edición de imágenes). El modelo está marcado como "uncensored", lo que puede implicar riesgos legales y éticos en su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/hmzoo/QI21O
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Código de evaluación: https://github.com/chatrlabs/omni-eval
- Estándar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard (referenciado en la model card): LEADERBOARD.md (en el repositorio)
- Método de benchmark (referenciado): BENCHMARK_METHOD.md (en el repositorio)
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
