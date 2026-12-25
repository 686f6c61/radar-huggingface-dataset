# flintglass/Gemma-4-E4B-PrismShell-GGUF

## Resumen
Gemma-4-E4B-PrismShell-GGUF es la version cuantizada en Q4_K_M del ajuste fino PrismShell (Wave 53) de flintglass, especializado en generacion de scripts Bash duros para entornos Linux, DevOps y SRE. Deriva de google/gemma-4-e4b-it, un modelo de 4.5B parametros efectivos y 7.463 millones de parametros totales declarados en los metadatos del Hub, y se distribuye como un unico fichero GGUF de 4.94 GB listo para llama.cpp y Ollama.

El problema que aborda es la generacion de scripts de shell que pasen estaticamente shellcheck sin avisos y se ejecuten de forma segura bajo bash -euo pipefail con casos adversarios (espacios, comillas, globs, ficheros con guion inicial, ausencia de newline final, codigos de salida y limpieza con trap). El ajuste se realizo sobre flintglass/PrismShell-Hard-Corpus, verificado en caliente con shellcheck v0.10.0.

Es relevante porque un modelo de 4.5B efectivos pasa de 11.60% a 44.40% en Pass@1 en el hard_test del corpus, superando en esa tarea concreta a modelos mucho mayores como Gemma-4-31B-IT (34.40%) o GPT-OSS-120B (33.00%), con una reduccion del 53.6% en tokens de salida medios.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (deriva de google/gemma-4-e4b-it; el repo solo publica GGUF cuantizado) |
| Parametros totales | 7.463.013.674 (metadatos Hub); 4.5B efectivos segun la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (4.94 GB) |
| Idiomas soportados | en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna del modelo base en la informacion disponible; los metadatos del Hub indican 7.463.013.674 parametros y la model card habla de 4.5B efectivos, terminologia compatible con un modelo de mezcla de expertos o con parametros no activos en cada paso, pero el dato de parametros activos no se declara. El modelo entregado es un destilado cuantizado a Q4_K_M de la adaptacion LoRA PEFT flintglass/Gemma-4-E4B-PrismShell.

El ajuste se realizo exclusivamente sobre flintglass/PrismShell-Hard-Corpus (3.200 ejemplos de entrenamiento, 300 de validacion y 500 en hard_test), sintetizado con profesores Apache-2.0 y verificado en vivo con shellcheck v0.10.0 -S warning -s bash, bash -n y ejecucion sandbox con bash -euo pipefail. La seleccion de checkpoint fue estricta sobre validacion (best_epoch=2). No se mencionan RLHF ni DPO.

## Capacidades
- Generacion de scripts Bash conformes a shellcheck sin avisos.
- Manejo robusto de casos adversarios: espacios, comillas, globs, nombres con guion inicial, ausencia de newline final, propagacion de codigos de salida y limpieza con trap.
- Ejecucion segura bajo bash -euo pipefail.
- Razonamiento aplicado a tareas de shell y utilidades CLI de coreutils.
- Conversacion multi-turno (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible) y despliegue local via llama.cpp y Ollama.
- No se declaran capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso
- Generacion de scripts de aprovisionamiento: el modelo produce scripts Bash conformes a shellcheck y con cleanup por trap, lo que reduce revisiones manuales en repos de infraestructura.
- Revision y correccion de scripts existentes: dada una tecnica con avisos de shellcheck, el modelo reescribe siguiendo las mismas reglas del corpus (comillas, globs, exit codes).
- Automatizacion de tareas de SRE en contenedores: scripts idempotentes con -euo pipefail y codigos de salida coherentes para pipelines de CI.
- Procesado seguro de nombres de fichero: normalizacion de ficheros con espacios y guiones iniciales, caso explicitamente cubierto en el corpus.
- Integracion en asistentes de terminal via Ollama: el modelo se sirve localmente con ollama run hf.co/flintglass/Gemma-4-E4B-PrismShell-GGUF:Q4_K_M para autocompletar o explicar comandos de shell.
- Generacion de utilidades CLI sobre coreutils: tareas acotadas de parseo, copia y renombrado en scripts de un solo uso con validacion estatica.

## Benchmarks y rendimiento
Resultados declarados sobre hard_test (n=500), comparativa identica base frente a modelos ajustados:

