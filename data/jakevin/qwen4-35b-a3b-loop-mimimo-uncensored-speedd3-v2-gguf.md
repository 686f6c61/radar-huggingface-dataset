# Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF

## Resumen

Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF es una cuantizacion GGUF de un modelo derivado de la familia Qwen4 con arquitectura Mixture-of-Experts (MoE) y parametros activos de 3B sobre un total nominal de 35B, publicada por el usuario Jakevin. El modelo extiende el trunk base de 40 capas a 48 capas mediante un mecanismo de "expert-tied loop" en el que los bloques 24 a 31 reutilizan los expertos enrutados de los bloques 16 a 23, con una puerta de mezcla fijada en 1.0, y anade una cabeza MTP nativa para decodificacion especulativa. Sobre esa base se aplica una ortogonalizacion de subespacio de rechazo mediante SVD de rango 3 en las capas 15 a 38 con alpha 1.25, orientada a eliminar respuestas de rechazo.

El paquete se distribuye en dos splits GGUF (15.30 GB y 2.88 GB) mas un proyector de vision en BF16 de 902.8 MB, con un total de repo de 19.1 GB. La relevancia practica es que ofrece inferencia multimodal y decodificacion especulativa en llama.cpp estandar a partir de la build b12973, sin parches de C++, con un rendimiento medido de 509.27 tok/s en prefill y 43.27 tok/s en generacion sobre un Apple M4 Pro de 64 GB.

La licencia declarada es Apache 2.0. El modelo esta etiquetado como uncensored y abliterated, y su model card reporta 0 de 32 en un conjunto de prueba de rechazo (Refusal-32). No publicado: numero de parametros activos exactos, longitud de contexto de entrenamiento e idiomas oficialmente soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con enrutado por expertos, capas recurrentes híbridas (SSM/GDN/QSA segun la model card), bucle expert-tied en bloques 24-31 y cabeza MTP nativa en blk.48 |
| Parametros totales | 63.175.741.952 segun metadatos del Hub |
| Parametros activos | 3B nominales (A3B en el nombre del modelo); no disponible el desglose exacto |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de uso emplean -c 8192) |
| Tipos de cuantizacion | GGUF con mezcla de Q8_0, BF16, F32, IQ2_S, IQ2_XS, IQ3_XXS y una tabla PLE en Q1_0 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dividido en 2 splits (00001-of-00002 y 00002-of-00002) mas mmproj-BF16.gguf |

## Arquitectura y entrenamiento

El modelo parte de un trunk de 40 capas al que se anaden 8 capas en bucle: los bloques 24 a 31 contienen pesos densos, de router, de normalizacion y de los modulos GDN y QSA entrenados en una segunda pasada, mientras que sus expertos enrutados son copias identicas byte a byte de los expertos de los bloques 16 a 23. El gate del bucle esta fijado en 1.0. Adicionalmente, el bloque 48 actua como cabeza MTP nativa, habilitando decodificacion especulativa con `--spec-type draft-mtp --spec-draft-n-max 1`. La tabla de embeddings posicionales se almacena en un segundo split en cuantizacion Q1_0, con 1086 tensores alineados entre ambos splits.

El proceso de "abliteration" descrito consiste en una ortogonalizacion del subespacio de rechazo mediante SVD de rango 3 aplicada a las capas 15 a 38 con alpha 1.25 sobre `attn_output`, `ssm_out` y `ffn_down_shexp`, tanto en el trunk base como en los pesos de la segunda pasada. No se proporciona informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y completado con etiquetas think segun el tag `conversational`.
- Razonamiento y resolucion de problemas de tipo STEM, medido con MMLU-STEM-200 y ARC-C-200 en la model card.
- Capacidad multimodal: el proyector `mmproj-BF16.gguf` permite entrada de imagenes con `llama-mtmd-cli`.
- Decodificacion especulativa nativa mediante la cabeza MTP incluida en el bloque 48.
- Inferencia compatible con endpoints de llama.cpp estandar, marcada como `endpoints_compatible`.
- Comportamiento "uncensored" declarado: 0/32 en el conjunto Refusal-32 reportado por el autor.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Despliegue local en estaciones Apple Silicon: el modelo corre en llama.cpp sin parches y esta calibrado para un M4 Pro de 64 GB, lo que permite usarlo como asistente personal sin GPU dedicada.
- Procesamiento de imagenes en local: con `mmproj-BF16.gguf` y `llama-mtmd-cli` se pueden describir imagenes o extraer informacion de capturas en un flujo offline.
- Generacion acelerada con decodificacion especulativa: activando `--spec-type draft-mtp --spec-draft-n-max 1` se aprovecha la cabeza MTP para aumentar el throughput de generacion en escenarios de chat interactivo.
- Evaluacion comparativa de tecnicas de abliteration: el modelo y su version estandar (`Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF`) permiten contrastar el impacto de la ortogonalizacion sobre perplejidad y benchmarks, con datos medidos publicados.
- Investigacion sobre arquitecturas de bucle (looped LLM): la modificacion expert-tied de 40 a 48 capas permite estudiar el efecto de reutilizar expertos en inferencia real, con metricas de PPL y MMLU-STEM comparadas en la tabla del autor.
- Servidor HTTP local compatible con la API de llama.cpp: los ejemplos de uso (`llama-server -ngl 99 -c 8192 --port 8080`) permiten integrar el modelo en aplicaciones internas mediante endpoints estandar.
- Estudio de cuantizaciones agresivas: la mezcla de IQ2_S, IQ2_XS, IQ3_XXS y Q1_0 en un mismo artefacto sirve para analizar el compromiso entre tamano (15.30 GB + 2.88 GB) y calidad medida frente al BF16 de 117 GB.

