# Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128

## Resumen

Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128 es una cuantizacion W4A16 completa del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-MoE de 35.000 millones de parametros totales con 3.000 millones activos por token. La cuantizacion la ha producido el usuario Michael6789 con llm-compressor 0.16.0 (modificador AWQ, formato compressed-tensors pack-quantized, grupo 128 simetrico) y cubre todos los modulos lineales: atencion (q/k/v/o), proyecciones de atencion lineal GDN, expertos enrutados y experto compartido.

Su relevancia radica en que, segun el autor, es la primera cuantizacion AWQ/W4A16 nativa de vLLM para este modelo. Las variantes comunitarias existentes son GPTQ y requieren un servicio externo de pesos PLE o una imagen parcheada de vLLM; esta version carga directamente en la imagen oficial `vllm/vllm-openai` sin servicios adicionales. Se ha verificado de extremo a extremo con vLLM sobre 2xRTX 3090 en tensor-parallel 2 y contexto de 512K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4Moe) con atencion lineal GDN, experto compartido, cabecera MTP y modulos de hiper-conexion |
| Parametros totales | 35.000 millones (aproximado, segun el nombre del modelo) |
| Parametros activos | 3.000 millones (aproximado, MoE A3B) |
| Longitud de contexto | 524.288 tokens (512K) verificados en despliegue |
| Tipos de cuantizacion | W4A16, grupo 128, simetrico, pack-quantized (AWQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, ~60 GB en 3 shards + `model_mtp.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es Qwen4Moe, una arquitectura MoE que carece de `input_layernorm` y `post_attention_layernorm` en todo el grafo: la normalizacion previa al bloque la realizan modulos de hiper-conexion cuyos pesos de mezcla sigmoide dependen de forma no lineal de la entrada normalizada. Incorpora proyecciones de atencion lineal GDN, expertos enrutados almacenados como `nn.Parameter` apilados (grouped-gemm) en lugar de `nn.Linear`, un experto compartido, una cabecera MTP (multi-token prediction) y tablas n-gram PLE.

La cuantizacion se realizo con llm-compressor 0.16.0 (`oneshot` + `AWQModifier`), observador de pesos `imatrix_mse` (con caida a MSE uniforme en la pasada residual final) y calibracion sobre `ultrachat_200k` (split train_sft), 64 muestras de 1024 tokens, en CPU (Xeon de 72 nucleos), ~6 horas de ejecucion. Se mantuvieron en BF16: lm_head, embeddings, torre visual, cabecera MTP, tablas n-gram PLE, modulos de hiper-conexion, conv1d, router y puerta del experto compartido. Los mapeos AWQ son personalizados porque los mapeos estandar de Llama fallan en esta arquitectura: se usan `self_attn.v_proj -> self_attn.o_proj` y `shared_expert.up_proj -> shared_expert.down_proj`. Los expertos enrutados requieren `load_quantizable_moe()` para no ser omitidos silenciosamente, y los pesos MTP deben quedar fuera del regex de cuantizacion para evitar fallos del cargador especulativo de vLLM.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento (parser `qwen4` en vLLM).
- Generacion y correccion de codigo: el fine-tune Swift mejora algoritmia y bugfix respecto al modelo base cuantizado.
- Tool calling y function calling nativos (`--enable-auto-tool-choice --tool-call-parser qwen4`).
- Capacidades multimodales: el repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json` para el procesador multimodal, y la torre visual se conserva en BF16.
- Decodificacion especulativa mediante cabecera MTP (3 tokens especulativos, ~2,86 tokens aceptados por paso medidos).
- Contexto largo verificado con needle-in-haystack a 32K, 128K y 256K.
- Modo sleep de vLLM verificado (`--enable-sleep-mode`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en produccion: el modelo soporta tool calling y parser de razonamiento en vLLM, por lo que puede integrarse en pipelines de CI/CD para generar parches, corregir bugs y ejecutar pruebas; en las pruebas del autor obtiene 100% en algoritmia (15 problemas, 58 casos) y 96% en bugfix (10 fragmentos, 25 casos).
- Servicio de chat multi-sesion con contexto largo: con 679.985 tokens de cache KV en 2xRTX 3090 (TP2) y ventana de 512K, es adecuado para atencion al cliente o analisis de documentos extensos con multiples conversaciones concurrentes (504 tok/s agregados en 5 vias).
- Analisis de repositorios y documentos largos: el rendimiento needle-in-haystack a 32K/128K/256K (8/9 en ambos modelos) permite recuperar informacion en contextos de cientos de miles de tokens.
- Despliegue en infraestructura de gama media: al cargar en la imagen oficial `vllm/vllm-openai:qwen4` sin parches ni servicios externos, reduce la complejidad operativa frente a las variantes GPTQ comunitarias que requieren servicio PLE o imagen parcheada.
- Servicio de baja latencia para un solo usuario: con decodificacion especulativa MTP activada se duplica la velocidad de decodificacion en un flujo (128 a 256 tok/s), adecuado para asistentes interactivos.
- Evaluacion de conocimiento y respuesta a preguntas: obtuvo 36/36 en MCQ de conocimiento (aunque el autor senala que las preguntas eran demasiado faciles para discriminar) y mantiene paridad en cumplimiento de formato estricto (12/12 tareas).
- Generacion multimodal: la torre visual y los preprocesadores incluidos permiten servir entradas de imagen y video a traves del procesador multimodal de vLLM.

## Benchmarks y rendimiento

Comparativa del autor en el mismo hardware (2xRTX 3090, TP2, condicion 4-bit), sirviendo ambos modelos en paralelo. A = cuantizacion Base-AWQ completa de la comunidad (formato AutoAWQ, misma cobertura); B = esta Swift-AWQ.

| Dimension | Base-AWQ (A) | Swift-AWQ (B) | Delta |
|---|---|---|---|
| Algoritmia (15 problemas, 58 casos) | 93,1% | 100% | +6,9 pp |
| Bugfix (10 fragmentos, 25 casos) | 88,0% | 96,0% | +8,0 pp |
| Tokens de salida por tarea (12 tareas x3, con razonamiento) | 4569 | 4328 | -5,3% |
| Needle-in-haystack 32K/128K/256K x3 posiciones | 8/9 | 8/9 | paridad |
| Cumplimiento de formato estricto (12 tareas) | 12/12 | 12/12 | paridad |
| MCQ de conocimiento (36) | 36/36 | 36/36 | paridad |
| Sondas de alucinacion (5 librerias falsas) | 2 fabricadas | 3 fabricadas | paridad dentro del ruido |
| Velocidad de decodificacion | 138,7 tok/s | 134,4 tok/s | -3,1% |
| TTFT a 128K | 16,2 s | 15,7 s | paridad |
| Throughput agregado en 5 vias | 510 tok/s | 504 tok/s | paridad |

Decodificacion especulativa (MTP): `--speculative-config '{"method":"mtp","num_speculative_tokens":3}'` ofrece +100% en decodificacion de flujo unico (128 a 256 tok/s, media de 2,86 tokens aceptados por paso) a costa de -33% en throughput concurrente y un limite de cache KV de ~400K.

Calidad absoluta de referencia: el autor del modelo base midio en GPQA con GGUF: BF16 87,17% -> Q8_0 85,96% -> Q4_K_M 83,94% (-3,2 pp frente a BF16). Para esta cuantizacion W4A16 se espera una banda de -2 a -3 pp en tareas de conocimiento frente a BF16.

## Requisitos de hardware

- Checkpoint de ~60 GB en disco (3 shards + `model_mtp.safetensors`).
- Verificado en 2xRTX 3090 (24 GB cada una) con tensor-parallel 2, `--gpu-memory-utilization 0.92` y contexto de 512K; cache KV resultante de 679.985 tokens.
- En GPUs de clase 24 GB, BF16 no es viable (los pesos solos exceden la VRAM), por lo que la comparativa practica es 4-bit Swift frente a 4-bit Base.
- Despliegue con vLLM: imagen oficial `vllm/vllm-openai:qwen4` sin parches. Otras builds recientes de vLLM deberian funcionar, aunque no se han probado.
- Requiere `--shm-size 512m` en Docker (el motor asigna mas de 160 MiB de /dev/shm; el valor por defecto de 64 m provoca fallo de inicializacion).
- Latencia y throughput medidos: TTFT de 15,7 s a 128K, 134,4 tok/s en decodificacion, 504 tok/s agregados en 5 vias; con MTP, 256 tok/s en flujo unico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128 (este) | 35B totales / 3B activos | 512K | W4A16 AWQ, compressed-tensors | Apache 2.0 | Carga en vLLM oficial sin parches; 100% algoritmia, 96% bugfix |
| Base-AWQ comunitario (Qwen4-35B-A3B) | 35B totales / 3B activos | 512K | AutoAWQ 4-bit | Apache 2.0 | Misma cobertura; 93,1% algoritmia, 88,0% bugfix; 138,7 tok/s |
| Variantes GPTQ comunitarias | 35B totales / 3B activos | no disponible | GPTQ | Apache 2.0 | Requieren servicio externo de pesos PLE o imagen parcheada de vLLM |
| ukisai/Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Modelo base del fine-tune; no cabe en GPUs de 24 GB |

## Limitaciones y advertencias

- Verificado unicamente en 2xRTX 3090 (TP2, 512K); el resto de configuraciones no esta probado.
- La cuantizacion introduce una perdida esperada de 2 a 3 pp en tareas de conocimiento y factuales frente a BF16 (banda estimada a partir de mediciones GGUF del modelo base).
- Riesgo de alucinacion presente: en las sondas con 5 librerias falsas el modelo fabrico 3 respuestas (frente a 2 del Base-AWQ), dentro del ruido pero no despreciable.
- Los numeros de ahorro de tokens son conservadores: ambos modelos estuvieron limitados a 8192 tokens en varias tareas.
- El MCQ de conocimiento (36/36) no discrimina porque las preguntas eran demasiado faciles.
- Requiere mapeos AWQ personalizados y `load_quantizable_moe()` para cuantizar correctamente los expertos enrutados; los mapeos estandar de Llama fallan en esta arquitectura.
- Los pesos MTP deben quedar fuera del regex de cuantizacion para evitar fallos del cargador especulativo de vLLM.
- La decodificacion especulativa MTP reduce el throughput concurrente un 33% y limita la cache KV a ~400K.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta; es una publicacion reciente sin validacion comunitaria amplia.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.

## Enlaces

- Hugging Face: https://huggingface.co/Michael6789/Swift-Qwen4-35B-A3B-AWQ-W4A16-GS128
- Modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- vLLM: https://github.com/vllm-project/vllm
