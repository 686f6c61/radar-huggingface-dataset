# flintglass/PrismAwk-9B-GGUF

## Resumen

PrismAwk-9B-GGUF es la version cuantizada en formato GGUF de PrismAwk-9B, un ajuste fino (LoRA PEFT) de Qwen/Qwen3.5-9B especializado en generacion de scripts no interactivos de Bash, `awk` y `sed` para procesamiento de flujos y logs en entornos Unix. Lo desarrolla flintglass (Wave 65) y se distribuye bajo licencia Apache-2.0.

El modelo aborda un problema muy concreto de DevOps: tareas de agregacion de logs, joins entre multiples ficheros, extraccion con estado por rangos, normalizacion CSV/TSV, transformaciones con expresiones regulares, uso de hold-space y branching en `sed`, reordenacion de columnas, deduplicacion y estadistica en streaming. Cada script generado durante el entrenamiento se ejecuto en vivo en directorios temporales aislados contra ficheros de entrada visibles y adversarios ocultos, lo que reduce el riesgo de soluciones que solo funcionan con el caso de prueba.

Es relevante porque demuestra que un ajuste fino pequeno (9B) con verificacion por ejecucion puede superar a modelos mucho mayores en una tarea de dominio estrecho: pasa de 61,40% a 80,20% de Pass@1 en su test duro de 500 casos, frente a Qwen3.8-27B (79,40%) o Gemma-4-31B-IT (76,80%). El repositorio GGUF pesa 5,7 GB y el fichero `Q4_K_M` ocupa 5,29 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B); no se detalla en la model card |
| Parametros totales | 8.953.803.264 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | no disponible (idiomas indicados como no disponibles en el Hub) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismAwk-9B-Q4_K_M.gguf`, 5,29 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante un adaptador PEFT LoRA (publicado por separado en `flintglass/PrismAwk-9B`) con datos del dataset `flintglass/PrismAwk-Hard-Corpus`. La model card no detalla la arquitectura interna del backbone ni los hiperparametros del LoRA, pero si indica que la seleccion de checkpoint se hizo de forma estricta solo con el conjunto de validacion (`best_epoch=2`).

El entrenamiento se basa en datos sinteticos generados por profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificados en vivo con GNU `awk` y `sed` sobre pares de ficheros visibles y ocultos. No se menciona RLHF ni DPO. La innovacion tecnica destacable es el filtrado por ejecucion: cada script Bash + `awk`/`sed` no interactivo se ejecuto en directorios temporales aislados, sin red externa ni dependencias de terminal interactiva, lo que garantiza que las respuestas pasen tanto el caso visible como una variante adversarial oculta.

## Capacidades

- Generacion de scripts no interactivos de Bash con `awk` y `sed` para procesamiento de texto y logs en Unix.
- Agregacion de logs, joins entre multiples ficheros, extraccion por rangos con estado y estadistica en streaming.
- Normalizacion de CSV/TSV, reordenacion de columnas y deduplicacion.
- Transformaciones con expresiones regulares, incluyendo hold-space y branching en `sed`.
- Ejecucion verificada frente a ficheros visibles y ocultos adversariales (hygiene del 95,0% en el test duro).
- Conversacional (tag `conversational` en el Hub) y compatible con endpoints.
- Formato GGUF listo para `llama.cpp` y Ollama.
- Capacidades generales de Qwen3.5-9B (razonamiento, codigo, matematicas): no confirmadas en la model card; `no disponible`.
- Tool calling, agentes y razonamiento multi-paso: `no disponible` en la informacion proporcionada.
- Multilingue: `no disponible` en la informacion proporcionada.

## Casos de uso

- Agregacion de logs de produccion: el modelo genera pipelines de `awk` que agrupan y resumen eventos por clave en ficheros de log grandes, verificados previamente contra variantes de entrada, lo que reduce fallos silenciosos en produccion.
- Normalizacion de CSV/TSV en ETL: convierte ficheros mal formados a un esquema fijo, reordena columnas y deduplica registros; el filtrado por ejecucion contra ficheros ocultos evita scripts que solo funcionan con la muestra original.
- Extraccion por rangos con estado: util para trocear transacciones o sesiones de log delimitadas por marcas de inicio y fin usando `sed` con hold-space y branching.
- Limpieza y anonimizacion de logs antes de almacenarlos: aplica expresiones regulares para enmascarar IPs, tokens o identificadores manteniendo la estructura del fichero.
- Generacion de scripts de mantenimiento en CI/CD: produce utilidades de Bash verificables para inspeccionar artefactos, contar errores o resumir ficheros de salida de tests.
- Analisis rapido en entornos sin dependencias Python: al basarse en `awk`/`sed` estandar, los scripts corren en contenedores minimos o nodos donde no se pueden instalar librerias.
- Asistencia en tareas de administracion de sistemas: explicar o generar comandos de linea de comandos para transformaciones puntuales de ficheros de configuracion.

## Benchmarks y rendimiento

Datos publicados en la model card (`hard_test`, n=500, mismos ficheros para base y ajustado):

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismAwk-9B (9B Edge) | 80,20% | 95,0% | 81,2% | 80,2% | 377,3 |
| Qwen3.8-27B | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |
| Base identica (Qwen/Qwen3.5-9B) | 61,40% | 91,6% | 62,6% | 61,4% | 356,9 |

Mejoras respecto a la base: +18,80 puntos en Pass@1 total, 62,6%/61,4% -> 81,2%/80,2% en visible/oculto, y reduccion del 5,7% en tokens de salida medios (356,9 -> 377,3). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: ~5,3 GB para los pesos en Q4_K_M mas el overhead de contexto; con ventana de 8192 tokens es razonable reservar 6-8 GB en total.
- GPU recomendadas: RTX 3090/4090 (24 GB) o superiores; A100/H100 para despliegues con mayor concurrencia o contexto ampliado.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en Q4_K_M; en 6 GB queda muy justo con contexto largo.
- Opciones de despliegue: `llama.cpp` con `llama-server -hf flintglass/PrismAwk-9B-GGUF:Q4_K_M --port 8080 -c 8192`; Ollama con `ollama run hf.co/flintglass/PrismAwk-9B-GGUF:Q4_K_M`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Como referencia de coste, la media de tokens de salida en el test duro es de 377,3 por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Awk Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAwk-9B-GGUF | 8,95B | no disponible | 80,20% | Apache-2.0 | GGUF / HF |
| Qwen3.8-27B | no disponible | no disponible | 79,40% | no disponible | citado como `qwen/qwen3.8-27b` |
| Gemma-4-31B-31B-IT | no disponible | no disponible | 76,80% | no disponible | citado como `google/gemma-4-31b-it` |
| Qwen3.6-35B-A3B | MoE (35B totales, A3B activos) | no disponible | 72,80% | no disponible | citado como `qwen/qwen3.6-35b-a3b` |
| DeepSeek-V3.2 | no disponible | no disponible | 71,20% | no disponible | citado como `deepseek/deepseek-v3.2` |
| GPT-OSS-120B | ~120B | no disponible | 61,80% | no disponible | citado como `openai/gpt-oss-120b` |
| Base Qwen3.5-9B | 8,95B | no disponible | 61,40% | no disponible | HF |

La ventaja declarada es obtener un rendimiento superior al de modelos de 27B, 31B y 35B en la tarea especifica con un modelo de 9B, facilitando su despliegue. Los modelos comparados no tienen publicado en esta ficha su contexto ni su licencia.

## Limitaciones y advertencias

- Dominio acotado: el ajuste esta orientado a `awk`, `sed` y Bash no interactivo; el rendimiento fuera de esa tarea no esta documentado.
- Riesgo de alucinacion en comandos: aunque los datos de entrenamiento se verificaron por ejecucion, el modelo puede producir scripts que fallen con entradas fuera de la distribucion del corpus sintetico.
- Evaluacion sintetica: los resultados del `hard_test` se obtuvieron en directorios temporales aislados, sin red externa y sin dependencias de terminal interactiva; no equivalen a un entorno real de produccion con permisos, locales o ficheros corruptos.
- Idiomas no declarados en el Hub; el soporte multilingue no esta confirmado.
- Contexto de referencia de 8192 tokens en el ejemplo de despliegue; los requisitos de contexto no se detallan.
- Dependencia de GNU `awk` y `sed`: puede haber diferencias de comportamiento frente a implementaciones como busybox o mawk en contenedores minimos.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en datos sinteticos generados por profesores con licencias y terminos propios; conviene revisar las condiciones de esos profesores.
- No se han publicado estimaciones de latencia ni throughput, por lo que no se pueden garantizar requisitos de servicio sin medir en el entorno propio.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismAwk-9B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismAwk-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Profesor citado: `google/gemma-4-26b-a4b-it` (sin URL en la informacion disponible)
- Profesor citado: `openai/gpt-oss-120b` (sin URL en la informacion disponible)
