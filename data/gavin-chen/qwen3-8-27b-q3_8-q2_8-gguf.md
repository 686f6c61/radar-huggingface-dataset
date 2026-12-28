# Gavin-chen/Qwen3.8-27B-Q3_8-Q2_8-GGUF

## Resumen
Qwen3.8-27B-Q3_8-Q2_8-GGUF es un repositorio de checkpoints GGUF pre-cuantizados de Qwen3.8-27B, un modelo de lenguaje de 27.320.697.856 parámetros (27,3B) con arquitectura transformer. Lo publica el usuario Gavin-chen, partiendo del modelo base en BF16 nativo de Unsloth (`unsloth/Qwen3.8-27B-GGUF`, 50,90 GiB). El objetivo no es reentrenar ni destilar, sino ofrecer variantes de muy baja precisión que permitan ejecutar un modelo de 27B en GPUs de consumo de 12 GB o menos.

El diferencial técnico es la familia de cuantización propietaria del autor, denominada *micro-block quantization family* con QK = 256, estructura 2x SoA, alineación de 2 bytes, precisión mixta estática y códebook asimétrico espejo sin sesgo. Una de las variantes clave es la que se indica como apta para 12 GB de VRAM (`Q3_16`, 11,14 GiB), mientras que la más comprimida (`Q2_16`) baja a 8,97 GiB y 2,82 BPW efectivos.

