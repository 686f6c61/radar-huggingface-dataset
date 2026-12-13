# Jejdjjeidi/Qwen-Image-2.1-Uncensored-Omni-Quantized

## Resumen

Qwen-Image-2.1-Uncensored-Omni-Quantized es un conjunto de pesos cuantizados del transformer de un modelo de difusion texto-a-imagen e imagen-a-imagen, derivado de Qwen/Qwen-Image-2.1 mediante la fusion de un adaptador LoRA de rango 128 (denominado "Omni") a fuerza 1.0 y posterior cuantizacion. Lo publica el usuario Jejdjjeidi bajo la marca ChatR Labs, y su proposito declarado es ofrecer generacion de imagenes y edicion de imagenes sin los filtros de contenido del modelo base, en formatos que caben en GPUs de consumo.

El repositorio no contiene un modelo completo: solo incluye los pesos del transformer cuantizado en multiples formatos (GGUF de BF16 a Q4_0, FP8 E4M3, INT8 ConvRot, NVFP4, NF4, INT8 bitsandbytes y BF16 safetensors). El text encoder, el processor y el VAE deben tomarse del repositorio base Qwen/Qwen-Image-2.1. El transformer tiene 7.115.124.736 parametros y el repositorio ocupa 93,2 GB en total.

Su relevancia practica es doble: por un lado demuestra un pipeline de cuantizacion amplio (hasta Q4_0 y NF4) para un modelo de difusion de ~7.100 millones de parametros, lo que permite ejecutarlo en hardware de consumo; por otro, incorpora LoRAs Turbo de 8 y 4 pasos con CFG 1.0 que reducen el coste de inferencia frente a los 35 pasos con CFG 5.0 del flujo estandar. La licencia es qwen-research, lo que condiciona seriamente el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion (text-to-image e image-editing) derivado de Qwen-Image-2.1 con adaptador LoRA rango 128 fusionado |
| Parametros totales | 7.115.124.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_0; FP8 E4M3; INT8 ConvRot; NVFP4; FP8 (torchao); NF4 (bitsandbytes); INT8 (bitsandbytes); BF16 |
| Idiomas soportados | no disponible |
| Licencia | qwen-research (license: other) |
| Formato de pesos | safetensors (BF16, FP8, INT8, NVFP4) y GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen-Image-2.1 es un modelo de difusion para generacion y edicion de imagenes. Sobre el se entreno un adaptador LoRA de rango 128 ("Omni") que, segun la model card, se fusiono a fuerza 1.0 en los pesos del transformer y despues se cuantizo. El repositorio solo distribuye ese transformer; el resto de componentes (text encoder, processor, VAE) se heredan del modelo base.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La model card menciona resultados de benchmark para los pasos de entrenamiento 32.000 y 90.000, y los pesos publicados corresponden al paso 90.000. Se incluyen LoRAs Turbo adicionales de 8 pasos y 4 pasos (CFG 1.0) entrenados sobre estos pesos, que reducen el numero de pasos de muestreo de 35 a 8 o 4. Tambien se publica codigo de evaluacion y un estandar de benchmark en el repositorio omni-eval.

## Capacidades

- Generacion de imagenes a partir de texto (text-to-image).
- Edicion de imagenes (image-editing), incluyendo preservacion de identidad segun la evaluacion declarada.
- Muestreo acelerado con LoRA Turbo: 8 pasos o 4 pasos con CFG 1.0, frente a 35 pasos con CFG 5.0.
- Despliegue en ComfyUI mediante workflows incluidos (text-to-image y edicion, 8 pasos y 35 pasos) y en Diffusers.
- Variantes de cuantizacion para distintos presupuestos de VRAM, desde BF16 (14,23 GB) hasta NF4 (3,67 GB).
- Variante "uncensored": el autor declara ausencia de filtros de contenido del modelo base.
- Soporte de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Prototipado rapido de generacion de imagenes en una RTX 4090 o similar: usar la variante GGUF Q4_K_M (4,47 GB) o FP8 (7,12 GB) en ComfyUI permite iterar sobre prompts con un solo fichero y los workflows incluidos.
- Edicion de imagenes por lotes en un pipeline de Diffusers: cargar los pesos NF4 (3,67 GB) o FP8 torchao junto al VAE y text encoder del modelo base para aplicar ediciones sobre un catalogo de imagenes con requisitos de VRAM reducidos.
- Generacion de alta velocidad en produccion: aplicar el LoRA Turbo de 8 pasos o 4 pasos con CFG 1.0 reduce el coste por imagen aproximadamente 6-7 veces frente a 35 pasos con CFG 5.0, adecuado para servicios con muchas peticiones.
- Investigacion sobre cuantizacion de modelos de difusion: el repositorio ofrece el mismo checkpoint en GGUF, FP8, INT8 ConvRot, NVFP4, NF4 e INT8 bitsandbytes, lo que permite comparar calidad y latencia entre esquemas sobre un modelo identico.
- Creacion de contenido artistico sin restricciones de filtrado: el autor declara el modelo como "uncensored", orientado a flujos creativos donde los filtros del modelo base resultan limitantes (con las advertencias legales de la seccion de limitaciones).
- Evaluacion reproducible de modelos de imagen: el codigo y el estandar de benchmark publicados en omni-eval permiten reproducir las puntuaciones General SFW, GEdit-Bench e identidad y compararlas con otros modelos abiertos.

