# kleinpanic93/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion independiente del checkpoint oficial Qwen/Qwen4-35B-A3B en BF16, publicada por el usuario kleinpanic93. Se trata de una build de precision reducida orientada a servir el modelo en hardware Blackwell con vLLM o SGLang, aplicando NVFP4 (W4A4) a las proyecciones de los expertos enrutados de la arquitectura MoE y FP8 E4M3 al embedding n-gram PLE, dejando el resto de tensores sin modificar respecto al original. El autor declara explicitamente que no esta afiliado a Qwen ni a NVIDIA y que no se ha aplicado fine-tuning, abliteration ni edicion de pesos de terceros.

El modelo base es un MoE de Qwen con 35B de parametros nominales y 3B activos por token (de ahi el sufijo A3B), aunque el recuento real de tensores en safetensors asciende a 56.823.261.843 parametros totales, incluyendo el modulo de Multi-Token Prediction (MTP) y los embeddings. Esta release incorpora los pesos MTP republicados por Qwen el 2026-12-07, sustituidos byte a byte desde la revision oficial c93e56b8.

La relevancia de esta ficha reside en que documenta un caso practico de cuantizacion NVFP4 con receta reproducible (NVIDIA Model Optimizer, calibracion max con 512 secuencias de longitud 2.048 sobre seis dominios publicos de Nemotron) y con recibos de validacion verificables: coincidencia byte a byte de 1.258 tensores invariantes, similitud coseno minima de 0,995401 en las 24 proyecciones de expertos muestreadas, y despliegue funcional en una DGX Spark (GB10) con vLLM, alcanzando 42-67 tokens/s en single-stream y 203 tokens/s agregados con ocho peticiones concurrentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con modulo MTP y embedding n-gram PLE |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales en el nombre del modelo base |
| Parametros activos | 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 262.144 tokens configurados en el ejemplo de servicio; el autor menciona contexto de 1M no ejercitado |
| Tipos de cuantizacion | NVFP4 W4A4 group-16 en expertos enrutados; FP8 E4M3 con escala compartida en embedding PLE; resto sin cuantizar; KV cache FP8 y QSA indexer FP8 en el despliegue de referencia |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (15 archivos, 46.877.945.380 bytes, 124.267 tensores indexados) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 3B de parametros activos por token. La release aqui documentada no entrena nada: es una cuantizacion post-entrenamiento del checkpoint BF16 oficial (revision 849378c8db0d4537b7c6731738147378729d8920). La receta emplea NVIDIA Model Optimizer en el commit 56e8d564db99ef02b7a8caf672c13e026a59ee4b, aplicando NVFP4 W4A4 con granularidad de grupo 16 exclusivamente a las proyecciones de los expertos enrutados, y FP8 E4M3 con una unica escala compartida al embedding n-gram PLE. El resto de tensores permanece intacto respecto al BF16 original.

La calibracion usa max calibration con 512 secuencias de longitud 2.048 distribuidas en seis dominios publicos de Nemotron. El autor aclara que no reproduce la receta de cuantizacion local-Hessian de RadixArk. Adicionalmente, la release sincroniza los 31 tensores mtp.* desde la revision oficial c93e56b8 (publicada el 2026-12-07), reemplazados byte a byte sin recuantizar; tras la sincronizacion, los 1.236 tensores compartidos con los tres shards oficiales modificados coinciden exactamente con esa revision. No se anaden metadatos de cuantizacion del KV cache al checkpoint: el uso de FP8 para KV cache e indexador QSA es una decision del despliegue en vLLM, separada de los pesos NVFP4 de los expertos.

## Capacidades

- Generacion de texto autoregresiva con decodificacion especulativa mediante el modulo MTP (hasta tres tokens draft, con index_share_for_mtp_iteration).
- Razonamiento multi-paso con parser de razonamiento qwen4 integrado en vLLM (el autor valida una respuesta de razonamiento correcta).
- Tool calling y function calling con parser qwen4 y modo auto-tool-choice en vLLM.
- Procesamiento de imagenes: la validacion incluye un prompt con imagen que devuelve resultado correcto, lo que implica soporte multimodal en el modelo base.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidad de contexto largo: ventana configurada de 262.144 tokens con prefix caching; el autor menciona contexto de 1M no ejercitado.

## Casos de uso

