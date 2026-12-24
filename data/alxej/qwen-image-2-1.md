# Alxej/Qwen-Image-2.1

## Resumen

Alxej/Qwen-Image-2.1 es un repositorio de pesos cuantizados derivado de Qwen/Qwen-Image-2.1, un modelo de difusion para generacion de imagenes a partir de texto y edicion de imagenes. El autor, Alxej, publica unicamente los pesos del transformer cuantizados en multiples formatos (GGUF, FP8, INT8, NVFP4, NF4), pensados para su uso en ComfyUI y Diffusers. El text encoder, el processor y el VAE no estan incluidos y deben tomarse del repositorio base de Qwen.

El repositorio se presenta como una variante "uncensored" con un adaptador LoRA de rango 128 fusionado a fuerza 1.0 sobre Qwen/Qwen-Image-2.1 antes de cuantizar, segun la model card heredada del proyecto ChatR Labs. Incluye LoRAs Turbo de 4 y 8 pasos con CFG 1.0 que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0 del flujo estandar. El tamano del repositorio es de 187.0 GB, aunque cada archivo individual de pesos ocupa entre 5 y 14 GB segun la cuantizacion.

Es relevante ahora porque permite ejecutar un modelo de generacion y edicion de imagenes de gran calidad en hardware de consumo mediante cuantizaciones agresivas (Q4_K_M, NF4, NVFP4) y flujos de pocos pasos. No obstante, la licencia qwen-research y la ausencia de datos tecnicos detallados en la informacion disponible obligan a extremar la cautela antes de un uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) para text-to-image e image editing; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M), FP8, INT8 ConvRot, NVFP4 (ComfyUI); FP8 (torchao), NF4, INT8 (bitsandbytes) para Diffusers |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las indicaciones de prompt se asumen en ingles y otros idiomas, sin datos confirmados) |
| Licencia | qwen-research (etiqueta "other") |
| Formato de pesos | GGUF, safetensors (Diffusers), con layout de 297 tensores en GGUF |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de Qwen/Qwen-Image-2.1 y que estos pesos son el resultado de fusionar un adaptador LoRA de rango 128 ("Omni") a fuerza 1.0 sobre el transformer base y cuantizarlo posteriormente. No se detalla la arquitectura interna del transformer (tipo de atencion, numero de bloques, dimensiones ocultas), ni el numero de tokens de entrenamiento, ni la composicion del dataset. Tampoco se confirma el uso de RLHF o DPO, algo poco habitual en modelos de difusion y no documentado aqui.

El proyecto ChatR Labs del que procede la model card publica resultados de evaluacion para los pasos de entrenamiento 32.000 y 90.000, asi como un banco de pruebas estandarizado (omni-eval) con evaluacion de calidad general, edicion (GEdit-Bench) e identidad. Se ofrecen LoRAs Turbo de 8 pasos (aproximadamente 6-7 veces mas rapidas que 35 pasos con CFG 5.0) y de 4 pasos con CFG 1.0, que reducen el numero de evaluaciones del transformer por imagen.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image) en flujos de 8 a 35 pasos.
- Edicion de imagenes (image editing) con instrucciones textuales.
- Variante "uncensored" con menos filtros de seguridad en la generacion, segun la model card.
- Integracion con ComfyUI mediante workflows proporcionados (er_sde sampler, simple scheduler).
- Integracion con Diffusers mediante formatos FP8 (torchao), NF4 e INT8 (bitsandbytes).
- Aceleracion con LoRAs Turbo de 4 y 8 pasos (CFG 1.0).
- Evaluacion reproducible con el codigo y el estandar omni-eval publicados por ChatR Labs.
- No dispone de capacidades de vision ni de generacion de lenguaje: es un modelo de difusion.

## Casos de uso

