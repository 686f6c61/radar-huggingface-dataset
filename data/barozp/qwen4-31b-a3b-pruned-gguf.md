# barozp/Qwen4-31B-A3B-Pruned-GGUF

## Resumen

Qwen4-31B-A3B-Pruned-GGUF es una versión podada y cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario barozp en Hugging Face. Se trata de un modelo de arquitectura Mixture of Experts (MoE) al que se le han eliminado 38 de sus 256 expertos enrutados por capa, conservando 218 en cada una (un 14,8 % menos de expertos), lo que da como resultado 30.991.996.800 parámetros totales frente a los 35B del original. Los pesos se distribuyen en formato GGUF para su uso con llama.cpp.

La relevancia de esta ficha radica en que el autor no se limita a cuantizar: aplica poda de expertos sobre los quants dinámicos de Unsloth, recortando el router para que coincida, sin reentrenar, fusionar ni recuantizar los tensores conservados. Cada tensor mantiene el tipo de cuantización y los bytes originales de Unsloth. El resultado es una familia de ficheros (29B, 31B y 33B según expertos conservados) pensada para ajustarse a GPUs de consumo de 10, 12 y 16 GB de VRAM.

El modelo se apoya además en una tabla n-gram (denominada "engram" en el repositorio) que permanece fuera de la GPU, mapeada en memoria desde disco y cargada con la opción `--ple` de llama.cpp. La licencia es Apache 2.0 y el repositorio acumula 7.553 descargas desde su creación el 5 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer, derivada de Qwen4-35B-A3B |
| Parametros totales | 30.991.996.800 (30,99 B) |
| Parametros activos | 3B (heredado de la nomenclatura A3B del modelo base; no confirmado en la informacion disponible) |
| Longitud de contexto | 16k y 32k documentados en las mediciones de VRAM; contexto maximo nativo no disponible |
| Tipos de cuantizacion | IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S (backbone); IQ4_NL y Q2_0 para la tabla engram |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 256 expertos enrutados por capa, de los cuales se activa un subconjunto por token (el sufijo A3B sugiere unos 3B de parámetros activos). Esta variante podada conserva 218 expertos por capa y elimina 38, lo que reduce el total a 30,99B de parámetros. El proceso de poda no incluye fine-tuning, merging ni recuantización: se parte de los quants dinámicos GGUF de Unsloth y se recortan los tensores de los expertos eliminados, ajustando el router para que coincida con la nueva cardinalidad.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La innovación técnica destacable de esta publicación es doble: por un lado, la poda selectiva de expertos aplicada directamente sobre cuants ya existentes, lo que permite generar variantes de menor tamaño sin pasar por un proceso de entrenamiento; por otro, el uso de una tabla n-gram externa (engram) que se mantiene fuera de la VRAM, mapeada desde disco y leída bajo demanda mediante `--ple`. El autor reporta métricas de calidad frente a los quants de Unsloth del mismo tamaño usando KLD sobre un conjunto sellado de GovReport y MMLU-Pro sobre 3.000 y 12.032 ítems.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento y respuesta a preguntas evaluados mediante MMLU-Pro (el modelo completo, en Q8_0, obtiene 79,33 sobre los 3.000 ítems de la criba y 79,01 sobre los 12.032 ítems).
- Razonamiento matemático evaluado con GSM8K (el autor indica que el resultado está empatado con el fichero comparable de Unsloth).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se detallan.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Integración con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).

## Casos de uso

