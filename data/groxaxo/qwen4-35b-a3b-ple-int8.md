# groxaxo/Qwen4-35B-A3B-PLE-INT8

## Resumen

Qwen4-35B-A3B-PLE-INT8 es una cuantizacion derivada del checkpoint Qwen4-35B-A3B-FP8, publicada por el usuario groxaxo. El modelo conserva la arquitectura MoE del original (35B parametros nominales, 3B activos por token) y sustituye las filas de la tabla de embeddings PLE (n-gram embedding) por INT8 con signo y una escala FP32 por fila, mientras que el resto de pesos se copian del checkpoint upstream. El resultado es un checkpoint de 56,63 GiB distribuido en 33 shards safetensors, con un error relativo RMS de reconstruccion del 0,67 % frente a la fuente FP8 en las filas muestreadas.

La relevancia de esta publicacion es operativa: incluye un parche para una build concreta de vLLM que permite cargar la tabla PLE desde SSD en INT8, empaqueta la proyeccion key/value de PLE a INT8 en el arranque y usa activaciones INT8 por token con CUTLASS, devolviendo activaciones BF16. Ademas incorpora soporte para decodificacion especulativa DFlash2 con un draft checkpoint separado.

No se trata de un modelo nuevo ni de un entrenamiento adicional: es un artefacto de cuantizacion y tooling orientado a reducir el coste de memoria de la tabla PLE y a habilitar su offload a disco, manteniendo el resto del modelo en BF16 para la inferencia. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con tabla PLE de embeddings n-gram |
| Parametros totales | 56.823.261.843 (segun safetensors); nominal 35B segun nombre del modelo base |
| Parametros activos | 3B (segun nombre del modelo base A3B) |
| Longitud de contexto | 88.128 tokens maximos reportados por vLLM en la configuracion de prueba (2x RTX 3090, TP1, PP2) |
| Tipos de cuantizacion | PLE en INT8 (w8a8 con escala FP32 por fila); proyeccion PLE K/V en INT8; resto de pesos en BF16; KV cache BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 56,63 GiB en total) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros nominales y 3B activos por token. La variante PLE anade una tabla de embeddings n-gram que se consulta durante la inferencia; en esta cuantizacion, las filas de esa tabla se almacenan en INT8 con signo y una escala FP32 por fila, y el parche de vLLM las lee directamente desde los shards en SSD. La proyeccion key/value de PLE se empaqueta a INT8 en el arranque y las activaciones se cuantizan a INT8 por token usando kernels CUTLASS, devolviendo BF16 a la salida.

No se ha realizado entrenamiento adicional ni fine-tuning: los pesos fuera de la tabla PLE se copian del checkpoint upstream Qwen4-35B-A3B-FP8, incluida la fuente BF16 de la proyeccion PLE. Los ficheros modificados son `config.json`, `model.safetensors.index.json` y los shards `model-00001-of-00033.safetensors` a `model-00011-of-00033.safetensors`. La innovacion tecnica destacable es el cargador PLE SSD INT8 y el soporte DFlash2 (decodificacion especulativa con 4 tokens draft, muestreo probabilistico y rechazo estandar) integrados en el parche de vLLM.

## Capacidades

- Generacion de texto autoregresiva con el modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling mediante los parsers `qwen4` de vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Soporte de razonamiento con parser dedicado (`--reasoning-parser qwen4`), que implica modo de razonamiento con etiquetas think en el modelo base.
- Decodificacion especulativa DFlash2 con draft checkpoint separado (RadixArk/Qwen4-35B-A3B-Dflash2), 4 tokens especulativos.
- Carga de la tabla PLE desde SSD mediante `--engram-config '{"cpu_offload":false,"disk_offload":true}'`, lo que permite ejecutar el modelo con memoria de GPU limitada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware consumer de gama alta: con dos RTX 3090 en TP1 y PP2 se obtiene un contexto maximo de 88.128 tokens y 35,1 tok/s en decodificacion de una peticion corta, lo que permite servir el modelo en estaciones de trabajo con 48 GB de VRAM agregada usando offload de PLE a SSD.
- Servicio de chat multi-turno con contexto largo: la ventana de 88K tokens y un TTFT de 11,22 s para un prompt de 82K lo hacen adecuado para asistentes que ingieren documentos extensos, con decodificacion sostenida de 32,4 tok/s en ese regimen.
- Procesamiento por lotes de cuatro peticiones simultaneas: el benchmark reporta 135,0 tok/s agregados end-to-end con cuatro peticiones cortas, util para colas de generacion en entornos de baja concurrencia.
- Agentes con tool calling: el parser `qwen4` y `--enable-auto-tool-choice` permiten integrar el modelo en pipelines de agentes que invocan funciones externas, con decodificacion especulativa para reducir latencia.
- Razonamiento con trazas explicitas: el parser de razonamiento `qwen4` separa el bloque de pensamiento de la respuesta final, adecuado para tareas de analisis que requieren auditar el razonamiento.
- Experimentacion con cuantizacion INT8 de tablas de embeddings: el checkpoint y el parche sirven como referencia reproducible para estudiar el impacto del offload a disco y la cuantizacion w8a8 en modelos MoE con tablas PLE, con un error RMS medido del 0,67 %.
- Inferencia en entornos con VRAM ajustada: el modo `--enforce-eager`, `--max-num-seqs 4` y `--max-num-batched-tokens 2048` de la receta permiten ajustar el consumo a GPUs de 24 GB por unidad en configuracion pipeline-parallel.