Es relevante ahora porque permite evaluar modelos de 27B en hardware modesto y porque introduce un formato GGUF experimental que requiere un fork específico de llama.cpp (`Gavin0725/llama.cpp-q3_8`). El proyecto está en fase de propuesta upstream (RFC Discussion #35883 y PR #35964), con benchmarks públicos de 230M, 1,8B, 9B y 12B pero sin perplejidad ni KLD verificados para el 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según modelo base Qwen3.8-27B); detalles de capas, cabezas y atención no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q3_8 (3,5625 bpw; 3,8432 BPW efectivos), Q3_16 (3,3125 bpw; 3,5034 BPW efectivos), Q2_8 (2,5625 bpw; 3,0052 BPW efectivos), Q2_16 (2,3125 bpw; 2,8203 BPW efectivos); precisión mixta estática por defecto |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros: Q3_8 12,22 GiB, Q3_16 11,14 GiB, Q2_8 9,56 GiB, Q2_16 8,97 GiB); modelos base en BF16 nativo |

Tamaño del repositorio en el Hub: 45,0 GB. Compatible con endpoints según metadatos Hub (`endpoints_compatible`).

## Arquitectura y entrenamiento
Arquitectura subyacente de Qwen3.8-27B en formato transformer; el repositorio no documenta número de capas, dimensiones de embeddings, tipo de atención (estándar o variantes), función de activación ni ventana de contexto. No hay información sobre datos de entrenamiento, composición del dataset, número de tokens ni fases de alineación (RLHF/DPO). El modelo base proviene de `unsloth/Qwen3.8-27B-GGUF` en BF16 nativo (50,90 GiB), y los checkpoints aquí publicados son conversiones de cuantización, sin reentrenamiento.

La innovación principal está en el esquema de cuantización: familia de cuatro niveles (Q3_8, Q3_16, Q2_8, Q2_16) con bloques micro QK = 256, disposición 2x SoA (structure-of-arrays), alineación a 2 bytes, códebook asimétrico en espejo libre de sesgo y precisión mixta estática por defecto, sin dependencias de kernels IQ. Cuantizada desde BF16 nativo para evitar la doble pérdida de un flujo FP4→GGUF, usando la matriz de importancia `imatrix_unsloth.gguf` de Unsloth. Las pruebas de humo (`llama-completion -ngl 16 --temp 0`) pasan para los cuatro checkpoints.

## Capacidades
- Generación de texto y modo conversacional, indicado por la etiqueta `conversational` y el flujo `llama-cli -cnv` de la model card.
- Inferencia con llama.cpp mediante el fork `Gavin0725/llama.cpp-q3_8`; los GGUF no cargan en llama.cpp upstream convencional sin el soporte correspondiente.
- Cuantización extrema de un modelo de 27B: la variante Q3_16 cabe en GPUs de 12 GB, y Q2_16 en ~9 GB.
- Cuantización directa desde BF16 nativo con matriz de importancia (imatrix), lo que reduce pérdida frente a flujos con reentrenamiento FP4 intermedio.
- Prompts deterministas con `--temp 0` verificados durante la generación de smoke tests.
- Capacidad de razonamiento, código, matemáticas, tool calling, agentes, multimodalidad o ventana de contexto extendida del Qwen3.8-27B subyacente: no documentadas en la model card del repositorio; conviene consultar la documentación del modelo base.

## Casos de uso
- Ejecución local de un 27B en GPU de 12 GB: usar `Qwen3.8-27B-Q3_16.gguf` desplegado con el fork de llama.cpp y `-ngl 99` para cargar todas las capas relevantes en memoria VRAM, útil en estaciones de trabajo con RTX 3060 12 GB, RTX 4070 o RTX 4090.
- Prototipado de agentes conversacionales en portátiles con GPU de 8 GB: elegir Q2_16 (8,97 GiB) o Q2_8 (9,56 GiB) y aceptar más pérdida de calidad a cambio de caber en el dispositivo; el modo `-cnv` de llama-cli proporciona el bucle de conversación.
- Evaluación de la familia de cuantización Q3_8/Q3_16/Q2_8/Q2_16 frente a Q4_K_M o Q3_K_M estándar en el mismo modelo: comparar perplejidad o KLD en WikiText-2 y medir velocidad de generación en hardware propio, contribuyendo después al RFC Discussion #35883.
- Integración en pipelines de texto con memoria justa: los GGUF más pequeños, combinados con `llama-completion -ngl 16 --temp 0`, permiten generación determinista para tareas de etiquetado o resumen en máquinas con poca VRAM.
- Servicio compatible con la API de endpoints: el repositorio lleva la etiqueta `endpoints_compatible`, lo que sugiere utilización en despliegues gestionados que soporten GGUF, siempre que acepten los formatos experimentales del fork.
- Despliegue en Apple Silicon o CPUs con cuantizaciones de ~9 GiB: los cuatro ficheros caben en RAM de portátiles modernos, lo que permite inferencia local en CPU con el fork, aunque no se han publicado cifras de tokens/s.
- I+D de cuantización: usar este repositorio como caso de prueba para validar la familia micro-block QK = 256 con códebook asimétrico espejo frente a K-quants estándar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible para el modelo de 27B. La model card indica explícitamente que no se ejecutaron perplejidad ni KLD sobre WikiText-2 para el 27B en la GPU de 8 GB del portátil del autor, y que solo se realizaron pruebas de humo de generación deterministas (`llama-completion -ngl 16 --temp 0`), con resultado PASS para los cuatro checkpoints. El informe de referencia (`BENCHMARK_REPORT.md`) del repositorio del fork contiene resultados para modelos de 230M, 1,8B, 9B y 12B, no para este 27B.

| Modelo | Tarea | Resultado |
|---|---|---|
| Qwen3.8-27B-Q3_8 | Smoke test de generación | PASS |
| Qwen3.8-27B-Q3_16 | Smoke test de generación | PASS |
| Qwen3.8-27B-Q2_8 | Smoke test de generación | PASS |
| Qwen3.8-27B-Q2_16 | Smoke test de generación | PASS |

## Requisitos de hardware
- VRAM mínima estimada para inferencia GPU: 12,22 GiB en Q3_8, 11,14 GiB en Q3_16 (la model card indica que cumple para 12 GB de VRAM), 9,56 GiB en Q2_8 y 8,97 GiB en Q2_16, sin contar KV-cache ni overhead del runtime.
- GPUs recomendadas: RTX 4070 Ti/Super 16 GB, RTX 4080 16 GB, RTX 4090 24 GB o A100/H100 para ejecutar todas las capas en GPU con margen; para Q3_16, la model card apunta a GPUs de 12 GB.
- Consumer GPU: sí, cabe en tarjetas de 12 GB con Q3_16 o inferiores; el autor lo probó en una GPU de portátil de 8 GB con `-ngl 16` (offload parcial) y pruebas de smoke.
- Opciones de despliegue: solo llama.cpp mediante el fork `Gavin0725/llama.cpp-q3_8`; no se documenta soporte en upstream llama.cpp estándar, vLLM, TGI, Ollama o LM Studio. Compilación recomendada: CMake con `-DGGML_CUDA=ON` y `-DCMAKE_CUDA_ARCHITECTURES=native`.
- Latencia y throughput: no disponibles; no se han publicado tokens/s ni tiempos por petición.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Cuantizaciones | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.8-27B-Q3_8-Q2_8-GGUF (este repo) | 27,3B | No disponible | Q3_8, Q3_16, Q2_8, Q2_16 propietarias | Apache-2.0 | Requiere fork llama.cpp-q3_8; benchmarks 27B no publicados |
| unsloth/Qwen3.8-27B-GGUF (base, BF16 y cuantizaciones estándar) | 27,3B | No disponible | GGUF estándar de Unsloth (en general K-quants y family IQ disponibles en Unsloth; el repositorio de este ficha no detalla su lista de ficheros) | Apache-2.0 | Uso directo en llama.cpp upstream |
| Qwen3.8-27B en BF16 nativo (50,90 GiB) | 27,3B | No disponible | Sin cuantizar | Apache-2.0 | Requiere ~51 GiB y GPUs de 80 GB para servirlo completo |

No se dispone de datos en la información proporcionada sobre alternativas con el mismo esquema micro-block QK = 256; la comparación anterior es de tipo y licencia, no de calidad medida.

## Limitaciones y advertencias
- Solo se han hecho smoke tests de generación determinista; no hay perplejidad, KLD ni evaluaciones sobre tareas estándar (MMLU, HumanEval, GSM8K), así que la calidad real de las cuantizaciones Q3_16, Q2_8 y Q2_16 no está cuantificada.
- Las cuantizaciones Q2_* implican BPW efectivos entre 2,82 y 3,01; con un 27B es esperable una degradación apreciable de precisión y un aumento de riesgo de alucinación respecto a Q4_K_M o Q5_K_M, aunque no hay mediciones publicadas.
- Los GGUF requieren el fork `Gavin0725/llama.cpp-q3_8` con kernels propios; llama.cpp upstream no los carga. No hay soporte documentado en Ollama, vLLM, TGI ni otros servidores estándar, lo que complica el despliegue en producción.
- Estado upstream: el soporte solo está propuesto en Discussion #35883 y PR #35964; no está fusionado, por lo que es un formato que puede cambiar sin compatibilidad garantizada.
- Idiomas soportados no documentados en el repositorio; heredados del modelo base Qwen3.8-27B, consúltese la documentación del padre para idiomas y sesgos.
- No hay indicación de requisitos exactos de KV-cache ni de la ventana de contexto del modelo base, por lo que el presupuesto de memoria debe verificarse empíricamente en cada despliegue.
- Licencia Apache-2.0 heredada del modelo base, pero conviene revisar la documentación de Qwen3.8-27B para condiciones adicionales o avisos de uso responsable.
- Creado y actualizado el 2026-12-28, con 0 descargas y 0 likes: repositorio muy reciente y sin validación pública de terceros.

## Enlaces
- Repositorio principal: https://huggingface.co/Gavin-chen/Qwen3.8-27B-Q3_8-Q2_8-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Fork de llama.cpp: https://github.com/Gavin0725/llama.cpp-q3_8
- RFC upstream en llama.cpp (Discussion #35883): https://github.com/ggml-org/llama.cpp/discussions/35883
- PR upstream (PR #35964): https://github.com/ggml-org/llama.cpp/pull/35964
- Informe de benchmarks del fork (230M, 1,8B, 9B, 12B): https://github.com/Gavin0725/llama.cpp-q3_8/blob/master/BENCHMARK_REPORT.md
