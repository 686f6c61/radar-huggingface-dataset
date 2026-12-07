# 91ArsnL/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una compilacion cuantizada de un adaptador LoRA de rango 128 (denominado "Omni" por el autor, el usuario de Hugging Face 91ArsnL, asociado a ChatR Labs) fusionado sobre el modelo base Qwen/Qwen-Image-2.1 de Alibaba Qwen. El resultado es un modelo de difusion texto-a-imagen y edicion de imagen con el filtrado de contenido relajado, distribuido unicamente como pesos del transformer cuantizados en multiples formatos (GGUF, FP8, INT8, NF4, NVFP4 y BF16). El repositorio no incluye el text encoder, el processor ni el VAE, que deben tomarse del repositorio base.

El modelo resuelve el problema de generar y editar imagenes con menos restricciones de contenido que el modelo original, manteniendo la arquitectura de difusion de Qwen-Image-2.1. Su relevancia practica esta en la variedad de formatos de cuantizacion ofrecidos, que permiten ejecutarlo en GPUs de consumo y en ComfyUI, ademas de incluir LoRAs Turbo para reducir el numero de pasos de inferencia de 35 a 8 o 4.

El transformer tiene 7.115.124.736 parametros en safetensors y el repositorio completo ocupa 93,2 GB. La licencia es qwen-research (etiquetada como "other"), lo que condiciona el uso comercial. No se dispone de informacion sobre idiomas soportados ni de resultados de benchmarks independientes en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (base Qwen-Image-2.1) con adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 (transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, NF4 (bitsandbytes), INT8 (bitsandbytes), FP8 (torchao) |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (etiquetada como "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura de difusion de Qwen-Image-2.1, sobre la que se ha fusionado un adaptador LoRA de rango 128 ("Omni") con fuerza 1.0. Posteriormente los pesos del transformer se han cuantizado en distintos formatos. El repositorio incluye unicamente los pesos del transformer; el text encoder, el processor y el VAE deben obtenerse del repositorio base Qwen/Qwen-Image-2.1.

El autor publica actualizaciones con resultados de evaluacion en los pasos de entrenamiento 32.000 y 90.000, y ofrece LoRAs Turbo adicionales: una de 8 pasos (CFG 1.0, aproximadamente 6-7 veces mas rapida que 35 pasos con CFG 5.0) y otra de 4 pasos (CFG 1.0). Tambien ha publicado codigo de evaluacion y un estandar de benchmark en github.com/chatrlabs/omni-eval. No se detalla en la informacion disponible la composicion del dataset de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en 35 pasos con CFG 5.0, o en 8 o 4 pasos con las LoRAs Turbo y CFG 1.0.
- Edicion de imagenes (image-editing), segun la model card.
- Generacion con filtrado de contenido relajado ("uncensored").
- Ejecucion en ComfyUI y Diffusers segun el formato de pesos elegido.
- Compatibilidad con cuantizaciones para GPUs de consumo (GGUF Q4, NF4, NVFP4).
- No se documentan capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustracion conceptual en estudios creativos: el modelo produce imagenes desde descripciones textuales con 35 pasos o con las LoRAs Turbo para iteracion rapida en 8 o 4 pasos.
- Edicion de imagenes existentes: la capacidad de image-editing permite modificar imagenes de partida, util para retoque y variaciones en flujos de diseno.
- Prototipado en ComfyUI: los workflows incluidos (8 pasos Turbo, 35 pasos texto-a-imagen y edicion) permiten montar un pipeline visual sin escribir codigo.
- Despliegue en GPU de consumo: las variantes GGUF Q4_0 (4,20 GB) y NF4 (3,67 GB) permiten ejecutar el transformer en tarjetas con poca VRAM, adecuado para entornos de investigacion con hardware limitado.
- Investigacion sobre cuantizacion: la disponibilidad de hasta diez formatos distintos (GGUF, FP8, INT8, NF4, NVFP4) permite comparar calidad y rendimiento entre esquemas de cuantizacion sobre el mismo modelo.
- Generacion de contenido sin filtrado estricto: para proyectos que requieren imagenes que el modelo base rechazaria, con las advertencias legales y eticas correspondientes.

## Benchmarks y rendimiento

La model card menciona resultados publicados para los pasos de entrenamiento 32.000 y 90.000, una leaderboard comparativa y un estandar de benchmark (omni-eval), pero los valores numericos concretos no se incluyen en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun formato: BF16 14,23 GB; FP8 7,12 GB; INT8 ConvRot 7,26 GB; GGUF Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; NVFP4 4,20 GB; NF4 3,67 GB. Hay que sumar la VRAM del text encoder y el VAE, que no se incluyen en el repositorio.
- GPU recomendadas: no disponibles de forma explicita; por tamano, las variantes de 4-7 GB caben en GPUs de consumo tipo RTX 3060/4060/4090, y las BF16 requieren GPUs de 16 GB o mas.
- Cabe en GPU de consumo: si, con las variantes GGUF Q4, NF4 y NVFP4.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4) y Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes, BF16).
- Latencia y throughput: la LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapida que 35 pasos con CFG 5.0, segun el autor; no se proporcionan valores absolutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115.124.736 | no disponible | qwen-research | GGUF, safetensors (FP8, INT8, NF4, NVFP4, BF16) | Version sin filtrado, cuantizada |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | qwen-research | safetensors | Modelo base con filtrado |
| Otros modelos texto-a-imagen open source | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

## Limitaciones y advertencias

- El contenido "uncensored" implica que el modelo puede generar imagenes no aptas para todos los publicos; requiere moderacion en produccion.
- La licencia qwen-research condiciona el uso comercial; hay que revisar el archivo LICENSE antes de desplegar.
- El repositorio solo contiene el transformer; sin el text encoder, processor y VAE del modelo base el modelo no es funcional.
- La variante NVFP4 presenta menor calidad segun las notas del autor, y la INT8 de bitsandbytes solo es valida para edicion de imagen.
- Riesgo de alucinacion visual (artefactos, incoherencias) inherente a los modelos de difusion; no se documentan tasas.
- No hay informacion sobre sesgos, idiomas soportados ni limites de contexto.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validacion de la comunidad.
- Las LoRAs Turbo requieren CFG 1.0 y pasos reducidos; usarlas con otros ajustes puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/91ArsnL/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- LoRA Turbo 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
