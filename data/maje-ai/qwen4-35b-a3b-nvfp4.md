# Maje-AI/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion comunitaria en formato NVFP4 del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen (Alibaba). La publica el usuario Maje-AI mediante NVIDIA Model Optimizer (ModelOpt) 0.48.0, aplicando la receta que NVIDIA empleo para el modelo hermano Qwen3.8-Flash-Next-NVFP4. El objetivo es reducir el peso del checkpoint de unos 106 GB en BF16 a 43,7 GiB, permitiendo su despliegue en hardware con memoria unificada como la DGX Spark (GB10).

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales y aproximadamente 3.000 millones de parametros activos por token (segun la nomenclatura A3B). Incorpora atencion lineal, expertos compartidos, hiper-conexiones, un codificador de vision y un cabezal MTP (multi-token prediction) para decodificacion especulativa. El pipeline declarado es image-text-to-text, por lo que admite entradas multimodales.

La relevancia de esta ficha radica en que demuestra que es posible servir un modelo MoE de gran tamano con contexto de hasta 1.048.576 tokens en una unica GPU Blackwell de consumo profesional, manteniendo calidad cercana al modelo original: en GPQA Diamond obtiene 88,4 frente a los 86,9 reportados por Qwen para la version BF16. Es, sin embargo, una cuantizacion no oficial, sin aval de NVIDIA ni de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, expertos compartidos, hiper-conexiones y cabezal MTP; incluye codificador de vision |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (nomenclatura A3B) |
| Longitud de contexto | Hasta 1.048.576 tokens (configurado con `--max-model-len 1048576` en vLLM) |
| Tipos de cuantizacion | NVFP4 W4A4 para expertos MoE enrutados (grupo 16, escalas estaticas por bloque via MSE, activaciones dinamicas); FP8 E4M3 para el embedding n-gram PLE; BF16 para atencion, expertos compartidos, routers, hiper-conexiones, embeddings, `lm_head`, cabezal MTP y codificador de vision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con configuracion ModelOpt `MIXED_PRECISION`; tamano del repo 46,9 GB, pesos 43,7 GiB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados por capa, expertos compartidos, mecanismos de atencion lineal combinados con atencion completa, hiper-conexiones y un cabezal MTP que permite decodificacion especulativa. El checkpoint cuantizado conserva en BF16 todos los componentes sensibles (atencion, routers, expertos compartidos, embeddings, `lm_head`, cabezal MTP y codificador de vision) y solo cuantiza a NVFP4 los expertos enrutados, que concentran la mayor parte de los parametros.

La cuantizacion se realizo con ModelOpt 0.48.0 mediante post-training quantization (PTQ). Las escalas de pesos de los expertos se obtuvieron con busqueda MSE y barrido de candidatos de escala FP8 por bloque; las activaciones usan escalas dinamicas NVFP4 por grupo de 16 elementos, con una escala global FP32 estatica por tensor calculada a partir del amax de calibracion. La calibracion empleo 1.024 muestras de `abisee/cnn_dailymail` y 1.024 de `nvidia/Nemotron-Post-Training-Dataset-v2` (divisiones stem, chat, math y code), con longitud 512 y batch 1, lo que supone 2.048 pasadas hacia delante y aproximadamente 2,4 horas en una GB10. El embedding n-gram PLE se convirtio a FP8 E4M3 fuera de ModelOpt con una escala por tensor `amax/448` y un error RMS relativo del 2,64%. No se aplico RLHF ni DPO en esta fase: es una cuantizacion del modelo ya entrenado.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con soporte de `reasoning_effort` (incluido `xhigh`) y parser de razonamiento `qwen4`.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador de vision conservado en BF16.
- Generacion de codigo y matematicas, con divisiones especificas de calibracion para estos dominios.
- Tool calling y function calling nativos, con `--enable-auto-tool-choice` y `--tool-call-parser qwen4` en vLLM.
- Razonamiento multi-paso y uso como agente, favorecido por el contexto de hasta 1M tokens.
- Decodificacion especulativa mediante cabezal MTP, con longitud media de aceptacion de aproximadamente 2,1 tokens con 3 tokens especulativos.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Etiquetas think para separar el razonamiento de la respuesta final, gestionadas por el parser de vLLM.

## Casos de uso

- Atencion al cliente automatizada: con 1.048.576 tokens de contexto y cache KV de aproximadamente 2,95 millones de tokens, el modelo puede mantener conversaciones multi-turno muy largas y consultar historiales completos sin truncar.
- Analisis de documentos extensos con imagenes: al aceptar entrada image-text-to-text, permite procesar informes, facturas o articulos escaneados junto con su texto en una sola pasada.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y explicacion de errores de compilacion.
- Agentes autonomas de varios pasos: el modo thinking con `reasoning_effort=xhigh` y el contexto de 1M tokens lo hacen adecuado para tareas que requieren planificacion prolongada y acumulacion de estado.
- Razonamiento cientifico y tecnico: su rendimiento en GPQA Diamond (88,4) lo situa como candidato para asistencia en dominios de posgrado, con la cautela de verificar siempre las respuestas.
- Despliegue en hardware de borde o unico nodo: con 43,7 GiB de pesos y KV cache en FP8, cabe en una DGX Spark (121 GiB de memoria unificada) o en GPUs Blackwell con suficiente VRAM, reduciendo costes de infraestructura frente al modelo BF16.
- Resumen y sintesis de corpus largos: la calibracion incluyo `cnn_dailymail`, y el contexto extendido permite resumir libros o transcripciones completas en una sola llamada.

