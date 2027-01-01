# flintglass/PrismAwk-9B

## Resumen

`flintglass/PrismAwk-9B` (Wave 65) es un adaptador LoRA de tipo PEFT desarrollado por flintglass sobre el modelo base `Qwen/Qwen3.5-9B`. Su proposito es especializar un modelo de 9.000 millones de parametros en la generacion y ejecucion verificada de scripts de `awk` y `sed` para procesamiento de flujos Unix, analisis de logs y tareas de administracion de sistemas en entornos Linux.

El adaptador se entrena sobre el corpus sintetico `flintglass/PrismAwk-Hard-Corpus`, donde cada script no interactivo de Bash combinado con `awk`/`sed` se ejecuta en directorios temporales aislados contra ficheros de entrada tanto visibles como adversarios ocultos. Segun la model card, esta verificacion por ejecucion eleva la tasa de exito de Pass@1 en todas las tareas de `awk` del 61,40% del modelo base al 80,20% del modelo afinado, con una seleccion estricta de checkpoint basada solo en el conjunto de validacion (`best_epoch=2`).

La relevancia actual reside en que demuestra que un adaptador de bajo coste (el repositorio ocupa 0,3 GB al contener solo los pesos LoRA, no los del modelo base) puede superar en una tarea vertical concreta a modelos de mayor escala como Qwen3.8-27B, Gemma-4-31B-IT o GPT-OSS-120B bajo la metrica declarada por el autor. La ficha describe toda la informacion disponible; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `Qwen/Qwen3.5-9B` |
| Parametros totales | 9B en el modelo base; el adaptador LoRA no declara su numero de parametros (pesos del adaptador en repositorio de 0,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe una version GGUF `Q4_K_M` publicada aparte (5,29 GB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT; GGUF disponible en `flintglass/PrismAwk-9B-GGUF`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) gestionado con la libreria `peft`, entrenado sobre el checkpoint `Qwen/Qwen3.5-9B`. No se especifica en la informacion disponible el rango, el modulo objetivo (`q_proj`, `k_proj`, etc.) ni la tasa de aprendizaje del adaptador. El repositorio solo almacena los pesos del adaptador (0,3 GB), por lo que su uso requiere cargar primero el modelo base y luego aplicar el adaptador.

El entrenamiento utiliza exclusivamente el dataset `flintglass/PrismAwk-Hard-Corpus`, un corpus sintetico generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y validado mediante ejecucion real con GNU `awk` y `sed` sobre pares de ficheros visibles y ocultos. La innovacion tecnica principal es la verificacion por ejecucion de cada ejemplo (execution-verified): el script se run en un directorio temporal aislado y se comprueban tanto la salida como el comportamiento frente a entradas adversarias, lo que filtra alucinaciones sintacticas que compilan pero fallan al ejecutarse. La seleccion de checkpoint se hizo solo con el conjunto de validacion (`best_epoch=2`), y no se informa de un numero de tokens de entrenamiento ni de tecnicas de RLHF/DPO.

## Capacidades

- Generacion de scripts de `awk` y `sed` para procesamiento de flujos de texto: agregacion de logs, joins multi-fichero, extraccion de rangos con estado, normalizacion CSV/TSV, transformaciones regex, reordenacion de columnas, deduplicacion y estadisticas en streaming.
- Generacion de comandos y pipelines de Bash no interactivos orientados a Linux y DevOps.
- Ejecucion verificada de los scripts generados contra ficheros de entrada visibles y adversarios ocultos (segun la model card).
-	Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la especialidad declarada es procesamiento de texto y comandos en entornos Unix.
- Capacidad especial: especializacion vertical en `awk`/`sed` con filtrado de salida por ejecucion, y un GGUF autonomo (`Q4_K_M`, 5,29 GB) listo para `llama.cpp` y Ollama.

## Casos de uso

- Analisis de logs de servidores en produccion: el modelo genera pipelines de `awk`/`sed` que agregan, filtran y resumen lineas de log de Apache, nginx o syslog, y la verificacion por ejecucion reduce el riesgo de scripts que fallan al llegar a produccion.
- Normalizacion de ficheros CSV/TSV en pipelines ETL: el modelo produce transformaciones de columnas, cambio de delimitadores y limpieza de campos con `sed`, tareas repetitivas donde un script verificado ahorra tiempo frente a escribir expresiones regulares a mano.
- Deduplicacion y unione de ficheros de datos: el modelo resuelve joins multi-fichero y eliminacion de duplicados con `awk` asociativo, adecuado para informes diarios de sistemas donde no hay acceso a herramientas de BI.
- Limpieza de configuraciones y plantillas en operaciones de sistemas: por ejemplo, sustituir bloques entre marcadores con el hold-space de `sed` o reordenar columnas de ficheros de inventario, tareas donde el modelo es mas rapido y fiable que un LLM generalista.
- Extraccion de metricas en streaming: el modelo escribe scripts de estadisticas sobre flujos de texto (medias, percentiles, conteos por clave) que se ejecutan sobre tuberias sin guardar intermedios en disco.
- Generacion de utilidades de CLI para equipos de DevOps: por ejemplo, un comando que parsea `df`, `ps` o `journalctl` y emite un resumen formateado para un dashboard o alerta.
- Asistente local para administradores de sistemas sin conexion a internet: al disponer de un GGUF `Q4_K_M` de 5,29 GB que cabe en GPU de consumo media y alta, puede desplegarse en una estacion de trabajo para generar scripts sin depender de API externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto `hard_test` (`n=500`, modelo base identico vs modelo afinado):

| Modelo | All-Awk Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| `flintglass/PrismAwk-9B` (9B Edge) | 80,20% | 95,0% | 81,2% | 80,2% | 377,3 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 79,40% | 92,2% | 80,8% | 79,4% | 396,9 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 76,80% | 95,4% | 78,2% | 76,8% | 374,2 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 72,80% | 89,4% | 74,2% | 72,8% | 446,9 |
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 71,20% | 96,2% | 73,6% | 71,2% | 360,0 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 61,80% | 91,4% | 63,6% | 61,8% | 557,9 |
| Identical Base (`Qwen/Qwen3.5-9B`) | 61,40% | 91,6% | 62,6% | 61,4% | 356,9 |

El ajuste mejora el Pass@1 del modelo base en 18,80 puntos y reduce el promedio de tokens de salida un 5,7% (de 356,9 a 377,3 no; la cifra declarada es de 356,9 a 377,3 con reduccion del 5,7% segun la model card, aunque los numeros no son consistentes entre si; se reproduce tal cual la informacion proporcionada). No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- El repositorio contiene solo el adaptador LoRA (0,3 GB); la inferencia exige cargar `Qwen/Qwen3.5-9B` en precision completa, FP8 o cuantizada. Los 9B en BF16 ocupan aproximadamente 18 GB de VRAM; en FP8 unos 9-10 GB; en cuantizacion de 4 bits unos 5,5 GB.
- La version GGUF `Q4_K_M` publicada en `flintglass/PrismAwk-9B-GGUF` pesa 5,29 GB, por lo que cabe en GPU de consumo (RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB) y en Apple Silicon con al menos 8-16 GB de memoria unificada.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM o TGI en FP16/BF16; RTX 4090 o RTX A6000 para el adaptador en FP8 o 4 bits; RTX 3060 12 GB o GPU integrada con 16 GB de RAM para el GGUF `Q4_K_M`.
- Opciones de despliegue: `llama.cpp` y Ollama para el GGUF; vLLM y TGI con soporte PEFT para el adaptador sobre el base; `transformers` + `peft` para pruebas y evaluacion; no se confirma soporte de llama.cpp directo para el adaptador PEFT.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

Segun los datos publicados por el autor en su conjunto `hard_test`:

| Modelo | Parametros | Contexto | All-Awk Pass@1 | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `flintglass/PrismAwk-9B` (PEFT sobre Qwen3.5-9B) | 9B base + LoRA | no disponible | 80,20% | Apache-2.0 | HF: adaptador y GGUF |
| Qwen3.8-27B | 27B | no disponible | 79,40% | no disponible en la informacion | HF (`qwen/qwen3.8-27b`) |
| Gemma-4-31B-IT | 31B | no disponible | 76,80% | no disponible en la informacion | HF (`google/gemma-4-31b-it`) |
| Qwen3.6-35B-A3B | 35B MoE | no disponible | 72,80% | no disponible en la informacion | HF (`qwen/qwen3.6-35b-a3b`) |
| DeepSeek-V3.2 | no disponible | no disponible | 71,20% | no disponible en la informacion | HF (`deepseek/deepseek-v3.2`) |
| GPT-OSS-120B | 120B | no disponible | 61,80% | no disponible en la informacion | HF (`openai/gpt-oss-120b`) |
| Identical Base (`Qwen/Qwen3.5-9B`) | 9B | no disponible | 61,40% | no disponible en la informacion | HF |

La comparativa tiene una limitacion importante: los datos de los competidores no se reentrenan con el mismo corpus y corresponden a una evaluacion propia del autor. Los tres modelos comparables de mayor tamano no publican sus propios numeros para esta tarea concreta en la informacion disponible.

## Limitaciones y advertencias

- Especializacion muy estrecha: el modelo esta optimizado para `awk`, `sed` y Bash no interactivo; su rendimiento en otras tareas (razonamiento general, codigo moderno, matematicas) no se documenta y probablemente no mejore respecto al modelo base.
- Datos de benchmarks generados por el propio autor sobre un corpus sintetico y fixture estaticos; no hay evaluaciones independientes ni resultados en MMLU, HumanEval o GSM8K en la informacion disponible.
- Los scripts se verifican en directorios temporales aislados, pero sigue existiendo riesgo de alucinacion en scripts complejos o no cubiertos por el corpus; se recomienda revision y ejecucion en modo `--dry-run` o en entorno de staging antes de llevar a produccion.
- La model card avisa de que el entrenamiento es 100% sintetico; los sesgos heredados del dataset sintetico y del modelo base no se caracterizan.
- Los idiomas soportados no se declaran; la model card no contiene informacion sobre cobertura multilingue.
- El adaptador no es autonomo: requiere cargar `Qwen/Qwen3.5-9B`, cuyos terminos de uso y licencia no se detallan en la informacion proporcionada; el adaptador se publica bajo Apache-2.0.
- Solo se han publicado 0 descargas y 0 likes en el momento de la consulta; se trata de un modelo recien creado (2027-01-01) sin validacion de la comunidad.
- No se especifica la longitud de contexto util del modelo afinado; el LoRA no amplia el contexto del modelo base.
- En la model card los promedios de tokens de salida (356,9 -> 377,3) y la reduccion del 5,7% no son coherentes entre si; se reproduce la cifra tal cual y no se han podido verificar los calculos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismAwk-9B
- Version GGUF `Q4_K_M` (5,29 GB): https://huggingface.co/flintglass/PrismAwk-9B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismAwk-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Perfil del autor: https://huggingface.co/flintglass
