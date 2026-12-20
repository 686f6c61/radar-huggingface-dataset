# anerjy/Swift-Qwen4-35B-A3B-Heretic-oQ4h-ple16-mtp

## Resumen

Swift-Qwen4-35B-A3B-Heretic-oQ4h-ple16-mtp es una cuantizacion de 4 bits en formato oQh (receta oMLX con rotacion Hadamard e imatrix de calibracion) del modelo OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez deriva de ukisai/Swift-Qwen4-35B-A3B. Lo publica el usuario anerjy en Hugging Face y esta pensado para ejecutarse con la libreria MLX de Apple (oMLX) en hardware Apple Silicon, no en CUDA.

El modelo conserva la arquitectura MoE del original (35B parametros totales, 3B activos segun la nomenclatura A3B), la cabeza de prediccion multi-token (MTP) y la tabla de n-gramas / per-layer embeddings en BF16 sin cuantizar ("ple16"). El resultado ocupa unos 59 GB en disco repartidos en 13 shards, frente a los aproximadamente 114 GB del checkpoint BF16 original, lo que permite cargarlo en equipos con memoria unificada de gama alta.

Su relevancia es practica: demuestra una receta reproducible para cuantizar un MoE grande con vision y MTP a 4 bits manteniendo la tabla de lookup en BF16 y calibrando la imatrix sobre los propios pesos "abliterated", con perdida de precision dentro del ruido segun las comprobaciones internas del autor. La naturaleza "uncensored"/"abliterated" del modelo base implica que se ha eliminado el comportamiento de rechazo, lo que condiciona su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal/hibrida, hiper-conexiones y cabeza MTP; encoder de vision incluido |
| Parametros totales | 35B (segun la nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (segun la nomenclatura A3B del ID; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4h: 4-bit affine con group_size 64 y rotacion Hadamard; 624 tensores en 8-bit (embeddings, proyecciones de atencion lineal, shared-expert, proyecciones MTP, pesos de mezcla hyper-connection); cabeza de salida en 6-bit; tabla n-gram/ple en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, ~59 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 35B parametros totales y 3B activos, segun la nomenclatura del identificador. Incluye mecanismos propios de la arquitectura qwen4_moe: proyecciones de atencion lineal, pesos de mezcla de hiper-conexiones (hyper-connection), shared experts y una cabeza de prediccion multi-token (MTP) que actua como draft head para decodificacion especulativa. Ademas incorpora una tabla de lookup de n-gramas / per-layer embeddings (ple) y un encoder de vision, ya que el pipeline declarado es image-text-to-text.

No hay informacion sobre el entrenamiento original (tokens, composicion del dataset, RLHF/DPO). Lo que si documenta la model card es el proceso de cuantizacion: oMLX 0.8.5 con `quantize_oq_streaming(level=4, group_size=64, dtype="bfloat16", enhanced=True, hadamard=True, preserve_ngram_table=True, trust_remote_code=True)`. La imatrix de importancia se calculo sobre los propios pesos Heretic con el set de calibracion `oqe_code_multilingual` (128 muestras x 512 tokens, 785 entradas, sin expertos enrutados sin tokens de calibracion; informe en `oq_imatrix_report.json`). La tabla de n-gramas se preserva en BF16 para evitar degradar el mecanismo de lookup. El modelo base es una version "abliterated" (Heretic) en la que se elimino el comportamiento de rechazo.

## Capacidades

- Generacion de texto y razonamiento en modo estandar y con modo "thinking" (etiquetas think del modelo base).
- Comprension de imagenes: el encoder de vision esta incluido; la model card reporta lectura correcta de una formula ("F = ma") desde imagen.
- Codigo y matematicas: el set de calibracion es `oqe_code_multilingual`, orientado a codigo y multilingue.
- Decodificacion especulativa mediante la cabeza MTP incluida, activable con el ajuste MTP de oMLX.
- Salida estructurada: la card prueba "answer with JSON only" con 4 aciertos de 5 prompts.
- Comportamiento sin rechazos: 1/8 rechazos con thinking desactivado y 0/8 con thinking activado en prompts que los modelos base suelen rechazar.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Inferencia local en Apple Silicon: cargar el modelo con oMLX y `trust_remote_code` en un Mac con memoria unificada suficiente (el autor lo ejecuta en un Mac Studio M3 Ultra), aprovechando el formato MLX nativo y el offload de la tabla BF16 a SSD mediante `qwen4_ple_ssd_offload`.
- Generacion de codigo asistida en local: el modelo esta calibrado con un set de codigo multilingue y conserva los tensores criticos (embeddings, shared-expert, proyecciones MTP) en 8-bit, lo que reduce la degradacion tipica de la cuantizacion en tareas de codigo.
- Decodificacion de baja latencia en un solo flujo: la cabeza MTP incluida permite decodificacion especulativa; el autor mide unos 117 tokens/s en decodificacion de flujo unico en M3 Ultra, adecuado para asistentes interactivos locales.
- Analisis de imagenes y documentos tecnicos: el pipeline image-text-to-text y el encoder de vision permiten extraer formulas, diagramas o texto de capturas y documentos en un flujo local sin enviar datos a la nube.
- Salidas estructuradas para integracion con pipelines: la prueba de JSON-only (4/5 correctos) indica viabilidad para extraccion de campos, aunque conviene validar y reparar la salida porque un caso incluyo texto antes del bloque de codigo.
- Evaluacion de seguridad y red-teaming: al ser un modelo abliterated, es util como sujeto de pruebas para medir tasas de rechazo y comportamiento en prompts sensibles (1/8 rechazos con thinking off, 0/8 con thinking on), siempre en entornos controlados.
- Investigacion sobre cuantizacion de MoE: la receta oQ4h con Hadamard, imatrix propia y tabla n-gram en BF16 sirve como referencia reproducible para comparar perdida de precision frente a builds alternativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo incluye comprobaciones internas del autor en un Mac Studio M3 Ultra con oMLX, comparadas con un build oQ4h previo del Qwen4-35B-A3B Heretic original:

| Comprobacion | Este build | Build previo |
|---|---|---|
| 300 preguntas cortas con respuesta conocida, thinking off | 290 / 300 | 292 / 300 |
| Prompts que los modelos base suelen rechazar (8) | 1 / 8 thinking off; 0 / 8 thinking on | no disponible |
| "Answer with JSON only" (5 prompts) | 4 / 5 | 5 / 5 |
| Lectura de formula desde imagen | "F = ma" exacto | no disponible |
| Decodificacion de flujo unico | ~117 tokens/s | ~115 tokens/s |

El autor indica que la diferencia de precision frente al build previo esta dentro del ruido en ese conjunto (ambos coincidieron en 293/300 respuestas).

## Requisitos de hardware

- Memoria: el repo ocupa 63,3 GB (unos 59 GB segun la card, 13 shards). Con la tabla BF16 descargada a SSD via `qwen4_ple_ssd_offload` se reduce la memoria residente, pero el resto de pesos debe caber en memoria unificada.
- Hardware de referencia: Mac Studio con M3 Ultra, segun las pruebas del autor. No hay datos de ejecucion en CUDA ni en GPU NVIDIA.
- GPU consumer: no aplica directamente, porque el formato es MLX (Apple Silicon). No hay informacion de una version GGUF para RTX 4090 u otras GPU consumer.
- Despliegue: oMLX 0.8.6rc2 (tambien carga en 0.8.5) con soporte Qwen4 y lector oQh, `trust_remote_code` activado, ajuste MTP para la draft head y `qwen4_ple_ssd_offload` para la tabla. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: ~117 tokens/s en decodificacion de flujo unico en M3 Ultra; sin datos de throughput por lotes ni de latencia de prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (oQ4h, 4-bit, MLX) | 35B totales / 3B activos (no verificado) | no disponible | 290/300 en set interno; ~117 tok/s en M3 Ultra | Apache-2.0 | Hugging Face, formato MLX |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | 35B / 3B | no disponible | no disponible | Apache-2.0 | Hugging Face, ~114 GB |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B | no disponible | no disponible | no disponible | Hugging Face |
| oQ4h del Qwen4-35B-A3B Heretic original (build previo del autor) | 35B / 3B | no disponible | 292/300 en set interno; ~115 tok/s | no disponible | no disponible |

La comparativa se limita a la familia de origen; no hay datos de modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: el rechazo se elimino en el modelo base; puede producir contenido sensible o inapropiado y el usuario es responsable de su uso. No es apto para despliegues publicos sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones de factualidad; las comprobaciones internas (290/300) son un conjunto pequeno de preguntas con respuesta conocida.
- Salida estructurada imperfecta: 1 de 5 prompts JSON incluyo texto antes del bloque de codigo; conviene validar y reparar la salida en produccion.
- Contexto e idiomas no declarados: no se puede asumir una ventana concreta ni cobertura multilingue verificada.
- Dependencia de MLX y Apple Silicon: no hay pesos GGUF ni safetensors estandar para CUDA; requiere oMLX con soporte Qwen4 y lector oQh, y `trust_remote_code` activado (implica ejecutar codigo del repositorio).
- Cuantizacion agresiva: 4-bit en la mayoria de tensores con 624 tensores en 8-bit y cabeza en 6-bit; la perdida frente al BF16 no esta medida con benchmarks publicos.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni informes independientes.
- Atribucion obligatoria: la licencia Apache-2.0 exige mantener la atribucion a los repositorios de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anerjy/Swift-Qwen4-35B-A3B-Heretic-oQ4h-ple16-mtp
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Modelo de origen: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Repositorio oMLX: https://github.com/jundot/omlx
