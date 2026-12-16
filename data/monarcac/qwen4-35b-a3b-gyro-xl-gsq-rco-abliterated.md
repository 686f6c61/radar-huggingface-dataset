# Monarcac/Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated

## Resumen

Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated es una cuantizacion GGUF de Qwen/Qwen4-35B-A3B, un modelo de lenguaje de tipo Mixture-of-Experts con 35.037.607.040 parametros totales, publicado por el usuario Monarcac. El modelo base pertenece a la familia Qwen4 y esta orientado a generacion de texto conversacional, con soporte declarado para ingles, castellano y chino. La variante Gyro-XL aplica una compresion agresiva de los expertos enrutados mediante rotaciones de Hadamard y el formato propietario TQP7, y ademas incorpora una ablacion (eliminacion de mecanismos de rechazo) obtenida a partir de un LoRA de terceros.

La relevancia de esta ficha radica en que propone ejecutar un MoE de 35B en una GPU consumer de 8 GB mediante el runtime Strata, manteniendo una cache de expertos en VRAM y transmitiendo el resto desde RAM del sistema. El autor reporta 33-36 tokens por segundo de decodificacion en una RTX 4060 Ti de 8 GB con 32 GB de DDR4, con contexto probado de hasta 256K tokens. No obstante, el formato de expertos no es compatible con llama.cpp, LM Studio ni Ollama, lo que limita su adopcion fuera del ecosistema Strata.

La licencia declarada es Apache 2.0, aunque el propio autor etiqueta el modelo como "uncensored", "abliterated" y "not-for-all-audiences", lo que introduce consideraciones adicionales para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con columna densa y 10.240 expertos enrutados |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (256K), segun la configuracion de referencia del autor |
| Tipos de cuantizacion | TQP7 (tipo GGUF 149) para expertos enrutados; columna densa mayoritariamente Q8_0, con Q6_K y Q5_K; down_proj de capas L10-29 en IQ4_NL con rotacion Hadamard; embeddings en BF16 |
| Idiomas soportados | en, es, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con pack de runtime Strata APR v5 y tabla n-gram/PLE en GGUF separado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, no un entrenamiento desde cero. La arquitectura subyacente es un Mixture-of-Experts con 10.240 expertos enrutados y una columna densa ("dense spine"). La cuantizacion se realizo en dos fases documentadas por el autor. La fase A (Gyro-XL) empleo calibracion con 61 secuencias de 512 tokens para generar 251 Hessianas densas y una matriz de saliencia de expertos de dimensiones [40, 256, 256] en FP16. Sobre esa base se aplico una asignacion de bits no uniforme mediante Riemannian Constrained Optimization y Gumbel-Softmax Quantization, con una media de 6,55 bits por peso en esa etapa. Los 10.240 expertos enrutados se rotaron con transformadas Sylvester-Walsh-Hadamard de bloque 128 con signo explicito y se empaquetaron en TQP7; las capas centrales (L10-29) mantienen down_proj en IQ4_NL con rotacion Hadamard. El autor reporta un error maximo absoluto de swiglu_gauge de 8,196e-8 sobre 8.900 expertos compensados.

La fase B consistio en una limpieza de la columna densa (eliminacion de deltas de fine-tuning de un build interno de investigacion y restauracion byte a byte de los tensores de normalizacion HC a los valores originales de Qwen4) y en la ablacion del modelo. La ablacion se realizo plegando proyectores de rechazo P3 de rango 2 (52 proyectores en las capas L8-33) procedentes del LoRA de ablacion de SC117 directamente en los pesos densos, sin sidecar en tiempo de ejecucion. Las matrices densas afectadas se recodificaron en Q8_0. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen4.
- Razonamiento con nivel de esfuerzo configurable (el autor recomienda "Xhigh").
- Capacidades agenticas y de codigo, segun las etiquetas del repositorio ("agentic", "qwen4").
- Soporte multilingue declarado para ingles, castellano y chino.
- Modo "uncensored" / "abliterated": los mecanismos de rechazo fueron eliminados mediante proyeccion de rango 2.
- Contexto largo de hasta 262.144 tokens, con decodificacion estable segun las mediciones del autor.
- Decodificacion especulativa configurable (parametro `--spec 2` en la configuracion de referencia).
- No se declara soporte de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 262.144 tokens) gracias a su ventana extendida, lo que permite mantener historiales extensos de cliente sin truncar.
- Generacion de codigo asistida en local: las etiquetas "agentic" y "qwen4" y el nivel de razonamiento Xhigh lo orientan a tareas de programacion, aunque no se documenta tool calling explicito.
- Despliegue en estaciones de trabajo con GPU de 8 GB: su razon de ser es ejecutar un MoE de 35B en hardware consumer mediante el runtime Strata, con cache de expertos en VRAM y streaming desde RAM.
- Procesamiento de documentos largos: con 256K de contexto puede resumir o analizar contratos, informes o libros completos en una sola pasada.
- Investigacion sobre cuantizacion de MoE: el repositorio documenta en detalle el pipeline GSQ-RCO y TQP7, util como referencia tecnica para experimentos de compresion.
- Roleplay y generacion creativa: el autor incluye una columna de muestreo especifica para roleplay probada por la comunidad, con temperatura 0,8 y top-k 40.
- Evaluacion de modelos ablacionados: sirve para estudiar el efecto de eliminar mecanismos de rechazo en un MoE de 35B, comparando con el modelo base Qwen4-35B-A3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas de rendimiento de inferencia:

