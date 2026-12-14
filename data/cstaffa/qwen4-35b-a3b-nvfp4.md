# cstaffa/Qwen4-35B-A3B-NVFP4

## Resumen

`cstaffa/Qwen4-35B-A3B-NVFP4` es una cuantizacion de precision mixta NVFP4/FP8/BF16 del modelo MoE `Qwen/Qwen4-35B-A3B` de Alibaba, generada con NVIDIA TensorRT Model Optimizer (`modelopt` 0.49.0) y pensada para servirse con vLLM. El objetivo del checkpoint es ejecutar el MoE completo de 35B parametros totales (A3B activos) —incluida su tabla de n-gramas Per-Layer-Embedding (PLE) de unos 40 GB en BF16— en una unica placa NVIDIA Jetson AGX Thor con 128 GB de memoria unificada (Blackwell, `sm_110`), aunque carga en cualquier entorno Blackwell reciente bajo vLLM.

El checkpoint ocupa unos 62 GB en disco (66,1 GB de tamano de repositorio) y se distribuye bajo licencia Apache-2.0, la misma del modelo base. La receta de cuantizacion es mixta y no uniforme: los FFN de expertos enrutados van en NVFP4, las proyecciones de atencion en FP8, y el indice QSA, las hiperconexiones, la tabla PLE, los embeddings, el cabezal MTP y el `lm_head` permanecen en BF16. La model card reporta unos 45 tok/s de decodificacion en un solo flujo con 256k de contexto sobre Jetson AGX Thor.

