# jnjn/Qwen4-35B-NVFP4-Spark

## Resumen

Qwen4-35B-NVFP4-Spark es una derivacion cuantizada del checkpoint `nvidia/Qwen4-35B-NVFP4`, publicada por el usuario jnjn y orientada a la inferencia nativa con vLLM sobre NVIDIA DGX Spark (GB10, arquitectura SM121a). El modelo conserva la arquitectura Qwen4 MoE del original (con atencion QSA, capas GDN y tabla PLE/Engram) y aplica una receta de cuantizacion mixta NVFP4/MXFP8/BF16 identica a la de `jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4` (SU v0.41), con 413 entradas cuantizadas y 176 modulos ignorados en BF16.

El objetivo principal es servir el modelo en paralelo con vLLM sobre DGX Spark reduciendo el consumo de memoria UMA, manteniendo la ventana completa de 1M tokens y habilitando cache KV en NVFP4. Ademas, soporta decodificacion especulativa mediante DFlash2 (con un modelo draft companion) o MTP nativo, y capacidades de vision, video, razonamiento y tool calling.

Su relevancia actual radica en que demuestra una receta reproducible de cuantizacion de 4 bits (NVFP4) para un MoE de gran tamano en hardware Blackwell de consumo/escritorio, con verificacion de consistencia de formas frente a la receta SU (127.667 claves, 0 discrepancias) y un rendimiento de decodificacion de un solo flujo de aproximadamente 100 tok/s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion QSA, capas GDN y tabla PLE/Engram (segun configuracion de cuantizacion del modelo base) |
| Parametros totales | No disponible (el nombre indica 35B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre indica A3B, pero no verificado) |
| Longitud de contexto | 1M tokens (soporte declarado en la model card) |
| Tipos de cuantizacion | NVFP4 W4A4 (expertos MoE enrutados), NVFP4 W4A16 (lm_head, out_proj GDN, MLP de vision), MXFP8 (QSA, shared experts, in_proj_qkv/z, atencion y merger de vision), FP8-E4M3 (tabla PLE/Engram), BF16 (embeddings, norms, conv1d, router, MTP no-experto) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 43,0 GB) |

## Arquitectura y entrenamiento

