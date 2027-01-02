# colt2822/Qwen4-35B-A3B-NABI-3.25bit

## Resumen

Qwen4-35B-A3B-NABI-3.25bit es una conversion cuantizada a 3,25 bits por peso del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario colt2822 para su runtime CUDA propio, NaBi v5. Se trata de un transformer Mixture-of-Experts (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con 40 capas de backbone y 256 expertos enrutados por capa, segun los datos de la model card. La cuantizacion afecta a los 256 expertos enrutados de cada capa, al experto compartido y a las proyecciones de atencion empaquetadas; el router y los embeddings de tokens se mantienen en BF16, la cabeza de salida en Q8 y la tabla de n-gramas en el host en INT4 con escala FP16.

El modelo esta disenado para ejecutarse en una sola GPU NVIDIA de 24 GB (medido en RTX 4090) con una ventana de contexto de 524.288 tokens, salida incluida, mediante KV cache PRO-Q4 y decodificacion especulativa hibrida. Segun la model card, resuelve 152 de 164 problemas de HumanEval (92,7%) en modo greedy sin modo de razonamiento, frente a 146 del release 2,9-bit y 139 del 2,25-bit, y se sitúa a la par de cuantizaciones llama.cpp UD-IQ2_XXS (151) y UD-Q4_K_M (153). Su relevancia para desarrolladores e investigadores radica en demostrar que un MoE de 35B puede caber en una GPU de consumo con contexto extremadamente largo y calidad de codigo casi equivalente a cuantizaciones de 4 bits, a costa de requerir un runtime especifico no estandar.

El repo ocupa aproximadamente 27 GB: 16,41 GB para los pesos NaBi v5, 10,56 GB para la tabla de n-gramas obligatoria y 13,31 MB para el tokenizer de Qwen sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (40 capas, 256 expertos enrutados + experto compartido) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 524.288 tokens (salida incluida) |
| Tipos de cuantizacion | 3,25 bits/peso en expertos enrutados, experto compartido y proyecciones de atencion; BF16 en router y embeddings; Q8 en cabeza de salida; INT4 con escala FP16 por fila en tabla n-gramas; KV cache PRO-Q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NaBi v5 propietario (`.nabi`) + tabla n-gramas (`.ngram_q4`) + `tokenizer.json` de Qwen |

## Arquitectura y entrenamiento

El modelo es una conversion de precision y layout del checkpoint Qwen4-35B-A3B, que segun la model card tiene 40 capas de backbone con 256 expertos enrutados por capa mas un experto compartido, y proyecciones de atencion empaquetadas. La cuantizacion a 3,25 bits incluye las escalas de cuantizacion, lo que explica que los pesos ocupen 16,41 GB frente a los ~70 GB en BF16 de un modelo de 35B. La tabla de n-gramas (10,56 GB, INT4 con escala FP16 por fila) se mantiene en el host y se combina con un "draft layer" y una tabla n-grama precalentada para decodificacion especulativa hibrida (`--spec hybrid`), que acelera la generacion sin cambiar la salida (segun las mediciones, las drafts no alteraron el output a 4K, 64K ni 512K).

No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF/DPO. Tampoco se documentan innovaciones arquitectonicas propias del modelo base mas alla del esquema MoE, ni detalles sobre la atencion (si es estandar, linear o hibrida) mas alla de que las proyecciones se empaquetan y cuantizan. El runtime NaBi v5 es el que aporta las optimizaciones propias: KV cache PRO-Q4, decodificacion especulativa hibrida y tabla n-grama en host.

## Capacidades

- Generacion de texto en modo texto (el encoder de vision se omite en esta conversion).
- Generacion y resolucion de problemas de codigo: HumanEval 152/164 (92,7%) en greedy, sin modo de razonamiento, con un maximo de 2.048 tokens y drafts hibridas.
- Contexto largo de hasta 524.288 tokens salida incluida, validado con un prompt de 523.776 tokens que contenia tres codigos ocultos y los devolvio todos.
- Decodificacion especulativa hibrida mediante draft layer y tabla n-grama precalentada, sin cambio en la salida.
- Ejecucion en una sola GPU NVIDIA de 24 GB con cuBLAS (medido en RTX 4090).
- Capacidades multilingues: no se documentan idiomas en la model card; no disponible.
- Modo de razonamiento (thinking): la model card no lo documenta para esta conversion; si el modelo base lo tiene, las etiquetas think no se describen en la ficha del autor.
- Tool calling / function calling: no disponible.
- Capacidades de agentes o multi-step reasoning: no disponibles.

## Casos de uso

- Generacion de codigo asistida en local: un desarrollador con una RTX 4090 o 3090 puede cargar el modelo en ~19,8 GB de VRAM pico y obtener completaciones de codigo con calidad comparable a cuantizaciones de 4 bits en llama.cpp (HumanEval 92,7% frente a 93,3% de UD-Q4_K_M), sin necesidad de GPU de centro de datos.
- Procesamiento de repositorios completos o documentos muy largos: con 524.288 tokens de contexto se pueden pasar ficheros de codigo fuente, logs o contratos extensos sin trocear, gracias a la KV cache PRO-Q4 y a la tabla n-grama en host que alivia la memoria de GPU.
- Inferencia offline en estaciones de trabajo sin acceso a la nube: la combinacion de pesos .nabi de 16,41 GB y tabla n-grama de 10,56 GB cabe en disco de consumo (27 GB) y en RAM del host para cachear la tabla.
- Evaluacion comparativa de cuantizaciones: el propio autor ofrece los releases 2,25-bit y 2,9-bit con el mismo pipeline, lo que permite medir la degradacion de calidad frente al coste en memoria (1 GB y 2,6 GB extra respectivamente) en tareas de codigo con HumanEval como referencia.
- Prototipado de agentes con contexto largo (experimental): aunque no se documenta tool calling, la ventana de 524K y la velocidad de decodificacion (hasta ~302 tokens/s con drafts a 64K) permiten probar bucles de razonamiento multi-turno con prompts muy largos, siempre con validacion manual.
- Benchmarking de runtimes personalizados: dado que el modelo solo carga en NaBi v5 y no en llama.cpp, Transformers ni paquetes CPU, sirve para caracterizar el rendimiento de un runtime propio en CUDA (prefill de 8.426 tokens/s a 4K y 6.557 tokens/s a 512K) frente a alternativas como llama.cpp.

## Benchmarks y rendimiento

Resultados de HumanEval publicados en la model card (greedy, una sola tentativa por problema, sin modo de razonamiento, maximo 2.048 tokens, drafts hibridas, mismo grader):

| Modelo | Resueltos | Porcentaje |
|---|---:|---:|
| NaBi 2.25-bit | 139 | 84,8% |
| NaBi 2.9-bit | 146 | 89,0% |
| NaBi 3.25-bit | 152 | 92,7% |
| llama.cpp UD-IQ2_XXS | 151 | 92,1% |
| llama.cpp UD-Q4_K_M | 153 | 93,3% |

Rendimiento medido en una RTX 4090 con KV cache PRO-Q4 asignada para 512K y tabla n-grama precalentada:

| Prompt | 4K | 64K | 512K |
|---|---:|---:|---:|
| Prefill (tokens/s) | 8.426 | 7.942 | 6.557 |
| Decode sin drafts (tokens/s) | 192 | 190 | 176 |
| Decode con drafts hibridas (tokens/s) | 259 | 302 | 288 |

Peak memory de toda la tarjeta: 19.806 MiB. Las cifras de 4K y 64K son medianas de tres ejecuciones; las de 512K (523.776 tokens de prompt) son ejecuciones unicas. La velocidad de las drafts depende del texto. El autor senala que las diferencias frente a 2.9-bit (12 a 6, McNemar p = 0,24) no son concluyentes, mientras que frente a 2.25-bit (16 a 3, p = 0,004) si lo son, y que no se distingue de los dos ficheros de llama.cpp. No hay datos de MMLU, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~19,8 GB pico medidos en RTX 4090 con KV cache PRO-Q4 para 512K; el modelo necesita alrededor de 1 GB mas que el release 2,9-bit y 2,6 GB mas que el 2,25-bit.
- GPU recomendadas: el autor ha medido solo en RTX 4090; el build soporta RTX 3090 (`QWEN4_ARCH=86`) y RTX 5090 (`QWEN4_ARCH=120`, CUDA 12.8 o posterior), pero no hay mediciones publicadas para esas tarjetas.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB); los 19,8 GB pico dejan margen reducido, por lo que conviene reducir `--max-seq` si se necesita mas VRAM libre.
- Opciones de despliegue: exclusivamente el runtime NaBi v5 (`build/nabi_qwen4_cuda` + `tools/qwen4_run.py`), compilado con CUDA toolkit, cuBLAS, compilador C++17, Make, zlib, Git y Python 3.10+. No es compatible con llama.cpp, Transformers estandar, paquetes CPU de NaBi ni lectores NaBi anteriores. En v0.5.0 el comando `nabi pull qwen4-35b:3.25bit` no funciona; hay que usar `hf download`.
- Latencia y throughput: prefill 8.426 tokens/s a 4K y 6.557 a 512K; decode 176-192 tokens/s sin drafts y 259-302 tokens/s con drafts hibridas.
- Almacenamiento y RAM: ~27 GB en disco; la tabla n-grama (10,56 GB) y los embeddings de tokens residen en el host, por lo que debe haber RAM suficiente para cachearlos.