| Hardware | Decodificacion | Prefill | Fuente |
|---|---|---|---|
| RTX 4060 Ti 8 GB + 32 GB DDR4 + i5-13400 | 33-36 tok/s (mediana), estable de 5K a 261K tokens de prompt | ~890-960 tok/s | Medido: logs del servidor Strata 0.1.77, 333 peticiones |
| GPU de estacion de trabajo de 24 GB | 70-75+ tok/s | no disponible | Reportado |

Desglose de decodificacion en la RTX 4060 Ti: mediana de 33,5 tok/s por debajo de 16K, 34,6 tok/s entre 16K y 64K, 32,9 tok/s entre 64K y 128K y 36,4 tok/s entre 128K y 256K. La cache de expertos mantiene unos 2.200 de los 10.240 expertos residentes en VRAM, con una tasa de acierto mediana de aproximadamente el 90%. El prompt mas largo servido fue de 261.642 tokens.

## Requisitos de hardware

- VRAM minima: 8 GB en GPU NVIDIA con CUDA 12-13, segun la configuracion medida por el autor.
- RAM del sistema: 32 GB recomendados para el streaming de expertos desde memoria.
- Almacenamiento: SSD con espacio para la tabla n-gram (el repo ocupa 21,2 GB y la tabla n-gram BF16 se descarga aparte).
- GPU recomendadas: RTX 4060 Ti 8 GB (configuracion medida); GPU de estacion de trabajo de 24 GB (rendimiento reportado de 70-75+ tok/s). No se documentan pruebas en A100, H100 ni otras GPUs de datacenter.
- Cabe en GPU consumer de 8 GB, pero unicamente con el runtime Strata.
- Opciones de despliegue: exclusivamente Strata >= 0.1.77 con el pack APR v5. Stock llama.cpp, LM Studio y Ollama no pueden decodificar el formato TQP7 (tipo GGUF 149).
- Latencia y throughput: prefill de ~890-960 tok/s y decodificacion de 33-36 tok/s en la RTX 4060 Ti 8 GB; 70-75+ tok/s en GPU de 24 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated (este) | 35,04B (MoE) | 262.144 | GGUF TQP7 + Strata | Apache 2.0 | Ablacionado, requiere Strata |
| Qwen/Qwen4-35B-A3B (base) | 35,04B (MoE) | no disponible | pesos originales | Apache 2.0 | Modelo base sin ablacion ni cuantizacion TQP7 |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35,04B (MoE) | no disponible | GGUF (UD) | no disponible | LoRA de ablacion usado como fuente; compatible con runtimes GGUF convencionales |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,04B (MoE) | no disponible | GGUF | no disponible | Repositorio de la tabla n-gram/PLE usada por este modelo |

## Limitaciones y advertencias

- Dependencia total de Strata: el formato TQP7 (tipo GGUF 149) con rotacion Hadamard no se puede decodificar con llama.cpp estandar, LM Studio ni Ollama.
- Modelo ablacionado: los mecanismos de rechazo se eliminaron deliberadamente; el autor lo etiqueta como "uncensored", "abliterated" y "not-for-all-audiences", lo que aumenta el riesgo de generar contenido inapropiado o danino.
- Riesgo de alucinacion: no hay benchmarks de calidad publicados que permitan acotar el comportamiento factual tras la cuantizacion y la ablacion.
- La tabla n-gram/PLE no esta incluida en el repositorio y debe descargarse de un repositorio externo (ISTA-DASLab), lo que anade una dependencia.
- Idiomas limitados a en, es y zh; no se declara soporte para otras lenguas.
- Si la decodificacion cae a pocos tokens por segundo, el autor recomienda aumentar `--vram-reserve-mib` a 512 o reducir `--max-context`.
- La licencia Apache 2.0 permite uso comercial, pero la naturaleza ablacionada y la etiqueta "not-for-all-audiences" exigen evaluacion propia antes de produccion.
- Los parametros activos del MoE no se detallan en la informacion disponible, lo que dificulta estimar coste computacional teorico.
- El modelo se creo y actualizo en diciembre de 2026; la informacion de calidad es escasa (1 like, 2.392 descargas) y no hay evaluaciones independientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Monarcac/Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime Strata: https://huggingface.co/strata-engine
- LoRA de ablacion de SC117: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Tabla n-gram/PLE: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Discusion de la comunidad sobre muestreo para roleplay: https://huggingface.co/Monarcac/Qwen4-35B-A3B-Gyro-XL-GSQ-RCO-Abliterated/discussions/2
