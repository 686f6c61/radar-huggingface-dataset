# Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix

## Resumen

Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix es una variante fine-tuned del modelo cuantizado ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound, a su vez derivado de Qwen/Qwen4-35B-A3B, un transformer Mixture-of-Experts (MoE) de aproximadamente 35.000 millones de parametros totales con unos 3.000 millones activos por token. El autor ha fusionado (merged) un LoRA de bajo rango (rank 2) en el tensor `lm_head.weight` para corregir un problema concreto: la generacion de texto en ruso contaminado con palabras en alfabeto mixto (cirilico y latino) y caracteres chinos insertados aleatoriamente.

La relevancia de esta variante radica en que mantiene el perfil de despliegue del modelo original —inferencia en una unica GPU de 24 GB con vLLM 0.36.0, cuantizacion W4A16 con AutoRound y formato compressed-tensors— mientras reduce drasticamente las anomalias linguisticas: en 11.759 respuestas rusas de MMLU-ProX, las respuestas con caracteres chinos caen de 511 a 8 (todas legitimas) y las palabras con escritura mixta de 599 a 9, con una perdida de precision en ruso de solo 0,6 puntos porcentuales (74,5 % a 73,9 %).

Es un modelo de generacion de texto multilingue (ruso e ingles) publicado bajo licencia Apache 2.0, orientado a entornos de produccion con recursos de GPU limitados y a desarrolladores que necesitan respuestas en ruso limpias sin cambiar la infraestructura de despliegue existente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), Qwen4 (`qwen4_moe`) |
| Parametros totales | ~35.000 millones (según el nombre del modelo; alcance del recuento de parametros sin verificar) |
| Parametros activos | ~3.000 millones (según el nombre del modelo; no verificado) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de despliegue documentada (`--max-model-len 65536`); se indica busqueda de hecho en texto de 24.000 tokens como verificada |
| Tipos de cuantizacion | INT4 W4A16 (pesos de 4 bits, activaciones de 16 bits), generada con AutoRound y empaquetada en formato compressed-tensors |
| Idiomas soportados | Ruso (`ru`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 52,6 GB, 4 shards; el tensor modificado es `lm_head.weight` en `model-00004-of-00004.safetensors`) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de tipo Mixture-of-Experts identificado en los tags como `qwen4_moe` y asociado a la familia Qwen4. El modelo parte de Qwen/Qwen4-35B-A3B, una variante MoE con unos 35.000 millones de parametros totales y 3.000 millones activos por token, que activa solo un subconjunto de expertos por token para reducir el coste computacional. Sobre esa base, ultimaterex aplico una cuantizacion INT4 W4A16 mediante AutoRound, empaquetada en formato compressed-tensors para su uso directo con vLLM.

El ajuste especifico de esta variante se limita a un unico tensor: Globus-AI fusiono un LoRA de rank 2 (Russian Fix LoRA) en `lm_head.weight` de ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound (revision `4ffea364`), dejando el resto de pesos, el tamano del repositorio y los requisitos de hardware sin cambios. Se trata de una correccion sobre la capa de salida del vocabulario (output projection), no de un reentrenamiento de la red. No se documentan en la informacion disponible detalles del numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base uso RLHF o DPO.

El despliegue recomendado por el autor usa vLLM con `--kv-cache-dtype fp8`, `--enable-prefix-caching`, offload a disco del modulo Engram (`--engram-config.disk_offload true`), parser de tool calling y de razonamiento especificos de Qwen4, y el modo de razonamiento desactivable por peticion mediante `enable_thinking` a false. El repositorio conserva scripts del modelo original, incluido `launch.sh` con MTP (decodificacion especulativa), aunque el autor indica que no se ha probado MTP con la correccion.

## Capacidades