## Comparativa con modelos similares

| Modelo | Tamano / cuantizacion | Contexto | HumanEval (mismo grader) | Licencia | Runtime / disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NABI-3.25bit | 35B totales, 3B activos; 3,25 bits; 16,41 GB pesos + 10,56 GB n-gramas | 524.288 tokens | 152/164 (92,7%) | Apache 2.0 | Solo NaBi v5 en GPU NVIDIA |
| Qwen4-35B-A3B-NABI-2.9bit | 35B totales, 3B activos; 2,9 bits | no disponible | 146/164 (89,0%) | Apache 2.0 | Solo NaBi v5 |
| Qwen4-35B-A3B-NABI-2.25bit | 35B totales, 3B activos; 2,25 bits | no disponible | 139/164 (84,4%) | Apache 2.0 | Solo NaBi v5 |
| Qwen4-35B-A3B (llama.cpp UD-IQ2_XXS) | 35B totales, 3B activos; ~2 bits | no disponible | 151/164 (92,1%) | Apache 2.0 | llama.cpp |
| Qwen4-35B-A3B (llama.cpp UD-Q4_K_M) | 35B totales, 3B activos; ~4 bits | no disponible | 153/164 (93,3%) | Apache 2.0 | llama.cpp |
| Qwen4-35B-A3B (checkpoint original) | 35B totales, 3B activos; BF16 | no disponible | no disponible | Apache 2.0 | Transformers, vLLM, TGI (no confirmado en la info disponible) |

