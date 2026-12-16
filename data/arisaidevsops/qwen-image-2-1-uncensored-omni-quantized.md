# Arisaidevsops/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un paquete de pesos cuantizados del transformer de un adaptador LoRA de rango 128 ("Omni") desarrollado por ChatR Labs (publicado bajo el usuario de Hugging Face Arisaidevsops) y fusionado sobre el modelo base Qwen/Qwen-Image-2.1 a fuerza 1.0. El modelo resultante realiza generacion de imagen a partir de texto (text-to-image) y edicion de imagen, y se distribuye exclusivamente como pesos del transformer cuantizados en multiples formatos: GGUF (de BF16 a Q4_0), FP8, INT8 ConvRot, NVFP4, NF4 e INT8 con bitsandbytes.

El repositorio no incluye el text encoder, el procesador ni el VAE, que deben tomarse del repositorio base Qwen/Qwen-Image-2.1. El conjunto de pesos completos ronda los 7.115 millones de parametros segun los metadatos del Hub, y el repo completo ocupa 93,2 GB. La relevancia actual del proyecto reside en que ofrece variantes cuantizadas listas para ComfyUI y Diffusers, junto con LoRAs Turbo de 8 y 4 pasos (CFG 1.0) que reducen drasticamente el coste de inferencia frente a los 35 pasos con CFG 5.0 del flujo estandar.

La licencia declarada es "other" con nombre "qwen-research", heredada del modelo base, lo que condiciona su uso comercial. El modelo se presenta como "uncensored", es decir, sin las restricciones de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para generacion y edicion de imagen (familia Qwen-Image 2.1); detalles internos no disponibles |
| Parametros totales | 7.115.124.736 (metadatos del Hub, pesos del transformer) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 (torchao); NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 safetensors |
| Idiomas soportados | no disponible |
| Licencia | other / qwen-research (heredada de Qwen/Qwen-Image-2.1) |
| Formato de pesos | safetensors, GGUF, directorios Diffusers (FP8 torchao, NF4 bnb, INT8 bnb, BF16) |
| Pipeline | text-to-image |
| Libreria | diffusers |
| Modelo base | Qwen/Qwen-Image-2.1 |
| Tamano del repo | 93,2 GB |
| LoRAs incluidos | Turbo 8 pasos (FP32) y Turbo 4 pasos (FP32, 671 MB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 128, denominado "Omni", entrenado por ChatR Labs y fusionado sobre Qwen/Qwen-Image-2.1 a fuerza 1.0. Tras la fusion, los pesos del transformer se cuantizaron en los formatos listados. No se dispone de informacion sobre la arquitectura interna del transformer base (numero de capas, dimensiones, mecanismo de atencion), ni sobre el dataset de entrenamiento del adaptador, el numero de tokens o imagenes vistas, ni sobre el uso de tecnicas como RLHF o DPO.

La model card documenta un proceso de entrenamiento por pasos (se publicaron resultados de benchmark para los pasos 32.000 y 90.000, y los pesos distribuidos corresponden al paso 90.000). Tambien se publicaron LoRAs Turbo de 8 y 4 pasos con CFG 1.0 que permiten generar en 8 o 4 pasos en lugar de los 35 pasos con CFG 5.0 estandar; el LoRA de 8 pasos se describe como aproximadamente 6-7 veces mas rapido que el flujo de 35 pasos. El modelo se presenta como "uncensored", sin las restricciones de contenido del modelo base.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image).
- Edicion de imagen (image-editing), segun la model card y el pipeline declarado.
- Ejecucion en ComfyUI mediante archivos GGUF o safetensors cuantizados, y en Diffusers mediante directorios FP8 (torchao), NF4 e INT8 (bitsandbytes) o BF16.
- Aceleracion mediante LoRAs Turbo: 8 pasos con CFG 1.0 o 4 pasos con CFG 1.0.
- Variante "uncensored" sin filtros de contenido del modelo original.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio; se trata de un modelo de generacion de imagen.

## Casos de uso