- Despliegue en GPU de consumo de 10 GB: el fichero 29B IQ1_M (9,0 GB) deja 1.134 MiB libres en una tarjeta de 10 GB a 16k de contexto con caché KV q8_0, lo que permite ejecutar un MoE de ~30B en hardware de gama media.
- Despliegue en GPU de 12 GB: los ficheros 33B IQ2_XXS (10,41 GB, pico de 10.398 MiB) y 31B IQ2_XS (11,36 GB, pico de 11.302 MiB) caben en una tarjeta de 12 GB a 16k de contexto, según mediciones en Colab CUDA.
- Despliegue en GPU de 16 GB: el fichero 33B IQ2_S (12,80 GB) y el 31B IQ2_XS a 32k de contexto (pico de 11.546 MiB) encajan en tarjetas de 16 GB, habilitando conversaciones de contexto largo.
- Sustitución de cuants de Unsloth en pipelines existentes de llama.cpp: al conservar el tipo de cuantización y los bytes de cada tensor, el modelo se puede intercambiar por los ficheros originales sin cambiar la configuración de inferencia, salvo la carga de la tabla engram con `--ple`.
- Evaluación comparativa de estrategias de poda: investigadores pueden reproducir las mediciones de KLD y MMLU-Pro del autor frente a los cuants de Unsloth y frente a los ficheros de Poindexter-Labs Lite para estudiar el impacto de eliminar expertos.
- Experimentación con tablas n-gram externas: el uso del fichero engram (IQ4_NL de 11,5 GB o Q2_0 de 5,8 GB) mapeado desde disco permite probar técnicas de memoria externa sin consumir VRAM adicional.
- Prototipado de asistentes conversacionales en entornos con VRAM limitada, aprovechando la ventana de 16k-32k para diálogos multi-turno.

## Benchmarks y rendimiento

El autor publica mediciones propias de MMLU-Pro y KLD. La tabla siguiente recoge los datos disponibles; las puntuaciones son sobre 100 y la diferencia es la del modelo propio menos Unsloth, con intervalo de confianza bootstrap pareado al 95 %.

| Metrica | Este modelo | Unsloth comparable | Diferencia |
|---|---|---|---|
| MMLU-Pro 3.000 items, 29B IQ1_M | 71,40 | 72,37 (UD-IQ1_S) | −0,97 [−2,50, +0,53] |
| MMLU-Pro 3.000 items, 33B IQ2_XXS | 74,37 | 75,70 (UD-IQ1_M) | −1,33 [−2,67, +0,00] |
| MMLU-Pro 3.000 items, 33B IQ2_S | 76,33 | 78,10 (UD-IQ2_XS) | −1,77 [−3,07, −0,50] |
| MMLU-Pro 3.000 items, 31B IQ2_XXS | no disponible | 75,70 (UD-IQ1_M) | −1,40 [−2,77, −0,07] |
| MMLU-Pro 3.000 items, 31B IQ2_XS | no disponible | 78,10 (UD-IQ2_XXS) | −1,47 [−2,80, −0,17] |
| KLD, 29B IQ1_M | 0,1968 | 0,1905 | mayor en este modelo |
| KLD, 33B IQ2_XXS | 0,1380 | 0,1490 (UD-IQ1_M) | menor en este modelo |
| KLD, 33B IQ2_S | 0,1020 | 0,0959 (UD-IQ2_XS) | mayor en este modelo |
| KLD, 31B IQ2_XXS | 0,1547 | 0,1490 (UD-IQ1_M) | mayor en este modelo |
| KLD, 31B IQ2_XS | 0,1363 | 0,1189 (UD-IQ2_XXS) | mayor en este modelo |

El modelo completo en Q8_0 (ggml-org) obtiene 79,33 sobre los 3.000 ítems y 79,01 sobre los 12.032 ítems de MMLU-Pro. El autor señala que el fichero 31B IQ2_XXS tiene una victoria medida en MMLU-Pro sobre el UD-IQ1_S de Unsloth en el conjunto de 12.032 ítems, con GSM8K empatado. No se publican resultados de HumanEval ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (backbone, a 16k de contexto con caché KV q8_0, medido en Colab CUDA):
  - 29B IQ1_M: 9,0 GB de fichero, pico de 9.106 MiB; cabe en 10 GB.
  - 33B IQ2_XXS: 10,41 GB, pico de 10.398 MiB; cabe en 12 GB.
  - 33B IQ2_S: 12,80 GB, pico de 12.654 MiB; cabe en 16 GB.
  - 31B IQ2_XXS: 10,41 GB, pico de 10.398 MiB; cabe en 12 GB.
  - 31B IQ2_XS: 11,36 GB, pico de 11.302 MiB a 16k y 11.546 MiB a 32k; cabe en 12 GB a 16k y en 16 GB a 32k.