## Benchmarks y rendimiento

| Modelo | GPQA Diamond |
|---|---|
| Qwen/Qwen4-35B-A3B (BF16, reportado por Qwen) | 86,9 |
| Maje-AI/Qwen4-35B-A3B-NVFP4 (esta cuantizacion) | 88,4 (175/198) |

La evaluacion se realizo con `reasoning_effort=xhigh`, `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0`, `presence_penalty=0`, `repetition_penalty=1.0` y `max_tokens=393216`, con el prompt de multiple choice de simple-evals y el `encoding_qwen4.py` original. No hubo preguntas sin responder ni truncadas. La longitud media de finalizacion fue de 9.426 tokens (mediana 1.494, maximo 180.087). Es una unica ejecucion pass@1 con una muestra por pregunta, por lo que la varianza entre ejecuciones no se ha caracterizado. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 43,7 GiB de pesos en NVFP4; el checkpoint completo ocupa 46,9 GB en disco. Con `gpu-memory-utilization 0.80` en una GB10 de 121 GiB se obtiene una cache KV de aproximadamente 2,95 millones de tokens.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) validada por el autor; cualquier GPU Blackwell con soporte NVFP4 y al menos 48-64 GB de memoria para pesos y cache. No se ha validado en A100 ni H100, que carecen de soporte nativo NVFP4.
- Cabe en GPU de consumo: si, en tarjetas Blackwell con memoria suficiente, como la DGX Spark (121 GiB unificados). No se garantiza en RTX 4090 (Ada Lovelace, sin NVFP4 nativo).
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4`, `--quantization modelopt`, `--trust-remote-code`, `--kv-cache-dtype fp8`, `--enable-prefix-caching`, `--reasoning-parser qwen4`, `--enable-auto-tool-choice --tool-call-parser qwen4` y configuracion especulativa MTP con 3 tokens. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles de forma absoluta; se conoce una longitud media de aceptacion MTP de aproximadamente 2,1 con 3 tokens especulativos, y un tiempo de calibracion de 2,4 horas en una GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maje-AI/Qwen4-35B-A3B-NVFP4 | 56,8B totales, ~3B activos | 1.048.576 | 88,4 | Apache 2.0 | Comunidad, Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | 1.048.576 | 86,9 | Apache 2.0 | Oficial, Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | No disponible | No disponible | No disponible | No disponible | Oficial NVIDIA, Hugging Face |

La comparativa con otros modelos de la misma categoria (por ejemplo, alternativas MoE de ~30-60B parametros totales con pocos activos) no esta disponible en la informacion proporcionada. El referente mas directo es el propio modelo base BF16, del que esta cuantizacion difiere en precision pero no en arquitectura.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de Maje-AI, no una release oficial de NVIDIA ni de Qwen; no hay garantia de soporte ni de recetas reproducibles por parte de los autores originales.
- La cuantizacion NVFP4 de los expertos introduce perdida de precision; aunque GPQA Diamond mejora ligeramente en esta evaluacion, no se han publicado resultados en otras tareas (codigo, matematicas, vision) que confirmen la ausencia de degradacion.
- El benchmark se basa en una unica ejecucion pass@1 con una muestra por pregunta; la varianza no esta caracterizada y el resultado debe tomarse con cautela.
- El embedding n-gram PLE en FP8 tiene un error RMS relativo del 2,64%, lo que puede afectar a tareas sensibles a representaciones lexicas finas.
- Requiere hardware Blackwell con soporte NVFP4; no es desplegable en GPUs Ampere o Ada sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen4-35B-A3B conviene verificar los terminos del modelo base y de los datasets de calibracion (`cnn_dailymail`, `nvidia/Nemotron-Post-Training-Dataset-v2`).
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado en modo thinking con generaciones muy largas (hasta 180.087 tokens observados en una sola respuesta).
- Idiomas soportados no documentados en la informacion disponible; el rendimiento fuera del ingles y el chino no esta verificado.
- El uso de `--trust-remote-code` implica ejecutar codigo del repositorio; conviene auditar `encoding_qwen4.py` antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Maje-AI/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de referencia NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- NVIDIA Model Optimizer (ModelOpt): https://github.com/NVIDIA/Model-Optimizer
- Dataset de calibracion CNN/DailyMail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibracion Nemotron: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
