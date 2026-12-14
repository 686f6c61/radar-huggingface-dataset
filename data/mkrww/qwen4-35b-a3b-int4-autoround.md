# MKRWW/Qwen4-35B-A3B-int4-AutoRound

## Resumen

Qwen4-35B-A3B-int4-AutoRound es una cuantizacion de pesos a 4 bits del modelo Qwen4-35B-A3B, desarrollada por el usuario MKRWW y publicada en Hugging Face. Se trata de un checkpoint de tipo MoE (mixture of experts) con capacidades multimodales de imagen y texto, cuantizado mediante AutoRound en formato compatible con GPTQ (`auto_round:auto_gptq`) para su uso con vLLM. El objetivo declarado por el autor es ofrecer un checkpoint que quepa en una unica tarjeta de 24 GB (RTX 3090) manteniendo la cabeza MTP y el contexto largo.

La relevancia de esta ficha radica en que demuestra una ruta practica para desplegar un modelo MoE multimodal de gran tamano en hardware de consumo, combinando cuantizacion int4 de pesos, una tabla de embeddings n-gram en FP8 con offload a disco y decodificacion especulativa mediante MTP. El repositorio ocupa unos 41,6 GB en disco, de los cuales aproximadamente 21,1 GB corresponden al modelo cuantizado y 20,5 GB a la tabla n-gram.

El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con atencion hibrida (atencion completa y atencion lineal), vision encoder y una cabeza MTP para decodificacion especulativa. La cuantizacion conserva en bf16 el experto compartido, el router, las normas, el embedding de tokens y el encoder de vision, mientras que los expertos enrutados, las proyecciones de atencion y el `lm_head` se cuantizan a int4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (completa y lineal), vision encoder y cabeza MTP |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 98.304 tokens (96K) en la configuracion recomendada con vLLM |
| Tipos de cuantizacion | int4 (group 128, simetrica) para expertos, atencion y `lm_head`; bf16 para experto compartido, router, normas, embedding y vision; FP8 (`float8_e4m3fn`) para la tabla n-gram |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato GPTQ `auto_round:auto_gptq`), compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas que combina atencion completa y atencion lineal, e incorpora un vision encoder para entrada de imagen y texto. La cuantizacion se realizo con auto-round 0.17.0 y transformers 5.26.0, usando `bits=4`, `group_size=128`, `sym=True`, `nsamples=128`, `iters=200`, `seqlen=2048`, `lr=0.005` y formato `auto_round:auto_gptq` en modo rapido. Se cuantizaron los bloques `model.language_model.layers` y `mtp.layers`, con el modelo transmitido bloque a bloque desde disco durante el ajuste: 48 minutos en una RTX PRO 6000 de 96 GB, con un pico de 64 GB de RAM de host y 57 GB de VRAM.

Tras la cuantizacion, la tabla n-gram en bf16 se elimino de los shards y se sustituyo por la tabla FP8 del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, copiando los tensores sin cambios y actualizando el indice y la configuracion (`text_config.ple_embedding_dtype = "float8_e4m3fn"`). La cabeza MTP se cuantizo a int4 mediante round-to-nearest, sin ajuste fino, ya que AutoRound la rellena despues de los bloques principales. El experto compartido, su puerta, el router (`mlp.gate`), los pesos de hiperconexion, `linear_attn.in_proj_a` / `in_proj_b` y las capas `fc_*` del MTP se mantienen en bf16. El tokenizer y la codificacion de chat (`encoding_qwen4.py`, `tokenization_qwen4.py`, `tiktoken.model`) no se modifican respecto al modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal imagen-texto, segun el pipeline `image-text-to-text` del modelo base.
- Soporte de tool calling y function calling mediante `--enable-auto-tool-choice --tool-call-parser qwen4` en vLLM.
- Razonamiento multi-paso con parser de razonamiento dedicado (`--reasoning-parser qwen4`).
- Decodificacion especulativa mediante la cabeza MTP (`--speculative-config '{"method":"mtp","num_speculative_tokens":3}'`).
- Contexto largo de hasta 96K tokens en la configuracion recomendada de una sola GPU de 24 GB.
- Capacidades multilingues: no disponibles de forma explicita; la model card advierte que, con sampling por defecto (temperature 1.0, top_p 1.0), las respuestas no inglesas podian degradarse con tokens en chino y cirilico.