- Generacion de imagenes en ComfyUI en GPUs de consumo: cargando el GGUF Q4_K_M (5,21 GB) o Q5_K_M (5,21-6,0 GB) junto con el text encoder y el VAE del repo base, se obtienen imagenes en 8 pasos con el LoRA Turbo en GPUs de 12-16 GB de VRAM.
- Edicion de imagenes iterativa en produccion creativa: el modelo soporta edicion guiada por prompt y los workflows de ComfyUI permiten encadenar ediciones manteniendo coherencia de identidad, evaluada por el banco GEdit-Bench del proyecto.
- Prototipado de assets para videojuegos y marketing: con cuantizacion NF4 o FP8 en Diffusers se puede integrar en pipelines Python con generacion por lotes para banners, iconos o conceptos.
- Generacion de imagenes para investigacion academica en modelos de difusion: los formatos FP8 e INT8 permiten ejecutar experimentos en estaciones de trabajo con A100/H100, y el estandar omni-eval permite comparar resultados frente a otros modelos abiertos.
- Edicion de fotografias sin filtros de contenido en entornos controlados: la variante "uncensored" puede usarse para casos editoriales o artisticos donde los filtros estandar bloquean prompts legitimos, siempre que se cumpla la licencia.
- Reduccion de costes de inferencia: los LoRAs Turbo de 4 y 8 pasos reducen 4-9 veces el numero de evaluaciones del transformer frente al flujo de 35 pasos, lo que abarata el despliegue en produccion a cambio de cierta perdida de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion proporcionada. La model card menciona la existencia de resultados para los pasos 32.000 y 90.000, un leaderboard comparando el modelo de 8 pasos con otros modelos abiertos de text-to-image y edicion, y el codigo de evaluacion en github.com/chatrlabs/omni-eval, pero no se incluyen los valores numericos concretos (FID, CLIP score, GEdit-Bench, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer: aproximadamente 14,2 GB en BF16, 7,7 GB en Q8_0, 6,0 GB en Q6_K, 5,2 GB en Q5_K_M y Q4_K_M, segun los tamanos de archivo de la model card. Hay que sumar la memoria del text encoder y del VAE, que no se incluyen en este repositorio.
- GPU recomendadas: A100 80 GB o H100 para BF16 y FP8 en produccion; L4/A10G con 24 GB para FP8 o INT8; RTX 4090 24 GB para Q8_0 y FP8; RTX 3090 y RTX 4080 (16 GB) para Q6_K y Q5_K_M; RTX 4060 Ti 16 GB o RTX 3060 12 GB para Q4_K_M con flujos de pocos pasos.
- Cabe en GPU de consumo con cuantizaciones Q4_K_M, Q5_K_M, Q6_K, NF4 y NVFP4, siempre que se anada la memoria del text encoder y VAE.
- Opciones de despliegue: ComfyUI (GGUF y FP8, workflows incluidos), Diffusers (FP8 torchao, NF4 e INT8 bitsandbytes), backend GGUF de ComfyUI o Diffusers.
- Latencia y throughput: no disponible de forma numerica. La model card indica que el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapido que el flujo de 35 pasos con CFG 5.0.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Alxej/Qwen-Image-2.1 | Difusion (cuantizado) | no disponible | no disponible | no disponible | qwen-research | Hugging Face (cuantizaciones GGUF/FP8/INT8/NVFP4/NF4) |
| Qwen/Qwen-Image-2.1 | Difusion (base) | no disponible | no disponible | no disponible | qwen-research | Hugging Face (repositorio base) |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized | Difusion (cuantizado, proyecto original) | no disponible | no disponible | Leaderboard propio y resultados en la model card | no disponible en la informacion | Hugging Face |
| chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1 | LoRA | rango 128 | no disponible | no disponible | no disponible en la informacion | Hugging Face |

No se dispone de datos numericos de comparacion con otras familias de modelos (FLUX, SDXL, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia es qwen-research, una licencia de investigacion de Qwen: no permite uso comercial general sin autorizacion expresa. Verificar el archivo LICENSE antes de cualquier despliegue en produccion.
- Es una variante "uncensored": el filtrado de seguridad es menor que el del modelo base, lo que implica riesgo de generar contenido inapropiado o ilegal segun jurisdiccion y obligaciones de compliance.
- El repositorio contiene solo el transformer cuantizado. Sin el text encoder, el processor y el VAE del repositorio base el modelo no puede ejecutarse; hay que descargarlos por separado.
- El tamano de 187,0 GB del repositorio completo puede exceder el espacio disponible en estaciones de trabajo; conviene descargar solo el archivo de cuantizacion necesario.
- Las cuantizaciones agresivas (Q4_K_M, NF4, NVFP4) pueden degradar la fidelidad de prompts y la calidad de edicion; el autor no publica metricas de degradacion por cuantizacion.
- No se documentan sesgos, idiomas soportados ni datos de entrenamiento, lo que dificulta evaluar riesgos de representacion.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar detalles anatomicos o textuales incorrectos incluso en el modelo base; la variante "uncensored" no elimina este comportamiento.
- El proyecto tiene 0 descargas y 0 likes en el momento de la consulta, lo que no aporta evidencia de uso en comunidad.
- La actualizacion mas reciente de la model card corresponde a finales de diciembre de 2026; conviene revisar el repositorio base para posibles cambios de licencia o version.

## Enlaces

- Repositorio principal: https://huggingface.co/Alxej/Qwen-Image-2.1
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Repositorio original cuantizado (ChatR Labs): https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Repositorio de LoRAs: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1
- Playground: https://thechatr.ai/playground
- Sitio de Chatr AI: https://thechatr.ai
- Codigo de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- Leaderboard y metodo de benchmark (en el repo original): LEADERBOARD.md y BENCHMARK_METHOD.md
