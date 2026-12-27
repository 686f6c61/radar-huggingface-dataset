# Aitherium/AitherApex-552B-1214-MixedV3-Hadamard

## Resumen

AitherApex-552B-1214-MixedV3-Hadamard es una cuantizacion de precision mixta de tipo MoE del modelo DeepSeek-V4.1-Flash-1214, publicada por Aitherium como el exponente "frontier" de su familia de pesos comprimidos para el backbone de 552B. El modelo base pertenece a la familia DeepSeek V4/V4.1 de deepseek-ai, con arquitectura de mezcla de expertos y soporte para razonamiento y generacion de texto en ingles y chino.

La relevancia del modelo radica en su estrategia de compresion: combina rotacion Fast Walsh-Hadamard de bloque de 128 elementos, una asignacion Zipf de tres niveles mediante MCKP para los expertos enrutados y una tabla Engram cuantizada a 2,50 bits (PTQ2_A32). El resultado ocupa 249,43 GB en disco y reporta una divergencia KL de 0,0884 y un 88,28 % de coincidencia Top-1 frente al maestro BF16, con una perdida de perplejidad del 3 % sobre 5,4768.

Se distribuye en formato GGUF y requiere el motor `awzeal-core`, propiedad de Aitherium, para su ejecucion. No es un modelo entrenado desde cero, sino un artefacto de cuantizacion optimizado para despliegues de gran memoria con aceleracion GPU o heap de 64 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos); backbone de DeepSeek-V4.1-Flash-1214 con rotacion Hadamard H_128 y tabla Engram |
| Parametros totales | 552B (segun identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluacion usa fragmentos de 512 tokens) |
| Tipos de cuantizacion | MXFP4 nativo (sin perdida) para expertos calientes, H_128 + PTQ2_A32, H_128 + PTQ2_0 y tabla Engram PTQ2_A32 de 2,50 bits (ggml_type 145) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | orrl-1.0 (licencia propia, "other") |
| Formato de pesos | GGUF (`library_name: gguf`) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint `deepseek-ai/DeepSeek-V4.1-Flash-1214`, un transformer con mezcla de expertos enrutados. La compresion emplea tres tecnicas combinadas: rotacion Fast Walsh-Hadamard de bloque 128 (`H_128`), que ecualiza la distribucion de valores previa a la cuantizacion; una asignacion convexa Zipf de tres niveles (MCKP) que decide el coste de bits por experto (10.704 expertos calientes en MXFP4 nativo sin perdida, 992 en H_128 + PTQ2_A32 y 34.384 en H_128 + PTQ2_0, sin ningun experto a 1 bit); y una cuantizacion de la tabla Engram a 2,50 bits con formato asimetrico de 40 bytes por bloque de 128.

El proceso de entrenamiento del modelo base (tokens, composicion del dataset, RLHF o DPO) no se detalla en la informacion disponible. La evaluacion de calidad se ha realizado sobre un corpus de 12 dominios (Python, CUDA, demostraciones matematicas, prosa tecnica en chino, JSON con tool calling, fisica, Wikipedia, SQL, redes Linux, logica, logs de contexto largo y codigo Rust/C/Python), con 2.040 posiciones de token puntuadas sobre un contexto de 512 y el vocabulario completo de 129.280 tokens. Segun el autor, la cuantizacion Engram PTQ2_A32 anade solo 0,0013 de KLD (0,2 sigma) respecto a Q8_0, permitiendo ahorrar 147,45 GB frente a la variante sin cuantizar.

## Capacidades

- Generacion de texto autoregresiva en ingles y chino.
- Razonamiento de codigo: el corpus de evaluacion cubre Python, CUDA, Rust y C, y la cuantizacion esta optimizada con imatrix sobre dominios tecnicos.
- Soporte de JSON con tool calling, segun el dataset de evaluacion.
- Razonamiento matematico (demostraciones) y logico.
- Contexto largo con degradacion controlada (evaluado sobre logs de contexto largo y ventanas de 512 tokens en la prueba de KLD; la longitud maxima real no esta publicada).
- Despliegue con decodificacion acelerada mediante el motor `awzeal-core`, que el autor enlaza en su repositorio.

## Casos de uso

- Asistencia en generacion de codigo de produccion: para tareas de Python, CUDA y Rust con precision cercana al maestro BF16 (88,28 % de coincidencia Top-1 y 99,71 % Top-5), util en pipelines donde un modelo de 552B solo es viable si ocupa menos de 250 GB.
- Revision de codigo y refactorizacion asistida con contexto tecnico amplio: el modelo mantiene coherencia en dominios de ingenieria de software porque su cuantizacion fue calibrada con imatrix en 12 dominios.
- Razonamiento matematico y demostraciones formales: el corpus incluye demostraciones matematicas; el modelo puede generar pasos intermedios y justificaciones, aunque la ausencia de benchmarks publicados obliga a validar el rendimiento antes de uso productivo.
- Generacion de JSON y structured outputs para tool calling: el modelo fue evaluado en tareas de llamada a herramientas; es adecuado para orquestacion de APIs cuando se necesita un modelo grande con salida estructurada.
- Atencion al cliente multilingue (ingles y chino): el modelo cubre los dos idiomas etiquetados y puede gestionar conversaciones multi-turno, aunque el contexto maximo real debe confirmarse antes de produccion.
- Analisis de logs y documentacion tecnica: el corpus de evaluacion incluye logs de contexto largo y prosa tecnica, lo que lo hace util para resumen y extraccion sobre trazas de sistemas.

## Benchmarks y rendimiento

