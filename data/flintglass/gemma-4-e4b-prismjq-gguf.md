# flintglass/Gemma-4-E4B-PrismJQ-GGUF

## Resumen

Gemma-4-E4B-PrismJQ-GGUF es la version cuantizada en GGUF (Q4_K_M) del ajuste fino PrismJQ sobre google/gemma-4-e4b-it, publicado por el usuario flintglass. El modelo esta especializado en la generacion de filtros jq 1.7 para transformacion de JSON y pipelines declarativos, un nicho habitual en automatizacion DevOps, procesamiento de logs y clasificacion de manifiestos. El adaptador LoRA original (en PEFT) se convirtio a pesos GGUF para su despliegue en llama.cpp y Ollama.

El ajuste se realizo sobre el corpus sintetico flintglass/PrismJQ-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido), con verificacion automatica de cada filtro mediante jq-1.7.1 tanto sobre entradas visibles como sobre payloads adversariales ocultos (nulos, claves opcionales ausentes, arrays vacios, empates y IDs duplicados). Segun la ficha del autor, el modelo base solo obtenia un 0,60 % de Pass@1 en el test retenido, mientras que el ajustado alcanza el 20,00 %, con una tasa de ejecucion limpia del 79,2 % y una reduccion del 48,3 % en tokens de salida (de 551,5 a 285,1 de media).

Su relevancia practica reside en que, con un modelo de tamano compacto (4,5B efectivos), supera en esta tarea concreta a modelos mucho mayores como Gemma-4-31B-IT, Qwen3.6-35B-A3B, DeepSeek-V3.2 o GPT-OSS-120B en el benchmark declarado por el autor. La distribucion se ofrece bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-e4b-it); el adaptador PrismJQ se publica como LoRA PEFT y se empaqueta en GGUF |
| Parametros totales | 7.463.013.674 (pesos completos segun metadatos del Hub; la ficha indica 4,5B efectivos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada; fichero Gemma-4-E4B-PrismJQ-Q4_K_M.gguf de 4,94 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el adaptador original esta en PEFT LoRA |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo base google/gemma-4-e4b-it, un transformer de la familia Gemma 4; sobre el se aplico un ajuste fino LoRA (adaptador PEFT publicado por separado como flintglass/Gemma-4-E4B-PrismJQ, Wave 55). El resultado se exporto a GGUF en cuantizacion Q4_K_M para su uso directo con llama.cpp y Ollama. La model card no detalla hiperparametros de entrenamiento, composicion exacta del dataset ni tecnicas de RLHF o DPO.

El dato de entrenamiento si esta documentado: flintglass/PrismJQ-Hard-Corpus, con 3.200 ejemplos de entrenamiento, 300 de validacion y 500 de hard_test. Los datos son sinteticos, generados con google/gemma-4-26b-a4b-it y validados en vivo con jq 1.7.1. Cada filtro se evalua tanto sobre la entrada JSON visible como sobre un payload oculto adversarial (valores nulos, claves opcionales ausentes, arrays vacios, empates y IDs duplicados). La seleccion de checkpoint es estricta y solo con validacion, con best_epoch=2. En el test retenido se reporta Pass@1 del 20,00 % frente al 0,60 % del base identico, tasa de ejecucion limpia del 79,2 % (desde 6,0 %) y 285,1 tokens de salida medios frente a 551,5.

## Capacidades

- Generacion de filtros jq 1.7 para transformar JSON: seleccion, agrupacion, ordenacion, agregacion y reestructuracion de documentos.
- Generacion de pipelines jq de un solo filtro sobre JSON visible y sobre payloads con casos limite (nulos, claves ausentes, arrays vacios, duplicados).
- Modo conversacional segun los tags del Hub.
- Compatibilidad con endpoints y despliegue en llama.cpp y Ollama.
- Uso orientado a DevOps, CLI y automatizacion de procesamiento de JSON.
- Capacidad multilingue: solo ingles en los metadatos.
- Sin soporte documentado de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Automatizacion de tuberias DevOps: el modelo puede escribir filtros jq para agrupar y contar contenedores o pods a partir de la salida JSON de kubectl, idoneo por su enfoque en jq 1.7 y su verificacion con jq-1.7.1.
- Procesamiento de logs estructurados: extraccion y normalizacion de campos en NDJSON de una linea por registro, tarea para la que el modelo fue entrenado (aunque no se evaluan NDJSON en streaming `--stream`).
- Enriquecimiento de manifiestos y configuracion: reescritura de ficheros JSON de configuracion (Kubernetes, Terraform, CI) usando filtros reproducibles en lugar de scripts ad hoc.
- Asistentes de CLI para equipos de plataforma: generacion de filtros jq bajo demanda en la terminal, donde el modelo compacto y cuantizado a Q4_K_M cabe en portatiles y entornos sin GPU dedicada.
- Tests de regresion de transformaciones JSON: produccion de filtros candidatos para validar con jq en un pipeline de CI antes de aplicarlos a datos reales.
- Prototipado de ETL ligero: limpieza y agregacion de respuestas de APIs JSON sin introducir dependencias de Python o Spark, mediante jq en el propio pipeline.

## Benchmarks y rendimiento

Resultados declarados por el autor en hard_test (n=500), con el mismo protocolo para todos los modelos:

| Modelo | All-JQ Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismJQ (4,5B efectivos) | 20,00 % | 79,2 % | 33,0 % | 20,0 % | 285,1 |
| Qwen3.8-27B (qwen/qwen3.5-27b) | 13,20 % | 66,8 % | 28,0 % | 13,2 % | 401,3 |
| DeepSeek-V3.2 | 11,80 % | 50,6 % | 21,6 % | 11,8 % | 226,4 |
| Qwen3.6-35B-A3B | 11,60 % | 57,4 % | 21,8 % | 11,6 % | 465,2 |
| Gemma-4-31B-IT | 11,40 % | 50,8 % | 22,6 % | 11,4 % | 324,7 |
| GPT-OSS-120B | 7,00 % | 26,2 % | 15,4 % | 7,0 % | 1795,9 |
| Base identico google/gemma-4-e4b-it | 0,60 % | 6,0 % | 1,4 % | 0,6 % | 551,5 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos anteriores corresponden exclusivamente al benchmark especifico de transformaciones jq de un solo filtro definido por el autor.

## Requisitos de hardware

- El fichero GGUF Q4_K_M ocupa 4,94 GB en disco; la VRAM necesaria para inferencia debe contemplar el tamano de pesos mas la cache KV, cuyo calculo no se detalla en la informacion disponible.
- Con 4,94 GB de pesos cuantizados, el modelo cabe en GPU de consumo con 8 GB o mas de VRAM, siempre que la ventana de contexto configurada no incremente la cache KV por encima del margen libre; en una RTX 4090 (24 GB) el margen es amplio, en GPUs de 8 a 12 GB puede ajustarse reduciendo el contexto.
- GPU profesionales recomendadas: A100, H100 y similares si se necesita un throughput alto en servicios; para uso interactivo es suficiente una GPU de consumo o incluso CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli/llama-server) y Ollama (ollama run hf.co/flintglass/Gemma-4-E4B-PrismJQ-GGUF:Q4_K_M); vLLM y TGI no estan verificados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta una reduccion del 48,3 % en tokens de salida medios (285,1 frente a 551,5 del base) en el benchmark, lo que implica una generacion mas corta en esta tarea.

