# flintglass/Gemma-4-26B-A4B-PrismShell

## Resumen

Gemma-4-26B-A4B-PrismShell es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base google/gemma-4-26b-a4b-it, especializado en generacion y depuracion de scripts Bash para entornos Linux, DevOps y SRE. Se entrena exclusivamente sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus (3.200 muestras de entrenamiento, 300 de validacion y 500 de test retenido) y se publica bajo licencia Apache-2.0, con la particularidad de que tanto el modelo base como los datos de entrenamiento siguen esa misma licencia.

Su relevancia actual radica en el salto medido sobre el modelo base en la evaluacion hard_test (n=500): la tasa de exito Pass@1 en tareas de shell completa pasa del 20,20 % al 60,80 % (+40,60 puntos), la tasa de cero avisos de ShellCheck sube del 46,0 % al 87,6 % y la longitud media de salida se reduce un 54,5 % (de 1418,1 a 644,8 tokens). Cada script del corpus se verifica en vivo con shellcheck v0.10.0 (`-S warning -s bash`), `bash -n` y ejecucion en sandbox con `bash -euo pipefail` frente a tests unitarios ocultos adversarios.

El modelo base es una arquitectura MoE de 26B parametros totales y 4B activos, segun el propio nombre y la tabla de benchmarks del autor; el repositorio publica unicamente el adaptador PEFT (51,8 GB de tamano de repo) y un GGUF independiente Q4_K_M de 15,64 GB para llama.cpp/Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MoE transformer; modelo base google/gemma-4-26b-a4b-it |
| Parametros totales | 26B (segun denominacion del modelo base; recuento no verificado en el repo del adaptador) |
| Parametros activos | 4B (segun denominacion del modelo base; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (release independiente del autor); cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles (etiqueta `en` en el repo) |
| Licencia | Apache-2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT LoRA); GGUF en el repo flintglass/Gemma-4-26B-A4B-PrismShell-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26b-a4b-it, un modelo de mezcla de expertos con 26B parametros totales y 4B activos por token segun la propia model card. La adaptacion se realiza mediante LoRA (biblioteca PEFT), lo que permite cargar el adaptador sobre el modelo base sin duplicar los pesos completos; para inferencia local independiente el autor publica ademas una version fusionada en GGUF Q4_K_M de 15,64 GB. No se especifican en la informacion disponible el rango del adaptador, las capas objetivo ni los hiperparametros de entrenamiento.

El entrenamiento utiliza unicamente el corpus sintetico flintglass/PrismShell-Hard-Corpus (3200/300/500), generado con profesores Apache-2.0 y verificado en vivo con shellcheck v0.10.0 (`-S warning -s bash`), `bash -n` y ejecucion en sandbox `bash -euo pipefail`. Los tests de evaluacion son unitarios ocultos y adversariales que cubren espacios, comillas, globs, nombres de fichero que empiezan por guion, ausencia de salto de linea final, codigos de salida y limpieza con `trap`. La seleccion de checkpoint se hizo estrictamente sobre validacion (`best_epoch=2`). No se indica si hubo RLHF, DPO u otras fases de alineamiento adicionales.

## Capacidades

