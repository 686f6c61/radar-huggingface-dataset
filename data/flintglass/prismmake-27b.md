# flintglass/PrismMake-27B

## Resumen

PrismMake-27B es un adaptador LoRA (PEFT) desarrollado por flintglass sobre el modelo base Qwen/Qwen3.8-27B, especializado en la generacion de ficheros GNU Make 4.3 correctos y verificables en ejecucion. El adaptador se ha entrenado exclusivamente sobre el corpus sintetico flintglass/PrismMake-Hard-Corpus, con validacion en vivo mediante GNU Make 4.3 en espacios de trabajo aislados.

El modelo aborda un nicho concreto de DevOps e ingenieria de build: producir Makefiles que funcionen de verdad (reglas de patron, variables automaticas `$@`/`$<`/`$^`, prerrequisitos order-only, objetivos `.PHONY`, reconstrucciones incrementales, VPATH multiproyecto y variables especificas de objetivo), reduciendo a la vez la longitud de la salida generada. Su relevancia radica en que la verificacion se realiza con Make real, no solo con similitud textual.

Segun la model card, el adaptador mejora la tasa Pass@1 sobre el modelo base en `+2,00 puntos` (de `85,20%` a `87,20%` en `n=500`) y reduce la media de tokens de salida un `12,3%` (`343,6` a `301,2`), con seleccion de checkpoint basada solo en validacion (`best_epoch=2`). El repositorio de pesos ocupa 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen/Qwen3.8-27B |
| Parametros totales | 27B (modelo base); adaptador LoRA: no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (version standalone de 15,59 GB en repositorio separado); otros: no disponible |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF en repositorio PrismMake-27B-GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de tipo PEFT montado sobre Qwen/Qwen3.8-27B, un transformer denso de 27.000 millones de parametros. No se documenta en la informacion disponible la configuracion del adaptador (rango LoRA, modulos objetivo, hiperparametros ni numero de tokens de entrenamiento).

El entrenamiento usa el dataset sintetico flintglass/PrismMake-Hard-Corpus, generado con profesores Apache-2.0 (google/gemma-4-26b-a4b-it y openai/gpt-oss-120b) y verificado en vivo con GNU Make 4.3 sobre pares de espacios de trabajo visibles y ocultos adversariales. La evaluacion cubre reglas de patron, variables automaticas, prerrequisitos order-only, `.PHONY`, comprobaciones de up-to-date, `.ONESHELL`, builds con VPATH/stamp en multiples directorios, sobrescritura de variables `?=`/variables por objetivo y limpieza con `clean`. La seleccion del checkpoint se realizo estrictamente sobre la particion de validacion (`best_epoch=2`). No se mencionan RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de ficheros GNU Make 4.3 completos y ejecutables en un espacio de trabajo local.
- Reglas de patron, variables automaticas (`$@`, `$<`, `$^`), prerrequisitos order-only (`|`) y objetivos `.PHONY`.
- Reconstrucciones incrementales y comprobaciones de up-to-date, incluidos ficheros stamp.
- Builds multiproyecto con VPATH y directorios multiples; `.ONESHELL`.
- Variables especificas de objetivo y sobreescritura (`?=`).
- Higiene de targets `clean`.
- Reduccion del volumen de salida: media de `301,2` tokens frente a `343,6` del modelo base.
- Tool calling, agentes y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues, vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Generacion de Makefiles en repositorios C/C++ con jerarquias de directorios multiples: el modelo produce reglas de patron y VPATH correctas; la verificacion en ejecucion con GNU Make reduce el riesgo de errores silenciosos en build.
- Inspeccion y correccion de Makefiles legacy: se le puede pedir que refactorice reglas sin variables automaticas ni prerrequisitos order-only y que anada `.PHONY` a los objetivos que no generan fichero.
- Pipelines de CI/CD: automatizar la creacion de targets `all`, `test` y `clean` coherentes con la estructura del proyecto, generando salida mas corta (`301,2` tokens de media) que el modelo base, lo que abarata el coste por invocacion.
- Sistemas de build incremental en proyectos con artifacts: la verificacion de ficheros stamp y comprobaciones de up-to-date es especialmente util para evitar recompilaciones innecesarias.
- Tooling de IDE o linter que sugiere Makefiles a partir de un arbol de fuentes: el adaptador se ajusta a un nicho especifico y puede desplegarse cuantizado en Q4_K_M (15,59 GB) en un servidor modesto.
- Educacion y revision de codigo de build: generar Makefiles de referencia para ejercicios o comparar propuestas contra una ejecucion real de GNU Make 4.3.
- Migracion de scripts ad-hoc (shell) a Makefile con variables de objetivo y reglas reutilizables.

