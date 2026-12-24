# Johneeee/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-oQ4h-mtp

## Resumen

Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-oQ4h-mtp es una cuantizacion mixta de un modelo de la familia Qwen3.6 (arquitectura etiquetada como `qwen3_5` en el repositorio) con aproximadamente 27,78 mil millones de parametros logicos, publicada por el usuario Johneeee en Hugging Face. El checkpoint se ha generado con la herramienta oQ (oMLX v0.8.8), un esquema de cuantizacion de precision mixta que combina capas en 4, 5 y 6 bits con formatos affine y trellis, mas un pequeno porcentaje en BF16.

El modelo incluye tres componentes diferenciados: el modelo de lenguaje (26,896B parametros), un modulo de vision (0,461B) y una cabeza MTP (multi-token prediction, 0,425B), lo que indica capacidades multimodales y decodificacion especulativa. El formato de pesos es MLX (`safetensors`), orientado a ejecucion en hardware Apple Silicon, con un peso efectivo medio de 5,045 bits por parametro y un tamano total de repositorio de 17,5 GB.

Su relevancia practica radica en que permite ejecutar un modelo de ~27,8B con vision y MTP en equipos Apple con memoria unificada, a un coste de almacenamiento de 16,3 GiB, manteniendo capas criticas en 6 bits y BF16. No obstante, la model card no documenta licencia, idiomas, datos de entrenamiento ni resultados de benchmarks, y el nombre sugiere una variante "uncensored" con posible eliminacion de mecanismos de rechazo, lo que exige cautela en despliegues de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (etiqueta `qwen3_5`), con modulo de vision y cabeza MTP |
| Parametros totales | 27,781B (26,896B LM + 0,461B vision + 0,425B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 4/5/6-bit (grupo 64), trellis 4/5/6-bit (row scale) y BF16; media efectiva de 5,045 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX); tamano de repo 17,5 GB (16,316 GiB de pesos) |

Distribucion de bits por tipo de almacenamiento:

| Formato | Pesos logicos | Cuota | Almacenamiento | Bits/peso efectivos |
|---|---|---|---|---|
| Affine 4-bit, grupo 64 | 0,254B | 0,913% | 0,133 GiB | 4,50 |
| Trellis 4-bit, row scale | 7,309B | 26,307% | 3,409 GiB | 4,01 |
| Affine 5-bit, grupo 64 | 1,414B | 5,089% | 0,905 GiB | 5,50 |
| Trellis 5-bit, row scale | 16,756B | 60,315% | 9,763 GiB | 5,00 |
| Affine 6-bit, grupo 64 | 1,271B | 4,576% | 0,962 GiB | 6,50 |
| Trellis 6-bit, row scale | 0,262B | 0,944% | 0,183 GiB | 6,00 |
| BF16 | 0,516B | 1,857% | 0,961 GiB | 16,00 |
| Total | 27,781B | 100% | 16,316 GiB | 5,045 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla de la etiqueta `qwen3_5` y de la presencia de tres submodulos: un modelo de lenguaje de 26,896B parametros, un codificador o modulo de vision de 0,461B y una cabeza MTP de 0,425B. La cabeza MTP es un mecanismo de prediccion multi-token que habilita decodificacion especulativa, reduciendo la latencia de generacion al proponer varios tokens por paso y validarlos en paralelo. El modulo de vision confirma que el checkpoint soporta entrada de imagenes, aunque no se detalla el tipo de proyector ni la resolucion de entrada.

El proceso de cuantizacion se realizo con oQ (oMLX v0.8.8), que asigna precision de forma no uniforme: aproximadamente el 60,3% de los pesos logicos se almacenan en trellis 5-bit (9,76 GiB) y el 26,3% en trellis 4-bit (3,41 GiB), mientras que las capas mas sensibles reciben 6 bits (5,5% del total) o se mantienen en BF16 (1,857% de los pesos, 0,961 GiB). Esta distribucion busca preservar la calidad de capas criticas (normalizaciones, embeddings o proyecciones de atencion) mientras comprime el grueso de las matrices. No se dispone de datos sobre el entrenamiento original del modelo base: numero de tokens, composicion del dataset, uso de RLHF/DPO ni procesos de ajuste fino. El sufijo "Uncensored-Heretic" del nombre sugiere una modificacion para reducir rechazos, pero no se documenta metodologia alguna.

## Capacidades

