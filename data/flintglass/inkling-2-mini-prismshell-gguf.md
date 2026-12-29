# flintglass/Inkling-2-Mini-PrismShell-GGUF

## Resumen

Inkling-2-Mini-PrismShell-GGUF es la version cuantizada en formato GGUF del ajuste fino flintglass/Inkling-2-Mini-PrismShell, un especialista en scripts Bash para entornos Linux, DevOps y SRE derivado del modelo base thinkingmachines/Inkling-2-Mini. El ajuste se ha realizado sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 de test retenido) y cada script generado se valida con shellcheck v0.10.0, bash -n y ejecucion en sandbox con bash -euo pipefail. El paquete que nos ocupa contiene una unica cuantizacion Q4_K_M de 16,28 GB.

El modelo base es un MoE de 26.070.385.152 parametros totales con 3.000 millones activos (26B-A3B), lo que permite ejecutar inferencia con un coste computacional por token cercano al de un modelo denso de 3B mientras se conserva la capacidad de un modelo de 26B. Sobre el test retenido de 500 tareas, el ajuste eleva el Pass@1 combinado (shellcheck sin avisos + pruebas visibles + pruebas ocultas) del 0,40 % del base al 57,20 %, y la tasa de scripts sin avisos de shellcheck del 3,0 % al 87,6 %, reduciendo ademas la longitud media de salida de 1.399,8 a 730,7 tokens.

La relevancia practica reside en que cubre una tarea muy concreta y de alto riesgo operativo (generacion y revision de scripts de shell robustos frente a nombres con espacios, guiones iniciales, globs, ausencia de salto de linea final y limpieza con trap) con licencia Apache-2.0 en todas las capas: base, corpus sintetico y adaptador. La cuantizacion GGUF lo hace consumible directamente con llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de thinkingmachines/Inkling-2-Mini; el tipo exacto de transformador no se detalla en la informacion disponible |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | 3B (designacion 26B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada en este repo, 16,28 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama); el adaptador fuente es un PEFT LoRA en el repo flintglass/Inkling-2-Mini-PrismShell |
| Tamano del repositorio | 86,9 GB |
| Volumen de entrenamiento | 3.200 train / 300 val / 500 hard_test |
| Estado de publicacion | Creado 2026-12-14, actualizado 2026-12-29; 907 descargas |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es una arquitectura MoE con 26B parametros totales y 3B activos. No se dispone en la informacion proporcionada de detalles sobre numero de capas, numero de expertos por capa, dimension oculta, ventana de contexto nativa ni composicion del dataset original de preentrenamiento. Tampoco se indica si el base paso por RLHF o DPO.

El ajuste fino se llevo a cabo como un adaptador PEFT LoRA (flintglass/Inkling-2-Mini-PrismShell, Wave 53) sobre el corpus sintetico flintglass/PrismShell-Hard-Corpus, compuesto por tareas de Bash puro y utilidades coreutils, generadas con profesores Apache-2.0 y verificadas en vivo con shellcheck v0.10.0 en modo -S warning -s bash, comprobacion sintactica bash -n y ejecucion en sandbox con bash -euo pipefail. Las pruebas cubren espacios, comillas, globs, ficheros cuyo nombre empieza por guion, ausencia de salto de linea final, codigos de salida y limpieza con trap. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=1). La distribucion evaluada es autocontenida: orquestacion SSH multimáquina y herramientas interactivas de TTY quedan fuera del dominio cubierto por el entrenamiento.

La innovacion principal no es arquitectonica sino de metodologia de datos: verificacion automatica del resultado de cada muestra contra un linter de shell y contra pruebas unitarias ocultas, lo que produce una senal de calidad muy por encima de la habitual en generacion de codigo sintetico y explica la ganancia de 56,80 puntos de Pass@1 respecto al base.

## Capacidades

- Generacion de scripts Bash conformes con shellcheck sin avisos y validos con bash -n.
- Manejo robusto de casos limite de ficheros: espacios, comillas, globs, nombres que empiezan por guion, ficheros sin salto de linea final.
- Gestion de codigos de salida y limpieza de recursos mediante trap en scripts con modo estricto (-euo pipefail).
- Redaccion de salidas considerablemente mas concisas que el base (730,7 frente a 1.399,8 tokens de media), lo que reduce el coste por generacion.
- Capacidad conversacional (tag conversational en el Hub).
- Endpoints compatibles con la infraestructura de Hugging Face (tag endpoints_compatible).
- Soporte multilingue: limitado a ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni razonamiento multi-paso en el material disponible; el model card no menciona modos de pensamiento ni etiquetas think.