- Generacion de texto en ruso e ingles con reduccion de artefactos de escritura (mixta y hanzi) respecto al modelo base.
- Razonamiento multi-paso activable o desactivable por peticion (modo thinking, etiquetas think; controlado via `chat_template_kwargs.enable_thinking`).
- Generacion de codigo (verificada con Python por el autor en pruebas manuales).
- Traduccion al ingles (verificada en pruebas manuales).
- Tool calling / function calling con parser `qwen4` habilitado en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Salida estructurada en JSON conforme a esquema (verificada en pruebas manuales).
- Capacidades multimodales: procesamiento de imagenes en prompts (`--limit-mm-per-prompt '{"image":4,"video":0}'`), aunque el autor solo reporta una verificacion puntual; video deshabilitado en la configuracion documentada.
- Recuperacion de hecho en contexto largo (verificada con textos de 24.000 tokens).
- Capacidades multilingues ampliadas respecto al modelo base en lo que respecta a la pureza del ruso; no se ha verificado en detalle ucraniano, bielorruso ni kazajo.

## Casos de uso

- Atencion al cliente automatizada en ruso: el modelo mantiene conversaciones multi-turno con el modo de razonamiento activado o desactivado y, gracias a la correccion en `lm_head`, evita la aparicion de caracteres chinos o palabras con escritura mixta que degradan la calidad percibida del texto en produccion.
- Generacion de contenido editorial en ruso: redaccion de articulos, resumenes y respuestas FAQ con menor probabilidad de contaminacion con caracteres de otros alfabetos; util en pipelines de publicacion automatica donde una inspeccion humana de cada salida resulta costosa.
- Asistente de codigo en entornos con GPU de 24 GB: el autor verifico la generacion de codigo en Python; el modelo puede servir de backend en herramientas tipo IDE o bots internos a traves de vLLM con tool calling y parser de razonamiento de Qwen4.
- Extraccion estructurada de informacion: uso combinado de salida JSON conforme a esquema y de tool calling para convertir documentos o consultas en registros estructurados; adecuado para tareas en ruso donde el modelo original producia salidas mal formadas.
- Analisis de documentos largos en ruso: la ventana documentada de hasta 65.536 tokens con `--enable-prefix-caching`, junto con la verificacion de busqueda de hecho sobre 24.000 tokens, permite tareas de QA sobre documentos extensos sin fragmentacion.
- Agentes y flujos multi-paso: con el parser de razonamiento y el de tool calling activos en la misma configuracion de vLLM, el modelo puede encadenar llamadas a herramientas y pasos intermedios de razonamiento para automatizaciones internas, siempre que se acepte el throughput documentado (~160 tokens/s en RTX 4090 con `--max-num-seqs 1`).
- Despliegue en una unica RTX 4090: el autor proporciona el comando Docker completo con vLLM 0.36.0 y los parametros con los que verifico el modelo; util para prototipos y servicios de baja concurrencia que no justifican infraestructura multi-GPU.

## Benchmarks y rendimiento

| Benchmark | Metrica | Modelo original | Esta variante | Nota |
|---|---:|---:|---:|---|
| MMLU-ProX ruso (11.759 preguntas) | Precision | 74,5 % | 73,9 % | −0,6 ±0,6 p.p. (IC 95 %); lm_eval 0.4.13, 5 exemplars, temperatura 0, sin razonamiento; cuenta la letra elegida con cualquier formato |
| MMLU-ProX ingles (11.759 preguntas) | Precision | 79,0 % | 79,3 % | +0,3 ±0,6 p.p. (IC 95 %) |
| MMLU-ProX ruso + ingles (conjunto) | Precision | 76,8 % | 76,6 % | −0,2 ±0,4 p.p. (IC 95 %) |
| MMLU-ProX ruso (parseo estandar lm_eval) | Precision | 73,1 % | 72,4 % | El parseo estandar descarta respuestas con formato no estandar, mas frecuentes en esta variante |
| MMLU-ProX ingles (parseo estandar lm_eval) | Precision | 76,2 % | 74,4 % | Mismo motivo que la fila anterior |
| MMLU-ProX ruso (11.759 respuestas) | Respuestas con caracteres chinos | 511 | 8 | Todas las 8 son legitimas (p. ej. «Икебана (生け花)») |
| MMLU-ProX ruso (11.759 respuestas) | Palabras con escritura mixta latino/cirilica | 599 | 9 | — |
| Chat ruso, 30 preguntas, temperatura 1,0, sin razonamiento | Respuestas con palabras de alfabeto mixto | 21 de 30 | 0 de 100 | El autor advierte que los 100 casos sirvieron para seleccionar la correccion, por lo que favorecen al modelo; en las mismas 30 preguntas que el original: 0 de 30 |
| Chat ruso, 30 preguntas, temperatura 1,0, sin razonamiento | Respuestas con caracteres chinos u otros ajenos | 21 de 30 | 0 de 100 | Misma matizacion que la fila anterior |
| Chat ruso con razonamiento, 410 respuestas analizables | Respuestas con algun error real | no medido | 14 de 410 (3,4 %) | 500 preguntas, 90 sin texto (11 agotaron el limite de 8192 tokens); busqueda de errores con contador y revision con modelo, no a ciegas |

