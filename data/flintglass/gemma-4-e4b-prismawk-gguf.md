# flintglass/Gemma-4-E4B-PrismAwk-GGUF

## Resumen

Gemma-4-E4B-PrismAwk-GGUF es la version cuantizada en GGUF (Q4_K_M) del modelo Gemma-4-E4B-PrismAwk, un ajuste fino de tipo LoRA sobre `google/gemma-4-e4b-it` desarrollado por el usuario flintglass. El modelo esta especializado en generacion de scripts de `awk` y `sed` para procesamiento de flujos Unix y logs, y esta orientado a tareas de automatizacion en linea de comandos, DevOps y administracion de sistemas Linux.

El entrenamiento se realizo sobre el corpus sintetico `flintglass/PrismAwk-Hard-Corpus`, en el que cada script no interactivo se ejecuto realmente en directorios temporales aislados contra ficheros de entrada visibles y ocultos adversariales. En la evaluacion `hard_test` (n=500), el modelo pasa del 39,60 % de acierto Pass@1 del modelo base al 74,20 %, una mejora de 34,60 puntos porcentuales, reduciendo ademas la longitud media de salida de 719,2 a 395,6 tokens.

El modelo tiene 7.463.013.674 parametros de pesos segun los metadatos del Hub, se distribuye bajo licencia Apache-2.0 y se publica en un unico fichero GGUF de 4,94 GB (tamano de repo 5,3 GB), lo que facilita su despliegue en `llama.cpp` y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de `google/gemma-4-e4b-it`); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (segun metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Gemma-4-E4B-PrismAwk-Q4_K_M.gguf`, 4,94 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-e4b-it` y se obtiene mediante ajuste fino con adaptador PEFT LoRA. La ficha no detalla la arquitectura interna exacta (capas, cabezas, atencion, etc.) del modelo base, por lo que estos datos figuran como no disponibles. El adaptador LoRA se publica por separado en `flintglass/Gemma-4-E4B-PrismAwk`.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismAwk-Hard-Corpus`, un corpus sintetico generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado mediante ejecucion real con GNU `awk` y `sed` sobre entornos de ficheros temporales aislados. La validacion de cada muestra se hizo con archivos visibles y archivos ocultos adversariales, cubriendo agregacion de logs, joins entre varios ficheros, extraccion de rangos con estado, normalizacion CSV/TSV, transformaciones con regex, `sed` con hold-space y branching, reordenado de columnas, deduplicacion y estadisticas en streaming. La seleccion del checkpoint se realizo estrictamente sobre el conjunto de validacion (`best_epoch=2`). No se especifica el numero total de tokens de entrenamiento ni si hubo etapas adicionales de RLHF/DPO.

## Capacidades

- Generacion de scripts de `awk` para procesamiento de texto: agregaciones, filtrado, reformateo y estadisticas en streaming.
- Generacion de scripts de `sed`, incluyendo transformaciones con regex, hold-space y branching.
- Generacion de comandos Bash no interactivos orientados a pipelines de procesamiento de ficheros.
- Razonamiento ejecutable sobre ficheros de entrada: el entrenamiento lo prioriza para tareas verificables donde la salida debe ejecutarse contra datos concretos.
- Procesamiento de logs y normalizacion de CSV/TSV, incluyendo joins entre multiples ficheros y deduplicacion.
- Capacidad conversacional (el modelo aparece etiquetado como `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints y con los motores `llama.cpp` y Ollama.
- Capacidades multilingues y soporte de tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Procesamiento de logs en servidores: generar scripts de `awk` que extraigan, agreguen y filtren campos de logs en produccion. El modelo esta entrenado con archivos visibles y ocultos para que la salida funcione contra log reales, no solo contra casos idealizados.
- Limpieza y normalizacion de CSV/TSV en pipelines de datos: producir scripts de `awk` y `sed` que normalicen columnas, cambien separadores o apliquen transformaciones regex sobre ficheros de tamanos grandes sin cargarlos en memoria.
- Automatizacion de tareas DevOps y scripts de shell: asistir en la generacion de comandos Bash no interactivos para tareas repetitivas de administracion Linux, gracias a la validacion en entornos aislados.
- Joins y cruce de datos entre multiples ficheros: generar scripts de `awk` que fusionen registros de varios ficheros por clave, util para consolidar informes periodicos en cronjobs.
- Extraccion de rangos con estado: construir scripts de `sed` o `awk` que capturen intervalos de un log (por ejemplo, entre un error y su resolucion), aprovechando la familiaridad del modelo con hold-space y branching.
- Estadisticas en streaming sobre ficheros grandes: generar comandos que calculen sumas, medias, percentiles o contadores por clave sin cargar el fichero completo.
- Despliegue local y ligero en herramientas de desarrollo: al estar en GGUF Q4_K_M y pesar 4,94 GB, se puede integrar en asistentes de linea de comandos en maquinas modestas con Ollama.

## Benchmarks y rendimiento

Resultados de la evaluacion `hard_test` (n=500) publicados por el autor:

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Qwen3.8-27B | 79,40 % | 92,2 % | 80,8 % | 79,4 % | 396,9 |
| Gemma-4-31B-IT | 76,80 % | 95,4 % | 78,2 % | 76,8 % | 374,2 |
| Gemma-4-E4B-PrismAwk (E4B Edge) | 74,20 % | 93,4 % | 76,2 % | 74,2 % | 395,6 |
| Qwen3.6-35B-A3B | 72,80 % | 89,4 % | 74,2 % | 72,8 % | 446,9 |
| DeepSeek-V3.2 | 71,20 % | 96,2 % | 73,6 % | 71,2 % | 360,0 |
| GPT-OSS-120B | 61,80 % | 91,4 % | 63,6 % | 61,8 % | 557,9 |
| Gemma-4-E4B-IT (base identico) | 39,60 % | 76,4 % | 39,8 % | 39,6 % | 719,2 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El unico fichero publicado es Q4_K_M de 4,94 GB; el repositorio completo ocupa 5,3 GB.
- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB para el Q4_K_M con contexto moderado (la ficha solo indica el uso de `-c 8192` en el ejemplo).
- Cabe en GPUs consumer con 8 GB o mas (RTX 3070, RTX 4060 Ti 8 GB, RTX 4070, RTX 4080, RTX 4090). Tambien es viable en equipos con CPU y RAM suficiente mediante `llama.cpp`.
- Despliegue con `llama-server` (`llama.cpp`) y con Ollama; otros motores (vLLM, TGI) no estan confirmados en la informacion disponible, aunque al ser GGUF el soporte depende del backend.
- Latencia y throughput estimados: no disponibles.
- Tamano del fichero y cuantizacion proporcionados por el autor: `Gemma-4-E4B-PrismAwk-Q4_K_M.gguf`, 4,94 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (All-Awk Pass@1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismAwk-GGUF | 7,46 B | No disponible | 74,20 % | Apache-2.0 | GGUF en el Hub |
| Gemma-4-31B-IT | No disponible | No disponible | 76,80 % | No indicada en la informacion | Referenciado como base comparativa |
| Qwen3.6-35B-A3B | No disponible (MoE por nombre) | No disponible | 72,80 % | No indicada en la informacion | Referenciado como base comparativa |
| Gemma-4-E4B-IT (base) | 7,46 B | No disponible | 39,60 % | No indicada en la informacion | Referenciado como base comparativa |

La comparativa se limita al benchmark especifico `hard_test` del autor; no hay otros datos de rendimiento disponibles para los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion se realizo sobre un corpus sintetico y con fixtures de texto/logs generados en directorios temporales aislados, sin I/O de red ni dependencias de terminal interactiva. El rendimiento fuera de ese dominio (por ejemplo, scripts de `awk`/`sed` sobre datos reales muy diversos) no esta garantizado.
- El modelo esta especializado en procesamiento `awk`/`sed`/Bash; para otras tareas (razonamiento general, programacion en otros lenguajes, vision) su comportamiento no esta documentado.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos mas alla del propio dominio; en general, los modelos pequenos ajustados pueden generar scripts que parecen razonables pero fallan, de ahi la importancia de ejecutar y validar la salida.
- La licencia es Apache-2.0, con disclosure de entrenamiento sintetico con profesores Apache-2.0; no se identifican restricciones de uso comercial en la informacion proporcionada, pero conviene revisar la licencia del modelo base `google/gemma-4-e4b-it`.
- No se detallan idiomas soportados; el contenido del entrenamiento es principalmente tecnico en ingles y comandos Unix.
- El modelo no publica datos de contexto maximo ni de otros formatos de cuantizacion distintos de Q4_K_M.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica un modelo nuevo con poca validacion comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAwk-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/Gemma-4-E4B-PrismAwk
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