## Benchmarks y rendimiento

Resultados reportados por el autor en Apple M4 Pro de 64 GB con llama.cpp b12973:

| Modelo | EN WT-2 20c PPL | ZH 10c PPL | MMLU-STEM-200 | ARC-C-200 | MC-400 | Refusal-32 | pp512 / tg128 |
|---|---|---|---|---|---|---|---|
| uncensored-SpeedD3-v2-16GB-GGUF (40L, 15.74 GB) | 8.4731 ± 0.323 | 11.1759 ± 0.699 | no disponible | no disponible | no disponible | 0/32 (0.0%) | 608.55 / 51.43 tok/s |
| loop-MiMiMo-SpeedD3-v2-GGUF (48L estandar) | 7.5479 ± 0.264 | 9.1800 ± 0.515 | 73.00% (146/200) | 92.50% (185/200) | 82.75% | no disponible | 505.87 / 43.50 tok/s |
| loop-MiMiMo-uncensored-48L (18.18 GB) | 7.6048 ± 0.267 (-10.25%) | 9.5285 ± 0.543 (-14.74%) | 74.00% (148/200) | 93.00% (186/200) | 83.50% | 0/32 (0.0%) | 509.27 / 43.27 tok/s |

Los datos proceden exclusivamente de la model card y del fichero `eval_receipt.json` citado en el repositorio; no se han publicado resultados independientes. No se reportan valores de MMLU completo, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada: 18.18 GB para el conjunto de dos splits GGUF mas aproximadamente 0.9 GB adicionales si se activa el proyector de vision en BF16.
- GPU recomendadas: no se documentan pruebas en GPU de forma explicita; el modelo esta medido en un Apple M4 Pro de 64 GB con memoria unificada.
- Compatibilidad con GPU de consumo: con 18.18 GB en cuantizacion mixta IQ2/IQ3/Q1_0/Q8_0, cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) y queda justo en tarjetas de 20 GB; no cabe en tarjetas de 16 GB o inferiores.
- Opciones de despliegue: llama.cpp b12973 o superior (`llama-server`, `llama-mtmd-cli`), Ollama (al ser GGUF estandar) y cualquier runtime compatible con GGUF; vLLM y TGI no estan documentados en la informacion proporcionada.
- Latencia y throughput medidos: 509.27 tok/s en prefill de 512 tokens y 43.27 tok/s en generacion de 128 tokens sobre M4 Pro con `-ngl 99`.
- No se proporcionan cifras de latencia ni throughput en GPU CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loop-MiMiMo-uncensored-SpeedD3-v2-GGUF (este) | 63.175.741.952 totales / 3B activos | no disponible | PPL EN 7.6048; MMLU-STEM 74.00%; ARC-C 93.00%; Refusal-32 0/32 | Apache 2.0 | GGUF (19.1 GB) |
| loop-MiMiMo-SpeedD3-v2-GGUF (48L estandar) | mismo base | no disponible | PPL EN 7.5479; MMLU-STEM 73.00%; ARC-C 92.50% | Apache 2.0 | GGUF |
| uncensored-SpeedD3-v2-16GB-GGUF (40L) | base 40 capas | no disponible | PPL EN 8.4731; Refusal-32 0/32 | Apache 2.0 | GGUF (15.74 GB) |
| loop-MiMiMo-BF16 | 63.175.741.952 totales | no disponible | no disponible | Apache 2.0 | BF16, 117 GB |

La comparativa con modelos externos de la misma categoria (MoE de aproximadamente 35B totales con 3B activos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta explicitamente modificado para eliminar rechazos ("uncensored" y "abliteration"); puede generar contenido que otros modelos alineados rechazarian, con implicaciones legales y de seguridad en produccion.
- La ortogonalizacion del subespacio de rechazo puede degradar capacidades generales: la propia tabla del autor muestra un aumento de perplejidad de +0.0569 en EN y +0.3485 en ZH frente a la version 48L estandar.
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad factual ni de tasas de alucinacion.
- La cuantizacion mixta con IQ2_S, IQ2_XS, IQ3_XXS y Q1_0 introduye perdida de precision no publicada en benchmarks estandar.
- La longitud de contexto real del modelo base Qwen4 no se especifica; los ejemplos usan `-c 8192`, pero no debe asumirse que este sea el maximo soportado.
- El identificador del modelo incluye "Qwen4", pero no se proporciona informacion de primera parte de Qwen que confirme el origen de los pesos base del submodelo `Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16`; conviene verificar el linaje antes de uso comercial.
- El proyector de vision se distribuye aparte y es necesario para tareas multimodales; sin el, solo funciona como modelo de texto.
- Licencia Apache 2.0 declarada en los metadatos, pero la condicion "uncensored" puede entrar en conflicto con politicas de proveedores de despliegue.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del comportamiento en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-GGUF
- Modelo base BF16: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-BF16
- Version MLX Speed-D3 v2: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-16GB-MLX
- Version MLX uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-uncensored-SpeedD3-v2-16GB-MLX
- Version GGUF 48L estandar: https://huggingface.co/Jakevin/Qwen4-35B-A3B-loop-MiMiMo-SpeedD3-v2-GGUF
- No se proporcionan papers, blogs ni demos adicionales en la informacion disponible.
