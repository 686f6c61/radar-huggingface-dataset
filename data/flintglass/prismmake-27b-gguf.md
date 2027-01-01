# flintglass/PrismMake-27B-GGUF

## Resumen

PrismMake-27B es un ajuste fino de tipo LoRA (adaptador PEFT) del modelo denso Qwen/Qwen3.8-27B, desarrollado por el usuario flintglass y especializado en la generacion de ficheros Makefile para GNU Make 4.3. Su proposito es resolver un problema muy concreto en el ambito DevOps y de integracion continua: la escritura de Makefiles correctos, ejecutables y con buena higiene de build (reglas de patron, variables automaticas, prerrequisitos order-only, reconstrucciones incrementales, VPATH, etc.).

La version publicada en este repositorio es la cuantizacion GGUF en formato Q4_K_M (15,59 GB de fichero, 16,7 GB de repositorio), pensada para ejecutarse con llama.cpp y Ollama. El modelo base tiene 26.895.998.464 parametros en precision completa y aproximadamente 27.000 millones de parametros en total. El ajuste fue entrenado sobre el corpus sintetico flintglass/PrismMake-Hard-Corpus y verificado ejecutando cada Makefile generado con GNU Make 4.3 real en espacios de trabajo visibles y ocultos (adversariales).

La relevancia reside en que combina una licencia permisiva Apache-2.0 con una mejora medible sobre el propio modelo base en la tarea de Makefiles: pasa de 85,20 % a 87,20 % de Pass@1 en el conjunto hard_test (n=500) y reduce la longitud media de salida un 12,3 %, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (ajuste LoRA sobre Qwen/Qwen3.8-27B) |
| Parametros totales | 26.895.998.464 (aprox. 27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q4_K_M (unica variante publicada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (fichero PrismMake-27B-Q4_K_M.gguf, 15,59 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer densa heredada del modelo base Qwen/Qwen3.8-27B, con ajuste fino mediante adaptador LoRA/PEFT (el adaptador se distribuye por separado en flintglass/PrismMake-27B). El entrenamiento se realizo unicamente sobre el dataset sintetico flintglass/PrismMake-Hard-Corpus, generado por profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en ejecucion real con GNU Make 4.3 en espacios de trabajo visibles y ocultos. La seleccion de checkpoint fue estrictamente sobre validacion, con best_epoch=2. El fine-tuning cubre tabs obligatorios, reglas de patron, variables automaticas como $@, $< y $^, prerrequisitos order-only con |, objetivos .PHONY, comprobaciones de reconstruccion incremental y de "up to date", .ONESHELL, builds con VPATH/stamp en multiples directorios, overrides ?= y variables especificas de objetivo, asi como la higiene de la regla clean.

No se indica el numero de tokens de entrenamiento ni la composicion detallada del corpus en la informacion disponible. El diseno de verificacion por ejecucion ("execution-verified") es la innovacion tecnica principal: cada Makefile propuesto se valida de forma automatica contra el binario de GNU Make 4.3 antes de darse por bueno.

## Capacidades

- Generacion de ficheros Makefile para GNU Make 4.3, con reglas de patron, variables automaticas y prerrequisitos order-only.
- Escritura de Makefiles incrementales correctos (stamps, VPATH, reconstrucciones selectivas, .ONESHELL).
- Gestion de higiene de objetivos: .PHONY, regla clean y variables con override ?= o especificas de objetivo.
- Generacion de configuraciones utilizables en pipelines de CI/CD y entornos Linux.
- Modo conversacional (etiqueta conversational en el Hub).
- Soporte de puntos finales compatibles (endpoints_compatible).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Tool calling/función calling: no documentado; el modelo se centra en la tarea de Makefiles.
- Razonamiento de multiples pasos y agentes: no documentado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de Makefiles en proyectos C/C++: el modelo puede producir un Makefile completo a partir de la descripcion del arbol de fuentes, con reglas de patron y variables automaticas, evitando errores tipicos como el uso de espacios en lugar de tabs.
- Integracion en pipelines de CI/CD: sirve para autogenerar o reparar Makefiles en repositorios Linux; su verificacion por ejecucion incrementa la probabilidad de que el fichero generado funcione a la primera en el entorno de build.
- Migracion y modernizacion de builds heredados: reescribir Makefiles antiguos aplicando .ONESHELL, order-only prerequisites y objetivo clean consistente.
- Automatizacion de tareas de mantenimiento: creacion de Makefiles para tareas repetitivas (stamp files, VPATH en multiples directorios, regeneracion incremental).
- Asistente de desarrollo en IDE o CLI: integrado via llama.cpp u Ollama, responde peticiones del desarrollador para corregir reglas de Makefile con pocos tokens de salida (media de 301,2 tokens frente a 343,6 del base).
- Evaluacion de soluciones de build en investigacion: como punto de partida para estudios de generacion de codigo verificada en ejecucion sobre herramientas de build reales.
- Entornos sin acceso a red: los benchmarks se basan en espacios de trabajo locales sin descargas remotas, por lo que el modelo puede usarse en builds aislados.

## Benchmarks y rendimiento

Resultados declarados por el autor en hard_test (n=500, mismos espacios de trabajo para base y ajustado):

| Modelo | All-Make Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismMake-27B (27B Dense) | 87,20 % | 99,6 % | 89,0 % | 87,2 % | 301,2 |
| DeepSeek-V3.2 (deepseek/deepseek-v3.2) | 86,00 % | 99,2 % | 90,0 % | 86,0 % | 397,0 |
| Base identico (Qwen/Qwen3.8-27B) | 85,20 % | 98,8 % | 88,2 % | 85,2 % | 343,6 |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 81,40 % | 98,8 % | 84,6 % | 81,4 % | 367,6 |
| Gemma-4-31B-IT (google/gemma-4-31b-it) | 81,00 % | 100,0 % | 84,4 % | 81,0 % | 386,1 |
| GPT-OSS-120B (openai/gpt-oss-120b) | 81,00 % | 99,2 % | 84,8 % | 81,0 % | 673,0 |
| Qwen3.6-35B-A3B (qwen/qwen3.6-35b-a3b) | 79,40 % | 98,8 % | 83,2 % | 79,4 % | 485,1 |

No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores son evaluaciones especificas de la tarea Makefile realizadas por el autor y estan en el propio modelo como fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 15,59 GB; el pico de VRAM suele situarse entre 17 y 20 GB incluyendo KV cache para 8K de contexto.
- GPU recomendadas: A100 40/80 GB, H100, RTX A6000 (48 GB) o dos RTX 4090 en paralelo si se requiere contexto amplio; una RTX 4090 de 24 GB en solitario puede ejecutar Q4_K_M con contexto reducido.
- Consumer GPU: cabe en RTX 4090 (24 GB) y en GPUs con 24 GB o mas; no cabe en tarjetas de 16 GB sin reducir contexto o cuantizacion adicional.
- Opciones de despliegue: llama.cpp (llama-server), Ollama (ollama run hf.co/flintglass/PrismMake-27B-GGUF:Q4_K_M), vLLM y TGI solo si se reconstruye en safetensors, ya que los pesos publicados en este repositorio estan en GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | License | Disponibilidad | Pass@1 Make |
|---|---:|---|---|---:|
| flintglass/PrismMake-27B-GGUF | 27B denso (GGUF Q4_K_M) | Apache-2.0 | GGUF en este repo, adaptador PEFT en flintglass/PrismMake-27B | 87,20 % |
| Qwen/Qwen3.8-27B (base) | 27B denso | Apache-2.0 | Hugging Face | 85,20 % |
| Qwen3.8-27B (qwen/qwen3.8-27b) | 27B denso | Apache-2.0 (inferido del base) | Hugging Face | 81,40 % |
| Gemma-4-31B-IT | 31B denso | no disponible | Hugging Face | 81,00 % |
| GPT-OSS-120B | 120B (MoE segun nombre) | Apache-2.0 (segun nombre) | Hugging Face | 81,00 % |

La comparativa se centra en la tarea de generacion de Makefiles segun la evaluacion del autor; no hay otros modelos especializados en Makefiles comparados en la information proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a Makefiles de GNU Make 4.3; puede degradar el rendimiento en tareas generales respecto al base Qwen/Qwen3.8-27B.
- Riesgo de alucinacion en Makefiles complejos: aunque el 89 % de los casos visibles pasan, un 11-13 % falla en la evaluacion, por lo que conviene ejecutar la generacion en un entorno de build aislado antes de fusionar.
- Contexto y idiomas: no disponibles en la informacion proporcionada; el ejemplo de uso define 8192 tokens de contexto.
- Evaluacion autoinformada: las metricas provienen del propio autor (hard_test, n=500) y no han sido reproducidas de forma independiente.
- Licencia: Apache-2.0 permite uso comercial con atribucion y sin copyleft; el modelo base Qwen/Qwen3.8-27B es Apache-2.0, compatible.
- Distribucion sintetica: el corpus se genera con profesores Apache-2.0; las salidas pueden heredar sesgos de esos modelos, aunque el dominio (Makefile) limita ese efecto.
- Sin descargas ni likes: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia publica de uso en produccion.
- La cuantizacion Q4_K_M introduce perdidas numericamente menores pero pueden afectar a la tasa de exito; la version LoRA PEFT completa esta disponible en el enlace del adaptador.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismMake-27B-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/flintglass/PrismMake-27B
- Dataset: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Profesor Gemma-4-26B-A4B-IT: https://huggingface.co/google/gemma-4-26b-a4b-it
- Profesor GPT-OSS-120B: https://huggingface.co/openai/gpt-oss-120b
- Articulo de GNU Make 4.3 (documentacion): no disponible en la informacion proporcionada
- Repositorio de llama.cpp: no disponible en la informacion proporcionada
- Repositorio de Ollama: no disponible en la informacion proporcionada