## Casos de uso

- Revision y correccion de scripts en pipelines de CI/CD: el modelo produce y corrige scripts que pasan shellcheck sin avisos el 87,6 % de las veces, por lo que puede insertarse como paso de generacion en un job que luego valide con shellcheck y bash -n antes de fusionar.
- Automatizacion de tareas de SRE: generacion de scripts de normalizacion de nombres de fichero, rotacion de logs, backups incrementales o limpieza de temporales con trap, tareas en las que la robustez ante nombres con espacios y guion inicial es un requisito real.
- Migracion de runbooks a scripts ejecutables: conversion de procedimientos operativos redactados en texto a scripts de Bash con modo estricto y manejo correcto de exit codes.
- Agente local de asistencia en terminal: despliegue con Ollama en una estacion de trabajo de administracion para consultas puntuales sobre sintaxis y buenas practicas de Bash sin depender de un servicio externo.
- Generacion de utilidades ad hoc para contenedores: scripts breves de comprobacion y post-procesado que se ejecutan dentro de imagenes sin necesidad de interpretes adicionales.
- Docencia y formacion en scripting de shell: el corpus y el modelo sirven para generar ejemplos verificados de manejo de casos limite, al ser Apache-2.0 y estar el corpus publicado.
- Preprocesado de datos en lotes: scripts de renombrado y saneado de ficheros combinando Bash y coreutils, con salida validada antes de su ejecucion en produccion.

## Benchmarks y rendimiento

Resultados publicados en el model card sobre el test retenido hard_test (n=500), con evaluacion identica para base y modelo ajustado. All-Shell Pass@1 combina shellcheck sin avisos, pruebas visibles y pruebas ocultas.

| Modelo | All-Shell Pass@1 | ShellCheck sin avisos | Visible Pass | Hidden Pass | Tokens medios |
|---|---:|---:|---:|---:|---:|
| flintglass/Inkling-2-Mini-PrismShell (26B-A3B MoE) | 57,20 % | 87,6 % | 68,2 % | 57,2 % | 730,7 |
| Qwen3.6-35B-A3B | 35,20 % | 68,0 % | 42,2 % | 35,2 % | 1405,5 |
| Gemma-4-31B-IT | 34,40 % | 84,2 % | 42,4 % | 34,4 % | 945,6 |
| GPT-OSS-120B | 33,00 % | 80,0 % | 39,0 % | 33,0 % | 2115,3 |
| Qwen3.8-27B | 29,60 % | 65,4 % | 34,6 % | 29,6 % | 1404,5 |
| DeepSeek-V3.2 | 21,40 % | 64,6 % | 27,4 % | 21,4 % | 1362,9 |
| thinkingmachines/Inkling-2-Mini (base identico) | 0,40 % | 3,0 % | 0,6 % | 0,4 % | 1399,8 |

Estos resultados son autodeclarados por el autor del modelo y provienen de un banco propio (PrismShell-Hard-Corpus hard_test), no de benchmarks estandar como MMLU, HumanEval o GSM8K, para los que no hay datos disponibles en la informacion proporcionada. Las cifras de los modelos comparados proceden del mismo model card.

## Requisitos de hardware