- Regla de ajuste del autor: una tarjeta admite el modelo si el pico de VRAM medido es como máximo sus MiB menos 768 (reservados para sistema operativo y escritorio).
- GPU recomendadas: tarjetas de 10, 12 y 16 GB de VRAM según el fichero elegido. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, en tarjetas de 10, 12 y 16 GB con los ficheros correspondientes. Las mediciones se hicieron en Colab CUDA, no en las tarjetas reales.
- La tabla engram (IQ4_NL de 11,5 GB o Q2_0 de 5,8 GB) no consume VRAM: llama.cpp la mapea desde disco y se carga con `--ple`.
- Opciones de despliegue: llama.cpp (librería declarada) y endpoints compatibles. No se detallan vLLM, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU-Pro / KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-31B-A3B-Pruned (este, 218 expertos) | 30,99 B | 16k-32k documentado | Ver tabla de benchmarks | Apache 2.0 | GGUF en HF |
| Qwen4-33B-A3B-Pruned (230 expertos) | no disponible | 16k-32k documentado | IQ2_XXS con KLD 0,1380 | Apache 2.0 | GGUF en HF |
| Qwen4-29B-A3B-Pruned (205 expertos) | no disponible | 16k-32k documentado | IQ1_M con MMLU-Pro 71,40 | Apache 2.0 | GGUF en HF |
| Unsloth Qwen4-35B-A3B-GGUF (sin podar) | 35 B | no disponible | MMLU-Pro 72,37-78,10 según fichero | Apache 2.0 | GGUF en HF |
| Poindexter-Labs Lite (224 expertos, UD-IQ2_XXS) | no disponible | no disponible | KLD inferior al IQ2_XXS de este repo (3,6σ) | no disponible | GGUF en HF |

El autor indica que el fichero 33B IQ2_XXS es 0,48 GB más pequeño que el 31B IQ2_XS de este mismo repositorio, con KLD empatado y mayor retención en la "Gate 1". También advierte que el fichero de Poindexter-Labs Lite tiene menor KLD en el conjunto sellado, con un backbone 0,22 GB mayor y una descarga más pequeña.

## Limitaciones y advertencias

- La poda de expertos degrada la calidad respecto al modelo completo: las diferencias de MMLU-Pro frente a Unsloth son negativas en la mayoría de comparaciones, con intervalos que en varios casos excluyen el cero.
- El KLD de este modelo es superior al de Unsloth en los ficheros 29B IQ1_M, 33B IQ2_S, 31B IQ2_XXS y 31B IQ2_XS, lo que indica mayor divergencia respecto al modelo original.
- Las mediciones de VRAM se realizaron en Colab CUDA, no en las tarjetas de destino; el ajuste real puede variar.
- El fichero 31B IQ2_XS a 32k de contexto requiere una tarjeta de 16 GB (pico de 11.546 MiB), no de 12 GB.
- La tabla engram debe descargarse por separado y cargarse con `--ple`; sin ella el modelo no funciona según lo previsto por el autor.
- No se dispone de información sobre sesgos, riesgo de alucinación, idiomas soportados ni capacidades de tool calling o agentes.
- La licencia Apache 2.0 permite uso comercial, pero se desconoce si el modelo base Qwen4-35B-A3B impone restricciones adicionales.
- El autor advierte de que el fichero Poindexter-Labs Lite es superior en KLD a este tamaño, por lo que conviene comparar antes de elegir.
- No se han publicado datos de latencia ni throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-GGUF
- Repositorio hermano 33B: https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF
- Repositorio hermano 29B: https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF
- Variante uncensored 31B: https://huggingface.co/barozp/Qwen4-31B-A3B-Pruned-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quants de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Fichero IQ1_M (29B): https://huggingface.co/barozp/Qwen4-29B-A3B-Pruned-GGUF/blob/main/Qwen4-29B-A3B-Pruned-IQ1_M.gguf
- Fichero IQ2_XXS (33B): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF/blob/main/Qwen4-33B-A3B-Pruned-IQ2_XXS.gguf
- Fichero IQ2_S (33B): https://huggingface.co/barozp/Qwen4-33B-A3B-Pruned-GGUF/blob/main/Qwen4-33B-A3B-Pruned-IQ2_S.gguf
