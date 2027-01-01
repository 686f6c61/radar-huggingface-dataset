# flintglass/PrismMake-9B-GGUF

## Resumen

PrismMake-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) de `flintglass/PrismMake-9B`, un ajuste fino tipo LoRA de Qwen/Qwen3.5-9B especializado en la generacion y depuracion de ficheros `Makefile` de GNU Make 4.3. Lo desarrolla el usuario flintglass y lo publica bajo licencia Apache-2.0, con un total de 8.953.803.264 parametros en los pesos completos y un repositorio de 5,7 GB.

El modelo resuelve un problema muy acotado del ecosistema de build en Linux: producir `Makefile` correctos y verificables en lugar de plantillas genericas. Para ello se entrena sobre `flintglass/PrismMake-Hard-Corpus` y cada `Makefile` generado se ejecuta en vivo con GNU Make 4.3 en espacios de trabajo aislados, tanto visibles como ocultos y adversariales. Es relevante porque, segun la model card, sube el Pass@1 global en la tarea de 64,00% (modelo base) a 83,00%, con un 25,6% menos de tokens de salida.

La distribucion GGUF esta pensada para despliegue local con llama.cpp y Ollama, e incluye la etiqueta `endpoints_compatible` para su uso detras de APIs compatibles. No se publican datos de contexto en la informacion disponible, aunque el ejemplo de arranque emplea `-c 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B, ajuste fino LoRA); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (pesos completos, metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de quickstart usa `-c 8192` |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`PrismMake-9B-Q4_K_M.gguf`, 5,29 GB); adaptador PEFT LoRA en el repo base `flintglass/PrismMake-9B` |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta mediante un adaptador PEFT LoRA (el repositorio base es `flintglass/PrismMake-9B`). La distribucion publicada aqui es unicamente la version cuantizada a Q4_K_M en GGUF, de 5,29 GB, preparada para llama.cpp y Ollama. La model card no detalla la arquitectura interna del transformer base ni el numero de tokens de entrenamiento.

El entrenamiento se realizo exclusivamente sobre `flintglass/PrismMake-Hard-Corpus`, un corpus sintetico generado con profesores Apache-2.0 (`google/gemma-4-26b-a4b-it` y `openai/gpt-oss-120b`) y verificado en vivo con GNU Make 4.3 sobre espacios de trabajo visibles y ocultos. La verificacion cubre reglas de patron, variables automaticas (`$@`, `$<`, `$^`), prerrequisitos de solo orden (`|`), objetivos `.PHONY`, reconstrucciones incrementales y comprobaciones de "up-to-date", `.ONESHELL`, builds multidirectorio con VPATH y ficheros stamp, sobrescritura de variables con `?=`, variables especificas de objetivo y limpieza con `clean`. La seleccion del checkpoint fue estricta sobre validacion (`best_epoch=2`). No se menciona RLHF ni DPO.

## Capacidades

- Generacion de ficheros `Makefile` completos y ejecutables con GNU Make 4.3, con sangrado por tabulador correcto.
- Uso de reglas de patron, variables automaticas (`$@`, `$<`, `$^`), prerrequisitos de solo orden (`|`) y objetivos `.PHONY`.
- Soporte de comprobaciones de reconstruccion incremental y "up-to-date", incluidos ficheros stamp.
- Construccion multidirectorio con VPATH y reglas de higiene (`clean`).
- Manejo de `.ONESHELL`, variables con `?=` y variables especificas de objetivo.
- Generacion de salidas mas concisas: 319,2 tokens de media frente a 429,1 del modelo base en la evaluacion publicada.
- Conversacional y compatible con endpoints de API segun las etiquetas del repositorio.
- Soporte de tool calling, agentes, razonamiento general o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de `Makefile` para proyectos C/C++ en Linux: el modelo produce reglas de compilacion, enlazado y `clean` verificadas contra GNU Make 4.3, lo que reduce iteraciones de depuracion manual en el fichero de build.
- Migracion de scripts de build ad hoc a `Makefile` mantenibles: a partir de la descripcion de un flujo de compilacion se pueden obtener reglas de patron y variables especificas de objetivo que aprovechan la reconstruccion incremental.
- Integracion en pipelines de CI/CD: al ser un GGUF ejecutable con llama.cpp u Ollama y estar etiquetado como `endpoints_compatible`, puede desplegarse como servicio interno que valide o genere `Makefile` en cada pull request.
- Revision automatizada de `Makefile` existentes: el modelo conoce patrones de error frecuentes (tabuladores, prerrequisitos de solo orden, objetivos `.PHONY`) y puede señalar correcciones concretas.
- Asistente local de desarrollo sin salida a la nube: el fichero Q4_K_M de 5,29 GB cabe en GPUs de consumo y permite ejecutar el asistente en la estacion de trabajo del desarrollador.
- Soporte a equipos de plataforma y DevOps: generacion de `Makefile` para builds multidirectorio con VPATH, ficheros stamp y reglas de empaquetado, un escenario cubierto explicitamente por el corpus de entrenamiento.
- Entrenamiento y evaluacion reproducible: el adaptador LoRA y el corpus publicados permiten reproducir el ajuste o extenderlo a otras herramientas de build.

## Benchmarks y rendimiento

Resultados declarados por el autor en `hard_test` con `n=500`, comparando el modelo base con el ajustado sobre espacios de trabajo visibles y ocultos:

| Modelo | All-Make Pass@1 | Higiene | Pass visible | Pass oculto | Tokens medios |
|---|---:|---:|---:|---:|---:|
| DeepSeek-V3.2 (`deepseek/deepseek-v3.2`) | 86,00% | 99,2% | 90,0% | 86,0% | 397,0 |
| `flintglass/PrismMake-9B` (9B Edge) | 83,00% | 99,0% | 85,4% | 83,0% | 319,2 |
| Qwen3.8-27B (`qwen/qwen3.8-27b`) | 81,40% | 98,8% | 84,6% | 81,4% | 367,6 |
| Gemma-4-31B-IT (`google/gemma-4-31b-it`) | 81,00% | 100,0% | 84,4% | 81,0% | 386,1 |
| GPT-OSS-120B (`openai/gpt-oss-120b`) | 81,00% | 99,2% | 84,8% | 81,0% | 673,0 |
| Qwen3.6-35B-A3B (`qwen/qwen3.6-35b-a3b`) | 79,40% | 98,8% | 83,2% | 79,4% | 485,1 |
| Base identico (`Qwen/Qwen3.5-9B`) | 64,00% | 99,2% | 67,2% | 64,0% | 429,1 |

La mejora declarada frente al base es de +19,00 puntos en Pass@1 global y una reduccion del 25,6% en tokens de salida. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF Q4_K_M ocupa 5,29 GB, por lo que se necesitan aproximadamente 6-7 GB de VRAM o memoria unificada para inferencia con contexto moderado.
- GPU de datacenter: A100, H100 u otras con 16 GB o mas ejecutan el modelo con holgura y contexto amplio.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y GPUs de 8 GB como RTX 3070/4060 con contexto reducido; tambien es viable en Apple Silicon con memoria unificada.
- Despliegue: llama.cpp (`llama-server -hf flintglass/PrismMake-9B-GGUF:Q4_K_M --port 8080 -c 8192`) y Ollama (`ollama run hf.co/flintglass/PrismMake-9B-GGUF:Q4_K_M`). No se mencionan otros motores como vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos especializados en `Makefile` o sistemas de build. Frente a los modelos generalistas usados como referencia en la model card:

| Modelo | Parametros | Pass@1 en Make | Higiene | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| PrismMake-9B (GGUF Q4_K_M) | 8,95B | 83,00% | 99,0% | Apache-2.0 | Hugging Face, GGUF local |
| Qwen/Qwen3.5-9B (base) | 9B | 64,00% | 99,2% | No disponible | Hugging Face |
| DeepSeek-V3.2 | No disponible | 86,00% | 99,2% | No disponible | API/terceros |
| GPT-OSS-120B | 120B | 81,00% | 99,2% | No disponible | Pesos abiertos |
| Gemma-4-31B-IT | 31B | 81,00% | 100,0% | No disponible | Pesos abiertos |
| Qwen3.8-27B | 27B | 81,40% | 98,8% | No disponible | Pesos abiertos |

La longitud de contexto de los modelos comparados no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta ajustado especificamente para GNU Make 4.3; su rendimiento en otras tareas de codigo, lenguajes distintos de Makefile o variantes como BSD Make no esta documentado.
- Verificacion sobre espacios de trabajo sinteticos: la model card declara explicitamente que los benchmarks se basan en espacios GNU Make locales autocontenidos, sin descargas de red ni registros remotos de artefactos, por lo que el rendimiento en proyectos reales con dependencias externas puede diferir.
- Riesgo de alucinacion en reglas y nombres de objetivos cuando el contexto del proyecto no es completo; se recomienda validar con una ejecucion real de `make` antes de integrar la salida.
- Idiomas soportados no declarados; la documentacion del corpus es en ingles y no hay evaluacion en castellano.
- Licencia Apache-2.0: permite uso comercial, pero el usuario debe revisar las obligaciones de atribucion y el origen sintetico de los datos.
- Repositorio sin descargas ni "likes" en el momento de la consulta; no hay evidencia de comunidad ni mantenimiento continuado.
- La model card no indica la longitud de contexto oficial del ajuste, por lo que los limites de ventana deben validarse en produccion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismMake-9B-GGUF
- Adaptador PEFT LoRA / modelo base del ajuste: https://huggingface.co/flintglass/PrismMake-9B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismMake-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
