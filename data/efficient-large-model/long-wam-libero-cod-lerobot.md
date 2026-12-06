# Efficient-Large-Model/Long-WAM-LIBERO-COD-LeRobot

## Resumen

Long-WAM LIBERO-COD es un modelo de politica robotica (vision-language-action) publicado por el equipo Efficient-Large-Model. Se trata de la version nativa para LeRobot del checkpoint original Long-WAM LIBERO-COD, un modelo que aborda el control de robots manipuladores mediante un esquema de denoising conjunto de video futuro y acciones (COD, "Co-Denoising"), en lugar de predecir solo la accion de forma aislada. El checkpoint esta especializado en el benchmark LIBERO, concretamente en la suite libero_spatial, y utiliza 48 ticks de historial de observacion como contexto.

El modelo cuenta con 12.406.309.603 parametros (unos 12,4 mil millones) segun los pesos en safetensors, con un repositorio de 24,8 GB. La arquitectura se apoya en un backbone de video y un tokenizador de texto cargado desde google/umt5-xxl, lo que lo situa en la familia de los modelos VLA multimodales de gran tamano aplicados a robotica. Su relevancia actual radica en que integra la generacion de video predictivo como senal auxiliar de entrenamiento e inferencia, una tendencia creciente para mejorar la coherencia temporal en tareas de manipulacion de largo horizonte.

La publicacion es reciente (octubre de 2026), con licencia Apache 2.0, lo que facilita su uso comercial y su integracion en stacks de investigacion. No obstante, la informacion publica disponible es limitada: la model card se centra en instrucciones de evaluacion e inferencia con LeRobot y no detalla la composicion del dataset de entrenamiento ni resultados numericos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con denoising conjunto de video y acciones (COD); backbone de video y tokenizador google/umt5-xxl |
| Parametros totales | 12.406.309.603 |
| Parametros activos | no disponible |
| Longitud de contexto | 48 ticks de historial de observacion (contexto de control); longitud de contexto textual no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo opera sobre instrucciones de tarea en el entorno LIBERO) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio LeRobot, 24,8 GB) |

## Arquitectura y entrenamiento

Long-WAM LIBERO-COD emplea un esquema de "co-denoising" (COD) en el que el modelo difumina y reconstruye simultaneamente el video futuro y la secuencia de acciones. Esta formulacion obliga al modelo a representar implicitamente la dinamica del entorno, lo que deberia mejorar la planificacion a medio plazo frente a politicas puramente reactivas. El checkpoint incorpora un backbone de video y utiliza el tokenizador de google/umt5-xxl para procesar las instrucciones de tarea, integrando asi lenguaje, vision y control en un unico pipeline.

El modelo esta especializado en el benchmark LIBERO, en particular la suite libero_spatial, y consume 48 ticks de observacion como historial. El repositorio incluye los pesos completos de la politica, la configuracion y las estadisticas de preprocesado (normalizacion de observaciones y acciones), lo que permite reproducir la inferencia sin pasos adicionales de calibracion. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO; la model card no detalla estos extremos.

## Capacidades

- Control robotico de manipulacion: genera acciones de bajo nivel a partir de observaciones visuales e instrucciones de tarea en entornos LIBERO.
- Prediccion de video futuro: el esquema COD modela la evolucion visual del entorno como parte del proceso de denoising, lo que aporta coherencia temporal.
- Historial de observacion: utiliza 48 ticks de contexto para mantener consistencia en tareas de multiples pasos.
- Integracion nativa con LeRobot: compatible con `LongWAMPolicy.from_pretrained(...)` y con `lerobot-eval`.
- Procesamiento de instrucciones en lenguaje natural mediante el tokenizador de umt5-xxl.
- Inferencia sincrona: `select_action` se invoca en cada tick de control y `reset()` entre episodios.
- Soporte de pre y post-procesadores guardados en el repositorio (estadisticas de normalizacion incluidas).
- No se documentan capacidades de tool calling, agentes genericos, vision general, audio ni modo de razonamiento explicito.

## Casos de uso

