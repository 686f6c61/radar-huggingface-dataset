# flintglass/PrismAwk-27B-GGUF

## Resumen

PrismAwk-27B-GGUF es la distribución cuantizada en formato GGUF del modelo PrismAwk-27B, un ajuste fino de Qwen/Qwen3.8-27B especializado en generación de scripts de `awk` y `sed` para procesamiento de flujos Unix, logs y ficheros de texto. Lo desarrolla el autor flintglass y se distribuye como un único fichero `PrismAwk-27B-Q4_K_M.gguf` de 15,59 GB, listo para ejecutarse en `llama.cpp` y Ollama.

El modelo parte de una base densa de 27B parámetros (26.895.998.464 pesos según los metadatos del Hub) y ha sido entrenado sobre el corpus sintético `flintglass/PrismAwk-Hard-Corpus`. Su propuesta diferencial es la verificación por ejecución: cada script no interactivo de Bash con `awk`/`sed` del corpus se ejecutó en directorios temporales aislados contra ficheros de entrada tanto visibles como ocultos y adversariales.

Es relevante ahora para equipos de DevOps, SRE y plataforma que necesitan un asistente local capaz de escribir tuberías de `awk`/`sed` robustas en entornos sin salida a red, con licencia Apache-2.0 y despliegue en una sola GPU. Frente a su base, el modelo declara una mejora de 6,20 puntos en Pass@1 en la suite `hard_test` (n=500) y una reducción del 6,6% en tokens de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso de `llama-server` emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M (unica publicada en el repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismAwk-27B-Q4_K_M.gguf`, 15,59 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA/PEFT (el adaptador se publica aparte en `flintglass/PrismAwk-27B`) sobre la base densa Qwen/Qwen3.8-27B. La tarea objetivo es la generación de scripts de Bash no interactivos que combinan `awk` y `sed`: agregación de logs, joins entre múltiples ficheros, extracción de rangos con estado, normalización de CSV/TSV, transformaciones con expresiones regulares, uso de hold-space y branching en `sed`, reordenación de columnas, deduplicación y estadísticas en streaming.

El entrenamiento emplea exclusivamente el dataset `flintglass/PrismAwk-Hard-Corpus`, sintetizado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y validado con GNU `awk` y `sed` reales. La clave metodológica es la verificación por ejecución: cada script se corre en un directorio temporal aislado contra fixtures visibles y contra ficheros ocultos adversariales, y solo se conservan las muestras cuyo resultado coincide con la salida esperada. La selección de checkpoint se hizo de forma estrictamente basada en validación (`best_epoch=2`). No se detalla en la información disponible si hubo etapas adicionales de RLHF, DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de scripts de Bash con `awk` y `sed` orientados a procesamiento de streams y ficheros de texto.
- Agregación y resumen de logs, incluyendo memoria de estado y extracción de rangos entre marcadores.
- Joins entre múltiples ficheros, normalización de CSV/TSV, deduplicación y reordenación de columnas.
- Transformaciones con expresiones regulares, incluidas construcciones avanzadas de `sed` (hold-space, branching).
- Estadísticas en streaming sobre flujos de texto.
- Diseño pensado para ejecución no interactiva, en directorios temporales aislados y sin dependencias de terminal.
- No se ha documentado en la información disponible soporte de tool calling/function calling, razonamiento multi-paso con agentes, modo thinking, visión o audio.
- Capacidades multilingües: no disponibles; la información proporcionada no declara idiomas.

## Casos de uso

- Generación de pipelines de análisis de logs en producción: el modelo produce scripts `awk`/`sed` que agregan, filtran y resumen ficheros de log por nivel, servicio o rango temporal, verificados contra ficheros ocultos durante el entrenamiento para reducir fallos silenciosos en entornos reales.
- Automatización en SRE y respuesta a incidentes: escritura rápida de comandos de una sola línea para extraer correlaciones entre dos ficheros (por ejemplo, IPs de acceso y errores de aplicación) sin salir del shell.
- Estandarización de datos tabulares en pipelines ETL ligeros: normalización de CSV/TSV (delimitadores, encabezados, columnas desalineadas) en nodos sin acceso a Python ni dependencias externas.
- Herramientas de desarrollo embebidas en CLI: integrar el modelo en un asistente de terminal que proponga comandos `awk`/`sed` para transformar salidas de comandos como `ps`, `ss`, `netstat` o `docker`.
- Auditoría y limpieza de datos antes de su ingesta: deduplicación y reordenación de campos en ficheros exportados, con la ventaja de que el modelo ha sido entrenado frente a entradas adversariales.
- Despliegue en entornos aislados (air-gapped) o edge: al ser un GGUF Q4_K_M de 15,59 GB sin I/O de red, se puede ejecutar localmente con `llama-server` u Ollama, sin exponer datos de logs a un servicio externo.
- Formación y soporte interno: generar ejemplos canónicos de `awk`/`sed` avanzado con hold-space y branching para documentación de equipos de plataforma.

## Benchmarks y rendimiento

Resultados publicados por el autor en la suite `hard_test` (n=500, comparación con la misma base y con otros modelos). Los datos proceden de la model card y corresponden a evaluación sobre fixtures sintéticos locales sin I/O de red.

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismAwk-27B (27B Dense) | 87,20% | 97,8% | 88,6% | 87,2% | 355,5 |
| Base identica (Qwen/Qwen3.8-27B) | 81,00% | 93,4% | 82,4% | 81,0% | 380,5 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) para este modelo.

## Requisitos de hardware

- VRAM aproximada para inferencia en la única cuantización publicada (Q4_K_M, 15,59 GB): en torno a 16-20 GB, según el tamaño de la caché KV y la longitud de contexto.
- GPU de centro de datos: A100 40/80 GB, H100, A6000 48 GB, L40S 48 GB; sobran para el fichero cuantizado y permiten contextos amplios.
- GPU de consumo: cabe en GPUs con 24 GB (RTX 3090, RTX 4090) si se limita el contexto y se reparte capa a capa entre GPU y CPU; en equipos con 16 GB habrá que usar offload parcial.
- CPU y RAM: es posible ejecutar en CPU con `llama.cpp`, pero se recomienda al menos 32 GB de RAM del sistema para cargar el fichero completo.
- Opciones de despliegue documentadas: `llama-server -hf flintglass/PrismAwk-27B-GGUF:Q4_K_M --port 8080 -c 8192` y `ollama run hf.co/flintglass/PrismAwk-27B-GGUF:Q4_K_M`. TGI y vLLM no se mencionan para este formato GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Awk Pass@1 (hard_test, n=500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAwk-27B-GGUF | 27B denso | No disponible | 87,20% | Apache-2.0 | GGUF en el Hub |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | 81,00% | No disponible en la informacion | Modelo base referenciado |
| Gemma-4-31B-IT | 31B (no se detalla si denso o MoE) | No disponible | 76,80% | No disponible en la informacion | Referenciado en la model card |
| Qwen3.6-35B-A3B | 35B totales, A3B activos (MoE) | No disponible | 72,80% | No disponible en la informacion | Referenciado en la model card |

La métrica comparativa procede de la suite propia del autor y no de un benchmark externo; conviene interpretarla como indicador de especialización en `awk`/`sed`, no de capacidad general.

## Limitaciones y advertencias

- Rendimiento medido únicamente en fixtures sintéticos locales (logs y ficheros de texto) sin I/O de red ni terminal interactiva; puede no transferir directamente a entornos con particularidades (GNU `awk` vs `mawk`/`gawk` en BusyBox, `sed` BSD en macOS, codificaciones no UTF-8).
- El modelo está especializado en `awk`/`sed`/Bash; su rendimiento en tareas generales de conversación, código o razonamiento no se ha caracterizado en la información disponible.
- Los benchmarks son autoinformados por el autor; no se han publicado resultados de evaluaciones independientes.
- Riesgo de alucinación en banderas y opciones poco habituales de utilidades GNU; no hay datos sobre tasas de fallo fuera del corpus de entrenamiento.
- No se documenta el soporte multilingüe; se recomienda asumir prompts y comentarios en inglés para máxima fiabilidad.
- Licencia Apache-2.0: permite uso comercial con atribución; aun así, conviene revisar las obligaciones de la licencia del modelo base Qwen/Qwen3.8-27B, cuyo detalle no se incluye en la información disponible.
- El modelo se publica como LoRA adaptado y cuantizado; si se necesita la versión sin cuantizar, hay que acudir a `flintglass/PrismAwk-27B`.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha; no hay todavía evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/flintglass/PrismAwk-27B-GGUF
- Adaptador LoRA del que deriva: https://huggingface.co/flintglass/PrismAwk-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
