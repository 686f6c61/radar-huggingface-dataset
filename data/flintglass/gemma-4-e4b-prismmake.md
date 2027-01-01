# flintglass/Gemma-4-E4B-PrismMake

## Resumen

Gemma-4-E4B-PrismMake es un adaptador LoRA de PEFT publicado por el usuario flintglass, construido sobre el modelo instructivo google/gemma-4-e4b-it. Su proposito es especializar un modelo de tamano "edge" (E4B) en la generacion y correccion de ficheros Makefile para GNU Make 4.3, abarcando reglas de patron, variables automaticas ($@, $<, $^), prerrequisitos order-only, objetivos .PHONY, reconstrucciones incrementales, .ONESHELL, VPATH y variables especificas de objetivo.

El adaptador se entrena exclusivamente con el corpus sintetico flintglass/PrismMake-Hard-Corpus, generado por profesores Apache-2.0 y verificado ejecutando cada Makefile con GNU Make 4.3 real en espacios de trabajo aislados, tanto visibles como ocultos y adversariales. Bajo esa evaluacion de ejecucion, el modelo pasa del 62,20 % de Pass@1 del base al 81,20 % en el conjunto completo (visible 83,4 % y oculto 81,2 %), con una reduccion del 40,4 % en tokens de salida (de 576,7 a 344,0 de media).

