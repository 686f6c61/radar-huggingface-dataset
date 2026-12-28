# Dexverse-CSI/DexJoCo-X_combined_DexFormer_smolvla_full

## Resumen

DexJoCo-X_combined_DexFormer_smolvla_full es una política robótica basada en SmolVLA (vision-language-action) desarrollada por Dexverse-CSI, orientada a manipulación diestra con manos robóticas y a la generalización entre distintas morfologías (cross-embodiment). El checkpoint se entrenó sobre el conjunto de tareas DexJoCo-X, abarcando tanto tareas de brazo único como bimanuales, con un total de 42 celdas (combinaciones de tarea y mano) durante 30.000 pasos.

Se trata de un modelo de aproximadamente 452,8 millones de parámetros almacenado en formato safetensors, con un tamaño de repositorio de 0,9 GB, publicado en el Hub con pipeline `robotics` y etiquetas que indican manipulación diestra, cross-embodiment y smolvla. Su relevancia radica en que unifica políticas separadas de una y dos manos en un solo modelo, empleando un esquema de slots articulares denominado DexFormer que no se aprende a partir de los datos, sino que fija un layout por cada lado de la mano.

El modelo no dispone de licencia especificada ni de idiomas declarados en los metadatos del Hub, y no se han publicado benchmarks de referencia habituales (MMLU, HumanEval, GSM8K). Los únicos resultados presentados son las tasas de éxito por celda en las tareas de manipulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA) con adaptador DexFormer de slots articulares |
| Parametros totales | 452.773.478 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se emplea un codificador de historial sobre los últimos 5 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoint LeRobot `pretrained_model`) |

## Arquitectura y entrenamiento

El modelo se apoya en SmolVLA como política vision-language-action y en DexFormer como representación de la mano: una serie de slots articulares definidos por un layout fijo para cada lado de la mano (mano izquierda y derecha), no aprendido a partir de los datos de entrenamiento. Esta representación homogeneiza el espacio de acción entre distintas manos y morfologías, permitiendo la transferencia cross-embodiment. El historial temporal se gestiona mediante un codificador de las últimas 5 observaciones (fichero `hist.json`), lo que aporta una ventana corta de memoria para el seguimiento de la trayectoria.

El entrenamiento se realizó sobre el conjunto DexJoCo-X completo, cubriendo las 42 celdas de combinación de tarea y mano, con 30.000 pasos de optimización. Los datos concretos de composición del dataset, número de tokens o demostraciones, uso de RLHF/DPO u otras técnicas de preferencia no están disponibles en la model card. Tampoco se detallan innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación y ejecución de políticas de manipulación diestra (dexterous manipulation) para brazos robóticos con manos multiarticuladas.
- Control de tareas de brazo único (single-arm) y bimanuales (bimanual) con un solo checkpoint.
- Generalización cross-embodiment acotada por el esquema DexFormer de slots articulares por lado de mano.
- Memoria temporal breve sobre los últimos 5 pasos mediante el codificador de historial.
- Codificación de instrucciones y percepción visual como política VLA (vision-language-action).
- No se ha documentado soporte de tool calling ni de agentic reasoning multi-paso.
- No se ha documentado soporte multilingüe específico.

## Casos de uso

- Manipulación diestra con una sola mano en línea de montaje: el checkpoint cubre 21 celdas de brazo único y puede ejecutar tareas de agarre articular fino sobre un brazo con mano multiarticulada.
- Tareas bimanuales colaborativas: al unificar bimanual y single-arm en un mismo modelo, se puede desplegar el mismo checkpoint para tareas que requieran dos manos (21 celdas bimanuales cubiertas) sin mantener políticas separadas.
- Transferencia entre manos y morfologías: el uso de slots articulares fijos por lado permite reutilizar la política en distintas configuraciones de mano, reduciendo el coste de reentrenamiento por plataforma.
- Integración en entornos LeRobot: al distribuirse como checkpoint `pretrained_model` de LeRobot junto con `settings.json` y `CONVENTION.md`, se integra directamente en las pipelines de entrenamiento y evaluación de LeRobot.
- Evaluación reproducible de políticas de manipulación: el repositorio incluye `eval/metrics.json` con resultados por celda, útil como línea base frente a nuevas variantes (DexFormer, distintas manos o algoritmos como SmolVLA vs. alternativas).
- Prototipado de investigación en cross-embodiment: sirve como punto de partida para experimentos sobre la generalización a nuevas tareas de DeJoCo-X sin partir de cero, siempre que la mano respete el layout de slots de DexFormer.

## Benchmarks y rendimiento

La model card publica resultados por celda (50 episodios por celda):

| Conjunto | Celdas | Episodios | Exitos | Tasa de exito |
|---|---|---|---|---|
| Single-arm | 21 | 1.050 | 304 | 29,0% |
| Bimanual | 21 | 1.050 | 184 | 17,5% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco hay comparativas numéricas con otras políticas en la model card más allá de la referencia a la "Cross-Dex main table" de DexFormer.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,9 GB de pesos, con overhead adicional de activaciones y contexto visual no cuantificado en la model card (estimación gruesa por debajo de ~2–3 GB para el modelo; el resto depende de la imagen y del stack SmolVLA).
- GPU recomendadas: no disponibles en la documentación; por tamaño, un modelo de 452,8 M de parámetros puede ejecutarse en GPUs de consumo, aunque el pipeline de robots suele desplegarse en GPUs de datacenter para tiempo real.
- Cabe en GPU consumer por tamaño de pesos, pero el requisito real depende del stack SmolVLA (encoder visual + transformador de política) y del control en tiempo real, no detallado.
- Opciones de despliegue: LeRobot (`pretrained_model`), con `settings.json` y `CONVENTION.md`; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/memoria | Resultados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DexJoCo-X_combined_DexFormer_smolvla_full | 452,8 M | Historial de 5 pasos | Single-arm 29,0%; bimanual 17,5% | no disponible | Hugging Face (Dexverse-CSI) |
| SmolVLA (base) | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |
| Otras políticas VLA de la familia DexJoCo-X | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card menciona una "Cross-Dex main table" con DexFormer sobre SmolVLA, pero no se incluyen resultados de modelos alternativos en la información proporcionada; por tanto, la comparativa cuantitativa con alternativas no está disponible.

## Limitaciones y advertencias

- Licencia no especificada: no es posible determinar las condiciones de uso comercial o de redistribución. Antes de cualquier uso en producción es necesario contactar al autor.
- Tasa de éxito baja en términos absolutos (29,0% en single-arm y 17,5% en bimanual), lo que limita su uso directo en producción sin un plan de recuperación de errores o verificación externa.
- El espacio de mano queda restringido al layout fijo de DexFormer por cada lado; no soporta manos cuya cinemática no encaje en esos slots sin adaptación.
- Memoria temporal limitada a los últimos 5 pasos; no sirve para tareas que requieran contexto prolongado.
- Sin información sobre sesgos, composición del dataset ni distribución de entrenamiento; riesgo de generalización deficiente fuera de las 42 celdas de DexJoCo-X.
- Riesgo de alucinación de acciones en el espacio de bajo nivel no evaluado; no hay métricas de seguridad ni de entrada de ámbito abierto.
- No hay datos sobre cuantización ni latencias, lo que impide garantizar despliegue en tiempo real sin pruebas previas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; sin validación externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Dexverse-CSI/DexJoCo-X_combined_DexFormer_smolvla_full
- Documentación interna del repositorio: `settings.json`, `CONVENTION.md`, `eval/metrics.json`, `hist.json`
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
