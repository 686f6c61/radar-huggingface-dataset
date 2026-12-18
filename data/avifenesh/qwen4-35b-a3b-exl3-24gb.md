# Avifenesh/Qwen4-35B-A3B-EXL3-24GB

## Resumen

Qwen4-35B-A3B-EXL3-24GB es una cuantizacion EXL3 del modelo Qwen4-35B-A3B de Qwen, preparada por el usuario Avifenesh mediante la herramienta drinkme. Se trata de un checkpoint en formato ExLlamaV3 (exl3) disenado especificamente para caber en una unica RTX 4090 con una cache de 16.384 tokens en 16 bits, algo que el autor valida con una medicion de pico de 19.739 MiB de VRAM en el modelo principal y 20.137 MiB con dos tokens de MTP.

El modelo base es un MoE (mixture of experts) de Qwen con 35B de parametros totales y 3B activos, aunque los metadatos del Hub reportan 10.097.473.152 parametros en los pesos del repositorio (los tensores cuantizados). La cuantizacion emplea una media de 3,9833 bits por peso en los expertos enrutados y 6 bits en la cabeza de salida, mientras que el backbone, la tabla de embeddings y el drafter opcional de 4 bits provienen de la rama 4.17bpw_h5_ng8 de turboderp.

Su relevancia radica en que ofrece una alternativa de cuantizacion con menor KL divergence frente a BF16 que las propuestas de Mia v2 y turboderp en tareas de codigo, prosa y agentes, manteniendo el consumo dentro de los 24 GB de una GPU consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) |
| Parametros totales | 35B (modelo base); 10.097.473.152 en pesos cuantizados del repo |
| Parametros activos | 3B (segun denominacion A3B del modelo base) |
| Longitud de contexto | 16.384 tokens en la configuracion de ejemplo (16-bit cache) |
| Tipos de cuantizacion | EXL3: expertos enrutados a 3,9833 bits/peso de media, cabeza de salida a 6 bits, backbone y embeddings de la rama 4.17bpw_h5_ng8, drafter opcional de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ExLlamaV3 / exl3) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B de parametros totales y aproximadamente 3B activos por token. La cuantizacion se realizo con la herramienta drinkme sobre los expertos y la cabeza de salida, mientras que el resto de tensores del backbone, la tabla de embeddings y el drafter opcional de 4 bits se tomaron de la rama 4.17bpw_h5_ng8 publicada por turboderp.

Una innovacion destacable del despliegue es el mapeo desde disco de la tabla de embeddings n-gram de 20,8 GB mediante la opcion `ngram_stream_from_disk`, lo que permite cargar el modelo sin mantener esa tabla residente en RAM de host. El autor reporta tambien soporte de MTP (multi-token prediction) con dos tokens, que eleva el pico de VRAM de 19.739 MiB a 20.137 MiB en la RTX 4090. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si el modelo base paso por RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con etiquetas think (el ejemplo de la model card usa un prompt con esfuerzo de razonamiento desactivado).
- Generacion de codigo y tareas de agente, dominio en el que el autor reporta menor KL frente a BF16 que las alternativas de turboderp y Mia v2.
- Soporte de razonamiento multi-paso y flujos de agente segun la evaluacion por dominios del autor (codigo, prosa y tareas de agente).
- Capacidades multilingues: el autor menciona que turboderp obtiene mejor KL en texto multilingue (0,05512 frente a 0,06296), lo que implica que el modelo soporta varios idiomas, aunque no se detalla la lista.
- Decodificacion especulativa mediante un drafter opcional de 4 bits y MTP de dos tokens.
- No se documenta soporte explicito de tool calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en RTX 4090: el checkpoint cabe en 24 GB con cache de 16K en 16 bits, lo que permite ejecutar un MoE de 35B en una GPU consumer sin recurrir a cuantizaciones de menor calidad.
- Asistentes de codigo en estacion de trabajo: el autor reporta mejor seguimiento de BF16 en codigo que las alternativas comparadas, adecuado para autocompletado y refactorizacion local con baja latencia.
- Agentes autonomos de un solo usuario: el soporte de MTP de dos tokens y el contexto de 16K permiten cadenas de razonamiento multi-paso en local.
- Evaluacion de cuantizaciones: util como referencia para comparar KL y top-1 agreement frente a BF16 en pipelines de investigacion sobre cuantizacion de MoE.
- Prototipado de aplicaciones con presupuesto de VRAM ajustado: la carga con `ngram_stream_from_disk` reduce la RAM de host necesaria, util en equipos con SSD local y memoria limitada.
- Despliegue con ExLlamaV3 en entornos de investigacion: la integracion con la libreria exllamav3 1.7.4 permite scripting directo en Python con control fino de cache y batch.