La model card advierte que los resultados no son comparables con benchmarks publicados que usan modo de razonamiento, y que las filas NaBi provienen de versiones distintas del motor (las cifras corresponden al commit `8631a86`, contenido en v0.5.0 pero que no fue benchmarkeado directamente; v0.4.1 carga el modelo a la misma velocidad pero su texto greedy diferia tras 14 tokens en una comparacion).

## Limitaciones y advertencias

- Solo texto: el encoder de vision del modelo base se omite en esta conversion.
- Compatibilidad muy restringida: requiere el ejecutable independiente NaBi v5; llama.cpp, Transformers y los paquetes CPU de NaBi no pueden abrirlo.
- La cuantizacion a 3,25 bits puede cambiar las salidas respecto al modelo base; no hay datos de divergencia mas alla de la comparacion de 14 tokens con v0.4.1.
- Las metricas de HumanEval son de una unica tentativa greedy, sin modo de razonamiento y con maximo 2.048 tokens; no comparables con resultados publicados en modo thinking.
- Los scores de HumanEval provienen del commit `8631a86` y no del build exacto de v0.5.0; ademas, las filas NaBi de la tabla comparativa usan versiones distintas del motor.
- El modelo solo se ha medido en RTX 4090; el soporte para RTX 3090 y RTX 5090 se anuncia via `QWEN4_ARCH` pero no hay datos de rendimiento.
- Con 19,8 GB de pico en una tarjeta de 24 GB el margen es estrecho; ventanas de contexto menores o cargas concurrentes pueden provocar OOM.
- La tabla n-grama y los embeddings de tokens viven en el host: sin RAM suficiente, la inferencia se degrada o falla.
- Sesgos conocidos, riesgo de alucinacion, idiomas soportados y restricciones de uso comercial especificas: no disponibles en la informacion proporcionada; la licencia heredada es Apache 2.0.
- No se documentan capacidades de tool calling, function calling ni agentes; cualquier uso de ese tipo deberia validarse empiricamente.
- El comando `nabi pull qwen4-35b:3.25bit` no funciona en v0.5.0; hay que descargar con `hf download` y verificar SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-3.25bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Repositorio NaBi (rama v0.5.0): https://github.com/colt2822/nabi/tree/v0.5.0
- Commit de metricas: https://github.com/colt2822/nabi/commit/8631a86c35eba8946436eb6010d107b91a98a04e
- Release NaBi 2.9-bit: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-2.9bit
- Release NaBi 2.25-bit: https://huggingface.co/colt2822/Qwen4-35B-A3B-NABI-2.25bit