| Modelo | All-Shell Pass@1 | ShellCheck Zero-Warn | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/Gemma-4-E4B-PrismShell (4.5B efectivos) | 44.40% | 84.0% | 54.4% | 44.4% | 656.6 |
| Qwen3.6-35B-A3B | 35.20% | 68.0% | 42.2% | 35.2% | 1405.5 |
| Gemma-4-31B-IT | 34.40% | 84.2% | 42.4% | 34.4% | 945.6 |
| GPT-OSS-120B | 33.00% | 80.0% | 39.0% | 33.0% | 2115.3 |
| Qwen3.8-27B | 29.60% | 65.4% | 34.6% | 29.6% | 1404.5 |
| DeepSeek-V3.2 | 21.40% | 64.6% | 27.4% | 21.4% | 1362.9 |
| Base identica (google/gemma-4-e4b-it) | 11.60% | 35.8% | 15.2% | 11.6% | 1415.1 |

La mejora del ajuste frente a la base es de +32.80 puntos en Pass@1 y de 35.8% a 84.0% en tasa de cero avisos de shellcheck. La reduccion de tokens medios de salida pasa de 1415.1 a 656.6 (-53.6%). El propio autor advierte de que el test es sintetico y autocentrado en Bash puro con coreutils; la orquestacion SSH multi-host y herramientas con TTY interactiva quedan fuera de la distribucion evaluada. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- El unico fichero publicado (Q4_K_M) ocupa 4.94 GB, por lo que la inferencia cabe en una GPU de consumo de 8 GB de VRAM en adelante.
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB para mayor margen de contexto; A100 o H100 no son necesarias para este tamano.
- Despliegue: llama.cpp (llama-cli) y Ollama; tambien deberia ser compatible con servidores GGUF como llama.cpp server o vLLM con soporte GGUF, aunque este ultimo no se menciona en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Pass@1 (hard_test) | Zero-Warn shellcheck | Licencia | Formato | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| Gemma-4-E4B-PrismShell-GGUF | 4.5B efectivos | 44.40% | 84.0% | Apache-2.0 | GGUF | HF (852 descargas) |
| Gemma-4-31B-IT | no disponible | 34.40% | 84.2% | no disponible | no disponible | Google/HF |
| Qwen3.6-35B-A3B | no disponible | 35.20% | 68.0% | no disponible | no disponible | Qwen/HF |
| GPT-OSS-120B | no disponible | 33.00% | 80.0% | no disponible | no disponible | OpenAI/HF |

La ventaja diferencial es el tamano: iguala o supera a modelos de 27B a 120B en la tarea de Bash del corpus con una ventaja de 5 a 25 veces menos parametros y menos tokens de salida. En contrapartida, es un especialista de dominio acotado cuyos benchmarks comparativos solo cubren esta distribucion sintetica, no tareas generales. La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Limitaciones y advertencias
- Especializacion estrecha: el ajuste se ha hecho solo sobre tareas de Bash puro y coreutils; en orquestacion SSH multi-host o con herramientas TTY interactiva el rendimiento puede degradarse.
- Benchmark sintetico: el corpus lo genero el propio autor con profesores sinteticos, por lo que las cifras de hard_test no equivalen a evaluaciones independientes.
- Idioma: solo ingles; la respuesta en castellano no esta garantizada.
- Riesgo de alucinacion: como modelo de generacion, puede inventar flags, rutas o comandos; los scripts deben ejecutarse en sandbox antes de produccion.
- Contexto: la longitud de contexto no se publica; con Q4_K_M en 4.94 GB conviene validar el limite real via llama.cpp antes de usarlo en tareas de contexto largo.
- Sesgos de dominio: puede sobreoptimizar para las reglas de shellcheck v0.10.0 con -s bash, ignorando ratchets de POSIX sh o de shells distintos.
- Licencia: Apache-2.0, uso comercial permitido; conviene verificar las condiciones de redistribucion del corpus y del modelo base google/gemma-4-e4b-it en cada despliegue.

## Enlaces
- Modelo GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell-GGUF
- Adaptador LoRA PEFT origen: https://huggingface.co/flintglass/Gemma-4-E4B-PrismShell
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismShell-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it
