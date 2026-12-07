# Jimbojim2179/Qwen4-35B-A3B-NVFP4-Spark

## Resumen

Qwen4-35B-A3B-NVFP4-Spark es una cuantizacion NVFP4 del modelo multimodal Qwen4-35B-A3B, publicada por el usuario Jimbojim2179. El modelo base lo desarrolla el equipo Qwen (Alibaba), y esta version aplica la receta de cuantizacion por capas que NVIDIA uso en su release Qwen3.6-35B-A3B-NVFP4, trasladandola capa por capa a la arquitectura de Qwen4. El resultado es un checkpoint de aproximadamente 43 GB en disco (frente a unos 114 GB en BF16) que carga en vLLM con `--quantization modelopt`.

La relevancia practica esta en que reduce el peso del modelo hasta hacerlo viable en una unica maquina GB10 (DGX Spark, 128 GB de memoria unificada), manteniendo el codificador de vision en BF16 para conservar la capacidad image-text-to-text. El autor reporta 55-57 tok/s de decodificacion frente a 35-40 tok/s de la version FP8 oficial de Qwen, con una calidad equiparable en sus pruebas.

El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y no es una publicacion oficial de Qwen ni de NVIDIA: es un trabajo de cuantizacion de terceros, con las garantias y riesgos que eso implica. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal y atencion dispersa (sparse attention), hiperconexiones y cabecera MTP; pipeline image-text-to-text |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (el nombre indica A3B, ~3B activos, pero no se confirma en la informacion) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo (`--max-model-len 65536`); maximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (expertos enrutados, experto compartido y `lm_head`, group size 16); FP8 per-tensor estatico en atencion; FP8 en tabla de embeddings n-gram; KV cache FP8; BF16 en router, gates, convs, norms, embeddings, indexer de atencion dispersa, hiperconexiones, proyecciones PLE, codificador de vision y cabecera MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato ModelOpt, compatible con vLLM) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa, un experto compartido y una combinacion de atencion lineal y atencion dispersa. Incorpora elementos propios de la generacion Qwen4: un indexer de atencion dispersa, hiperconexiones y proyecciones PLE, ademas de una cabecera MTP (multi-token prediction) que habilita decodificacion especulativa. El checkpoint cuantizado conserva estos componentes en BF16 para no romper ni la vision ni el MTP.

El proceso de cuantizacion lo realizo el autor con NVIDIA Model Optimizer 0.48.0 sobre transformers 5.26.0, partiendo de la revision `849378c8db0d4537b7c6731738147378729d8920` del modelo base. La calibracion uso 512 muestras de `abisee/cnn_dailymail`; la receta original de NVIDIA tambien emplea Nemotron-Post-Training-Dataset-v2, pero ese dataset esta restringido y no se utilizo. Los 160 layers MLP se etiquetaron como `W4A16_NVFP4` para replicar las etiquetas de NVIDIA, y la tabla n-gram se convirtio a FP8 en un paso final. No hay informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, con modo de razonamiento configurable via `--reasoning-parser qwen4`.
- Generacion de codigo: el autor reporta 37/37 en su suite privada de coding.
- Entrada de imagenes (image-text-to-text): el codificador de vision se mantiene en BF16, por lo que acepta fotos y capturas de pantalla. Probado en extraccion de datos de recibos y facturas.
- Tool calling / function calling nativo, con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Decodificacion especulativa MTP activable mediante `--speculative-config` con `method: mtp`.
- Soporte de contexto largo: hasta 65.536 tokens en la configuracion probada, con recall verificado en documentos reales de 48k tokens.
- Capacidades multilingues: no disponible.

## Casos de uso

- Extraccion de datos de documentos: el modelo procesa imagenes de recibos y facturas y devuelve campos estructurados. El autor valido 173 campos sobre documentos reales, con 117 aciertos, lo que lo hace util en pipelines de digitalizacion contable donde se combine con revision humana.
- Atencion al cliente multi-turno: con 65.536 tokens de contexto y tool calling, puede gestionar conversaciones largas con acceso a sistemas internos via function calling.
- Asistente de codigo en produccion: los 37/37 de la suite de coding y el soporte de tool calling permiten integrarlo en flujos de revision de PR, generacion de tests o autocompletado en IDE mediante vLLM como backend OpenAI-compatible.
- Despliegue en hardware compacto: al ocupar 43 GB en disco y cargar en una GB10 de 128 GB, es adecuado para prototipado y demos en una unica maquina de escritorio o estacion de trabajo, sin cluster.
- Procesamiento de documentos largos: con recall verificado en documentos de 48k tokens, sirve para resumen y Q&A sobre informes extensos, contratos o expedientes.
- Agentes multi-paso: la combinacion de razonamiento, tool calling y decodificacion MTP permite construir agentes que encadenan llamadas a herramientas con latencia reducida (1,9 s de media en 10 tool calls segun el autor).
- Generacion de texto con limites de formato: la suite de writing (12 tareas con restricciones de longitud y formato) obtuvo 11/12 sin alucinaciones, util para generacion de contenido con plantillas estrictas.