- Servicio de inferencia en hardware Blackwell de gama workstation: el checkpoint esta disenado para cargarse como modelopt_mixed en vLLM o SGLang sobre GPU RTX PRO 6000 Blackwell o DGX Spark (GB10), aprovechando NVFP4 para reducir huella de memoria frente al BF16.
- Asistentes conversacionales con contexto largo: con 262.144 tokens configurados y prefix caching activo, el modelo puede mantener conversaciones multi-turno con documentos extensos sin reencodificar el prefijo en cada peticion.
- Agentes con tool calling en produccion: el parser qwen4 y el modo auto-tool-choice permiten integrar el modelo en pipelines de agentes que invocan APIs externas, con reasoning parser separando la traza de pensamiento de la respuesta final.
- Procesamiento de documentos con imagen: el soporte multimodal validado (prompt con imagen) habilita tareas de extraccion y descripcion sobre capturas, diagramas o formularios escaneados.
- Despliegue en nodos unicos de bajo consumo: la DGX Spark con 59,6 GiB consumidos a gpu-memory-utilization 0,75 demuestra que el checkpoint cabe en un solo nodo con 128 GB de memoria unificada, util para entornos de laboratorio o edge.
- Evaluacion de tecnicas de cuantizacion: los recibos de validacion (fidelidad byte a byte, similitud coseno, checksums) convierten esta release en una referencia reproducible para investigadores que comparan NVFP4 frente a otras recetas como local-Hessian o FP8 puro.
- Servicio de alto throughput moderado: 203 tokens/s agregados con ocho peticiones concurrentes y 64% de aceptacion de drafts MTP lo hacen viable para cargas de batch pequeno en un solo nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El autor indica explicitamente que no se ha ejecutado ningun benchmark de tarea sobre este checkpoint y que el contexto de 1M no se ha ejercitado. Los unicos datos medidos son de servicio en una DGX Spark (GB10) con vLLM:

| Metrica | Valor |
|---|---|
| Memoria consumida por vLLM | 59,6 GiB |
| KV cache reportada | 2.152.812 tokens |
| Throughput single-stream | 42 a 67 tokens/s |
| Throughput agregado (8 concurrentes) | 203 tokens/s |
| Aceptacion de drafts MTP | 64% |
| Similitud coseno minima (24 proyecciones de expertos) | 0,995401 (umbral 0,995) |
| Tensores invariantes verificados byte a byte | 1.258 |

El autor advierte que se trata de una unica ejecucion corta en una sola maquina, no de un benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,9 GB en disco; en el despliegue de referencia vLLM consumio 59,6 GiB con gpu-memory-utilization 0,75 y KV cache FP8, lo que sugiere un minimo practico en torno a 80-96 GB de memoria para contexto largo.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (validada en SGLang) y NVIDIA DGX Spark GB10 (validada en vLLM). El soporte NVFP4 requiere arquitectura Blackwell.
- Cabe en consumer GPU: no disponible en la informacion proporcionada; el tamano del checkpoint y la necesidad de NVFP4 hacen inviable su carga en GPUs de consumo actuales sin cuantizaciones adicionales.
- Opciones de despliegue: vLLM con imagen vllm/vllm-openai:qwen4 (arm64, sha256:d835af2c76ac370346ada7d8e8e61152fbf0a401b03f7732be3039fb49951d67) y flag --quantization modelopt_mixed; SGLang cargando el checkpoint como modelopt_mixed. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: 42-67 tokens/s single-stream y 203 tokens/s agregados con ocho concurrentes en DGX Spark, con 64% de aceptacion de drafts MTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta ficha) | 56,8B totales / 3B activos | 262.144 configurados; 1M mencionado sin ejercitar | NVFP4 W4A4 en expertos + FP8 PLE | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (BF16) | 35B nominales / 3B activos | no disponible | BF16 | apache-2.0 | Hugging Face, checkpoint oficial |
| RadixArk (receta local-Hessian) | no disponible | no disponible | cuantizacion local-Hessian | no disponible | mencionado por el autor, no enlazado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La validacion realizada es un smoke test basico: dos sondas deterministas de texto devolvieron "56" y "Blue", lo que el propio autor califica como prueba de funcionamiento, no de paridad de calidad ni de rendimiento frente al BF16.
- No se ha ejecutado ningun benchmark de tarea sobre este checkpoint; cualquier afirmacion de calidad relativa al modelo base carece de respaldo empirico en esta release.
- El contexto de 1M mencionado no se ha ejercitado; solo se ha validado el servicio a 262.144 tokens.
- La cuantizacion NVFP4 W4A4 puede degradar tareas sensibles a precision numerica (matematicas, codigo de baja tolerancia) sin que existan mediciones publicadas que lo cuantifiquen.
- La release no esta afiliada a Qwen ni a NVIDIA; el soporte oficial no cubre este checkpoint.
- Requiere hardware Blackwell para aprovechar NVFP4; en arquitecturas anteriores el checkpoint no es directamente servible con modelopt_mixed.
- Los metadatos de cuantizacion del KV cache no estan en el checkpoint: el FP8 de KV y QSA es una configuracion de despliegue que debe replicarse manualmente.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias y la responsabilidad de validacion en produccion recae en el integrador.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; hereda los del modelo base Qwen4-35B-A3B, no documentados aqui.

## Enlaces

- Hugging Face: https://huggingface.co/kleinpanic93/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision BF16 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Commit de republicacion MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/c93e56b88723044caa5fb44d752795e41f7a0cc8
- NVIDIA Model Optimizer (commit usado): 56e8d564db99ef02b7a8caf672c13e026a59ee4b (no se proporciona URL directa)
- Imagen vLLM de referencia: vllm/vllm-openai:qwen4, sha256:d835af2c76ac370346ada7d8e8e61152fbf0a401b03f7732be3039fb49951d67 (no se proporciona URL directa)
