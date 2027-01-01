# flintglass/PrismMake-9B

## Resumen

PrismMake-9B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.5-9B, especializado en la generacion y depuracion de ficheros GNU Make (Makefiles) para sistemas de construccion en entornos Linux y DevOps. El adaptador se ha entrenado exclusivamente sobre el corpus sintetico flintglass/PrismMake-Hard-Corpus, cuyas muestras se verificaron ejecutando cada Makefile generado con GNU Make 4.3 en espacios de trabajo aislados, tanto visibles como ocultos y adversariales.

La propuesta resulta relevante porque aborda una tarea de nicho con verificacion ejecutable: no se premia la sintaxis plausible, sino que el Makefile funcione en escenarios como reglas de patron, variables automaticas ($@, $<, $^), prerrequisitos order-only (|), objetivos .PHONY, reconstrucciones incrementales, .ONESHELL, VPATH multidiirectorio, variables especificas de objetivo y limpieza con clean. Segun la model card, el adaptador eleva el Pass@1 de la tarea de 64,00% a 83,00% sobre un conjunto de 500 casos, con una reduccion del 25,6% en tokens de salida medios.

Al tratarse de un adaptador LoRA, el repositorio ocupa 0,3 GB y requiere cargar el modelo base Qwen/Qwen3.5-9B. Existe ademas una version GGUF Q4_K_M independiente de 5,29 GB para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (adaptador de 0,3 GB; el modelo base Qwen/Qwen3.5-9B no especifica cifra exacta en la informacion) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Version GGUF Q4_K_M (5,29 GB); adaptador en safetensors (PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); GGUF en el repositorio flintglass/PrismMake-9B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-9B, un transformer de la familia Qwen 3.5. No se modifican los pesos completos del modelo base: el adaptador se distribuye como pesos PEFT en safetensors. La tarea de ajuste se centra en la generacion de Makefiles para GNU Make 4.3, con un pipeline de verificacion ejecutable que valida cada salida contra espacios de trabajo visibles y ocultos adversariales.

El entrenamiento emplea unicamente el dataset sintetico flintglass/PrismMake-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con GNU Make 4.3. La seleccion de checkpoint es estricta, usando solo validacion (best_epoch=2). Los datos de entrenamiento y los benchmarks son autocontenidos: no dependen de descargas de red ni registros remotos.

## Capacidades

- Generacion de ficheros Makefile para GNU Make 4.3 con reglas de patron, variables automaticas y prerrequisitos order-only.
- Escritura de objetivos .PHONY, reglas de limpieza (clean) y comprobaciones de reconstruccion incremental y up-to-date.
- Manejo de .ONESHELL, VPATH multidiirectorio, ficheros stamp y variables especificas de objetivo.
- Uso de variables con sobrescritura condicional (?=) y sobrescritura por linea de comandos.
- Generacion de salidas mas concisas que el modelo base (319,2 frente a 429,1 tokens medios en la evaluacion).
- Especializacion en tareas de DevOps y sistemas de construccion en Linux y CI/CD.
- Soporte de tool calling, agentes o razonamiento multietapa: no disponible en la informacion.
- Capacidades multilingues y vision o audio: no disponible en la informacion.

## Casos de uso

- Generacion de Makefiles en proyectos C/C++: el modelo produce reglas de compilacion, enlazado y objetivos incrementales verificables con GNU Make 4.3, reduciendo errores de sintaxis y dependencias en proyectos con estructura de directorios compleja.
- Pipelines de CI/CD en Linux: integracion del adaptador para sintetizar o reparar Makefiles dentro de flujos de integracion continua, con la ventaja de que el entrenamiento premia la ejecucion correcta y la higiene de objetivos.
- Migracion y refactorizacion de sistemas de construccion heredados: reescritura de reglas implicitas, variables automaticas y objetivos .PHONY para proyectos que aun usan Make como capa de orquestacion.
- Depuracion de builds incrementales: identificacion de dependencias mal declaradas, uso de order-only (|) y problemas con ficheros stamp o VPATH en entornos multiirectorio.
- Generacion asistida de automatizaciones DevOps: creacion de objetivos de despliegue, limpieza y empaquetado que se ejecutan localmente sin dependencias remotas.
- Evaluacion y benchmarking de modelos en tareas verificables: uso del corpus y del protocolo visible/hidden como referencia para medir calidad en generacion de codigo verificable por ejecucion.

