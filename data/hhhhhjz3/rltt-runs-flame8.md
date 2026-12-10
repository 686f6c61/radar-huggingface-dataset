# hhhhhjz3/rltt-runs-flame8

## Resumen

`rltt-runs-flame8` no es un modelo entrenado, sino un artefacto de investigación: una copia del directorio de ejecución `/tmp/rltt-2710253` de un nodo de cómputo llamado `orchard-flame-8`, realizada el 10 de diciembre de 2026 antes de que terminara la asignación del nodo. El repositorio, de 26,2 GB, contiene checkpoints intermedios, modelos base, datos de entrenamiento, registros de ejecución y salidas de evaluación de una serie de experimentos de aprendizaje por refuerzo (RL) sobre modelos pequeños.

El contenido principal es un checkpoint en el paso 60 de la ejecución `verl-rltt-native-cons-base-cmp32k-cfg3-168100-20261117`, con exportación a formato Hugging Face, junto con los modelos base de partida (variantes Ouro-1.4B de ByteDance, bajo licencia Apache-2.0) y los ficheros de datos usados en el entrenamiento. El autor lo publica como material reproducible de investigación, no como un modelo listo para uso en producción.

Por tanto, esta ficha describe un contenedor de artefactos experimentales y no un modelo con pesos finales publicados y documentados. La mayoría de las especificaciones habituales (arquitectura, contexto, licencia del propio artefacto, idiomas) no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el checkpoint deriva de variantes Ouro-1.4B de ByteDance, arquitectura no detallada en la informacion) |
| Parametros totales | no disponible (los modelos base son de 1,4B según su nombre) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el nombre de la ejecucion sugiere 32k, sin confirmacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el artefacto; los modelos base Ouro-1.4B son Apache-2.0 |
| Formato de pesos | safetensors (tag del repo); checkpoint con exportacion `huggingface/` y ficheros por rango (model, optimizer, extra-state) |

## Arquitectura y entrenamiento

El repositorio empaqueta el estado de una ejecución de RL distribuida lanzada con el framework `verl` (visible en el nombre `source-verl/` y en la ruta de la ejecución). El checkpoint principal, `runs/verl-rltt-native-cons-base-cmp32k-cfg3-168100-20261117/global_step_60/actor`, incluye los ficheros de modelo, optimizador y estado extra por rango, además de una exportación en formato Hugging Face. Los modelos de partida son variantes de Ouro-1.4B de ByteDance, y `assets-joint/fetch_receipt.json` documenta el origen de `grpo-base-step100`.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO más allá de la naturaleza de RL del pipeline (`grpo` aparece en el nombre de un modelo base). Los directorios `source-verl/`, `source-queue/`, `source-eval/`, `records/` y `followups/` se almacenan como archivos `.tar.zst` con listados `.files.tsv`, y los scripts de lanzamiento y evaluación están en `records.tar.zst`, `resume/` y `tmp/`.

## Capacidades

- No es un modelo desplegable: es un conjunto de artefactos de investigación (checkpoints, logs, configuraciones, datos y salidas de evaluación).
- Permite reproducir o auditar una ejecución de RL sobre modelos Ouro-1.4B, incluyendo el estado del actor en el paso 60.
- Incluye salidas de evaluación (`followups.tar.zst` con `samples.jsonl` y resúmenes) para inspeccionar el comportamiento del checkpoint.
- Contiene los modelos base y los ficheros de datos de entrenamiento con procedencia documentada (`provenance.json`).
- Incluye el código fuente de los lanzamientos (`source-*.tar.zst`) para reconstruir el pipeline.
- No se documentan capacidades de generación, tool calling, agentes, multilingüismo ni modos especiales para el artefacto en sí.

## Casos de uso

- Reproducción de experimentos de RL: restaurar los archivos `.tar.zst` y reutilizar las configuraciones de `runs/` para repetir la ejecución sobre los modelos Ouro-1.4B con el mismo pipeline de `verl`.
- Auditoría de entrenamiento: inspeccionar `records/` y los logs para verificar hiperparámetros, semillas y estado del optimizador en el paso 60.
- Análisis de checkpoints intermedios: cargar la exportación `huggingface/` del actor en el paso 60 para evaluar su comportamiento frente al modelo base.
- Estudio de evaluación: usar `followups.tar.zst` para analizar las muestras generadas y sus resúmenes sin volver a ejecutar la evaluación.
- Trazabilidad de datos: consultar `assets/provenance.json` y `assets-joint/fetch_receipt.json` para verificar el origen y la revisión de los modelos y datasets empleados.
- Reutilización de código: extraer `source-verl/`, `source-queue/` y `source-eval/` para adaptar los scripts de lanzamiento y evaluación a otros experimentos.
- Docencia o revisión metodológica: estudiar la estructura completa de una ejecución de RL distribuida en un clúster, incluidos los artefactos descartados (cachés, sockets) listados en `SYMLINKS.tsv`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: el repositorio ocupa 26,2 GB; el directorio original en el nodo era de unos 30 GiB.
- VRAM para inferencia: no disponible; dependería del modelo base Ouro-1.4B y de la cuantización elegida, no documentada.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no confirmada; un modelo de 1,4B en precisión reducida podría caber en GPUs de consumo, pero no se aportan datos.
- Despliegue: no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este artefacto; las cachés de vLLM y TorchInductor del nodo no se incluyeron.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rltt-runs-flame8 | no disponible (base 1,4B) | no disponible | no disponible (base Apache-2.0) | repo de artefactos, 0 descargas |
| Ouro-1.4B (ByteDance) | 1,4B | no disponible | Apache-2.0 | modelos base incluidos en el repo |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar rendimiento con otros modelos de la misma categoría.

## Limitaciones y advertencias

- No es un modelo final: el checkpoint corresponde al paso 60 de una ejecución y no se presenta como versión lista para producción.
- Ausencia de model card técnica: no hay datos de arquitectura, contexto, idiomas ni licencia del artefacto.
- Licencia del artefacto no especificada; los modelos base Ouro-1.4B son Apache-2.0, pero el uso comercial del conjunto no está claramente delimitado.
- Los nombres de entidad y usuario de Weights & Biases están sustituidos por marcadores (`<wandb-entity>`, `<wandb-user>`), y las rutas de configuración y logs apuntan al clúster original, lo que dificulta la reproducción directa.
- No se incluyen cachés (vLLM, TorchInductor, Triton, Hugging Face, W&B), el directorio `paper/` de las instantáneas de código ni la descarga del dataset `assets/math_source`; su origen está en `provenance.json`.
- Los sockets de `tmp/` no se copiaron; `SYMLINKS.tsv` lista lo omitido.
- Riesgo de alucinación y sesgos: no evaluables sin ejecutar el checkpoint; no hay datos publicados.
- Repositorio con 0 descargas y 0 likes: sin validación externa ni comunidad que lo respalde.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hhhhhjz3/rltt-runs-flame8
- Modelos base Ouro-1.4B de ByteDance: no se proporciona enlace directo en la información disponible (sus model cards están dentro de las carpetas `assets/` y `assets-joint/` del repositorio).
- Framework `verl`: no se proporciona enlace en la información disponible.
- No se han encontrado papers, blogs, repos adicionales ni demos en la búsqueda web.