- Evaluacion en LIBERO spatial: ejecutar `lerobot-eval` con `--env.type=libero --env.task=libero_spatial` para medir la tasa de exito del checkpoint en tareas de manipulacion espacial, sirviendo como linea base reproducible para comparar variantes de politica.
- Investigacion en VLA con video predictivo: usar el modelo como referencia para estudiar si el denoising conjunto de video y acciones mejora la generalizacion frente a politicas que solo predicen acciones.
- Fine-tuning sobre dominios propios: partir de los pesos y las estadisticas de preprocesado incluidas para adaptar la politica a un nuevo conjunto de tareas con el mismo formato de observacion y accion.
- Desarrollo de pipelines de robotica con LeRobot: integrar `LongWAMPolicy` en un bucle de control sincrono que llame a `select_action` en cada tick y gestione `reset()` entre episodios.
- Benchmarking de infraestructura: con 12,4 mil millones de parametros y 24,8 GB de pesos, el checkpoint es util para medir latencia y throughput de politicas VLA grandes en GPUs de datacenter.
- Reproducibilidad de experimentos: al incluir configuracion, pesos y estadisticas, permite replicar resultados de LIBERO sin depender del checkpoint original en otro formato.
- Analisis de robustez temporal: los 48 ticks de historial permiten estudiar como decae el rendimiento cuando se trunca o se corrompe el contexto de observacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente describe el procedimiento de evaluacion con `lerobot-eval` sobre libero_spatial, sin cifras de tasa de exito ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 12,4 mil millones de parametros en precision completa (fp32) se requieren aproximadamente 50 GB solo para pesos; en bf16/fp16, unos 25 GB, a lo que hay que sumar el estado de inferencia y el buffer de video. No se dispone de cifras oficiales de cuantizacion.
- GPU recomendadas: A100 80 GB o H100 para ejecucion comoda en bf16 con margen para el historial de 48 ticks; A100 40 GB podria ser ajustado.
- GPU de consumo: una RTX 4090 (24 GB) queda al limite en bf16 y probablemente requiera cuantizacion u offloading, no documentados por el autor.
- Opciones de despliegue: LeRobot con soporte de politica Long-WAM y los extras `longwam` y `libero`; inferencia directa mediante `LongWAMPolicy.from_pretrained(...)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La ejecucion es sincrona por diseno (`select_action` en cada tick de control).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de control | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Long-WAM LIBERO-COD (LeRobot) | 12,4 B | 48 ticks | LIBERO spatial | Apache 2.0 | Hugging Face (LeRobot) |
| Long-WAM LIBERO-COD (original) | no disponible | 48 ticks | LIBERO spatial | Apache 2.0 | Hugging Face |
| Otras politicas VLA para LIBERO | no disponible | no disponible | LIBERO | variable | no disponible |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas de la misma categoria; la informacion proporcionada solo cubre el checkpoint original y su version LeRobot.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta entrenado para LIBERO (libero_spatial) y no hay evidencia de generalizacion a otros entornos o robots.
- Ausencia de benchmarks publicados: no se puede verificar la tasa de exito ni comparar de forma objetiva con alternativas.
- Dependencia de LeRobot: requiere una version con soporte de politica Long-WAM y los extras `longwam` y `libero`; no es un modelo de texto generico.
- Requisito de tokenizador externo: carga desde google/umt5-xxl, lo que anade una dependencia de descarga y versionado.
- Sensibilidad al preprocesado: es obligatorio usar el orden de camaras y las definiciones de accion/estado guardadas; cualquier desviacion invalida la inferencia.
- Inferencia sincrona: no esta disenado para ejecucion asincrona ni para control en tiempo real de alta frecuencia sin evaluacion previa.
- Riesgo de alucinacion visual: al predecir video futuro, errores en la dinamica modelada pueden propagarse a la politica de acciones.
- Sesgos: no documentados; al entrenarse en un benchmark simulado, puede heredar sesgos de las tareas y objetos de LIBERO.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrecen garantias ni soporte del autor.
- Idiomas: no se especifican; las instrucciones de tarea de LIBERO estan en ingles, por lo que el soporte multilingue no esta garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-COD-LeRobot
- Checkpoint original: https://huggingface.co/Efficient-Large-Model/Long-WAM-LIBERO-COD
- Tokenizador: https://huggingface.co/google/umt5-xxl
- LeRobot: https://github.com/huggingface/lerobot
