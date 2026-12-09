# Avesed/Qwen4-35B-A3B-INT8-W8A8

## Resumen

Qwen4-35B-A3B-INT8-W8A8 es una cuantizacion INT8 de pesos y activaciones (W8A8) del modelo Qwen4-35B-A3B, un Mixture-of-Experts multimodal desarrollado por el equipo Qwen de Alibaba. La cuantizacion la firma Avesed, un tercero independiente, y se distribuye bajo licencia Apache 2.0. El modelo base combina 256 expertos enrutados con top-8 mas un experto compartido, lo que da unos 3.000 millones de parametros activos sobre un total real de 56.800 millones, incluyendo una tabla de embeddings n-gram de aproximadamente 20.000 millones de parametros.

El interes de esta version es que aplica cuantizacion INT8 tanto a pesos como a activaciones exclusivamente en las FFN de los expertos enrutados, manteniendo el resto de componentes (atencion QSA, Gated DeltaNet, router, experto compartido, torre de vision, cabecera MTP y tabla n-gram) en su formato original. Segun el autor, la divergencia respecto al modelo BF16 es practicamente nula: KL de 0,062 nats/token, identica a la de una variante W8A16 sin cuantizacion de activaciones, lo que indica que la perdida proviene de la propia cuantizacion de pesos y no de las activaciones.

El modelo esta pensado para despliegues en vLLM con soporte de Qwen4, en configuraciones de tensor parallel 2 sobre GPUs con mas de 24 GB de VRAM. Mantiene capacidad multimodal image-text-to-text, modo de razonamiento con etiquetas think y decodificacion especulativa mediante cabecera MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (256 expertos enrutados, top-8, mas experto compartido); 30 capas Gated DeltaNet y 10 capas QSA; hyper-connections; torre de vision; cabecera MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | Aproximadamente 3.000 millones (segun model card del autor) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos simetricos por canal con observador MSE + activaciones dinamicas por token); AWQ en la busqueda de escalas; solo FFN de expertos enrutados |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`int-quantized`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido con mezcla de expertos. Combina 30 capas de Gated DeltaNet (mecanismo de estado recurrente lineal) con 10 capas de atencion QSA, e incorpora hyper-connections para el mezclado entre capas. El enrutamiento usa 256 expertos con top-8 mas un experto compartido siempre activo, lo que reduce el coste computacional por token a unos 3.000 millones de parametros activos. Ademas incluye una tabla de embeddings n-gram de aproximadamente 20.000 millones de parametros, una torre de vision para entrada de imagenes y una cabecera MTP (multi-token prediction) para decodificacion especulativa.

