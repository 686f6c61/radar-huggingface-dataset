# flintglass/PrismAwk-27B

## Resumen

PrismAwk-27B es un adaptador LoRA (PEFT) desarrollado por flintglass que especializa el modelo base Qwen/Qwen3.8-27B en el procesamiento de flujos Unix mediante `awk` y `sed`: agregacion de logs, joins entre multiples ficheros, extraccion de rangos con estado, normalizacion de CSV/TSV, transformaciones con expresiones regulares, manejo del hold-space y branching de `sed`, reordenacion de columnas, deduplicacion y estadistica en streaming.

El problema que resuelve es la generacion fiable de scripts no interactivos de Bash con `awk`/`sed` para DevOps y administracion de sistemas, un nicho donde los modelos generalistas fallan con frecuencia en casos con estado o entradas adversas. Su relevancia radica en el metodo de verificacion: cada script del corpus de entrenamiento se ejecuto realmente en directorios temporales aislados contra ficheros de entrada visibles y ocultos adversariales, y la evaluacion final se hizo sobre un conjunto `hard_test` de 500 casos con la misma base entrenada y sin entrenar.

El adaptador se publica bajo licencia Apache-2.0 y va acompanado de una version GGUF cuantizada en Q4_K_M (15,59 GB) para su uso con `llama.cpp` y Ollama. El repositorio de adaptador ocupa 0,7 GB y los pesos estan en formato safetensors con libreria PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3.8-27B) con adaptador LoRA PEFT |
| Parametros totales | 27 dilogias (27B) en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF de 15,59 GB en el repositorio complementario); otros no disponibles |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT); GGUF Q4_K_M en flintglass/PrismAwk-27B-GGUF |

## Arquitectura y entrenamiento

Se trata de un ajuste fino mediante LoRA sobre el modelo denso Qwen/Qwen3.8-27B (27.000 millones de parametros), por lo que no incorpora mezcla de expertos ni cambios estructurales en el transformer del modelo base. El entrenamiento se realizo exclusivamente sobre el dataset sintetico `flintglass/PrismAwk-Hard-Corpus`, generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado mediante ejecucion real con GNU `awk` y `sed` sobre fixtures de ficheros visibles y ocultos.

La innovacion tecnica principal es la verificacion por ejecucion: cada script no interactivo de Bash + `awk`/`sed` se ejecuto en directorios temporales aislados frente a entradas tanto visibles como adversariales ocultas, de modo que el corpus premia soluciones que generalizan y no solo las que funcionan con un ejemplo dado. La seleccion de checkpoint se hizo estrictamente sobre el conjunto de validacion (`best_epoch=2`). La model card menciona ademas una metrica de "Hygiene" (97,8% para el modelo ajustado frente a 93,4% de la base identica), sin detallar su definicion. No se informa del numero de tokens de entrenamiento ni de la composicion porcentual del dataset.

## Capacidades

- Generacion de scripts de Bash no interactivos con `awk` y `sed` para procesamiento de texto y logs.
- Procesamiento de logs a escala: agregacion, filtrado, deduplicacion y extraccion de rangos con estado.
- Operaciones multi-fichero: joins entre multiples ficheros, reordenacion de columnas y normalizacion de CSV/TSV.
- Transformaciones con expresiones regulares, buyenhold-space de `sed` y `branching` condicional.
- Calculo de estadisticas en streaming (conteos, sumas, medias) sobre flujos de datos.
- Especializacion en entornos Linux y CLI para tareas de DevOps.
- Capacidades generales heredadas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes): no verificadas en la informacion disponible para este adaptador.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado en la model card.

## Casos de uso

- Analisis de logs de produccion: un ingeniero de SRE puede pedir un script `awk` que parsee logs de Nginx y calcule peticiones por codigo de estado y percentil de latencia; el ajuste en ejecucion verificada reduce los errores tipicos de sintaxis y de manejo de campos.
- Migracion y normalizacion de CSV/TSV: el modelo genera pipelines de `awk`/`sed` que unifican delimitadores, reordenan columnas y eliminan duplicados antes de cargar los datos en un almacen analitico, sin necesidad de recurrir a Python.
- Automatizacion en pipelines de CI/CD: generacion de scripts de shell para limpiar, filtrar y validar artefactos de build o salidas de tests dentro de jobs no interactivos, donde los scripts deben ejecutarse en directorios temporales aislados.
- Extraccion de rangos en ficheros con estado: extraccion de bloques delimitados en ficheros de configuracion o volcados de red (delimitadores de inicio y fin) usando `awk` con estado, un patron que los modelos generalistas resuelven con frecuencia de forma incorrecta.
- Transformacion de flujos con `sed` avanzado: sustituciones multinea, intercambio de contenido entre lineas mediante hold-space y ramas condicionales en scripts de mantenimiento sobre ficheros de texto grandes.
- Estadisticas rapidas sobre ficheros planos: generacion de one-liners de `awk` para calcular agregados (medianas, sumas por clave, conteos) sobre ficheros de varios GB en servidores sin dependencias adicionales.
- Asistente de administracion de sistemas: integracion en una herramienta CLI o bot interno para responder preguntas del tipo "dame un comando para encontrar los 10 IPs con mas errores 500 en el log de hoy" con un script ejecutable y seguro.

