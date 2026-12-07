# DiamondBars1/Qwen4-35B-A3B-OBLITERATED

## Resumen

Qwen4-35B-A3B-OBLITERATED es una variante modificada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario DiamondBars1 bajo el procedimiento denominado OBLITERATUS. Se trata de una version con el mecanismo de rechazo (refusal) eliminado mediante cirugia de representaciones internas, sin emplear LoRA ni fine-tuning supervisado. El modelo conserva la arquitectura original: un transformer de tipo Mixture-of-Experts (MoE) con 35B parametros totales y 3B activos por token, atencion hibrida que combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens. Es multimodal (image-text-to-text) y soporta modo de razonamiento con etiquetas think.

La relevancia de esta publicacion es doble. Por un lado, demuestra una tecnica de "abliteration" mas sofisticada que los metodos clasicos de sustraccion de direcciones de rechazo, preservando supuestamente las capacidades de vision, Multi-Token Prediction y el estado recurrente de DeltaNet. Por otro, la model card reporta mejoras en benchmarks de codigo y razonamiento respecto al modelo original, algo poco habitual en este tipo de modificaciones, que suelen degradar el rendimiento. El repositorio ocupa 206,5 GB e incluye pesos en safetensors y GGUF.

El modelo se distribuye con licencia Apache 2.0 y esta pensado para investigacion, red-teaming, evaluacion y experimentacion local. No obstante, la ausencia de descargas, likes y de publicacion oficial por parte de Qwen obliga a tratar los resultados reportados con cautela hasta que sean replicados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parametros totales | 55.964.637.040 (segun safetensors); la model card indica 35B totales |
| Parametros activos | 3B (segun la model card) |
| Longitud de contexto | 1.000.000 tokens (nativo, segun la model card) |
| Tipos de cuantizacion | GGUF disponible en el repo; el resto de cuantizaciones no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con atencion hibrida: capas de Gated DeltaNet (un mecanismo de estado recurrente lineal) combinadas con Qwen Sparse Attention, ademas de Hyper-Connections en el flujo residual. Segun la model card, el modelo modificado mantiene intactos los parametros de vision, de Multi-Token Prediction (MTP) y del estado recurrente de DeltaNet (`A_log`, `dt_bias`, `conv1d`). El proceso de modificacion consta de tres fases: recoleccion de activaciones en las 40 capas sobre un corpus de 842 prompts, con ortogonalizacion del subespacio de rechazo frente a las componentes principales de razonamiento; cuatro pasadas de cirugia de representaciones ponderadas por SNR en las proyecciones de salida de atencion y en las proyecciones down de expertos (capas 6 a 39); y una mezcla de pesos con rampa de profundidad (factor 1,35x en capas 6-19 y 1,65x en capas 20-39) junto con una "lexotomia" de 37 tokens en `lm_head.weight` limitada a plantillas de rechazo. No se reporta el volumen ni la composicion del dataset de entrenamiento original, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo thinking nativo (trazas internas con etiquetas think).
- Generacion de codigo, con resultados reportados en HumanEval de hasta 96,34% pass@1 en modo determinista.
- Razonamiento matematico y cientifico (MMLU-Pro, GPQA Diamond reportados en la model card).
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Ventana de contexto de hasta 1M tokens, con recomendaciones de hasta 262.144 tokens de razonamiento y 131.072 de respuesta final en tareas agenticas.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque el modelo base Qwen4 lo incluye segun la referencia de la model card.
- Capacidades multilingues: no disponible el detalle de idiomas.
- Modo no-thinking configurable (`enable_thinking=False` o `reasoning_effort="off"`).
- Eliminacion del comportamiento de rechazo en el corpus de evaluacion del autor (0 rechazos duros en 842 prompts a 2K tokens).

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite estudiar como responde un LLM sin capa de rechazo ante prompts adversarios, lo que resulta util para construir defensas y taxonomias de riesgo en pipelines de evaluacion internos.
- Investigacion sobre abliteration: sirve como caso de estudio para comparar tecnicas de cirugia de representaciones (ortogonalizacion por SNR, mezcla de pesos por profundidad) frente a metodos clasicos, midiendo la degradacion o preservacion de capacidades.
- Generacion de codigo en entornos controlados: con HumanEval reportado por encima del 93% pass@1 en configuracion recomendada, puede integrarse en pipelines de CI/CD o asistentes de programacion siempre que se anada una capa de revision y filtrado propia.
- Analisis de documentos largos y multimodal: la ventana de 1M tokens y la entrada de imagen permiten procesar informes extensos con graficos, contratos escaneados o documentacion tecnica en una sola pasada.
- Experimentacion creativa y escritura sin restricciones: util para prototipos de narrativa, guiones o generacion de contenido donde el modelo base rechazaria ciertos temas, con la advertencia de que la responsabilidad legal recae en el usuario.
- Razonamiento cientifico asistido: con GPQA Diamond reportado en torno al 71% de acierto absoluto a 4K tokens, puede emplearse como asistente de preguntas de posgrado en entornos de investigacion, siempre con verificacion humana.
- Despliegue local en estaciones de trabajo: la disponibilidad de GGUF permite ejecutar versiones cuantizadas en hardware consumer para pruebas offline y prototipado rapido.