- Generacion de scripts Bash para administracion de sistemas Linux, con enfasis en robustez frente a entradas adversarias (espacios, comillas, globs, nombres con guion inicial).
- Cumplimiento de buenas practicas de ShellCheck: el 87,6 % de las salidas no genera ningun aviso con `shellcheck -S warning -s bash`.
- Depuracion y correccion de scripts existentes: el modelo esta entrenado con tareas de shell verificadas contra tests visibles y ocultos.
- Razonamiento de varios pasos orientado a DevOps y SRE (automatizacion, gestion de ficheros, codigos de salida, limpieza de recursos con `trap`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento extendido o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de scripts de respaldo automatizado: el modelo redacta scripts Bash que gestionan nombres de fichero con espacios y guiones iniciales y fijan codigos de salida correctos, algo critico en tareas cron desatendidas.
- Revision de scripts en pipelines de CI: integrado como paso de generacion o correccion previa a `shellcheck`, reduce la tasa de avisos del 54 % de fallo del base al 12,4 % restante y acorta las salidas un 54,5 %, lo que abarata el coste por revision.
- Asistencia en tareas de SRE: el modelo produce scripts con limpieza mediante `trap` y manejo estricto de errores (`-euo pipefail`), adecuados para runbooks de incidentes y scripts de arranque.
- Automatizacion de tareas de administracion de ficheros y procesos: los tests del corpus cubren globs, comillas y codigos de salida, escenarios habituales en scripts de mantenimiento de servidores.
- Formacion y generacion de playbooks internos: al ser Apache-2.0 en modelo base, adaptador y datos, es desplegable en entornos corporativos sin restricciones de licencia adicionales.
- Inferencia local en estaciones de trabajo: la version GGUF Q4_K_M (15,64 GB) permite ejecutar el modelo con llama.cpp u Ollama sin depender de APIs externas, util en entornos con requisitos de confidencialidad.
- Generacion de tests de shell: el modelo puede producir scripts acompanados de comprobaciones de comportamiento, aprovechando el estilo de verificacion con el que fue entrenado.

## Benchmarks y rendimiento

Resultados de `hard_test` (n=500) publicados por el autor, con base y adaptador evaluados de forma identica:

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-26B-A4B-PrismShell (26B MoE / 4B activos) | 60,80 % | 87,6 % | 72,0 % | 60,8 % | 644,8 |
| Qwen3.6-35B-A3B | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1404,5 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1362,9 |
| Base identico (google/gemma-4-26b-a4b-it) | 20,20 % | 46,0 % | 25,4 % | 20,2 % | 1418,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores provienen exclusivamente del corpus y la metodologia del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El autor advierte explicitamente que el recuento de parametros no debe usarse para inferir el tamano de pesos ni la VRAM; el unico dato de pesos publicado es el GGUF Q4_K_M de 15,64 GB, que en la practica exige del orden de 16 GB de memoria para pesos mas overhead de contexto (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU consumer: no disponible de forma verificada; un fichero de 15,64 GB no cabe en GPUs de 12 GB ni en 16 GB con contexto apreciable, por lo que el autor no documenta soporte en consumer GPU.
- Opciones de despliegue: PEFT sobre transformers (cargando el base google/gemma-4-26b-a4b-it y el adaptador), llama.cpp y Ollama mediante el GGUF independiente flintglass/Gemma-4-26B-A4B-PrismShell-GGUF. vLLM y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | All-Shell Pass@1 (hard_test) | ShellCheck Zero-Warn | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Gemma-4-26B-A4B-PrismShell | 26B MoE / 4B activos | 60,80 % | 87,6 % | Apache-2.0 | Adaptador PEFT y GGUF Q4_K_M en Hugging Face |
| Qwen3.6-35B-A3B | 35B MoE / 3B activos (segun denominacion) | 35,20 % | 68,0 % | no disponible | Referenciado en la model card |
| Gemma-4-31B-IT | 31B | 34,40 % | 84,2 % | no disponible | Referenciado en la model card |
| Base google/gemma-4-26b-a4b-it | 26B MoE / 4B activos | 20,20 % | 46,0 % | Apache-2.0 | Hugging Face |

Las cifras de los modelos comparados provienen del propio autor del adaptador y no se han verificado de forma independiente. La longitud de contexto de los comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Distribucion sintetica: los benchmarks se limitan a tareas puras de Bash con coreutils; la orquestacion SSH multi-host y las herramientas interactivas de TTY quedan fuera de la distribucion evaluada, por lo que el rendimiento fuera de ese dominio no esta caracterizado.
- Sesgos y dominio: el entrenamiento en un corpus sintetico de 3200 muestras puede producir sobreajuste al estilo de verificacion del corpus y menor generalizacion a tareas no cubiertas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones fuera de hard_test; en tareas de shell una salida plausible pero incorrecta puede destruir datos o fallar en produccion, por lo que la verificacion con shellcheck y ejecucion en sandbox sigue siendo necesaria.
- Idioma: el repositorio declara unicamente ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la longitud de contexto no se documenta en la informacion disponible, lo que impide garantizar el comportamiento en scripts y ficheros largos.
- Licencia: Apache-2.0 tanto en modelo base como en adaptador y datos, sin restricciones adicionales conocidas para uso comercial; aun asi procede revisar los terminos del modelo base google/gemma-4-26b-a4b-it.
- Metadatos: el repositorio indica un unico idioma, 51 descargas y 0 likes en el momento de la consulta; la seleccion de checkpoint se hizo solo con validacion, sin evaluacion independiente de terceros.
- El recuento de parametros del repositorio no esta verificado y el autor advierte de no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell
- GGUF Q4_K_M independiente: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismShell-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