- El archivo GGUF Q4_K_M ocupa 16,28 GB, de modo que la inferencia requiere al menos 16-17 GB de VRAM o memoria unificada para cargar los pesos completos; con overhead de contexto y buffers de llama.cpp conviene reservar del orden de 18-22 GB segun la longitud de prompt.
- Cabe en GPUs de consumo de gama alta con 24 GB de VRAM (RTX 3090, RTX 4090) apurando la ventana de contexto, y con mas holgura en tarjetas de 32 GB o superiores.
- Para despliegue en servidor son adecuadas A100 40/80 GB, H100 y L40S. Al ser un MoE con 3B activos, el coste de computo por token es bajo y el rendimiento esta dominado por el ancho de banda de memoria.
- En equipos sin GPU puede ejecutarse en CPU con llama.cpp u Ollama, aunque con la penalizacion de throughput habitual en 26B totales.
- Opciones de despliegue documentadas: llama.cpp (llama-cli con -hf) y Ollama (ollama run hf.co/...). También es compatible con endpoints segun el tag endpoints_compatible; vLLM y TGI no se mencionan en la informacion disponible y requeririan una conversion a safetensors del modelo fusionado.
- Latencia y throughput concretos: no disponibles. El model card no publica mediciones de tokens por segundo ni de latencia.
- El repositorio completo ocupa 86,9 GB, por lo que hay que descargar unicamente el fichero Q4_K_M y no clonar el repo entero.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Shell Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| flintglass/Inkling-2-Mini-PrismShell-GGUF | 26B totales, 3B activos | no disponible | 57,20 % | Apache-2.0 | GGUF en Hugging Face; adaptador PEFT publicado |
| Qwen3.6-35B-A3B | 35B (MoE, segun denominacion) | no disponible | 35,20 % | no disponible en la informacion proporcionada | requisito del autor del modelo; no verificado aqui |
| Gemma-4-31B-IT | 31B | no disponible | 34,40 % | no disponible en la informacion proporcionada | requisito del autor del modelo; no verificado aqui |
| GPT-OSS-120B | 120B | no disponible | 33,00 % | no disponible en la informacion proporcionada | requisito del autor del modelo; no verificado aqui |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales, 3B activos | no disponible | 0,40 % | Apache-2.0 (heredada segun el model card) | disponible en Hugging Face |

La comparativa se limita a la metrica del propio autor. No hay datos disponibles de MMLU, HumanEval, GSM8K ni de tareas generales para ninguno de los modelos comparados en la informacion proporcionada, por lo que no puede afirmarse que el modelo supere a estos alternativas fuera del dominio de generacion de Bash.

## Limitaciones y advertencias

- El modelo es un especialista: esta entrenado unicamente para tareas de Bash y coreutils. Su rendimiento en generacion general de texto, otros lenguajes de programacion o razonamiento abierto no esta medido y probablemente degradado respecto al base.
- Los resultados de benchmarks son autodeclarados por el autor y proceden de un banco propio con evaluacion automatizada; no hay verificacion independiente publicada.
- El 87,6 % de scripts sin avisos de shellcheck implica que aproximadamente uno de cada ocho scripts generados presenta avisos de linter; es obligatorio ejecutar shellcheck y bash -n en produccion antes de aplicar la salida.
- Dominio acotado: la evaluacion cubre Bash puro y coreutils; orquestacion SSH multimáquina y herramientas interactivas de TTY quedan explicitamente fuera de la distribucion evaluada.
- Idiomas: los metadatos indican solo ingles; prompts y comentarios en castellano no estan cubiertos.
- No se documenta la longitud de contexto del modelo base; tareas que requieran repositorios largos o historiales extensos pueden exceder la ventana, y no hay datos de comportamiento degradado.
- Riesgo de alucinacion de opciones de linea de comandos, flags poco comunes o rutas de herramientas no presentes en el sistema: es imprescindible validar la ejecucion en sandbox, como hace el propio pipeline de entrenamiento.
- Licencia Apache-2.0 en el adaptador, el corpus y el modelo base segun el model card, lo que permite uso comercial; sin embargo, el autor advierte que el corpus es sintetico y generado por profesores Apache-2.0, no con datos de terceros.
- El repositorio tiene 86,9 GB y solo una cuantizacion Q4_K_M publicada; no hay versiones Q5, Q6, Q8 ni de menor precision (por ejemplo Q3) para entornos con menos memoria, ni ficheros safetensors listos para vLLM o TGI.
- Metadatos pobres en adopcion: 0 likes y 907 descargas en el momento de la consulta, lo que se traduce en poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell-GGUF
- Adaptador PEFT LoRA fuente: https://huggingface.co/flintglass/Inkling-2-Mini-PrismShell
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Referencia del linter usado en la validacion: shellcheck v0.10.0 (https://github.com/koalaman/shellcheck)
- Repositorio de inferencia recomendado: llama.cpp (https://github.com/ggml-org/llama.cpp) y Ollama (https://ollama.com)