## Casos de uso

- Despliegue en una unica RTX 3090 de 24 GB: la configuracion recomendada con KV cache FP8, MTP y offload de la tabla n-gram a disco permite servir el modelo con 96K de contexto en hardware de consumo, ideal para prototipado y entornos de investigacion con presupuesto limitado.
- Asistentes conversacionales de contexto largo: con 96K tokens de ventana, el modelo puede mantener conversaciones multi-turno con documentos extensos o historiales largos sin truncar.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permite extraer y razonar sobre informacion de capturas, diagramas o documentos escaneados, aunque el encoder de vision no se evaluo en esta cuantizacion.
- Agentes con tool calling: la integracion con el parser `qwen4` de vLLM permite construir agentes que invocan funciones externas y encadenan pasos de razonamiento.
- Generacion de codigo asistida: el modelo base Qwen4 esta orientado a tareas de codigo y razonamiento; esta cuantizacion permite integrarlo en pipelines locales de CI/CD o entornos de desarrollo sin GPU de datacenter.
- Investigacion sobre cuantizacion: el checkpoint sirve como referencia reproducible de un flujo AutoRound + GPTQ + FP8 para modelos MoE multimodales, con detalles completos de hiperparametros y tiempos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni comparaciones numericas con el modelo base o con otras cuantizaciones.

## Requisitos de hardware

- VRAM estimada: aproximadamente 21,1 GB de pesos cuantizados en GPU; la configuracion recomendada cabe en 24 GB con KV cache FP8 y `--gpu-memory-utilization 0.97`.
- GPU recomendadas: RTX 3090 (24 GB) como objetivo minimo documentado; el autor uso una RTX PRO 6000 de 96 GB para el proceso de cuantizacion (pico de 57 GB de VRAM).
- Consumer GPU: si, en RTX 3090 de 24 GB. Es imprescindible `--language-model-only` (elimina el vision encoder, unos 0,85 GiB); sin ello el KV cache no llega ni a 32K.
- Almacenamiento: unos 41,6 GB en disco; se recomienda SSD rapido porque `--engram-config '{"disk_offload": true}'` lee las filas n-gram de disco en cada paso.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`, vLLM `0.1.dev26393+gf247de72b`). No se documentan otras opciones como llama.cpp u Ollama.
- Latencia y throughput: no disponibles. El arranque tarda 4-5 minutos por compilacion y captura de CUDA graphs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MKRWW/Qwen4-35B-A3B-int4-AutoRound | no disponible (MoE, 40 capas) | hasta 96K en 24 GB | int4 AutoRound + FP8 n-gram | apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | bf16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 | apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cabeza `lm_head` es int4 y requiere un parche de una linea en builds de vLLM anteriores al 2026-12-05 (PR vllm-project/vllm#71999); sin el, la carga falla con `no module or parameter named 'lm_head.qweight'`.
- La cabeza MTP se cuantizo con round-to-nearest sin ajuste fino, por lo que su calidad puede ser inferior a la de los bloques principales.
- El vision encoder no se evaluo en esta cuantizacion y se elimina con `--language-model-only` en la configuracion de 24 GB.
- Antes del 2026-12-13 el repositorio incluia un `generation_config.json` sin valores de sampling, lo que provocaba respuestas no inglesas degradadas con tokens en chino y cirilico; si se descargo antes de esa fecha, hay que sustituir el archivo o pasar valores de sampling por peticion.
- El offload de la tabla n-gram a disco exige un SSD rapido y puede afectar a la latencia.
- No hay informacion publica sobre sesgos, tasas de alucinacion ni evaluacion multilingue de esta cuantizacion.
- La licencia apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base y de los componentes derivados del checkpoint FP8 oficial.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MKRWW/Qwen4-35B-A3B-int4-AutoRound
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- AutoRound: https://github.com/intel/auto-round
- PR de vLLM con el parche de `lm_head`: https://github.com/vllm-project/vllm/pull/71999
- README del tokenizer: `README-tokenizer.md` (incluido en el repositorio)