## Benchmarks y rendimiento

Mediciones del autor con dos RTX 3090, TP1, PP2, DFlash2, PLE en SSD y KV cache BF16:

| Carga de trabajo | FP8 PLE | INT8 PLE |
|---|---:|---:|
| Peticion corta unica, decodificacion | 34,4 tok/s | 35,1 tok/s |
| Cuatro peticiones cortas simultaneas, agregado end-to-end | 112,9 tok/s | 135,0 tok/s |
| Prompt de 82K, tiempo hasta el primer token | 11,99 s | 11,22 s |
| Prompt de 82K, decodificacion | 34,1 tok/s | 32,4 tok/s |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint completo ocupa 56,63 GiB en disco; con PLE en SSD y offload a disco, la receta probada funciona con 2x RTX 3090 (48 GB agregados) usando `--gpu-memory-utilization 0.94`.
- GPUs recomendadas: RTX 3090 en pipeline-parallel 2 es la configuracion validada. Para TP1 sin PP se necesitaria una GPU con al menos ~48 GB utiles (A6000, A100 80 GB, H100).
- Cabe en consumer GPU: si, en dos RTX 3090 con PP2 y offload de PLE a SSD. No cabe en una unica GPU consumer de 24 GB con esta receta.
- Opciones de despliegue: exclusivamente vLLM con la build Qwen4 en el commit `f247de72ba79b767ef778ec3b8ae042f77f56c13` (version probada `0.1.dev26393+gf247de72b`) y el parche `vllm-ple-int8-dflash2.patch` incluido. Requiere `--trust-remote-code`. No hay soporte documentado para llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 11,22 s para 82K tokens; 35,1 tok/s en decodificacion de peticion corta; 135,0 tok/s agregados con cuatro peticiones concurrentes.
- Flags relevantes de la receta: `--tensor-parallel-size 1 --pipeline-parallel-size 2 --distributed-executor-backend mp --disable-custom-all-reduce --enforce-eager --max-num-seqs 4 --max-num-batched-tokens 2048 --kv-cache-dtype auto --attention-config.indexer_kv_dtype bf16 --disable-flashinfer-autotune --disable-extensible-kv-cache`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| groxaxo/Qwen4-35B-A3B-PLE-INT8 | 56,82B (safetensors); 35B nominales, 3B activos | 88.128 tokens (vLLM, 2x RTX 3090) | PLE INT8 w8a8, resto BF16 | Apache 2.0 | vLLM parcheado + DFlash2 |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B nominales, 3B activos | no disponible | FP8 | Apache 2.0 | build Qwen4 de vLLM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | draft checkpoint para decodificacion especulativa | no disponible | no disponible | no disponible | vLLM con `--speculative-config` |

La comparativa se limita al ecosistema del propio modelo base porque la informacion disponible no incluye alternativas externas con datos verificables. El checkpoint INT8 mejora el throughput agregado con cuatro peticiones (135,0 frente a 112,9 tok/s) y el TTFT en prompt de 82K (11,22 frente a 11,99 s) respecto a la variante FP8 PLE, con una ligera perdida en decodificacion de contexto largo (32,4 frente a 34,1 tok/s).

## Limitaciones y advertencias

- Artefacto de cuantizacion, no un modelo nuevo: no hay entrenamiento ni evaluacion propia; la calidad hereda la del checkpoint Qwen4-35B-A3B-FP8.
- Error de reconstruccion medido del 0,67 % RMS relativo en filas muestreadas de la tabla PLE; no se reporta el error agregado sobre el conjunto completo de la tabla ni su impacto en tareas downstream.
- Dependencia estricta de una build concreta de vLLM (commit `f247de72ba79b767ef778ec3b8ae042f77f56c13`) y de un parche aplicado manualmente; cualquier actualizacion de vLLM puede romper la compatibilidad.
- Requiere `--trust-remote-code` y ejecucion de codigo del repositorio; conviene auditar el parche antes de desplegarlo en produccion.
- El offload de PLE a SSD exige almacenamiento local rapido; el rendimiento depende de la latencia y el ancho de banda del disco.
- La configuracion validada usa `--enforce-eager` y `--max-num-seqs 4`, lo que limita el batching y el throughput en escenarios de alta concurrencia.
- Idiomas soportados no declarados en la model card; no se puede confirmar cobertura multilingue especifica.
- Sin datos publicados de benchmarks academicos ni de sesgos; el riesgo de alucinacion es el del modelo base y no ha sido caracterizado en esta publicacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de la receta.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero la ausencia de una model card completa del autor limita las garantias sobre el contenido derivado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/groxaxo/Qwen4-35B-A3B-PLE-INT8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8/tree/7e689cc8aa1658cac9c3186dacd502852f312385
- Draft checkpoint DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Receta de vLLM para Qwen4-35B-A3B: https://recipes.vllm.ai/Qwen/Qwen4-35B-A3B
- Mediciones detalladas: benchmark.json (incluido en el repositorio del modelo)
- Parche de vLLM: vllm-ple-int8-dflash2.patch (incluido en el repositorio del modelo)
