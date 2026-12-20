# Madmarkuk/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un paquete de pesos cuantizados del modelo de difusion Qwen-Image-2.1, publicado por el usuario Madmarkuk con la marca ChatR Labs. Se trata de un adaptador LoRA de rango 128 ("Omni") fusionado sobre el modelo base Qwen/Qwen-Image-2.1 a fuerza 1.0 y posteriormente cuantizado en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4). El repositorio distribuye unicamente los pesos del transformer; el text encoder, el processor y el VAE deben tomarse del repositorio base.

El modelo resuelve dos tareas de generacion de imagenes: text-to-image e image editing, con la particularidad de estar etiquetado como "uncensored" (sin filtros de contenido) y de incluir LoRAs Turbo opcionales que reducen el muestreo de 35 pasos con CFG 5.0 a 8 o 4 pasos con CFG 1.0. El repositorio pesa 93,2 GB e incluye 7.115.124.736 parametros declarados en los metadatos del Hub.

Su relevancia actual radica en que ofrece variantes cuantizadas de un modelo de difusion de gran tamano para ejecucion local en ComfyUI y Diffusers, con workflows publicados y un banco de evaluacion abierto (omni-eval) para reproducir las metricas declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) con adaptador LoRA de rango 128 fusionado sobre Qwen/Qwen-Image-2.1 |
| Parametros totales | 7.115.124.736 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0), FP8 E4M3, FP8 (torchao), INT8 ConvRot, INT8 (bitsandbytes), NVFP4, NF4 (bitsandbytes), BF16 |
| Idiomas soportados | No disponibles (el pipeline es text-to-image; el encoder de texto proviene del modelo base) |
| Licencia | qwen-research (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors, GGUF, directorios Diffusers (FP8-torchao, NF4-bnb, INT8-bnb, BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion para generacion y edicion de imagenes, derivado de Qwen/Qwen-Image-2.1. Sobre el modelo base se ha fusionado un adaptador LoRA de rango 128 denominado "Omni" a fuerza 1.0, y el resultado se ha cuantizado en distintos esquemas. El repositorio no incluye text encoder, processor ni VAE: esos componentes deben cargarse desde el repositorio base.

No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. La model card menciona resultados de entrenamiento en los pasos 32.000 y 90.000, y los archivos distribuidos corresponden al checkpoint step90000. Se publican LoRAs Turbo adicionales (8 pasos y 4 pasos, CFG 1.0) que aceleran la inferencia entre 6 y 7 veces respecto a los 35 pasos con CFG 5.0. Tambien se ha publicado codigo de evaluacion abierto en github.com/chatrlabs/omni-eval con un estandar de benchmark reproducible.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes (image editing) con el mismo modelo.
- Modo "uncensored": la model card indica que el adaptador elimina filtros de contenido, sin detallar el procedimiento.
- Aceleracion por LoRA Turbo: 8 pasos con CFG 1.0 y 4 pasos con CFG 1.0, frente a los 35 pasos con CFG 5.0 estandar.
- Integracion con ComfyUI mediante workflows publicados (8-step Turbo, 35-step text-to-image y edicion, BF16).
- Integracion con Diffusers mediante carpetas especificas para FP8 (torchao), NF4 (bitsandbytes), INT8 (bitsandbytes) y BF16.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del que soporte el text encoder del modelo base.

## Casos de uso

- Generacion de ilustraciones y concept art en local: el modelo puede ejecutarse en ComfyUI con cualquiera de los GGUF (desde Q4_0 de 4,20 GB hasta BF16 de 14,23 GB), lo que permite ajustar el compromiso entre calidad y VRAM en equipos de consumo.
- Edicion de imagenes por instruccion: el pipeline soporta image editing, de modo que puede usarse para retoques, cambios de estilo o modificaciones de escena sin reentrenar; la variante INT8 (bitsandbytes) esta indicada especificamente para edicion.
- Prototipado rapido con LoRA Turbo: con el LoRA de 8 pasos o el de 4 pasos y CFG 1.0 se reduce el coste de inferencia entre 6 y 7 veces, adecuado para iterar prompts en sesiones de diseno.
- Pipelines de generacion por lotes en servidor: las variantes FP8 e INT8 permiten servir el modelo en GPUs con menos memoria que la BF16, manteniendo el formato safetensors para Diffusers.
- Evaluacion y benchmarking reproducible: el repositorio publica omni-eval y un leaderboard, por lo que puede usarse como referencia para comparar modelos abiertos que hacen text-to-image y edicion.
- Investigacion sobre filtrado de contenido: al estar etiquetado como "uncensored", puede emplearse en estudios sobre sesgos y seguridad de modelos generativos, siempre respetando la licencia qwen-research.
- Despliegue en entornos con GPU NVIDIA de gama alta: la variante NVFP4 (4,20 GB) esta pensada para ComfyUI en hardware compatible con FP4, aunque la model card advierte de menor calidad.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, un leaderboard comparativo con otros modelos abiertos de text-to-image y edicion, y un metodo de evaluacion descrito en BENCHMARK_METHOD.md. Sin embargo, en la informacion proporcionada no se incluyen las cifras concretas de dichos benchmarks.

No se han publicado resultados numericos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del formato. GGUF Q4_0 ocupa 4,20 GB de pesos, Q4_K_M 4,47 GB, Q5_K_M 5,21 GB, Q6_K 6,00 GB, Q8_0 7,69 GB y BF16 14,23 GB. Hay que sumar la memoria del text encoder, el VAE y el resto del pipeline, que no se incluyen en este repositorio.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible. Las variantes NVFP4 requieren hardware compatible con FP4 para aprovecharse.
- Cabe en GPU de consumo: si, en principio, con las variantes GGUF Q4_0, Q4_K_M y NVFP4 (4,20 GB de pesos), siempre que se anada la memoria del resto del pipeline. No se indica una GPU concreta.
- Opciones de despliegue: ComfyUI (GGUF, FP8 E4M3, INT8 ConvRot, NVFP4 y BF16 con workflow especifico) y Diffusers (FP8 torchao, NF4 bitsandbytes, INT8 bitsandbytes y BF16).
- Latencia y throughput: no disponibles. La model card indica que el LoRA Turbo de 8 pasos es entre 6 y 7 veces mas rapido que 35 pasos con CFG 5.0, pero sin cifras absolutas.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa con cifras verificables frente a otros modelos de text-to-image y edicion. La model card referencia un leaderboard propio (LEADERBOARD.md) que compara este modelo de 8 pasos con otros modelos abiertos que hacen text-to-image e image editing, pero los valores no se incluyen en el material disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115.124.736 | No disponible | No disponible (ver leaderboard del autor) | qwen-research | Hugging Face (repo de Madmarkuk) |
| Qwen/Qwen-Image-2.1 (base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La licencia es qwen-research, no una licencia permisiva; deben revisarse las restricciones de uso comercial antes de desplegar en produccion.
- El repositorio solo contiene los pesos del transformer cuantizados: sin el text encoder, el processor y el VAE del modelo base no es funcional.
- La etiqueta "uncensored" implica ausencia de filtros de contenido, lo que conlleva riesgo de generar material inapropiado o no conforme a politicas de uso; es responsabilidad del operador aplicar controles.
- La variante NVFP4 presenta, segun la model card, menor calidad que las demas.
- La variante INT8 (bitsandbytes) esta indicada unicamente para edicion de imagenes, no para text-to-image.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible; al ser un modelo de difusion, el riesgo se traduce en artefactos visuales y sesgos en la generacion.
- No se especifican idiomas soportados ni longitud de contexto; dependen del text encoder del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de validacion por la comunidad.
- El tamano total del repositorio (93,2 GB) obliga a descargar solo los archivos necesarios, no el conjunto completo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Madmarkuk/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground: https://thechatr.ai/playground
- Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
