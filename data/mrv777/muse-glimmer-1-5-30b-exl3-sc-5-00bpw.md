# mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw es una cuantizacion de 5 bits por peso del modelo multimodal Muse-Glimmer-1.5-30B, publicado por el usuario mrv777. Se trata de un checkpoint derivado (relacion `quantized`) del modelo base `meta-models/Muse-Glimmer-1.5-30B`, orientado a reducir el peso en disco y en VRAM manteniendo el decodificador de texto en EXL3 y el torre de vision, adaptador y proyeccion en BF16 original.

La cuantizacion se ha realizado con la receta auto-calibrada `EXL3-SC` de ExLlamaV3 (version 1.7.4), con asignacion entera de bits por tensor (`min_k=4`), logrando 4.9997 bpw efectivos en el decodificador de texto y un `lm_head` en 6 bits. El resultado ocupa 23.3 GB en disco (21.7 GiB) repartidos en 6 shards de safetensors, e incluye la receta de calibracion, metricas de evaluacion y sumas SHA256.

Es relevante para desarrolladores que necesiten desplegar un modelo vision-language de ~30B en GPUs con VRAM limitada usando ExLlamaV3 o TensorFold, con soporte de decodificacion especulativa y entrada multimodal de imagen y video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal vision-language; decodificador de texto cuantizado en EXL3, torre de vision en BF16) |
| Parametros totales | 11.642.536.832 (metadatos del Hub); el nombre del modelo indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 `mul1` a 5.00 bpw en decodificador de texto; `lm_head` en 6 bits; embeddings, normas, torre de vision, adaptador y proyeccion en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (6 shards, 23.3 GB / 21.7 GiB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base `meta-models/Muse-Glimmer-1.5-30B` en la informacion proporcionada. La model card indica que el checkpoint es una cuantizacion EXL3 auto-calibrada del decodificador de texto, manteniendo el torre de vision, el adaptador y la proyeccion en BF16 original (`-vb 16`), y preservando parametros especificos del modelo base como `use_ij_pos_encoding` y `video_compression_ratio=4`.

El proceso de cuantizacion emplea ExLlamaV3 v1.7.4 con la secuencia `sc_trace`, `sc_measure --shaped`, `sc_optimize` y `convert.py`. Se aplica un codebook `mul1` con asignacion entera de bits por tensor (`min_k=4`, 4.9997 bpw efectivos), escalas de salida automaticas (`--out_scales auto`) y emparejamiento de bitrates entre proyecciones hermanas (`q/k/v/gate` y `gate/up`). La cabeza de salida (`lm_head`) se cuantiza a 6 bits en EXL3 `mul1`, rellenada a 202.112 filas segun el estandar de ExLlamaV3. No se detallan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagen y video (pipeline `image-text-to-text`).
- Entrada multimodal de imagen y video, con `video_compression_ratio=4` preservado del modelo base.
- Conversacion multi-turno (`conversational`).
- Compatibilidad con decodificacion especulativa mediante el modelo asistente `meta-models/Muse-Glimmer-1.5-30B-assistant`.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, thinking mode, audio o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo vision-language de gran tamano en GPUs con VRAM limitada: la cuantizacion a 5 bpw reduce el peso del decodificador de texto a 23.3 GB en disco, permitiendo cargar el modelo en GPUs de 24-48 GB con ExLlamaV3 o TensorFold.
- Analisis de imagenes en produccion: el pipeline `image-text-to-text` permite describir, clasificar o extraer informacion de imagenes manteniendo el torre de vision en BF16 para preservar la calidad visual.
- Procesamiento de video: el parametro `video_compression_ratio=4` del modelo base habilita el analisis de clips de video en flujos de indexacion o resumen automatico.
- Asistentes conversacionales multimodales: el formato `conversational` y la entrada conjunta de imagen y texto permiten construir chatbots que respondan a consultas sobre imagenes adjuntas.
- Inferencia acelerada con decodificacion especulativa: la compatibilidad con `Muse-Glimmer-1.5-30B-assistant` en TensorFold permite reducir la latencia en generacion autoregresiva.
- Evaluacion comparativa de cuantizaciones: los ficheros `calibration/recipe.yaml`, `eval_metrics.json` y `SHA256SUMS` incluidos facilitan reproducir y auditar la cuantizacion frente al modelo base BF16.
- Integracion en pipelines de investigacion: la licencia Apache-2.0 permite uso comercial y modificacion, adecuada para prototipos y despliegues internos.

## Benchmarks y rendimiento

Evaluacion de calidad sobre WikiText-2 `raw-v1` (16 x 2048):

| Checkpoint | Perplexity | Delta PPL | Mean KL | Median KL | p95 KL | Top-1 Match |
|---|---:|---:|---:|---:|---:|---:|
| Base BF16 | 6.5752 | — | — | — | — | — |
| EXL3-SC 5.00 bpw | 6.6065 | +0.0312 (+0.48%) | 0.00490 | 0.00158 | 0.01674 | 97.30% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 23.3 GB en disco (21.7 GiB); se requiere al menos esa cantidad de VRAM para cargar los pesos, mas overhead de contexto y activaciones.
- GPU recomendadas: no disponible de forma explicita; por tamano, encaja en GPUs de 24 GB (RTX 4090, A5000) con margen ajustado, y en GPUs de 40-80 GB (A100, H100) con holgura.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con margen limitado para contexto.
- Opciones de despliegue: ExLlamaV3 (>= v1.7.4) y TensorFold, con soporte opcional de decodificacion especulativa usando `Muse-Glimmer-1.5-30B-assistant`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw | 11.642.536.832 (metadatos); 30B nominal | no disponible | EXL3 + BF16 | Apache-2.0 |
| Muse-Glimmer-1.5-30B (base BF16) | no disponible | no disponible | BF16 safetensors | Apache-2.0 |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas del modelo base ni del asistente en la informacion proporcionada; la comparativa se limita a lo indicado en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; la cuantizacion introduce una degradacion medida de +0.48% en perplexity y 97.30% de Top-1 Match frente al BF16, lo que puede amplificar errores en tareas sensibles.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache-2.0, heredada del modelo base, permite uso comercial con atribucion y aviso de cambios.
- Caveats para produccion: el checkpoint solo funciona con ExLlamaV3 >= v1.7.4 y TensorFold; no es compatible con llama.cpp, Ollama, vLLM ni TGI segun la informacion disponible. El modelo base es multimodal, por lo que el despliegue debe soportar entrada de imagen y video. Los metadatos del Hub indican 11.642.536.832 parametros de pesos, en conflicto con el nombre "30B" del modelo; conviene verificar el tamano real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/mrv777/Muse-Glimmer-1.5-30B-EXL3-SC-5.00bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