Los benchmarks publicados se centran en calidad de cuantizacion frente al maestro BF16, no en tareas estandar (MMLU, HumanEval, GSM8K no aparecen). Se comparan las variantes del mismo modelo base:

| Modelo (DeepSeek-V4.1-Flash-1214) | Disco total | PPL (BF16 = 5,4768) | KLD media | Top-1 | Top-5 | NaNs |
|---|---|---|---|---|---|---|
| BF16 Teacher | 514,57 GB | 5,4768 | 0,0000 | 100,00 % | 100,00 % | 0 |
| AitherApex-552B-1214-MixedV3-Hadamard (este repo) | 249,43 GB | 5,6435 | 0,0884 ± 0,0029 | 88,28 % | 99,71 % | 0 |
| Unsloth UD-IQ1_M (ablacion Q8_0 Engram) | 348,71 GB | 5,8731 | 0,1079 ± 0,0040 | 87,84 % | — | 0 |
| Unsloth UD-IQ1_M (headline <251 GB) | 250,40 GB | 5,8694 | 0,1093 ± 0,0040 | 87,45 % | — | 0 |
| AitherApex v3.0 (Q8_0 Engram) | 390,66 GB | 5,8009 | 0,1199 ± 0,0045 | 85,98 % | 98,68 % | 0 |
| Unsloth UD-IQ1_S | 232,98 GB | 6,1663 | 0,1437 ± 0,0052 | 84,46 % | — | 0 |
| AitherApex MixedImatrix-Full384 (v2) | 249,56 GB | 6,4583 | 0,2748 ± 0,0085 | 80,25 % | 95,98 % | 0 |
| AitherApex PTQ1_0-Full384 (v1) | 336,55 GB | 7,5497 | 0,4603 ± 0,0128 | 73,92 % | 92,75 % | 0 |

Segun el autor, este modelo mejora a UD-IQ1_M en todas las metricas de calidad con 0,97 GB menos de disco, y reduce la degradacion de perplejidad en un 57,5 % frente a esa cuantizacion.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 249,43 GB; se necesita espacio suficiente para cargar pesos y cache. El autor menciona un heap de 64 GB con arranque en frio de 15,4 s.
- Aceleracion recomendada: GPUs de datacenter como H100; el autor reporta 27,3–28,7 tokens/s con 2x H100 y 49,8 tokens/s en Graviton 5. Tambien cita la variante PTQ1_0-Full384 como opcion de mayor velocidad de decodificacion.
- Consumer GPU: no cabe en GPUs de consumo individuales de 24–32 GB en una sola instancia; el modelo esta orientado a configuraciones multigraficas o de gran memoria.
- Motor de inferencia: `awzeal-core` (repositorio del autor), imprescindible segun la model card; el formato GGUF sugiere compatibilidad con llama.cpp/ggml, aunque el soporte de los tipos `PTQ2_A32` y `H_128` depende de dicho motor.
- Latencia y throughput: 27,3–28,7 tok/s en 2x H100 segun el autor.

## Comparativa con modelos similares

| Modelo | Disco | KLD | Top-1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AitherApex-552B-1214-MixedV3-Hadamard | 249,43 GB | 0,0884 | 88,28 % | orrl-1.0 | Hugging Face (0 descargas, 1 like) |
| Unsloth UD-IQ1_M | 250,40 GB | 0,1093 | 87,45 % | depende del base | Hugging Face |
| Unsloth UD-IQ1_S | 232,98 GB | 0,1437 | 84,46 % | depende del base | Hugging Face |
| AitherApex-552B-1214-PTQ1_0-Full384 (v1) | 336,55 GB | 0,4603 | 73,92 % | orrl-1.0 | Hugging Face |

Las cuantizaciones comparables son todas del mismo modelo base DeepSeek-V4.1-Flash-1214; no hay datos de benchmarks de tareas estandar para comparar con modelos de otros autores a ese tamano.

## Limitaciones y advertencias

- Dependencia de un motor propietario: la model card indica que se necesita `awzeal-core`, lo que puede limitar el despliegue en infraestructuras estandar si ese motor no esta disponible o mantenido.
- Licencia ORRL-1.0: licencia propia "other" que debe revisarse antes de uso comercial; no quedan claros los terminos de redistribucion y derivacion.
- El modelo base es un checkpoint no publicado en detalle en esta informacion; el comportamiento en tareas reales depende de las capacidades del base DeepSeek-V4.1-Flash-1214.
- Cobertura de idiomas limitada a ingles y chino; no hay soporte declarado para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de seguridad, sesgo o robustez.
- Sin benchmarks estandar (MMLU, HumanEval, GSM8K): no se puede comparar con modelos frontera de otros fabricantes.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta: es un artefacto reciente y poco validado por la comunidad.
- La evaluacion KLD se hizo con ventanas de 512 tokens y 2.040 posiciones; no cubre contextos largos reales ni el comportamiento con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedV3-Hadamard
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor: https://github.com/Aitherium/awzeal-core
- Variante PTQ1_0-Full384: https://huggingface.co/Aitherium/AitherApex-552B-1214-PTQ1_0-Full384
- Variante MixedImatrix-Full384: https://huggingface.co/Aitherium/AitherApex-552B-1214-MixedImatrix-Full384
- Modelo para GPU unica (alternativa): https://huggingface.co/Aitherium/AitherZeal-35B-Orchestrator-v2-PTQ1_0-MoTE
- Modelo 14B (alternativa): https://huggingface.co/Aitherium/AitherCore-14B-Hadamard-PTQ2_A32
