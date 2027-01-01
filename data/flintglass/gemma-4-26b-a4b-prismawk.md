# flintglass/Gemma-4-26B-A4B-PrismAwk

## Resumen

PrismAwk es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base `google/gemma-4-26b-a4b-it`, un MoE de Gemma 4 con 26.000 millones de parametros totales y unos 4.000 millones activos por token. El adaptador esta especializado en generacion y depuracion de scripts de procesamiento de flujos Unix, concretamente `awk` y `sed` no interactivos invocados desde Bash, un nicho habitual en pipelines de DevOps, observabilidad y ETL ligero.

La relevancia del modelo radica en su metodologia de entrenamiento: cada script generado se ejecuta en vivo dentro de directorios temporales aislados contra ficheros de entrada visibles y adversariales ocultos (agregacion de logs, joins multi-fichero, extraccion con rangos con estado, normalizacion CSV/TSV, transformaciones con regex, hold-space y branching de `sed`, reordenacion de columnas, deduplicacion y estadistica en streaming). Segun la model card, esto eleva el Pass@1 conjunto de 72,20% a 80,00% respecto al modelo base identico y reduce la longitud media de salida de 832,6 a 402,4 tokens.

El adaptador se distribuye como pesos PEFT en safetensors (0,2 GB en el repositorio) y existe una conversion independiente a GGUF `Q4_K_M` de 15,64 GB para `llama.cpp` y Ollama, lo que facilita su despliegue en entornos con GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer MoE del modelo base Gemma 4 26B-A4B |
| Parametros totales | 26B en el modelo base; el repositorio contiene unicamente los pesos del adaptador LoRA |
| Parametros activos | Aproximadamente 4B (modelo base, denominacion A4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El repositorio contiene el adaptador en safetensors; existe una version GGUF `Q4_K_M` publicada aparte |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF `Q4_K_M` en el repositorio `flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF` |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango bajo sobre `google/gemma-4-26b-a4b-it`, un MoE con 26B parametros totales y 4B activos. La libreria declarada es `peft` y el repositorio ocupa 0,2 GB, lo que confirma que solo se publican los pesos del adaptador, no el modelo base completo. No se detalla el rango LoRA, los modulos objetivo ni el hiperparametro de escala en la informacion disponible.

El entrenamiento se realizo unicamente sobre el corpus sintetico `flintglass/PrismAwk-Hard-Corpus`, generado con profesores bajo licencia Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado en vivo con GNU `awk` y `sed` sobre fixtures de ficheros visibles y ocultos. Cada script no interactivo generado se ejecuta en un directorio temporal aislado sin acceso a red ni dependencias de terminal interactiva. La seleccion del checkpoint se hizo estrictamente sobre el conjunto de validacion (`best_epoch=2`). No se especifica el numero de tokens de entrenamiento ni si hubo fases de RLHF o DPO sobre el adaptador.

## Capacidades

- Generacion de scripts Bash no interactivos que invocan `awk` y `sed` para procesar flujos de texto y logs.
- Agregacion de logs, joins entre multiples ficheros, extraccion con rangos con estado y estadistica en streaming.
- Normalizacion de CSV y TSV, reordenacion de columnas y deduplicacion.
- Transformaciones con expresiones regulares, incluyendo hold-space y branching de `sed`.
- Capacidades generales heredadas del modelo base Gemma 4 26B-A4B-IT: generacion de texto, razonamiento, codigo y matematicas (no detalladas en la informacion disponible).
- Soporte multilingue y de tool calling: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido o vision/audio: no disponible en la informacion proporcionada.

## Casos de uso

- Agregacion de logs de produccion: el adaptador genera scripts `awk` que extraen, filtran y sumarizan campos de logs de servicios en streaming, evitando cargar el fichero completo en memoria.
- Normalizacion de exportaciones CSV/TSV en ETL ligero: se usa para escribir pipelines Bash reproducibles que reordenen columnas, unifiquen separadores y dedupliquen registros antes de cargarlos en un almacen de datos.
- Joins multi-fichero en entornos sin Python: util en contenedores minimos donde no se permite instalar dependencias; el modelo produce `awk` con arrays asociativos para cruzar dos o mas ficheros por clave.
- Extraccion con rangos con estado sobre logs de aplicacion: por ejemplo, capturar bloques delimitados por marcas de inicio y fin, tarea en la que `awk` con estado es mas fiable que `grep` por lineas sueltas.
- Transformaciones con `sed` sobre ficheros de configuracion: el adaptador cubre hold-space y branching, capacidades que suelen fallar en modelos generalistas y que son utiles en tareas de saneado de configuraciones.
- Estadistica en streaming sobre telemetria: calcular medias, percentiles, maximos y contadores por ventana directamente con `awk`, reduciendo la salida a un resumen compacto.
- Integracion en scripts de CI/CD: generacion y reparacion de utilidades de inspeccion de artefactos o informes de compilacion; la reduccion de tokens de salida respecto al base (402,4 frente a 832,6) abarata su uso en pipelines automatizados.

## Benchmarks y rendimiento

Los datos provienen del `hard_test` del autor, con `n=500` y comparacion frente al modelo base identico y a otros modelos citados en la model card. La metrica All-Awk Pass@1 combina ficheros visibles y ocultos.

| Modelo | All-Awk Pass@1 | Higiene | Visible | Hidden | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `flintglass/Gemma-4-26B-A4B-PrismAwk` | 80,00% | 94,4% | 81,0% | 80,0% | 402,4 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| Gemma-4-26B-A4B-IT (base identico) | 72,20% | 88,6% | 73,2% | 72,2% | 832,6 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Inferencia en precision completa: el modelo base tiene 26B parametros totales y 4B activos; no se detalla la VRAM necesaria para bf16/fp16 en la informacion disponible.
- Despliegue GGUF `Q4_K_M`: la model card indica un fichero de 15,64 GB, por lo que se necesita al menos esa cantidad de memoria disponible entre VRAM y RAM unificada para cargar los pesos.
- GPU de consumo: cabe en tarjetas con 24 GB de VRAM en cuantizacion `Q4_K_M` (como RTX 3090 o RTX 4090) siempre que el runtime permita offload parcial de capas a RAM.
- GPU de datacenter: A100 40/80 GB y H100 permiten cargar el modelo en cuantizaciones mas altas sin offload; no se detallan cifras especificas en la informacion disponible.
- Opciones de despliegue: los pesos PEFT requieren cargar el modelo base con `transformers` + `peft`; la version GGUF `Q4_K_M` permite usar `llama.cpp` y Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Awk Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismAwk (sobre Gemma 4 26B-A4B) | 26B totales / ~4B activos | No disponible | 80,00% | Apache-2.0 | Adaptador PEFT en HF + GGUF independiente |
| Qwen3.8-27B | 27B | No disponible | 79,40% | No disponible | Citado en la model card; no verificable en esta ficha |
| Gemma-4-31B-IT | 31B | No disponible | 76,80% | No disponible | Citado en la model card |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | No disponible | 72,80% | No disponible | Citado en la model card |
| Gemma-4-26B-A4B-IT (base) | 26B totales / ~4B activos | No disponible | 72,20% | No disponible | Disponible en HF |

La comparativa se limita a los datos publicados por el autor; la longitud de contexto y las condiciones de licencia de los modelos de referencia no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- La evaluacion se realizo sobre un `hard_test` propio de 500 casos y fixtures locales sin red; el rendimiento en entornos reales con logs heterogeneos, dependencias externas o comandos interactivos no esta verificado independientemente.
- Riesgo de alucinacion en opciones de `awk`/`sed` poco comunes; la verificacion por ejecucion mitiga pero no elimina este riesgo.
- La model card no especifica longitud de contexto, idiomas soportados ni composicion completa del corpus de entrenamiento mas alla de la descripcion de tareas.
- El repositorio contiene unicamente el adaptador LoRA (0,2 GB); usarlo exige descargar aparte el modelo base `google/gemma-4-26b-a4b-it` y cumplir las condiciones de licencia de este.
- La licencia declarada del adaptador es Apache-2.0, pero el uso combinado con el modelo base puede estar sujeto a los terminos de este; conviene revisarlos antes de su uso comercial.
- El autor declara que el corpus de entrenamiento es sintetico, lo que puede introducir un sesgo hacia los patrones de los profesores utilizados (`gemma-4-26b-a4b-it` y `gpt-oss-120b`).
- El repositorio tiene 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia de validacion por terceros.

## Enlaces

- Repositorio del modelo: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAwk
- Version GGUF `Q4_K_M`: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismAwk-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