La model card describe el modelo como una derivacion cuantizada del checkpoint `nvidia/Qwen4-35B-NVFP4`. La arquitectura subyacente es la de Qwen4 MoE, que segun los metadatos del esquema de cuantizacion incluye 40 capas con 256 expertos enrutados, 30 capas GDN (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`), 10 capas de self-attention QSA con indexer, expertos compartidos en 40 capas, una tabla PLE/Engram de 128 shards y un tower de vision con atencion y merger. No se proporcionan datos sobre el entrenamiento original (numero de tokens, composicion del dataset, RLHF/DPO) ni sobre innovaciones de entrenamiento.

La innovacion tecnica de esta derivacion es la receta de cuantizacion mixta: los expertos MoE enrutados y la tabla PLE/Engram se reutilizan literalmente del release de NVIDIA (formatos NVFP4 W4A4 y FP8-E4M3), mientras que el resto de modulos cuantizados se recuantizan con la receta SU (MXFP8 para QSA, shared experts y proyecciones GDN; NVFP4 W4A16 para lm_head, out_proj y MLP de vision). El resultado se verifico como identico en formas a SU en las 127.667 claves del checkpoint. Ademas, el modelo habilita cache KV en NVFP4 y decodificacion especulativa DFlash2 (plugin `qwen4-dflash-plugin`) o MTP nativo con 2 tokens especulativos.

## Capacidades

- Generacion de texto y razonamiento (el modelo declara soporte de reasoning y puntua 82,6% en GPQA Diamond).
- Vision-lenguaje: pipeline `image-text-to-text`, con tower de vision cuantizado en MXFP8/NVFP4.
- Soporte de video (etiqueta `video` en los metadatos).
- Tool calling y function calling nativo (parsers `qwen4` para tool-call y reasoning en vLLM).
- Modo de razonamiento con etiquetas think (soportado via `--reasoning-parser qwen4`).
- Decodificacion especulativa DFlash2 y MTP nativo.
- Contexto largo de hasta 1M tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales extensos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling nativo y parsers dedicados en vLLM, por lo que puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o agentes de desarrollo con llamadas a herramientas.
- Analisis de documentos largos con vision: al ser image-text-to-text y soportar video, puede procesar capturas, diagramas o fotogramas junto con texto extenso en una unica peticion.
- Agentes multi-paso: la combinacion de razonamiento, tool calling y contexto de 1M tokens permite orquestar tareas de varios pasos con estado persistente.
- Despliegue en DGX Spark para prototipado: la receta vLLM validada en GB10/SM121a con `--gpu-memory-utilization 0.35` y cache KV NVFP4 permite servir el modelo en un equipo de escritorio con memoria unificada.
- Servicio de inferencia de alto rendimiento con decodificacion especulativa: el uso de DFlash2 con 3 tokens especulativos alcanza aproximadamente 100 tok/s en decodificacion de un solo flujo, adecuado para aplicaciones interactivas.
- Evaluacion de razonamiento cientifico: con 82,6% en GPQA Diamond, es util para tareas de preguntas y respuestas de nivel avanzado en dominios cientificos.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| GPQA Diamond | 82,6% | Media de rondas con `repetition_penalty=1.1`; el base `nvidia/Qwen4-35B-NVFP4` con `repetition_penalty=1.0` obtiene 82,32% |
| Decodificacion single-stream | ~100 tok/s | Medido en DGX Spark con DFlash2 spec=3 |

La model card menciona resultados de un benchmark de rendimiento TEB (`--perf-only`, pp=2048/tg=128, runs=3) medidos el 2026-12-16 en DGX Spark con vLLM `0.35.0rc1.dev911`, pero la tabla no aparece completa en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 43,0 GB en safetensors y la receta recomienda `--gpu-memory-utilization 0.35` sobre DGX Spark (memoria unificada), lo que sugiere un consumo de memoria del orden de decenas de GB.
- GPU recomendadas: NVIDIA DGX Spark (GB10 / SM121a) es el objetivo principal y el unico hardware validado segun la model card. No se proporcionan datos para A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el modelo esta orientado a hardware Blackwell con soporte NVFP4 y requiere parches especificos para QSA y cache KV NVFP4.
- Opciones de despliegue: vLLM (nightly con build nativo SM121a desde `sunshinejnjn/qwen4-sm121a-native`), con `--kv-cache-dtype nvfp4`, `--moe-backend marlin`, `--enable-prefix-caching`, `--enable-chunked-prefill` y `--async-scheduling`. Para DFlash2 se requiere el plugin `qwen4-dflash-plugin`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 100 tok/s en decodificacion single-stream con DFlash2 spec=3; no se proporcionan cifras de latencia de prefill ni de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jnjn/Qwen4-35B-NVFP4-Spark | No disponible (nombre indica 35B totales / A3B activos) | 1M | GPQA Diamond 82,6%; ~100 tok/s single-stream | Apache 2.0 | Hugging Face, vLLM |
| nvidia/Qwen4-35B-NVFP4 | No disponible (nombre indica 35B / A3B) | No disponible | GPQA Diamond 82,32% (`repetition_penalty=1.0`) | No disponible | Hugging Face |
| jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4 (SU v0.41) | No disponible (nombre indica 35B / A3B) | No disponible | No disponible | No disponible | Hugging Face |

La derivacion de jnjn mantiene un rendimiento en GPQA Diamond practicamente identico al checkpoint de NVIDIA (82,6% frente a 82,32%) con una receta de cuantizacion que coincide en formas con SU v0.41 (127.667 claves verificadas), lo que permite intercambiar checkpoints sin cambios de layout.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta; el modelo declara modo de razonamiento, pero no hay evaluaciones de fidelidad.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; el contexto de 1M tokens se declara, pero no se detallan degradaciones en contextos extremos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card no detalla obligaciones adicionales derivadas del modelo base de NVIDIA.
- Caveats para produccion: requiere vLLM nightly con build nativo para SM121a y parches especificos para QSA y cache KV NVFP4; el plugin `qwen4-dflash-plugin` es obligatorio para el modo DFlash2 (sin el, vLLM falla con "arch not found"); la receta recomienda `--gpu-memory-utilization 0.35` y `repetition_penalty=1.1`; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir del nombre.
- El modelo esta etiquetado como version v0.1 inicial, con descargas y likes muy bajos (92 descargas, 3 likes), lo que indica poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/jnjn/Qwen4-35B-NVFP4-Spark
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Derivacion SU de referencia: https://huggingface.co/jnjn/Qwen4-35B-A3B-Spark-UC-NVFP4
- Modelo draft DFlash2: https://huggingface.co/jnjn/Qwen4-35B-A3B-Dflash2-NVFP4-vLLM-VocaTrim
- Repositorio GitHub (scripts, docs, recetas): https://github.com/sunshinejnjn/qwen4-sm121a-native
