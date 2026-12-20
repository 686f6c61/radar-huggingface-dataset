# aRetroPanda/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es una build cuantizada del adaptador "Omni" de ChatR Labs (rank 128) fusionado sobre el modelo base Qwen/Qwen-Image-2.1, un modelo de difusion texto-a-imagen y edicion de imagen. El autor del repositorio, aRetroPanda, distribuye unicamente los pesos del transformer cuantizados; el text encoder, el processor y el VAE deben tomarse del repositorio base. El modelo se publica en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4 y BF16) para ComfyUI y Diffusers.

La propuesta del modelo es ofrecer generacion de imagen y edicion de imagen en un mismo pipeline con un adaptador que elimina filtros de contenido (etiqueta "uncensored"), pensado para entornos de investigacion y despliegue local. La cuantizacion permite ejecutar el transformer en GPUs de consumo con huellas de memoria de entre 3,67 GB y 14,23 GB segun el formato, lo que resulta relevante para quien quiere experimentar con modelos de difusion de 7.115 millones de parametros sin infraestructura de centro de datos.

El repositorio incluye LoRAs Turbo de 8 y 4 pasos con CFG 1.0 que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0 estandar, junto con workflows de ComfyUI y codigo de evaluacion abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) basado en Qwen-Image-2.1 con adaptador LoRA Omni rank 128 fusionado |
| Parametros totales | 7.115.124.736 (pesos del transformer, metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, INT8 ConvRot, NVFP4, FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes), BF16 |
| Idiomas soportados | No disponible |
| Licencia | qwen-research (etiqueta "other") |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion derivado de Qwen/Qwen-Image-2.1. Sobre el modelo base se fusiona un adaptador LoRA "Omni" de rango 128 a fuerza 1.0, que habilita tanto generacion texto-a-imagen como edicion de imagen en un mismo checkpoint. Posteriormente los pesos del transformer se cuantizan a distintos formatos para reducir el uso de memoria y acelerar la inferencia. El text encoder, el processor y el VAE no estan incluidos en este repositorio y deben cargarse desde el repositorio base.

El autor publica resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, y el repositorio incluye LoRAs Turbo de 8 pasos y 4 pasos con CFG 1.0. Segun la model card, el LoRA de 8 pasos es aproximadamente 6-7 veces mas rapido que la configuracion estandar de 35 pasos con CFG 5.0. No se dispone de informacion detallada sobre el dataset de entrenamiento, el numero de tokens de imagen o si se emplearon tecnicas de refinamiento por preferencias.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes guiada por instrucciones (image-editing).
- Modo "uncensored": el adaptador Omni elimina filtros de contenido del modelo base.
- Inferencia acelerada mediante LoRAs Turbo de 8 y 4 pasos con CFG 1.0.
- Compatibilidad con ComfyUI (via GGUF, FP8, INT8 ConvRot, NVFP4 y BF16) y con Diffusers (via FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes y BF16).
- Soporte de cuantizacion en multiples precisiones para ajustar calidad y memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multimodalidad de entrada adicional.

## Casos de uso

- Generacion de imagenes en local en GPU de consumo: usando los GGUF Q4_0 (4,20 GB) o Q4_K_M (4,47 GB) el transformer cabe en tarjetas de 8 GB de VRAM, permitiendo experimentar con un modelo de 7.115 millones de parametros sin infraestructura dedicada.
- Edicion de imagenes en pipelines de diseno: el modelo soporta edicion guiada por instrucciones, util para retoques iterativos en flujos de trabajo de ComfyUI con los workflows publicados por el autor.
- Prototipado rapido con LoRA Turbo de 4 pasos: con CFG 1.0 y 4 pasos de muestreo se reduce drasticamente el tiempo por imagen, adecuado para exploracion de prompts y generacion de variaciones.
- Investigacion sobre modelos sin filtros de contenido: el adaptador "uncensored" permite estudiar el comportamiento de modelos de difusion sin restricciones de contenido, util en entornos academicos controlados.
- Despliegue en ComfyUI para artistas tecnicos: los formatos FP8 E4M3 (7,12 GB) e INT8 ConvRot (7,26 GB) ofrecen un equilibrio entre calidad y memoria para estaciones de trabajo con 12-16 GB de VRAM.
- Evaluacion reproducible de modelos de difusion: el autor publica codigo de evaluacion abierto (omni-eval) y un estandar de benchmark, lo que permite reproducir las puntuaciones de edicion e identidad en prompts propios.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona la existencia de un leaderboard y de resultados para los pasos 32.000 y 90.000, asi como un estandar de evaluacion en github.com/chatrlabs/omni-eval, pero no incluye cifras concretas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para el transformer segun formato: BF16 14,23 GB; FP8/INT8 7,12-7,26 GB; GGUF Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; NF4 3,67 GB; NVFP4 4,20 GB.
- La VRAM total necesaria es mayor, ya que el text encoder, el processor y el VAE se cargan desde el repositorio base y no estan incluidos en este repo.
- GPU recomendadas: el formato BF16 requiere GPUs de 24 GB o mas (RTX 4090, A100, H100). Los formatos FP8/INT8 son adecuados para GPUs de 12-16 GB. Los GGUF Q4 y NF4 permiten ejecucion en GPUs de 8 GB.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB con GGUF Q4_0/Q4_K_M o NF4, y en 12-16 GB con FP8/INT8.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4, BF16), Diffusers (FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes, BF16). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de difusion.
- Latencia y throughput: el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0; el LoRA de 4 pasos reduce aun mas el coste. No se proporcionan cifras absolutas de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformer) | No disponible | qwen-research | Hugging Face (133 descargas) |
| Qwen/Qwen-Image-2.1 (base) | No disponible en la informacion | No disponible | No disponible | Hugging Face |
| Otros modelos texto-a-imagen de la misma categoria | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar parametros, contexto o rendimiento con alternativas concretas como Flux, SDXL o modelos equivalentes de la familia Qwen-Image. El autor menciona un leaderboard comparativo con otros modelos abiertos que hacen texto-a-imagen y edicion, pero no se incluyen cifras en la informacion disponible.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de cualquier despliegue en produccion.
- El modelo esta etiquetado como "uncensored": elimina filtros de contenido, lo que implica riesgos legales y eticos segun la jurisdiccion y el caso de uso.
- Solo se distribuyen los pesos del transformer; el text encoder, el processor y el VAE deben obtenerse del repositorio base, lo que anade dependencias y complejidad de despliegue.
- La cuantizacion NVFP4 presenta menor calidad segun la model card; el formato INT8 (bitsandbytes) solo funciona para edicion de imagen.
- Riesgo de alucinacion visual y artefactos propios de modelos de difusion, especialmente en formatos muy cuantizados (Q4_0, NF4).
- No se documentan sesgos conocidos ni idiomas soportados; la informacion sobre sesgos es no disponible.
- El repositorio tiene 133 descargas y 0 likes, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- No se dispone de informacion sobre el dataset de entrenamiento, por lo que no se pueden evaluar sesgos de datos ni cobertura de dominios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aRetroPanda/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