## Benchmarks y rendimiento

Los datos disponibles son de una suite privada del autor, no de benchmarks estandar. Se presentan tal cual, con la advertencia de que no son cifras de leaderboard.

| Suite | Qwen 4 FP8 (release oficial) | Este modelo |
|---|---|---|
| General (28 tareas) | 27/28 | 26-28/28 en 3 ejecuciones |
| Coding (37 tareas) | 37/37 | 37/37 |
| Writing (12 tareas, limites de longitud/formato) | 12/12 | 11/12, sin alucinaciones |
| Tool calls (10) | 10/10, 3,8 s de media | 10/10, 1,9 s de media |
| Extraccion de documentos desde imagen (173 campos) | 119/173 | 117/173 |
| Velocidad de decodificacion, 500 tokens | 35-40 tok/s | 55-57 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 43 GB en disco; en una GB10 con 128 GB de memoria unificada el autor usa `--gpu-memory-utilization 0.62`, lo que sugiere un consumo en torno a 79 GB incluyendo KV cache y buffers. La cifra exacta de VRAM para otras GPUs no esta disponible.
- GPU recomendadas: NVIDIA GB10 (DGX Spark) es el unico hardware probado. Por formato (NVFP4 + FP8), requiere GPUs Blackwell o posteriores con soporte de FP4; no se ha validado en A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado. Las RTX 40xx no soportan NVFP4 de forma nativa; las RTX 50xx (Blackwell) podrian ser compatibles, pero el autor no lo ha probado.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (diciembre de 2026) y `--quantization modelopt`. SGLang y TensorRT-LLM no estan probados. llama.cpp y Ollama no se mencionan y probablemente no soporten este formato.
- Latencia y throughput: 55-57 tok/s de decodificacion en GB10 con batch 1; tiempo de carga aproximado de 130 s. Tool calls con latencia media de 1,9 s en la suite de 10 pruebas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-NVFP4-Spark) | 56,8B totales (MoE) | 65.536 en la config probada | NVFP4 W4A16 + FP8 atencion | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (FP8 oficial) | 56,8B totales (MoE) | no disponible | FP8 | Apache 2.0 | Hugging Face, oficial |
| Repos NVFP4 W4A4 (RadixArk, local-inference-lab, cfkydev) | 56,8B totales (MoE) | no disponible | NVFP4 W4A4, atencion FP8/MXFP8/BF16 | Apache 2.0 | Hugging Face |
| Repos NVFP4A16 (primitive-ai, philbert440, kadiraltan) | 56,8B totales (MoE) | no disponible | NVFP4 W4A16, atencion BF16, compressed-tensors | Apache 2.0 | Hugging Face |

La diferencia de este repo frente a los demas es la combinacion de W4A16 en expertos con atencion FP8 per-tensor, siguiendo la receta de NVIDIA para Qwen3.6. No hay datos de benchmarks publicos que permitan comparar calidad entre estas variantes.

## Limitaciones y advertencias

- Solo probado en GB10 con vLLM. Otros GPUs y motores (SGLang, TensorRT-LLM) no estan validados.
- Model Optimizer 0.48.0 soporta oficialmente transformers < 5.19; se ejecuto con 5.26.0 y emite un aviso de "no probado".
- La calibracion uso solo texto de noticias (cnn_dailymail), por lo que dominios alejados de ese registro pueden perder algo mas de precision.
- Es una cuantizacion de terceros, no oficial de Qwen ni de NVIDIA; no hay garantia de soporte ni de mantenimiento.
- Riesgo de alucinacion: el autor reporta 11/12 en writing sin alucinaciones, pero no hay evaluacion sistematica de factualidad.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Aplican todas las limitaciones y terminos de uso del modelo base Qwen4-35B-A3B.
- El formato NVFP4 requiere hardware Blackwell; en GPUs anteriores el modelo no cargara con esta cuantizacion.
- Con 0 descargas y 1 like, el repo carece de validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jimbojim2179/Qwen4-35B-A3B-NVFP4-Spark
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de calibracion: https://huggingface.co/datasets/abisee/cnn_dailymail
- NVIDIA Model Optimizer: no disponible en la informacion proporcionada
- Imagen vLLM `vllm/vllm-openai:qwen4`: no disponible enlace directo en la informacion proporcionada
- Paper o blog del modelo base: no disponible en la informacion proporcionada