## Benchmarks y rendimiento

La model card aporta los resultados de `hard_test` con `n=500` y comparativa entre modelos (misma evaluacion, espacios visibles + ocultos):

| Modelo | All-Make Pass@1 | Hygiene | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismMake-27B (27B denso) | 87,20% | 99,6% | 89,0% | 87,2% | 301,2 |
| DeepSeek-V3.2 | 86,00% | 99,2% | 90,0% | 86,0% | 397,0 |
| Qwen/Qwen3.8-27B (base identico) | 85,20% | 98,8% | 88,2% | 85,2% | 343,6 |
| Qwen3.8-27B | 81,40% | 98,8% | 84,6% | 81,4% | 367,6 |
| Gemma-4-31B-IT | 81,00% | 100,0% | 84,4% | 81,0% | 386,1 |
| GPT-OSS-120B | 81,00% | 99,2% | 84,8% | 81,0% | 673,0 |
| Qwen3.6-35B-A3B | 79,40% | 98,8% | 83,2% | 79,4% | 485,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos anteriores corresponden a la propia evaluacion del autor sobre tareas de Make y no son directamente comparables con benchmarks generales.

## Requisitos de hardware

- Inferencia del adaptador: requiere cargar el modelo base Qwen/Qwen3.8-27B (27B parametros) mas los pesos LoRA del adaptador (repositorio de 0,7 GB).
- VRAM estimada: no disponible en la informacion proporcionada. Como referencia general para un transformer denso de 27B, se espera un consumo alto (no se ofrecen valores concretos).
- Version cuantizada: el repositorio complementario flintglass/PrismMake-27B-GGUF ofrece un fichero `Q4_K_M` de 15,59 GB, que reduce sustancialmente el requisito de memoria frente a pesos completos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano del modelo base, el adaptador no esta pensado para GPUs consumer de gama baja.
- Opciones de despliegue: llama.cpp y Ollama (via el GGUF Q4_K_M), inferencia PEFT con el stack de transformers, y vLLM/TGI si se fusionan los adaptadores con la base (no documentado en la model card).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa mas directa es con el modelo base y con los modelos evaluados en la misma tabla de `hard_test`:

| Modelo | Parametros | Contexto | All-Make Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismMake-27B | 27B denso (+ LoRA) | no disponible | 87,20% | Apache-2.0 | Hugging Face (PEFT + GGUF) |
| Qwen/Qwen3.8-27B (base) | 27B denso | no disponible | 85,20% | no disponible en esta ficha | Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 86,00% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 81,00% | no disponible | no disponible |
| GPT-OSS-120B | 120B | no disponible | 81,00% | no disponible | no disponible |

Los modelos comparados en la tabla se incluyen tal como aparecen en la model card del autor; no se dispone de detalles de contexto ni licencia de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en Makefiles y sistemas GNU Make 4.3; fuera de ese dominio su utilidad frente al modelo base no esta documentada.
- Los benchmarks son de autoevaluacion del autor sobre un corpus sintetico propio (`hard_test`, `n=500`) y no han sido verificados de forma independiente.
- El corpus de entrenamiento es sintetico y generado por profesores; puede arrastrar sesgos y estilos propios de esos modelos y no cubrir casos reales de repositorios complejos.
- No se documentan los idiomas soportados, la longitud de contexto ni el comportamiento ante conversaciones multilingues.
- Riesgo de alucinacion en Makefiles fuera del patron verificado (tabs, reglas, variables): la verificacion en ejecucion con Make 4.3 es la unica garantia, por lo que se recomienda ejecutar siempre el resultado antes de usarlo en produccion.
- La licencia es Apache-2.0 segun la model card, pero el modelo base Qwen/Qwen3.8-27B tiene condiciones propias que el usuario debe revisar antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion comunitaria.
- El campo `pipeline` no esta disponible en Hugging Face, por lo que no hay inferencia directa de referencia documentada.

## Enlaces

- Modelo (adaptador PEFT): https://huggingface.co/flintglass/PrismMake-27B
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/PrismMake-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