## Comparativa con modelos similares

| Modelo | Tamano efectivo | Contexto | All-JQ Pass@1 | Ejecucion limpia | Licencia |
|---|---|---|---|---|---|
| flintglass/Gemma-4-E4B-PrismJQ-GGUF | 4,5B (7,46B en pesos) | no disponible | 20,00 % | 79,2 % | Apache-2.0 |
| Qwen3.8-27B | 27B | no disponible | 13,20 % | 66,8 % | no disponible |
| DeepSeek-V3.2 | MoE desconocido | no disponible | 11,80 % | 50,6 % | no disponible |
| Qwen3.6-35B-A3B | 35B totales / A3B activos | no disponible | 11,60 % | 57,4 % | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 11,40 % | 50,8 % | no disponible |
| GPT-OSS-120B | 120B | no disponible | 7,00 % | 26,2 % | no disponible |

La comparativa se limita al benchmark declarado por el autor; no se dispone de datos de contexto, licencias ni rendimiento general para los modelos de referencia.

## Limitaciones y advertencias

- Especializacion estrecha: el rendimiento solo esta documentado para transformaciones JSON de un filtro jq; tareas generales de texto, codigo o razonamiento no estan evaluadas y probablemente se degradan respecto al base.
- Fuera de distribucion de evaluacion: el streaming `--stream` de NDJSON de varios GB y los modulos externos de jq no fueron medidos.
- Dependencia del corpus sintetico: el entrenamiento usa datos generados por modelo (gemma-4-26b-a4b-it) y verificados con jq-1.7.1; sesgos propios del generador pueden trasladarse a los filtros.
- Riesgo de alucinacion: en jq, un filtro sintacticamente valido pero semanticamente incorrecto puede ejecutarse sin error y devolver datos incorrectos; conviene validar el resultado con jq en produccion, no solo la ejecucion.
- Idiomas: solo ingles en los metadatos del Hub, por lo que peticiones en castellano pueden degradar la precision.
- Licencia Apache-2.0: permite uso comercial y modificaciones, pero la model card no detalla obligaciones adicionales ni la licencia del modelo base mas alla de la declarada.
- Seleccion de checkpoint: el autor indica seleccion estricta solo por validacion con best_epoch=2; no hay detalle de hiperparametros, semillas ni replicabilidad.
- Datos incompletos: la longitud de contexto, los parametros activos y la arquitectura interna no estan publicados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ-GGUF
- Adaptador LoRA PEFT original: https://huggingface.co/flintglass/Gemma-4-E4B-PrismJQ
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Repositorio de jq 1.7 (verificador citado en la model card): https://jqlang.github.io/jq/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