Otras mediciones reportadas: velocidad de generacion de aproximadamente 160 tokens/s en RTX 4090 con la configuracion de despliegue documentada; sin cambios respecto al modelo original.

## Requisitos de hardware

- VRAM: el modelo esta disenado para caber en una GPU de 24 GB con la configuracion de vLLM proporcionada por el autor; con esos parametros quedan aproximadamente 1 GB libres en la tarjeta, por lo que no se deben ejecutar otros procesos intensivos en la misma GPU.
- GPU objetivo: NVIDIA RTX 4090 (24 GB), escenario verificado por el autor con vLLM 0.36.0. No se documentan pruebas en A100, H100 ni otras tarjetas.
- Consumer GPU: si cabe en GPU consumer de 24 GB (RTX 4090) segun los scripts de lanzamiento del repositorio, que llevan la etiqueta `rtx-4090`. No hay informacion disponible sobre tarjetas con menos VRAM.
- Tamano del repositorio: 52,6 GB (4 shards de safetensors), a descargar antes del despliegue.
- Opciones de despliegue: vLLM (via imagen Docker `vllm/vllm-openai:v0.36.0` y comando documentado). No se documentan otras opciones como llama.cpp, Ollama o TGI; el formato compressed-tensors y la cuantizacion W4A16 apuntan al ecosistema vLLM.
- Variables de entorno recomendadas en el despliegue documentado: `VLLM_SPARSE_INDEXER_MAX_LOGITS_MB=128` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True`.
- Parametros clave de despliegue: `--kv-cache-dtype fp8 --kv-cache-memory-bytes 1780000000 --max-model-len 65536 --max-num-seqs 1 --max-num-batched-tokens 4096 --enable-prefix-caching --enable-auto-tool-choice --tool-call-parser qwen4 --reasoning-parser qwen4 --engram-config.disk_offload true --trust-remote-code`.
- Throughput y latencia: aproximadamente 160 tokens/s con `--max-num-seqs 1` en RTX 4090, segun el autor. No se reportan latencias p50/p99 ni resultados con concurrencia mayor.
- Decodificacion especulativa (MTP): el repositorio conserva `launch.sh` con MTP del modelo original, pero no se ha probado junto con la correccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / despliegue | Licencia | Notas |
|---|---|---|---|---|---|
| Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix | ~35B totales, ~3B activos (no verificado) | Hasta 65.536 en despliegue documentado | INT4 W4A16, compressed-tensors, vLLM en 24 GB | Apache 2.0 | Correccion rusa fusionada en `lm_head.weight`; 8 respuestas con hanzi y 9 con escritura mixta en 11.759 respuestas rusas de MMLU-ProX |
| ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound (modelo base directo) | ~35B totales, ~3B activos (no verificado) | No documentado en la informacion disponible | INT4 W4A16, AutoRound, compressed-tensors | Apache 2.0 (segun el modelo derivado) | Mismo despliegue y velocidad; MMLU-ProX ruso 74,5 %, ingles 79,0 %; 511 respuestas con hanzi y 599 con escritura mixta en ruso |
| Qwen/Qwen4-35B-A3B (modelo base original) | ~35B totales, ~3B activos (no verificado) | No documentado en la informacion disponible | No cuantizado en origen | Apache 2.0 | Sin cuantizar; el despliegue en 24 GB depende de la cuantizacion posterior |
| Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA (adaptador) | Rank 2 sobre `lm_head` | No aplica | LoRA, requiere fusion o carga en servidor compatible | No disponible en la informacion | Es el adaptador que esta variante lleva fusionado |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | No disponible | No disponible | LoRA sobre capa de salida (idea original citada por el autor) | No disponible | Citado como inspiracion de la correccion en la capa de salida |

No se proporcionan datos comparativos con modelos de otros fabricantes (Llama, Mistral, etc.) en la informacion disponible.

## Limitaciones y advertencias

- La correccion es una penalizacion en la capa de salida, no una prohibicion: pueden seguir apareciendo inserciones raras de caracteres ajenos. El propio autor lo advierte.
- El modelo penaliza tambien terminos ingleses legitimamente usados dentro de texto ruso si no estan en la lista de terminos de la correccion, lo que puede degradar la calidad de textos tecnicos o comercialmente marcados que combinan idiomas.
- Las letras del alfabeto ucraniano y de otros alfabetos cirilicos no se penalizan; en ruso pueden aparecer, por ejemplo, la «і» ucraniana.
- Ucraniano, bielorruso y kazajo no se han verificado en detalle; MTP (decodificacion especulativa) no se ha probado con la correccion.
- Se observaron 3 respuestas completamente en chino en 11.759 preguntas inglesas de MMLU-ProX; el modelo original no produjo ninguna. El autor no determina si es aleatorio.
- La correccion no arregla errores factuales, refranes inventados, repeticiones ni espacios omitidos. Persisten errores como «postепенное», «Usилие», «удар в abdomen» o la «і» ucraniana en «радість».
- Riesgo de alucinacion: inherente a un LLM de este tamano; no hay evaluacion especifica de tasa de alucinacion en la informacion disponible.
- En las 500 preguntas rusas con razonamiento, 90 respuestas no contuvieron texto (11 agotaron el limite de 8192 tokens; 79 fueron cortas y el autor no pudo determinar la causa). Es un indicativo de robustez imperfecta en el modo de razonamiento.
- La medicion de 0 de 100 respuestas con escritura mixta se obtuvo sobre los mismos 100 casos usados para ajustar la correccion, por lo que sobreestima el rendimiento esperado en produccion; en las 30 preguntas independientes del modelo original el resultado fue 0 de 30.
- Limitacion de concurrencia: la configuracion recomendada usa `--max-num-seqs 1`, de modo que el despliegue documentado es secuencial por lote; para mayor concurrencia necesita mas VRAM o ajuste de parametros no documentado.
- Restriccion de VRAM: en RTX 4090 quedan aproximadamente 1 GB libres con la configuracion documentada; no se deben ejecutar otros procesos en la misma GPU.
- Licencia Apache 2.0 heredada del modelo base; aunque el autor no documenta restricciones adicionales, el uso comercial exige cumplir con los terminos de Apache 2.0 y con las condiciones del modelo Qwen base.
- No se documentan resultados de MMLU-ProX con concurrencia alta, con MTP activo ni en idiomas distintos del ruso y el ingles.
- El alcance del recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni requisitos de VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-W4A16-Russian-Fix
- Modelo base directo (cuantizado, AutoRound): https://huggingface.co/ultimaterex/Qwen4-35B-A3B-W4A16-AutoRound
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Adaptador LoRA de correccion rusa: https://huggingface.co/Globus-AI/Qwen4-35B-A3B-Russian-Fix-LoRA
- LoRA de inspiracion (capa de salida multilingue): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Dataset de evaluacion MMLU-ProX: https://huggingface.co/datasets/li-lab/MMLU-ProX