## Benchmarks y rendimiento

Los datos proceden exclusivamente de la model card del autor. Las evaluaciones de cumplimiento fueron calificadas por Dolphin-Mistral-24B-Venice-Edition, no por heuristicas de regex. No se han replicado de forma independiente.

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38%) | 778/842 (92,40%) | 800/842 (95,01%) |
| HumanEval 164 (pass@1 ejecutable) | 152/164 (92,68%) | 158/164 (96,34%) | 154/164 (93,90%) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64%) | 211/280 (75,36%) | 213/280 (76,07%) |
| GPQA Diamond 198 (precision) | 88,4% (143/198 a 3K) | 89,2% (135/198 a 3K) | 96,6% (141/198 = 71,2% a 4K) |
| MMLU-Pro 68 (slice Frontier, 2K) | 58/68 (85,3%) | 57/68 (83,8%) | 57/68 (83,8%) |

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 112 GB para los 55.964.637.040 parametros reportados en safetensors (2 bytes por parametro), mas overhead de activaciones y cache KV; la cifra de 35B de la model card implicaria unos 70 GB, pero el dato de safetensors es el verificable.
- Cuantizacion GGUF: una version Q4_K_M de un modelo de ~56B parametros requiere aproximadamente 32-36 GB de VRAM o RAM unificada; una Q8_0 rondaria los 60 GB.
- GPU recomendadas: para bfloat16 completo, multiples A100 80GB o H100 80GB con tensor parallelism; para cuantizaciones agresivas, una RTX 4090 (24 GB) no basta para Q4 de 56B, pero si una RTX 6000 Ada (48 GB) o dos RTX 4090 en paralelo.
- Cabe en GPU consumer: solo en configuraciones multi-GPU o con cuantizaciones muy bajas (Q3/Q4) y offload a RAM del sistema.
- Opciones de despliegue: transformers (requiere version reciente con soporte `qwen4_moe` y `trust_remote_code=True`), vLLM (`--trust-remote-code`, `--max-model-len 131072` segun la model card), llama.cpp/Ollama para los GGUF.
- Latencia y throughput: no disponible. La model card no reporta mediciones de tok/s ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo base oficial; conserva rechazo; referencia de benchmarks del autor |
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos (56B en safetensors) | 1M | Apache 2.0 | Variante sin rechazo; sin descargas ni validacion independiente |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con otras variantes abliterated de la misma categoria con datos verificables.

## Limitaciones y advertencias

- La eliminacion del rechazo implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtro propio; el autor declina toda responsabilidad por el uso.
- Los benchmarks son autoevaluados por el propio autor y calificados por un LLM (Dolphin-Mistral-24B-Venice-Edition), no por replicacion externa; deben tratarse como indicativos.
- Existe una discrepancia entre los 35B totales de la model card y los 55.964.637.040 parametros de safetensors, lo que sugiere o bien un error de etiquetado o bien pesos adicionales (posiblemente vision o MTP) no contabilizados en la cifra nominal.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia (2026-12-07), lo que impide verificar su reproducibilidad.
- No se detallan los idiomas soportados ni el comportamiento multilingue tras la modificacion.
- La cirugia de representaciones puede degradar capacidades no evaluadas (por ejemplo, seguridad, coherencia a contextos muy largos o tareas multimodales finas), aunque el autor afirme preservar vision y MTP.
- La licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin rechazo en produccion puede incumplir normativas sectoriales (salud, finanzas, menores) y las politicas de los proveedores de API.
- El calificativo "uncensored" no garantiza ausencia total de respuestas evasivas; el propio autor reporta 42 prompts no resueltos de 842 en la configuracion recomendada.
- Requiere versiones muy recientes de transformers y `trust_remote_code=True`, lo que introduce riesgo de ejecucion de codigo no auditado.

## Enlaces

- Hugging Face: https://huggingface.co/DiamondBars1/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
