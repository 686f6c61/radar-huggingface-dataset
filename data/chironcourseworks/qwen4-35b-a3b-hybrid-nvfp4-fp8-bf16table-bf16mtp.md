# ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8-BF16Table-BF16MTP

## Resumen

Qwen4-35B-A3B-Hybrid-NVFP4-FP8-BF16Table-BF16MTP es una cuantizacion post-entrenamiento hibrida del modelo Qwen4-35B-A3B de Alibaba, un transformer de mezcla de expertos (MoE) con 35B parametros totales y unos 3B activos por token. La ha publicado el usuario independiente ChironCourseworks utilizando NVIDIA Model Optimizer, y no esta afiliada ni respaldada por el equipo Qwen ni por NVIDIA. Su proposito es reducir el peso del checkpoint de 105,84 GiB en BF16 a 61,42 GiB, permitiendo servir el modelo en una sola GPU Blackwell (GB10) con aproximadamente 21 GiB de pesos residentes en memoria de video.

La estrategia de cuantizacion es selectiva: los 256 expertos enrutados por capa (40 capas) se almacenan en NVFP4 con valores E2M1, bloques de 16 elementos y escalas de bloque FP8 (E4M3); las capas densas (proyecciones de atencion, proyecciones gated-delta y experto compartido) se guardan en FP8 con escala por tensor; y la cache KV tambien pasa a FP8. Se mantienen en BF16 los embeddings, la cabeza LM, el router, las normas, la torre de vision, la cabeza de prediccion multi-token (MTP) y una tabla de embeddings n-gram de 38 GiB que se lee desde los ficheros del checkpoint en tiempo de servicio.

El resultado es relevante para quienes despliegan modelos MoE grandes en hardware limitado: segun las mediciones del autor, el rendimiento en tareas de razonamiento y codigo cae solo marginalmente respecto al BF16 original (una media de -1,08 puntos en cuatro benchmarks con un intervalo de confianza del 95% de -2,04 a -0,10), mientras que el throughput de generacion casi se duplica (363,0 frente a 188,2 tokens/s en un GB10). Es, por tanto, una opcion practica para inferencia en produccion sobre GPUs Blackwell de consumo profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 40 capas (30 gated delta-rule + 10 sparse indexed attention), cada una seguida de bloque MoE |
| Parametros totales | 56.823.261.843 (~56,8B segun safetensors; ~35B segun el autor) |
| Parametros activos | ~3B por token (top-8 de 256 expertos enrutados + 1 experto compartido) |
| Longitud de contexto | Segun el modelo base (no especificada en la informacion disponible) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 per-tensor (capas densas), FP8 (cache KV); BF16 en embeddings, LM head, router, normas, tabla PLE, torre de vision y cabeza MTP |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria vllm) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen4-35B-A3B, sin cambios estructurales: 40 capas que combinan 30 capas gated delta-rule con 10 capas de atencion dispersa indexada, cada una seguida de un bloque MoE con 256 expertos enrutados (top-8 por token) y un experto compartido. El tamano oculto es de 2048 y el vocabulario de 248.320 tokens. La cuantizacion no modifica el numero de parametros activos por token, que se mantiene en unos 3B.

El proceso de cuantizacion se realizo con NVIDIA Model Optimizer. Los expertos enrutados usan NVFP4 con valores E2M1, bloques de 16 elementos, escalas de bloque FP8 (E4M3) y escala de tensor FP32, con escalas estaticas de peso seleccionadas por minimo error cuadratico medio (MSE). Las capas densas usan FP8 E4M3 con escala por tensor, y la cache KV FP8 tiene escalas calibradas almacenadas en el checkpoint. Dos componentes fuera de las capas cuantizadas, la tabla de embeddings n-gram (PLE, 38 GiB) y la cabeza de prediccion multi-token (1,6 GiB), se mantienen en BF16 y la tabla se lee desde los ficheros del checkpoint mediante mapeo de memoria en tiempo de servicio. La torre de vision y la cabeza MTP se copian sin cambios desde el modelo base. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento general, con rendimiento medido en MMLU-Pro (76,2) y MATH-500 (95,3).
- Razonamiento matematico de varios pasos, con resultados en GSM8K de 94,9 en configuracion 8-shot CoT.
- Generacion de codigo, con HumanEval pass@1 de 91,2.
- Seguimiento de instrucciones, con IFEval prompt-level strict de 77,6.
- Tool calling agentico: la model card incluye una seccion dedicada a "Agentic tool calling", aunque el contenido disponible esta truncado.
- Capacidades multimodales: incluye una torre de vision copiada del modelo base en BF16, por lo que hereda las capacidades de vision del original.
- Prediccion multi-token (MTP) mediante la cabeza correspondiente, que puede habilitar decodificacion especulativa.
- Soporte de contexto largo: la cache KV en FP8 permite 1.360.236 tokens en un pool fijo de 20 GiB, frente a 827.170 en BF16.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma del modelo.