## Benchmarks y rendimiento

La model card publica resultados sobre `hard_test` con n=500, comparando el mismo modelo base antes y despues del ajuste, junto con modelos de referencia declarados por el autor.

| Modelo | All-Make Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 | 86,00% | 99,2% | 90,0% | 86,0% | 397,0 |
| flintglass/PrismMake-9B | 83,00% | 99,0% | 85,4% | 83,0% | 319,2 |
| Qwen3.8-27B | 81,40% | 98,8% | 84,6% | 81,4% | 367,6 |
| Gemma-4-31B-IT | 81,00% | 100,0% | 84,4% | 81,0% | 386,1 |
| GPT-OSS-120B | 81,00% | 99,2% | 84,8% | 81,0% | 673,0 |
| Qwen3.6-35B-A3B | 79,40% | 98,8% | 83,2% | 79,4% | 485,1 |
| Qwen/Qwen3.5-9B (base) | 64,00% | 99,2% | 67,2% | 64,0% | 429,1 |

El ajuste mejora el Pass@1 en +19,00 puntos y reduce los tokens de salida medios en un 25,6%. La seleccion de checkpoint se hizo unicamente con validacion (best_epoch=2).

## Requisitos de hardware

- VRAM para el adaptador PEFT: ~0,3 GB adicionales sobre el peso del modelo base Qwen/Qwen3.5-9B segun el tamano del repositorio; el consumo de inferencia en precision completa no se especifica.
- Version GGUF Q4_K_M: fichero de 5,29 GB, apto para equipos con 8 GB de VRAM en GPUs de consumo y para ejecucion en CPU con llama.cpp u Ollama.
- GPU recomendadas: no disponible en la informacion. La model card no fija GPUs concretas; por el tamano del modelo base (categoria 9B) cabria en GPUs de consumo de gama alta (p. ej. RTX 4090) y en GPUs profesionales.
- Despliegue: llama.cpp y Ollama mediante la version GGUF; el adaptador PEFT puede cargarse con librerias compatibles con PEFT/safetensors y el modelo base. vLLM y TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | All-Make Pass@1 | Tokens medios | Licencia | Formato |
|---|---|---:|---:|---|---|
| DeepSeek-V3.2 | No disponible | 86,00% | 397,0 | No disponible en la informacion | No disponible |
| PrismMake-9B | 9B (adaptador LoRA) | 83,00% | 319,2 | Apache-2.0 | PEFT/safetensors, GGUF |
| Qwen3.8-27B | 27B | 81,40% | 367,6 | No disponible en la informacion | No disponible |
| Gemma-4-31B-IT | 31B | 81,00% | 386,1 | No disponible en la informacion | No disponible |
| GPT-OSS-120B | 120B | 81,00% | 673,0 | No disponible en la informacion | No disponible |
| Qwen3.6-35B-A3B | 35B totales (A3B activos) | 79,40% | 485,1 | No disponible en la informacion | No disponible |

La comparativa se limita a la tarea de construccion evaluada por el autor. Los modelos de referencia son considerablemente mayores; PrismMake-9B iguala o supera a modelos de 27B a 120B en Pass@1 y consume menos tokens de salida.

## Limitaciones y advertencias

- La evaluacion procede de un corpus sintetico y autocontenido; no se han publicado resultados en repositorios reales con dependencias externas o registros remotos.
- Los benchmarks son publicados por el propio autor del adaptador; no se dispone de replicacion independiente.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado por el autor; la especializacion estrecha puede reducir la generalizacion fuera de GNU Make 4.3.
- Longitud de contexto e idiomas: no disponibles.
- Requiere cargar el modelo base Qwen/Qwen3.5-9B ademas del adaptador; el repositorio contiene solo los pesos LoRA.
- Licencia Apache-2.0, compatible con uso comercial; no se indican restricciones adicionales por parte del autor.
- En produccion conviene validar cada Makefile generado con GNU Make real en un espacio de trabajo aislado, dado que la calidad se define por ejecucion y no solo por la sintaxis.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/flintglass/PrismMake-9B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismMake-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