## Benchmarks y rendimiento

El autor publica una comparativa de calidad de cuantizacion medida en una RTX PRO 6000 Blackwell con limite de allocator de PyTorch, cargando con 16K de contexto:

| Checkpoint | Cargado con 16K | Mean KL | Top-1 agreement |
|---|---:|---:|---:|
| Mia v2 24 GB | 18,97 GiB | 0,04041 | 95,14% |
| turboderp 4.17 | 19,41 GiB | 0,03573 | 95,30% |
| Este checkpoint | 19,35 GiB | 0,03504 | 95,54% |

El autor indica que su build sigue mas de cerca a BF16 en codigo, prosa y tareas de agente, mientras que turboderp obtiene mejor KL en texto multilingue (0,05512 frente a 0,06296). La evaluacion se realizo sobre 49.749 tokens de asistente extraidos de 120 conversaciones. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pico de 19.739 MiB con el modelo principal y 20.137 MiB con MTP de dos tokens en una RTX 4090, con cache de 16.384 tokens en 16 bits.
- GPU recomendadas: RTX 4090 (validada por el autor); el autor menciona tambien mediciones en RTX PRO 6000 Blackwell con un pico de 20,92 GiB de allocator de PyTorch durante el scoring.
- Cabe en GPU consumer: si, en RTX 4090 de 24 GB.
- Espacio en disco: 42 GB para la descarga; la tabla de embeddings n-gram de 20,8 GB puede mapearse desde disco o mantenerse residente en RAM de host.
- Opciones de despliegue: ExLlamaV3 1.7.4 con CUDA (libreria exllamav3); no se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles; el autor solo indica que completo 16 peticiones cortas en las pruebas de ajuste en RTX 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean KL (16K) | Top-1 agreement | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (Avifenesh) | 35B MoE / 3B activos | 16.384 | 0,03504 | 95,54% | Apache 2.0 | Hugging Face |
| Mia v2 24 GB | 35B MoE / 3B activos | 16.384 | 0,04041 | 95,14% | no disponible | Hugging Face |
| turboderp 4.17 | 35B MoE / 3B activos | 16.384 | 0,03573 | 95,30% | no disponible | Hugging Face |

Los tres son cuantizaciones EXL3 del mismo modelo base Qwen4-35B-A3B. La diferencia principal es la calidad de cuantizacion medida como KL frente a BF16 y el consumo de VRAM al cargar con 16K de contexto.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion.
- El rendimiento en texto multilingue es inferior al de la cuantizacion de turboderp (KL 0,06296 frente a 0,05512), por lo que conviene evitarlo en cargas de trabajo multilingues intensivas.
- La tabla de embeddings n-gram de 20,8 GB requiere gestion explicita: o se mapea desde disco (con penalizacion en lecturas en frio si no hay SSD local) o se mantiene en RAM de host.
- El checkpoint esta atado a ExLlamaV3 1.7.4 y a CUDA; no hay formatos GGUF ni soporte documentado para vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen4-35B-A3B debe verificarse por separado.
- El repositorio tiene 92 descargas y 0 likes, por lo que la validacion comunitaria es escasa; las mediciones provienen unicamente del autor.
- El contexto de 16.384 tokens es la configuracion validada en la model card; no se documenta si el modelo base soporta contextos mayores en este formato.

## Enlaces

- Hugging Face: https://huggingface.co/Avifenesh/Qwen4-35B-A3B-EXL3-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Rama de turboderp (4.17bpw_h5_ng8): https://huggingface.co/turboderp/Qwen4-35B-A3B-exl3/tree/4.17bpw_h5_ng8
- Checkpoint Mia v2 24 GB: https://huggingface.co/Mia-AiLab/Qwen4-35B-A3B-EXL3-v2-24GB
- Herramienta drinkme: https://github.com/avifenesh/drinkme
- Resultados RTX 4090: https://github.com/avifenesh/drinkme/blob/ef445a6efc7dc6f9cc220d18c33f8840c2c18c29/docs/results.md#rtx-4090-fit-check
- Metodo de evaluacion: https://github.com/avifenesh/drinkme/blob/main/docs/results.md#qwen4-35b-a3b
- ExLlamaV3 1.7.4: https://github.com/turboderp-org/exllamav3/tree/813d9d3f13379770e260b9178a465fcb75ddf6fc