## Casos de uso

- Servicio de inferencia en una sola GPU Blackwell: el checkpoint de 61,42 GiB con unos 21 GiB de pesos residentes permite desplegar el modelo en un GB10 sin necesidad de multiples GPUs, algo inviable con el BF16 original de 105,84 GiB.
- Razonamiento matematico y resolucion de problemas: con 95,3 en MATH-500 y 94,9 en GSM8K, es adecuado para asistentes de calculo, tutoria STEM y verificacion de operaciones paso a paso.
- Generacion de codigo en pipelines de desarrollo: su 91,2 en HumanEval y el soporte de tool calling permiten integrarlo en herramientas de autocompletado, revision de PRs o generacion de tests dentro de flujos CI/CD.
- Atencion al cliente automatizada con contexto largo: la cache KV FP8 permite mantener conversaciones multi-turno de hasta 1,36 millones de tokens en un pool de 20 GiB, suficiente para historiales extensos o documentos de referencia adjuntos.
- Procesamiento de documentos con vision: la torre de vision heredada del modelo base permite extraer informacion de imagenes, capturas y PDFs escaneados combinada con generacion de texto.
- Agentes autonomos con tool calling: la seccion agentica de la model card y la cabeza MTP (que puede usarse para decodificacion especulativa y acelerar bucles de agente) lo hacen apto para orquestacion de tareas multi-paso con llamadas a APIs.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de NVFP4+FP8 frente a BF16 y FP8 en un MoE de 35B, con intervalos de confianza publicados.

## Benchmarks y rendimiento

Resultados medidos por el autor contra el BF16 original y contra la version FP8 oficial de Qwen, sobre el mismo harness y configuracion de muestreo:

| Benchmark | BF16 original | FP8 oficial Qwen | Este modelo | Diferencia vs BF16 (IC 95%) | Preguntas |
|---|---|---|---|---|---|
| GSM8K (8-shot CoT) | 95,5 | 95,6 | 94,9 | -0,6 (-1,6; +0,4) | 1319 |
| MMLU-Pro (5-shot CoT) | 77,5 | 77,2 | 76,2 | -1,2 (-2,6; +0,1) | 2800 |
| IFEval (prompt-level strict) | 80,4 | 78,4 | 77,6 | -2,8 (-5,9; +0,4) | 541 |
| MATH-500 (boxed answer) | 95,0 | 94,5 | 95,3 | +0,3 (-1,4; +2,0) | 500 |
| HumanEval (pass@1, T=0,2) | 92,1 | 93,6 | 91,2 | -0,9 (-4,0; +2,1) | 164 |

Agregado sobre los cuatro benchmarks con umbral de significacion (GSM8K, MMLU-Pro, IFEval, MATH-500): -1,08 puntos frente a BF16 (IC 95%: -2,04 a -0,10). El ruido de medicion del propio BF16 con semillas distintas es de +0,5 en GSM8K, -0,3 en MMLU-Pro, -1,7 en IFEval, -0,8 en MATH-500 y +1,8 en HumanEval.

Throughput en el mismo conjunto de pruebas, 96 peticiones en vuelo sobre una GB10:

| Metrica | BF16 original | FP8 oficial Qwen | Este modelo |
|---|---|---|---|
| Tokens de salida/s en carga | 188,2 | 210,6 | 363,0 |
| Peticiones medias en vuelo | 43,2 | 43,2 | 43,2 |
| Tiempo total del suite (s) | 9541 | 8600 | 5140 |

## Requisitos de hardware

- VRAM estimada: unos 21 GiB de pesos residentes en GPU al servir, segun el autor. El checkpoint completo ocupa 61,42 GiB en disco, e incluye la tabla PLE de 38 GiB que se lee desde fichero mediante mapeo de memoria.
- GPU recomendadas: NVIDIA Blackwell, en particular la GB10 del DGX Spark, que es el hardware sobre el que se midieron los benchmarks. El uso de NVFP4 requiere soporte de esa generacion.
- GPU de consumo: no hay datos sobre compatibilidad con RTX 4090 u otras arquitecturas anteriores; las etiquetas del modelo apuntan a Blackwell y DGX Spark, por lo que no se puede confirmar su funcionamiento en GPUs consumer previas.
- Opciones de despliegue: vLLM es la libreria declarada. En la imagen de Qwen las capas densas FP8 usan el matmul escalado de FlashInfer y los expertos enrutados el kernel fused-MoE de TRT-LLM via FlashInfer. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 363,0 tokens/s de salida con 96 peticiones en vuelo en una GB10, frente a 188,2 del BF16 y 210,6 del FP8 oficial. Tiempo total del suite de evaluacion: 5140 s frente a 9541 s en BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (GSM8K / MMLU-Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (NVFP4+FP8) | ~56,8B totales, ~3B activos | Segun base | 94,9 / 76,2 | Apache 2.0 | Hugging Face, vLLM, Blackwell |
| Qwen4-35B-A3B BF16 (base) | ~56,8B totales, ~3B activos | Segun base | 95,5 / 77,5 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | ~56,8B totales, ~3B activos | Segun base | 95,6 / 77,2 | Apache 2.0 | Hugging Face |

La comparativa se limita a las tres variantes del mismo modelo base porque la informacion proporcionada no incluye otros modelos de la misma categoria. Frente al BF16, este checkpoint reduce el tamano 1,72x y casi duplica el throughput, a costa de una perdida media de 1,08 puntos en los benchmarks evaluados. Frente al FP8 oficial, mejora el throughput (363,0 frente a 210,6 tokens/s) con una calidad agregada ligeramente inferior en MMLU-Pro e IFEval, aunque superior en MATH-500 y similar en GSM8K.

## Limitaciones y advertencias

- Perdida de calidad medible: la cuantizacion NVFP4+FP8 degrada el rendimiento entre 0,6 y 2,8 puntos en los benchmarks evaluados; IFEval es el mas afectado (-2,8), con un intervalo que llega a -5,9.
- Idiomas: la etiqueta de idioma declara unicamente ingles; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no se especifica en la informacion disponible; solo se conoce la capacidad de la cache KV (1.360.236 tokens en 20 GiB), que no equivale al contexto maximo del modelo.
- Hardware restringido: el uso de NVFP4 requiere GPUs Blackwell; no se ha verificado su funcionamiento en arquitecturas anteriores como Ampere o Ada Lovelace.
- Naturaleza del artefacto: es una cuantizacion de un modelo base de Alibaba realizada por un tercero independiente, sin afiliacion ni respaldo del equipo Qwen ni de NVIDIA; la responsabilidad sobre la calidad recae en el autor del checkpoint.
- Dependencia de la tabla PLE: la tabla de embeddings n-gram de 38 GiB se lee desde los ficheros del checkpoint en tiempo de servicio, lo que exige mantener el repositorio completo accesible en disco y puede afectar al arranque y a la latencia de carga.
- Riesgo de alucinacion: no se documenta en la informacion disponible; como modelo generativo, mantiene el riesgo habitual del modelo base.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero al ser un derivado cuantizado conviene conservar el fichero LICENSE original incluido en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChironCourseworks/Qwen4-35B-A3B-Hybrid-NVFP4-FP8-BF16Table-BF16MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c06f0c19d9411aba77f8d5948f69ae825c7161cb
- Licencia Apache 2.0 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
