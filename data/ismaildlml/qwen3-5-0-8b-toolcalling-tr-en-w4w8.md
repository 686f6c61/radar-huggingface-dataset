# ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8

## Resumen

Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 es un ajuste fino (fine-tuning) experimental del modelo Qwen3.5-0.8B de Qwen, publicado por el usuario ismaildlml. El objetivo es mejorar las capacidades de tool calling y function calling en turco e ingles, partiendo de un modelo base de 0,8B parametros. El checkpoint combina pesos cuantizados en 4 y 8 bits (W4W8) junto con un cargador CUDA personalizado, y ha pasado por cuatro epocas de entrenamiento de recuperacion tras la compresion.

La relevancia de esta ficha radica en que documenta un caso practico de cuantizacion mixta W4W8 aplicada a un modelo pequeno orientado a agentes y llamadas a herramientas, con datos comparativos locales frente al modelo original y a versiones BF16 e INT8. El autor reporta una reduccion del 63% en memoria GPU residente en una NVIDIA L4, a costa de caidas medibles en precision de tool calling en turco y un deterioro severo en tareas aritmeticas (GSM8K). Es, por tanto, un modelo de investigacion mas que un candidato directo a produccion.

El modelo maneja turco e ingles, con un contexto que no se especifica en la informacion disponible, y su repo ocupa 0,6 GB. La licencia del checkpoint no esta declarada, aunque los pesos originales de Qwen son Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B); detalles internos no disponibles |
| Parametros totales | 0,8B (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4W8 (mezcla de pesos 4 bits y 8 bits), BF16 e INT8 en los checkpoints comparados |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | No declarada en el checkpoint; pesos base Qwen Apache-2.0 |
| Formato de pesos | safetensors, con cargador CUDA/Triton personalizado (`oz_loader.py`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de 0,8B parametros. Sobre esa base se aplico un ajuste fino con LoRA de rango 16 usando 2.080 ejemplos de entrenamiento (1.633 unicos, 70% en turco). La mezcla de datos combina datos sinteticos bilingues con tres fuentes publicas: bilalabic/turkish-tool-calling (CC BY 4.0), Dbmaxwell/turkish-function-calling (MIT) y el subconjunto de function calling de NousResearch/hermes-function-calling-v1 (Apache-2.0), todas filtradas y remuestreadas.

Tras la compresion a W4W8, el modelo recibio cuatro epocas de entrenamiento de recuperacion. El checkpoint emplea un cargador personalizado en CUDA/Triton (`oz_loader.py`) para expandir y ejecutar los pesos empaquetados; el autor indica que, en una comprobacion separada de 64 casos, el cargador empaquetado altero tres salidas sin cambiar los juicios de correccion. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general en turco e ingles.
- Tool calling y function calling: seleccion de herramienta y generacion de argumentos, evaluados con BFCL y pruebas mixtas.
- Manejo de pares de comandos en turco (afirmacion frente a prohibicion, por ejemplo `iptal et` frente a `iptal etme`).
- Seguimiento de instrucciones (IFEval) y comprension lectora (XQuAD, Belebele).
- Conocimiento general y gramatica en turco (TurkishMMLU, TurBLiMP).
- Aritmetica basica (GSM8K), aunque con rendimiento muy degradado en W4W8.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido; el ejemplo de la model card usa `enable_thinking=False`.

## Casos de uso

- Asistentes de atencion al cliente en turco: el modelo puede decidir que herramienta invocar (por ejemplo `cancel_order`) y generar los argumentos a partir de una peticion del usuario, con la advertencia de validar intencion y argumentos antes de ejecutar.
- Prototipado de agentes bilingues en entornos con VRAM limitada: el checkpoint W4W8 reduce la memoria residente un 63% frente a BF16 en una L4, lo que permite desplegar un agente de tool calling en GPUs modestas.
- Investigacion sobre cuantizacion mixta: sirve como referencia empirica del impacto de W4W8 en precision de tool calling, comparando BF16, INT8 y W4W8 sobre el mismo modelo base.
- Evaluacion de robustez ante negaciones en turco: los pares de comandos (afirmacion/prohibicion) permiten medir si el modelo distingue "cancelar" de "no cancelar", un caso frecuente en automatizacion de ordenes.
- Generacion de llamadas a funciones en pipelines internos: con un cargador CUDA/Triton y Transformers 5.21.0, puede integrarse en servicios que necesiten decidir herramientas sobre dominios conocidos.
- Clasificacion y extraccion ligera en turco e ingles: tareas de comprension lectora y seguimiento de instrucciones con un modelo de 0,8B apto para entornos de bajo coste.
- No es adecuado para tareas aritmeticas ni para dominios nuevos en turco sin validacion previa, dado el deterioro observado.

## Benchmarks y rendimiento

Resultados de tool calling (porcentaje, mayor es mejor salvo la ultima fila):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| BFCL · TR | 25,60 | 66,80 | 66,80 | 60,40 |
| BFCL · EN | 64,40 | 82,80 | 83,20 | 74,00 |
| Mixed tool use · TR | 62,00 | 80,00 | 72,00 | 60,40 |
| Mixed tool use · EN | 93,60 | 94,80 | 90,00 | 80,40 |
| New domains · TR | 47,78 | 77,22 | 73,89 | 62,78 |
| New domains · EN | 81,11 | 98,33 | 93,33 | 100,00 |
| Command pairs · TR | 5,00 | 53,00 | 47,00 | 37,50 |
| Unwanted calls · TR (menor es mejor) | 83,50 | 43,50 | 49,00 | 43,00 |

BFCL y las pruebas mixtas cubren 250 ejemplos por idioma. BFCL evalua herramienta y argumentos con correccion local; las pruebas mixtas usan el prompt por defecto. Los pares turcos solo pasan si ambas respuestas son correctas; la ultima fila cuenta llamadas no deseadas sobre 200 prohibiciones.

Resultados de lenguaje y razonamiento (porcentaje):

| Tarea (%) | Qwen original | BF16 | INT8 | W4W8 |
|---|---:|---:|---:|---:|
| TurBLiMP · gramatica | 76,31 | 75,12 | 74,67 | 72,11 |
| TurkishMMLU · conocimiento | 24,22 | 23,56 | 23,22 | 24,56 |
| Belebele · TR | 37,56 | 39,11 | 37,44 | 35,33 |
| Belebele · EN | 63,11 | 64,11 | 64,00 | 59,22 |
| XQuAD · TR F1 | 33,91 | 35,57 | 34,47 | 31,97 |
| XQuAD · EN F1 | 67,76 | 70,22 | 69,90 | 61,52 |
| IFEval · seguimiento de instrucciones | 52,50 | 57,86 | 56,19 | 47,50 |
| GSM8K · matematicas | 51,10 | 53,30 | 51,55 | 30,33 |

Rendimiento en NVIDIA L4:

| Batch x tokens de entrada | MiB residentes | MiB pico | Primer token (ms) | Decodificacion (tokens/s) |
|---|---:|---:|---:|---:|
| 1 x 128 | 535,73 | 609,74 | 105,03 | 19,41 |
| 8 x 512 | 535,76 | 1.192,89 | 416,23 | 160,55 |

La decodificacion es el total del batch. El autor senala que la precision BFCL en turco cae 6,4 puntos porcentuales y que la perdida en GSM8K hace que esta version sea poco adecuada para tareas aritmeticas.

## Requisitos de hardware

- VRAM estimada: el checkpoint W4W8 ocupa 535,73 MiB residentes y 609,74 MiB de pico con batch 1 x 128 tokens; con batch 8 x 512 tokens el pico sube a 1.192,89 MiB en una L4.
- GPU recomendadas: NVIDIA L4 (mediciones del autor); cualquier GPU CUDA compatible con Triton y el cargador personalizado.
- Cabe en GPU de consumo: si, dado el bajo consumo de memoria del checkpoint empaquetado, aunque no se han publicado mediciones en GPUs de consumo.
- Opciones de despliegue: el autor requiere CUDA, Triton, safetensors y Transformers 5.21.0, descargando el snapshot y ejecutando `oz_loader.load(".")`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput en L4: primer token de 105,03 ms (batch 1 x 128) y 416,23 ms (batch 8 x 512); decodificacion de 19,41 tokens/s y 160,55 tokens/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8 | 0,8B | no disponible | BFCL EN 74,00; BFCL TR 60,40 | no declarada (base Apache-2.0) | safetensors + cargador CUDA/Triton |
| Qwen/Qwen3.5-0.8B (original) | 0,8B | no disponible | BFCL EN 64,40; BFCL TR 25,60 | Apache-2.0 | safetensors |
| Checkpoint BF16 del mismo ajuste | 0,8B | no disponible | BFCL EN 82,80; BFCL TR 66,80 | no declarada | safetensors |
| Checkpoint INT8 del mismo ajuste | 0,8B | no disponible | BFCL EN 83,20; BFCL TR 66,80 | no declarada | safetensors |

No se dispone de datos de otros modelos de 0,8B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Deterioro aritmetico severo: GSM8K cae de 53,30 (BF16) a 30,33 (W4W8), por lo que no es apto para calculo.
- Caida de tool calling en turco: BFCL TR pasa de 66,80 a 60,40 y los pares de comandos de 53,00 a 37,50.
- Riesgo de llamadas no deseadas: 43,00 llamadas no deseadas sobre 200 prohibiciones en turco; el propio autor recomienda confirmar intencion y validar argumentos antes de ejecutar cualquier llamada.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado explicitamente; el modelo base TurkishMMLU ronda el 24%, lo que indica conocimiento limitado.
- Contexto e idiomas: contexto no disponible; solo turco e ingles, sin cobertura documentada de otras lenguas.
- Licencia: el checkpoint no declara licencia; deben conservarse los avisos upstream de Qwen (Apache-2.0) y revisarse los terminos de los datos fuente y de los kernels personalizados antes de redistribuir.
- Requisitos de ejecucion: depende de un cargador CUDA/Triton personalizado y de Transformers 5.21.0; no hay soporte documentado en runtimes estandar como vLLM o llama.cpp.
- Caracter experimental: el autor lo describe como version experimental de investigacion, con pruebas que informaron la seleccion de checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8
- Snapshot del checkpoint: https://huggingface.co/ismaildlml/Qwen3.5-0.8B-ToolCalling-TR-EN-W4W8/tree/c3dbc6f660dd2f07c3cab32052cca76d1cfd86fa
- Coleccion con los tres checkpoints: https://huggingface.co/collections/ismaildlml/qwen35-08b-toolcalling-tr-en-6b23fea220354b8287381e81
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Dataset bilalabic/turkish-tool-calling: https://huggingface.co/datasets/bilalabic/turkish-tool-calling/tree/bc5c18c7da15811c740682844cdf7a801c7a65f5
- Dataset Dbmaxwell/turkish-function-calling: https://huggingface.co/datasets/Dbmaxwell/turkish-function-calling/tree/46428fa0727ca9b3cf8a64bbe46aba00f0491d78
- Dataset NousResearch/hermes-function-calling-v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1/tree/dae3e1d28cfbcf4b915c04ea1e072030529b4bda