El proceso de cuantizacion lo realizo Avesed con una implementacion propia de AWQ con streaming de capas y semantica de llm-compressor. La calibracion uso 400 muestras de chat (182.000 tokens) con mezcla de codigo, chat en ingles, chino y matematicas. Las escalas de los expertos enrutados se pliegan exactamente en los pesos de mezclado de las hyper-connections. El 7 de diciembre de 2026 se actualizo la cabecera MTP con los pesos oficiales revisados de Qwen, que se mantienen en bf16 (31 tensores) y no se cuantizan. El resto de pesos es identico byte a byte a la subida anterior. No se dispone de informacion sobre el entrenamiento original del modelo base (numero de tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto y razonamiento en ingles y chino, con modo de razonamiento activable mediante etiquetas think.
- Procesamiento de imagenes (pipeline image-text-to-text) gracias a la torre de vision incluida en el checkpoint.
- Razonamiento matematico de varios pasos: 99,0% en GSM8K segun la evaluacion del autor.
- Conocimiento general y profesional: 83,0% en MMLU-Pro.
- Decodificacion especulativa mediante cabecera MTP, que acelera la generacion.
- Capacidad de contexto largo derivada de la combinacion de Gated DeltaNet y QSA (longitud exacta no disponible).
- Integracion con la API OpenAI a traves de vLLM, con parser de razonamiento `qwen4`.

## Casos de uso

- Razonamiento matematico y resolucion de problemas cuantitativos: el modelo alcanza 99,0% en GSM8K, lo que lo hace adecuado para asistentes de calculo, tutoria de matematicas o generacion de explicaciones paso a paso en produccion.
- Analisis de documentos con imagenes: al soportar entrada image-text-to-text, puede procesar capturas, graficos o diagramas junto con texto para tareas de extraccion y resumen.
- Atencion al cliente bilingue ingles-chino: el soporte nativo de ambos idiomas permite desplegar un unico modelo para conversaciones multi-turno en mercados asiaticos y anglosajones.
- Asistentes con razonamiento explicito: el modo thinking con etiquetas think permite separar el razonamiento interno de la respuesta final, util en herramientas donde se quiere auditar el proceso.
- Despliegue en infraestructura con GPUs de 48 GB o mas: con 18,7 GiB de pesos por GPU a TP2, encaja en configuraciones de 2x A6000, 2x L40S o 2x A100 40GB, dejando margen amplio para cache KV.
- Generacion acelerada con MTP: la cabecera de prediccion multi-token permite decodificacion especulativa, adecuada para servicios interactivos donde la latencia importa.
- Evaluacion y experimentacion en investigacion: al mantener calidad casi identica a BF16 (KL 0,062), sirve como sustituto economico del modelo completo en pipelines de evaluacion.

## Benchmarks y rendimiento

Evaluacion realizada por el autor con 2x RTX 3090, tensor parallel 2, vLLM sobre API OpenAI, thinking activado, muestreo con temperatura 1,0, top-p 0,95 y top-k 20.

| Benchmark | Este modelo |
|---|---:|
| GSM8K (200) | 99,0% |
| MMLU-Pro (500) | 83,0% |
| KL respecto a BF16 (nats/token) | 0,062 |
| Acuerdo top-1 con BF16 | 93,7% |

La KL se calculo sobre vocabulario completo en 280 muestras de chat reservadas (138.000 tokens). El autor indica que cualquier perturbacion pequena de Qwen4 ronda 0,06, por lo que este checkpoint se situa en ese suelo: la variante W8A16 sin cuantizacion de activaciones obtiene 0,060. La version INT4 del mismo autor obtiene 0,114. No se evaluaron la entrada de imagen ni la cabecera MTP con este checkpoint. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 18,7 GiB de pesos por GPU con tensor parallel 2 (unos 37,4 GiB totales en pesos); el resto se destina a cache KV.
- GPU recomendadas: 2x A100 40GB, 2x A6000 48GB, 2x L40S 48GB o superiores. El autor advierte que en 2x 24 GB solo quedan unos 55.000 tokens de KV a `--gpu-memory-utilization 0.95`, insuficiente para contextos largos.
- Cabe en consumer GPU: si, en 2x RTX 3090 o 2x RTX 4090, pero con ventana de contexto muy limitada; el autor recomienda la variante INT4 para esas tarjetas.
- Opciones de despliegue: vLLM (obligatorio para INT8 real con `TritonExperts [w=int8, a=int8]`), version main posterior a v0.35.0rc1 o imagen `vllm/vllm-openai:qwen4`. No se mencionan llama.cpp, Ollama ni TGI.
- RAM de host: aproximadamente 35 GB para el servidor, ya que vLLM mantiene la tabla n-gram en memoria del host por defecto.
- Throughput estimado: alrededor de 125 tok/s en decodificacion, comparable a la variante INT4 en las mismas condiciones de memoria.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Avesed/Qwen4-35B-A3B-INT8-W8A8 | 56,8B | ~3B | No disponible | INT8 W8A8 | Apache 2.0 | compressed-tensors |
| Avesed/Qwen4-35B-A3B-INT4-W4A16 | No disponible | ~3B | No disponible | INT4 W4A16 | Apache 2.0 | No disponible |
| Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4 | No disponible | ~3B | No disponible | INT4 W4A16 + NVFP4 en tabla n-gram | Apache 2.0 | No disponible |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B | ~3B | No disponible | Sin cuantizar | Apache 2.0 | safetensors |

La variante INT8 ofrece menor perdida de calidad (KL 0,062 frente a 0,114 de INT4) a cambio de mayor huella de memoria, por lo que es preferible cuando hay VRAM suficiente. La variante con tabla n-gram en NVFP4 reduce el peso de la tabla de 20,5 GB a un formato de 4 bits. No se dispone de datos de benchmarks comparativos entre estas variantes mas alla de la KL y el rendimiento en GPQA-Diamond mencionado para INT4.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de factualidad.
- La cabecera MTP y la entrada de imagen no fueron evaluadas con este checkpoint, por lo que su comportamiento en produccion no esta validado.
- La cuantizacion solo cubre las FFN de los expertos enrutados; el resto de componentes se mantiene en su precision original, lo que limita el ahorro de memoria frente a soluciones mas agresivas.
- Requiere vLLM con soporte especifico de Qwen4 (posterior a v0.35.0rc1); no funciona en otras pilas de inferencia sin adaptacion.
- La tabla n-gram ocupa unos 35 GB de RAM de host por defecto en vLLM, lo que puede ser un cuello de botella en servidores con memoria limitada.
- El modelo tiene 167 descargas y 1 like en el momento de la consulta; es una cuantizacion de terceros, no oficial de Qwen, y su mantenimiento depende de un unico autor.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base por si Qwen anade restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT8-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante INT4-W4A16: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16
- Variante INT4-W4A16 con tabla n-gram NVFP4: https://huggingface.co/Avesed/Qwen4-35B-A3B-INT4-W4A16-Engram-NVFP4
- Commit de pesos MTP actualizados: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Pull request de soporte Qwen4 en vLLM: https://github.com/vllm-project/vllm/pull/71659