- Generacion de texto autoregresiva con un modelo de ~27,8B parametros en precision mixta de 5,045 bits.
- Razonamiento y generacion de codigo: capacidades inferidas de la familia Qwen3.5, no verificadas en la model card.
- Entrada multimodal: el checkpoint incluye un modulo de vision de 0,461B parametros, por lo que admite imagenes como entrada.
- Decodificacion especulativa: la cabeza MTP de 0,425B permite prediccion multi-token y aceleracion de inferencia.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.
- Ejecucion nativa en Apple Silicon via MLX.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 16,3 GiB en disco y puede cargarse en un Mac con 24-32 GB de RAM unificada usando MLX, permitiendo ejecutar un modelo de ~27,8B con vision sin GPU dedicada.
- Analisis de imagenes en local: el modulo de vision de 0,461B permite procesar capturas, diagramas o documentos escaneados en flujos de trabajo privados donde no se pueden enviar datos a la nube.
- Generacion de codigo asistida en el editor: integrable en entornos de desarrollo sobre macOS mediante MLX, aprovechando la cabeza MTP para reducir la latencia por token en completado de codigo.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP permite medir el impacto de la prediccion multi-token en tareas de razonamiento multi-paso antes de escalar a despliegues con vLLM o TGI.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como caso de estudio de la distribucion trellis/affine de oQ, permitiendo comparar la perplejidad frente a cuantizaciones uniformes de 4 y 5 bits.
- Evaluacion de variantes sin censura: util para estudiar el comportamiento de modelos con mecanismos de rechazo reducidos en tareas de redaccion o analisis de contenido sensible, siempre bajo revision etica y legal.
- Resumen y extraccion de informacion de documentos con imagenes: combinacion de vision y contexto de texto para tareas de OCR semantico o extraccion estructurada en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 16,3 GiB solo para los pesos; con cache KV y overhead de ejecucion, se recomienda un minimo de 24 GB de memoria unificada en Apple Silicon y 32 GB para contextos largos.
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4 con 24 GB o mas de memoria unificada), dado que el formato es MLX. No es directamente ejecutable en GPU NVIDIA sin conversion previa de formato.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de RAM unificada. En GPUs NVIDIA de consumo (RTX 4090 de 24 GB) requeriria reconvertir los pesos a otro formato y no hay soporte MLX nativo.
- Opciones de despliegue: MLX (`mlx-lm` / `mlx` de Apple), oMLX (herramienta de cuantizacion y ejecucion), y potencialmente llama.cpp u Ollama tras conversion, no documentada en la model card.
- Latencia y throughput estimados: no disponible. La cabeza MTP deberia reducir la latencia por token frente a decodificacion autoregresiva estandar, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-oQ4h-mtp | 27,781B | no disponible | safetensors MLX, 5,045 bits/peso | no disponible | Vision + MTP, cuantizacion mixta oQ |
| Modelo base Qwen3.5 de ~27B | no disponible | no disponible | BF16/FP16 | no disponible | Referencia de calidad sin cuantizar; no se dispone de ficha concreta |
| Cuantizaciones GGUF Q4_K_M de modelos ~27B | ~27B | no disponible | GGUF | depende del modelo base | Compatibles con llama.cpp/Ollama, sin vision ni MTP garantizados |
| Cuantizaciones MLX 4-bit uniformes | ~27B | no disponible | safetensors MLX | depende del modelo base | Menor tamano pero mayor perdida de calidad que la mixta de 5,045 bits |

La comparativa se limita a categorias genericas porque no se dispone de fichas de modelos alternativos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; debe verificarse con el autor antes de cualquier despliegue productivo.
- El sufijo "Uncensored-Heretic" indica una posible reduccion de mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado o danino y exige filtros adicionales en produccion.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad ni de tasas de alucinacion para esta cuantizacion.
- La cuantizacion mixta a 5,045 bits introduce perdida de precision frente al modelo base en BF16; el impacto en tareas de razonamiento y codigo no esta medido.
- Formato MLX: no es portable directamente a ecosistemas NVIDIA/AMD sin conversion, lo que limita su uso fuera de Apple Silicon.
- Idiomas soportados no documentados: no se puede garantizar calidad en castellano ni en otros idiomas.
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Datos de entrenamiento, dataset y proceso de ajuste no documentados, lo que impide evaluar sesgos heredados del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- El recuento de parametros no esta verificado por la plataforma; los tamanos de pesos y VRAM se derivan de la model card, no de una medicion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Johneeee/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-oQ4h-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