- Generacion de imagenes en produccion con ComfyUI: usar cualquiera de los GGUF (de Q4_0 a BF16) como unico archivo para los flujos de text-to-image y edicion, cargando el text encoder, el procesador y el VAE desde el repositorio base Qwen/Qwen-Image-2.1.
- Edicion de imagenes con requisitos de memoria reducidos: emplear el build NF4 (bitsandbytes, 3,67 GB) o GGUF Q4_0 (4,20 GB) en Diffusers o ComfyUI para editar imagenes en GPUs de gama media.
- Pipelines de generacion rapida: combinar un build cuantizado con el LoRA Turbo de 8 pasos (CFG 1.0) para obtener aproximadamente 6-7 veces mas velocidad que el flujo estandar de 35 pasos con CFG 5.0, adecuado para prototipado interactivo.
- Generacion en 4 pasos: usar el LoRA Turbo de 4 pasos (671 MB, FP32) sobre un build cuantizado para escenarios de baja latencia donde la calidad sea secundaria.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece el mismo checkpoint en GGUF, FP8, INT8 ConvRot, NVFP4, NF4 e INT8, lo que permite comparar calidad y rendimiento entre esquemas de cuantizacion con el codigo de evaluacion publicado en github.com/chatrlabs/omni-eval.
- Reproduccion de benchmarks: utilizar el estandar de benchmark publicado (STANDARD.md) y los jueces del repositorio omni-eval para evaluar General SFW, GEdit-Bench e identidad sobre prompts propios.
- Generacion de contenido sin filtros: el ajuste "uncensored" permite generar imagenes que el modelo base rechazaria, sujeto a las restricciones de la licencia qwen-research.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark publicados para los pasos 32.000 y 90.000, un leaderboard comparativo con otros modelos abiertos que hacen text-to-image y edicion de imagen, y un metodo de benchmark documentado (BENCHMARK_METHOD.md), pero los valores numericos no aparecen en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del build del transformer y de los componentes adicionales (text encoder, VAE) que se cargan desde el modelo base. Los pesos del transformer van de 3,67 GB (NF4) a 14,23 GB (BF16).
- GPU recomendadas: no disponibles en la informacion proporcionada. Los builds NVFP4 y FP8 estan orientados a GPUs con soporte de esos formatos; los GGUF y NF4/INT8 son compatibles con GPUs consumer de gama media.
- Cabe en GPU consumer: si, con los builds de menor tamano (GGUF Q4_0 4,20 GB, NF4 3,67 GB, NVFP4 4,20 GB), sumando la memoria del text encoder y del VAE.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4, BF16) y Diffusers (GGUF, FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16).
- Latencia y throughput: el LoRA Turbo de 8 pasos (CFG 1.0) se describe como aproximadamente 6-7 veces mas rapido que el flujo de 35 pasos con CFG 5.0; no se proporcionan cifras absolutas de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de datos numericos de modelos comparables en la informacion proporcionada. La model card menciona un leaderboard propio que compara el modelo de 8 pasos con otros modelos abiertos que realizan text-to-image y edicion de imagen, pero los valores no estan incluidos en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7,115 M (transformer) | no disponible | no disponible | qwen-research | Hugging Face (repo de 93,2 GB, 0 descargas, 1 like) |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | no disponible | qwen-research | Hugging Face |
| Otros modelos abiertos de text-to-image y edicion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other" con nombre "qwen-research": las restricciones de uso comercial se heredan del modelo base y deben consultarse en el archivo LICENSE del repositorio antes de cualquier despliegue en produccion.
- El repositorio solo contiene los pesos cuantizados del transformer; sin el text encoder, el procesador y el VAE del repositorio base Qwen/Qwen-Image-2.1 el modelo no es funcional.
- La variante "uncensored" elimina los filtros de contenido del modelo original, lo que implica riesgos legales y de reputacion en aplicaciones publicas.
- El build NVFP4 se documenta con menor calidad ("lower quality"), y el build INT8 con bitsandbytes solo es valido para edicion de imagen.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, idiomas soportados ni limitaciones de resolucion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no hay evidencia de uso comunitario ni validacion independiente.
- Los pesos corresponden al paso de entrenamiento 90.000; no se dispone de datos comparativos de calidad frente al paso 32.000 en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Arisaidevsops/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- ChatR AI: https://thechatr.ai
- Codigo de evaluacion y estandar de benchmark: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