Su relevancia es practica: demuestra una ruta reproducible para llevar un MoE de contexto nativo de 1M a hardware de borde con memoria unificada, incluyendo el truco de `disk_offload` para transmitir la tabla PLE desde NVMe y reducir el uso residente de ~103 GiB a ~63 GiB sin penalizacion medible de latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4) con atencion lineal, hiperconexiones, indice QSA, tabla PLE de n-gramas y cabezal MTP; configuracion de cuantizacion mixta (`quant_method=modelopt`, `quant_algo=MIXED_PRECISION`) |
| Parametros totales | 35B (segun denominacion del modelo base; recuento no verificado en el repo) |
| Parametros activos | 3B (A3B, segun denominacion del modelo base; no verificado) |
| Longitud de contexto | 1M nativo; validado a 256k en este checkpoint |
| Tipos de cuantizacion | Mixta: NVFP4 (FFN de expertos enrutados), FP8 (proyecciones de atencion y cache KV), BF16 (PLE, embeddings, MTP, `lm_head`, router, experto compartido, hiperconexiones, indice QSA, conv/in-proj de atencion lineal) |
| Idiomas soportados | Ingles (segun metadatos del repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria vLLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen4 con 35B parametros totales y 3B activos por token. La arquitectura combina capas de atencion estandar con proyecciones de atencion lineal, hiperconexiones, un indice QSA, un cabezal MTP (multi-token prediction) y una tabla Per-Layer-Embedding (PLE) de n-gramas de aproximadamente 40 GB en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos no estan disponibles en la informacion proporcionada.

La innovacion de este checkpoint es la receta de cuantizacion, no el entrenamiento. Una cuantizacion `--qformat nvfp4` uniforme no carga en vLLM para esta arquitectura porque sobrecuantiza las proyecciones de hiperconexion y del indice QSA, que el cargador espera en BF16. La receta mixta replica el esquema de referencia de NVIDIA para Qwen4: expertos enrutados en NVFP4, atencion en FP8, cache KV en FP8 y el resto de componentes criticos en BF16. El checkpoint se genero desde los pesos BF16 oficiales de Qwen, no desde otra cuantizacion comunitaria, y los scripts de reproduccion son publicos. Los kernels MoE NVFP4 requieren FlashInfer (`VLLM_USE_FLASHINFER_MOE_FP4=1`).

## Capacidades

- Generacion de texto y razonamiento, con parser de razonamiento dedicado (`--reasoning-parser qwen4`) en vLLM.
- Entrada multimodal: texto, imagen y video; salida solo de texto.
- Tool calling / function calling con parser especifico (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Flujos de agente y razonamiento multi-paso, apoyados en el contexto nativo de 1M tokens.
- Contexto largo: 1M nativo, validado a 256k en este checkpoint.
- Multilingue: los metadatos declaran solo ingles.
- Requiere `trust_remote_code` para el tokenizador `Qwen4Tokenizer`; sin el, el chat, el tool calling y el razonamiento se rompen.

## Casos de uso

- Inferencia en borde con Jetson AGX Thor: el checkpoint esta disenado para ejecutar el MoE completo en una placa de 128 GB de memoria unificada usando `disk_offload` para la tabla PLE, con ~63 GiB residentes y ~45 tok/s de decodificacion. Es el escenario principal y el unico medido por el autor.
- Procesamiento de documentos largos en local: con 256k de contexto validado y 1M nativo, el modelo puede resumir, extraer y razonar sobre contratos, informes o codebases completos sin troceado agresivo, en entornos sin GPU de datacenter.
- Asistentes con tool calling en vLLM: los parsers `qwen4` de tool calling y razonamiento permiten integrar el modelo en agentes que invocan APIs o funciones, siempre que se sirva con `--trust-remote-code`.
- Analisis de imagen y video en el borde: el pipeline es `image-text-to-text`, por lo que puede describir o responder preguntas sobre fotogramas y clips en un dispositivo embebido, aunque la salida es solo texto.
- Evaluacion y prototipado de cuantizacion NVFP4: al ser una receta reproducible desde los pesos BF16 oficiales, sirve como referencia para validar precision mixta en MoE sobre Blackwell antes de llevarla a produccion.
- Despliegue en GPU discreta Blackwell: la model card indica que carga en cualquier entorno Blackwell reciente bajo vLLM, por lo que puede usarse como variante de bajo peso del modelo base en servidores con GPU de esa generacion.

## Benchmarks y rendimiento

El autor publica mediciones de servicio con `vllm bench serve` (prompts de 2048 tokens, generaciones de 512 tokens) en Jetson AGX Thor, con `disk_offload` activado y contexto de 256k:

| Metrica | Valor |
|---|---|
| Tiempo medio por token de salida | 20,43 ms |
| P99 de tiempo por token de salida | 20,70 ms (1,3% sobre la media) |
| Throughput de decodificacion | ~45 tok/s |
| Time-to-first-token medio / P99 | 858 / 947 ms |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria: el checkpoint ocupa ~62 GB en disco. En memoria unificada, el uso residente es de ~103 GiB con la tabla PLE en el pool compartido y de ~63 GiB con `disk_offload` activado.
- Cache KV: unos 16 GiB en FP8 para una secuencia completa de 256k; debe dimensionarse `--kv-cache-memory-bytes` en consecuencia o el arranque falla.
- GPU objetivo: NVIDIA Jetson AGX Thor (128 GB de memoria unificada, Blackwell `sm_110`). La model card indica compatibilidad con cualquier entorno Blackwell reciente bajo vLLM.
- GPU de consumo: no disponible; no se reporta ejecucion en RTX 4090 ni similares.
- Despliegue: vLLM con `--trust-remote-code`, `--kv-cache-dtype fp8` y `VLLM_USE_FLASHINFER_MOE_FP4=1`; no dejar `--quantization` fijado, ya que la configuracion mixta se autodetecta.
- Offload de la tabla PLE: `--engram-config '{"disk_offload":true}'` requiere que la tabla este pre-dividida en `ngram_embedding.shard_<i>.weight` (512 shards por defecto); si no, hay que re-dividirla con `reshard-ple.py` del repositorio del autor.
- Latencia y throughput: ~45 tok/s de decodificacion en un flujo y TTFT medio de 858 ms en Jetson AGX Thor con 256k de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cstaffa/Qwen4-35B-A3B-NVFP4` | 35B totales / 3B activos | 1M nativo, validado a 256k | Mixta NVFP4/FP8/BF16 | Apache-2.0 | Hugging Face, vLLM |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos | 1M nativo | BF16 | Apache-2.0 (segun la model card; conviene verificar el LICENSE del repo oficial) | Hugging Face |
| Otras cuantizaciones comunitarias de Qwen4-35B-A3B | 35B totales / 3B activos | 1M nativo | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere `trust_remote_code` para el tokenizador `Qwen4Tokenizer`; sin el, el chat, el tool calling y el razonamiento fallan. Los ficheros `.py` del tokenizador se ejecutan en el proceso de inferencia y deben auditarse antes de servir.
- Una cuantizacion NVFP4 uniforme no carga en vLLM para esta arquitectura; hay que usar esta receta mixta y no fijar `--quantization`.
- `disk_offload` solo funciona con la tabla PLE pre-dividida en 512 shards; un export estandar provoca un error de formas de tensor al cargar.
- Los metadatos declaran solo ingles; el rendimiento en otros idiomas no esta documentado.
- La salida es solo texto, aunque la entrada admita imagen y video.
- La licencia Apache-2.0 debe conservarse junto con el aviso de atribucion al equipo Qwen; la model card advierte de verificar el LICENSE del repositorio oficial del modelo base, ya que no todos los lanzamientos de Qwen son Apache-2.0.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el recuento de parametros no esta verificado; los datos de rendimiento provienen unicamente del autor.
- No hay benchmarks de calidad publicados, por lo que no se puede cuantificar la perdida de precision frente al modelo base BF16.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cstaffa/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de herramientas y receta: https://github.com/haai/qwen4-jetson-thor