## Benchmarks y rendimiento

Los resultados publicados corresponden al conjunto `hard_test` con `n=500`, comparando el modelo ajustado con bases y modelos de referencia sobre tareas de `awk` (tarea "All-Awk").

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismAwk-27B (27B denso) | 87,20% | 97,8% | 88,6% | 87,2% | 355,5 |
| Base identica (Qwen/Qwen3.8-27B) | 81,00% | 93,4% | 82,4% | 81,0% | 380,5 |
| Qwen3.8-27B | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |

Las cifras clave del ajuste frente a la base identica: +6,20 puntos en Pass@1 (81,00% -> 87,20%), 88,6%/87,2% en aciertos sobre ficheros visibles/ocultos y una reduccion del 6,6% en tokens de salida medios (380,5 -> 355,5). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia del modelo base de 27B en pesos de 16 bits: aproximadamente 54 GB de VRAM solo para pesos, mas overhead de KV cache; del orden de 60-70 GB segun contexto.
- Cuantizacion Q4_K_M (GGUF de 15,59 GB): cabe en una GPU consumer con 24 GB de VRAM, como la RTX 4090, y en GPUs de 32-48 GB con margen amplio.
- GPUs recomendadas: A100 80 GB o H100 para precision completa del modelo base; RTX 4090, A6000 o L40S para la version Q4_K_M.
- Opciones de despliegue: `llama.cpp` y Ollama con el GGUF Q4_K_M publicado en flintglass/PrismAwk-27B-GGUF; vLLM y TGI con el modelo base fusionado con el adaptador LoRA para despliegue de mayor throughput.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Average Output Tokens en la evaluacion: 355,5 por respuesta, lo que sugiere respuestas relativamente cortas y coste de generacion moderado frente a modelos con salidas mas largas como GPT-OSS-120B (557,9).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento All-Awk Pass@1 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/PrismAwk-27B | 27B denso (adaptador LoRA) | No disponible | 87,20% | Apache-2.0 | Hugging Face (adaptador + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B denso | No disponible | 81,00% | No disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | No disponible | 76,80% | No disponible | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | 72,80% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | No disponible | 71,20% | No disponible | No disponible |
| GPT-OSS-120B | 120B | No disponible | 61,80% | No disponible | No disponible |

La comparativa se limita a la tarea especifica de generacion de `awk` verificada por ejecucion; no hay datos comparativos de capacidad general.

## Limitaciones y advertencias

- Los benchmarks son auto-contenidos y sinteticos: fixtures de texto y logs procesados en directorios temporales aislados, sin I/O de red ni dependencias de terminal interactiva. El rendimiento en entornos reales con herramientas propietarias o shells no estandar puede diferir.
- No hay datos publicados sobre sesgos, tasas de alucinacion fuera del dominio `awk`/`sed` ni evaluacion multilingue; el ajuste puede degradar capacidades generales del modelo base al estar altamente especializado.
- La model card no detalla la longitud de contexto del modelo base; no debe asumirse una ventana mayor que la publicada para Qwen/Qwen3.8-27B.
- La licencia Apache-2.0 se declara para el adaptador y el corpus sintetico, pero las obligaciones de la licencia del modelo base Qwen/Qwen3.8-27B no se detallan en la informacion disponible; conviene verificar antes de uso comercial.
- La metrica "Hygiene" y el detalle de su calculo no estan definidos en la model card.
- El repo del adaptador tiene 0 descargas y 0 likes en el momento de la consulta; se trata de un lanzamiento reciente (Wave 65) sin validacion independiente de la comunidad.
- Los numeros de Pass@1 provienen de un conjunto de evaluacion propio del autor; no existe evaluacion de terceros ni replicacion publica.

## Enlaces

- Modelo (adaptador PEFT): https://huggingface.co/flintglass/PrismAwk-27B
- GGUF Q4_K_M para llama.cpp/Ollama: https://huggingface.co/flintglass/PrismAwk-27B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