## Benchmarks y rendimiento

La model card menciona resultados de benchmark para los pasos 32.000 y 90.000, una tabla comparativa (LEADERBOARD.md) frente a otros modelos abiertos de text-to-image y edicion, y puntuaciones General SFW, GEdit-Bench e identidad. Sin embargo, los valores numericos concretos no estan incluidos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el transformer segun variante: BF16 14,23 GB; FP8 7,12 GB; INT8 ConvRot 7,26 GB; Q8_0 7,69 GB; Q6_K 6,00 GB; Q5_K_M 5,21 GB; Q4_K_M 4,47 GB; Q4_0 4,20 GB; NVFP4 4,20 GB; NF4 3,67 GB. Hay que sumar la VRAM del text encoder, el VAE y el processor del modelo base.
- GPU recomendadas: A100 o H100 para BF16 y lotes grandes; RTX 4090 (24 GB) para FP8, INT8 o GGUF de alta calidad; GPUs de 8-12 GB para Q4_K_M, Q4_0 o NF4, con margen limitado para el resto de componentes.
- Cabe en GPU de consumo: si, en tarjetas de 12-24 GB con las variantes cuantizadas; las variantes Q4 y NF4 apuntan a 8-12 GB.
- Opciones de despliegue: ComfyUI (GGUF, FP8, INT8 ConvRot, NVFP4 y BF16 con workflow), Diffusers (FP8 torchao, NF4, INT8 bitsandbytes, BF16 y GGUF).
- Latencia y throughput: la model card indica que el LoRA Turbo de 8 pasos es aproximadamente 6-7 veces mas rapido que 35 pasos con CFG 5.0; no se aportan cifras absolutas de latencia ni de imagenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Edicion de imagen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-2.1-Uncensored-Omni-Quantized | 7.115 M (transformer) | no disponible | si | qwen-research | Hugging Face, ComfyUI, Diffusers |
| Qwen/Qwen-Image-2.1 (base) | no disponible | no disponible | si (segun model card) | qwen-research | Hugging Face |
| Otros modelos abiertos de text-to-image y edicion | no disponible | no disponible | no disponible | no disponible | recogidos en LEADERBOARD.md del autor |

La model card referencia una tabla comparativa propia (LEADERBOARD.md) con otros modelos abiertos que hacen text-to-image y edicion, pero los datos concretos no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es imprescindible revisar el fichero LICENSE antes de cualquier despliegue en produccion.
- El repositorio no incluye text encoder, processor ni VAE; sin ellos el modelo no es funcional por si solo.
- La etiqueta "uncensored" implica ausencia de filtros de contenido: riesgo de generar material no apto, con implicaciones legales y reputacionales en servicios publicos.
- La variante NVFP4 presenta, segun el autor, menor calidad que el resto.
- La variante INT8 bitsandbytes esta limitada a edicion de imagen segun las notas de calidad del autor.
- Riesgo de alucinacion visual y de artefactos inherente a los modelos de difusion; no se documentan tasas de fallo.
- No hay informacion sobre sesgos demograficos, idiomas soportados ni robustez multilingue de los prompts.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en la misma fecha; no hay evidencia de uso en produccion.
- Los benchmarks propios del autor no se han podido verificar con los valores numericos en la informacion disponible.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Jejdjjeidi/Qwen-Image-2.1-Uncensored-Omni-Quantized
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Playground del autor: https://thechatr.ai/playground
- Sitio del autor: https://thechatr.ai
- Codigo y estandar de evaluacion: https://github.com/chatrlabs/omni-eval
- Estandar de benchmark: https://github.com/chatrlabs/omni-eval/blob/main/STANDARD.md
- LoRA Turbo de 8 pasos: https://huggingface.co/chatrlabs/Qwen-Image-2.1-Uncensored-Omni-LoRA-v0.1/blob/main/chatrlabs-omni-turbo-8step-fp32.safetensors