Es relevante ahora porque demuestra que un adaptador de bajo rango y 0,3 GB puede llevar a un modelo pequeno a un rendimiento en tareas de build systems comparable al de modelos mucho mayores (Qwen3.8-27B, Gemma-4-31B-IT, GPT-OSS-120B) en un dominio estrecho, con la ventaja de poder desplegarse en hardware modesto mediante el GGUF Q4_K_M independiente que el autor enlaza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only (modelo base google/gemma-4-e4b-it) |
| Parametros totales | No disponible (tamano del repositorio del adaptador: 0,3 GB; parametros del modelo base no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; existe un GGUF independiente en cuantizacion Q4_K_M (4,94 GB) publicado por el autor |
| Idiomas soportados | No disponibles (el modelo card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en el repositorio GGUF enlazado |

## Arquitectura y entrenamiento

El artefacto publicado es un adaptador LoRA entrenado con PEFT sobre google/gemma-4-e4b-it. No se documentan en la informacion disponible ni el rango, ni el alpha, ni las capas objetivo del adaptador, ni la arquitectura interna concreta del modelo base mas alla de su identificador (familia Gemma 4, variante "E4B" de tipo edge).

El entrenamiento usa exclusivamente el dataset sintetico flintglass/PrismMake-Hard-Corpus, sintetizado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado ejecutando cada Makefile generado con GNU Make 4.3 en espacios de trabajo aislados. La evaluacion combina fixtures visibles y fixtures ocultos adversariales, lo que introduce una verificacion por ejecucion (execution-verified) en lugar de una comparacion textual. La seleccion de checkpoint se hizo estrictamente sobre validacion, con best_epoch=2. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Generacion de ficheros Makefile para GNU Make 4.3 con reglas de patron y variables automaticas ($@, $<, $^).
- Manejo de prerrequisitos order-only (|), objetivos .PHONY, .ONESHELL y VPATH.
- Reconstruccion incremental y comprobaciones de up-to-date mediante archivos stamp.
- Variables con asignacion condicional (?=) y variables especificas de objetivo.
- Reglas de higiene para el objetivo clean.
- Generacion de configuraciones de construccion en proyectos Linux con estructura de multiples directorios.
- Reduccion del numero de tokens generados frente al modelo base en la misma tarea (344,0 frente a 576,7 de media).
- Capacidades generales heredadas del modelo base (razonamiento, codigo, conversacion): no disponibles en detalle en la informacion proporcionada.
- Soporte de tool calling, function calling y agentes: no disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Generacion automatica de Makefiles en proyectos C/C++ con multiples directorios: el modelo produce reglas de patron y objetivos .PHONY que GNU Make 4.3 ejecuta correctamente, validado en espacios de trabajo visibles y ocultos, lo que reduce el ciclo de prueba y error en integracion continua.
- Reparacion de Makefiles fallidos en pipelines de CI/CD: el adaptador se invoca sobre el Makefile y el log de error para proponer una version corregida, apoyandose en la verificacion por ejecucion con la que fue entrenado.
- Definicion de reglas de reconstruccion incremental en proyectos grandes: el modelo genera dependencias con archivos stamp y reglas order-only, utiles para evitar recompilaciones completas en monorepos.
- Estandarizacion de plantillas de build en equipos de plataforma: sirve como generador de plantillas de Makefile con higiene de clean y variables configurables con ?=, desplegable en un GGUF Q4_K_M en una estacion de trabajo.
- Soporte en entornos con recursos limitados: al tratarse de un adaptador sobre un modelo E4B, puede ejecutarse en GPUs de consumo o incluso en CPU mediante llama.cpp/Ollama, lo que permite integrar asistencia de build systems en portatiles de desarrollo.
- Documentacion y explicacion de Makefiles existentes: el modelo puede describir que hace cada regla (variables automaticas, prerrequisitos, .ONESHELL) y proponer simplificaciones, aprovechando que su entrenamiento cubre las construcciones mas habituales de GNU Make 4.3.
- Migracion de scripts de construccion a Make: ayuda a traducir scripts shell ad hoc a reglas declarativas con objetivos y dependencias correctas antes de llevarlas a un pipeline.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto hard_test (n=500, misma evaluacion para el base y el modelo entrenado). Las cifras proceden de la model card del propio autor.

| Modelo | All-Make Pass@1 | Higiene | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 | 86,00 % | 99,2 % | 90,0 % | 86,0 % | 397,0 |
| Qwen3.8-27B | 81,40 % | 98,8 % | 84,6 % | 81,4 % | 367,6 |
| flintglass/Gemma-4-E4B-PrismMake (E4B Edge) | 81,20 % | 99,2 % | 83,4 % | 81,2 % | 344,0 |
| Gemma-4-31B-IT | 81,00 % | 100,0 % | 84,4 % | 81,0 % | 386,1 |
| GPT-OSS-120B | 81,00 % | 99,2 % | 84,8 % | 81,0 % | 673,0 |
| Qwen3.6-35B-A3B | 79,40 % | 98,8 % | 83,2 % | 79,4 % | 485,1 |
| Identical Base (google/gemma-4-e4b-it) | 62,20 % | 99,0 % | 63,6 % | 62,2 % | 576,7 |

Mejoras declaradas frente al base identico: +19,00 puntos de Pass@1 global, +19,8 puntos en visibles y +19,0 en ocultos, con un -40,4 % de tokens medios de salida.

## Requisitos de hardware

- VRAM estimada para el adaptador: no disponible; el repositorio ocupa 0,3 GB y debe combinarse con el modelo base google/gemma-4-e4b-it.
- VRAM estimada para el GGUF Q4_K_M independiente: 4,94 GB de peso en disco; la carga en memoria depende del backend y de la longitud de contexto, no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible en la documentacion. Por tamano, un modelo E4B cuantizado a Q4_K_M se puede ejecutar en GPUs de consumo con al menos 6-8 GB de VRAM, pero el autor no publica recomendaciones concretas.
- Cabe en GPU de consumo: si, en el caso del GGUF Q4_K_M, segun el tamano del fichero; no hay datos de latencia que lo confirmen.
- Opciones de despliegue: llama.cpp y Ollama para el GGUF enlazado; integracion PEFT para cargar el adaptador junto al modelo base; otras opciones (vLLM, TGI) no disponibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Make Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismMake (este modelo) | No disponible (base E4B) | No disponible | 81,20 % | Apache-2.0 | Adaptador PEFT + GGUF Q4_K_M |
| Gemma-4-31B-IT | No disponible | No disponible | 81,00 % | No disponible | Modelo completo en HF |
| Qwen3.8-27B | No disponible | No disponible | 81,40 % | No disponible | Modelo completo en HF |
| GPT-OSS-120B | No disponible | No disponible | 81,00 % | No disponible | Modelo completo en HF |
| google/gemma-4-e4b-it (base) | No disponible | No disponible | 62,20 % | No disponible | Modelo base en HF |

El adaptador iguala en Pass@1 a modelos de 27B a 120B en esta tarea especifica de Make, con menos tokens de salida que todos ellos salvo Qwen3.8-27B, que usa 367,6 frente a 344,0. La comparacion se limita a la tarea de generacion de Makefiles evaluada por el autor; no se dispone de comparativas en tareas generales.

## Limitaciones y advertencias

- Dominio estrecho: el adaptador esta especializado en Makefiles para GNU Make 4.3; en otras tareas heredara el comportamiento del base, sin evidencia publicada de mejora ni de degradacion.
- Evaluacion autocontenida: los benchmarks se realizan en espacios de trabajo locales de GNU Make sin descargas de red ni registros remotos, por lo que los resultados pueden no trasladarse a proyectos que requieran descargar dependencias o usar herramientas remotas.
- Datos sinteticos: el corpus es integramente sintetico, generado por profesores; puede no cubrir convenciones de proyectos reales ni Makefiles con extensiones GNU no contempladas.
- Evaluacion declarada por el autor, con 0 descargas y 0 likes en Hugging Face en el momento de crear esta ficha; no se dispone de replicaciones independientes.
- Riesgo de alucinacion: el modelo puede producir reglas sintacticamente validas en GNU Make pero semanticamente incorrectas para un proyecto concreto; la verificacion por ejecucion debe repetirse en el entorno destino.
- Idiomas: no declarados; la model card esta en ingles y no se documenta cobertura multilingue.
- Contexto: no disponible; no puede asumirse una ventana larga para Makefiles de gran tamano sin comprobacion.
- Licencia Apache-2.0 declarada, permitida para uso comercial; verificar no obstante las condiciones y avisos del modelo base google/gemma-4-e4b-it, cuya licencia no se detalla en la informacion proporcionada.
- Ausencia de secciones sobre sesgos y seguridad en la model card; no hay datos sobre alineacion ni sobre el comportamiento ante prompts maliciosos.

## Enlaces

- Hugging Face (adaptador): https://huggingface.co/flintglass/Gemma-4-E4B-PrismMake
- GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-E4B-PrismMake-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Referencias a profesores citados: https://huggingface.co/google/gemma-4-26b-a4b-it y https://huggingface.co/openai/gpt-oss-120b
