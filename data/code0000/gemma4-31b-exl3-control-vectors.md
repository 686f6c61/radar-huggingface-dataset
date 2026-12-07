# Code0000/gemma4-31b-exl3-control-vectors

## Resumen

`Code0000/gemma4-31b-exl3-control-vectors` no es un modelo de lenguaje en sentido estricto, sino un paquete de vectores de control (control vectors) para el modelo `gemma4-31b-exl3`, pensado para su uso con la herramienta de steering de activaciones Radiance. El autor, Code0000, publica un bundle multi-dominio con separacion por fases que modifica el comportamiento del modelo base mediante intervenciones sobre las activaciones internas, sin necesidad de reentrenar los pesos.

El artefacto se distribuye como un fichero binario (`gemma4-31b-exl3_dev.bin`, perfil `dev`) que define una banda de steering sobre las capas 15 a 20 y un router lineal de dominio en la capa 15 con guarda de subespacio para entradas fuera de distribucion (OOD). La licencia es Apache 2.0 y el repositorio tiene un tamano de 0.0 GB, lo que es coherente con un conjunto de vectores de baja dimension y no con pesos completos.

La relevancia de esta publicacion reside en su enfoque de evaluacion: el autor reporta una comparativa de siete dominios frente al modelo base sin modificar, con deltas de rendimiento y de consumo de tokens. Los resultados muestran mejoras en instrucciones (IFEval) y en uso de herramientas multi-paso (Agentic-Long), pero tambien degradaciones en tool calling (BFCL) y en fundamentacion factual (SimpleQA), lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control (activation steering) sobre el modelo base `gemma4-31b-exl3`; no es un modelo autonomo |
| Parametros totales | no disponible (el artefacto es un fichero de vectores, no pesos del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base `gemma4-31b-exl3`, no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | binario propietario de Radiance (`.bin`); no es safetensors ni GGUF |
| Modelo objetivo | `gemma4-31b-exl3` |
| Perfil | `dev` |
| Banda de steering | capas 15 a 20 |
| Router de dominio | capa 15 (router lineal de dominio + guarda de subespacio OOD) |
| `think_end_id` | -1 |
| `alpha_think` | 0.035 |
| `alpha_answer` | 0.014 |
| Tamano del repositorio | 0.0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El artefacto implementa activation steering: en lugar de modificar los pesos del modelo base, inyecta vectores de direccion en las activaciones de un rango concreto de capas (15 a 20) durante la inferencia. Un router lineal situado en la capa 15 decide que subconjunto de vectores aplicar segun el dominio detectado, y una guarda de subespacio OOD evita aplicar el steering cuando la activacion cae fuera de la distribucion esperada. El bundle separa ademas dos fases mediante los coeficientes `alpha_think` (0.035) y `alpha_answer` (0.014), con `think_end_id` fijado a -1, lo que sugiere un control diferenciado entre la fase de razonamiento y la fase de respuesta.

No se dispone de informacion sobre el dataset de entrenamiento de los vectores, el numero de ejemplos, ni el procedimiento exacto de optimizacion (por ejemplo, diferencias de medias de activaciones, regresion o aprendizaje supervisado de direcciones). Tampoco se documenta si los vectores se derivaron de pares de respuestas contrastivas ni cuantos dominios cubre el router mas alla de los siete evaluados. Toda esta informacion figura como no disponible.

## Capacidades

- Modificacion del comportamiento del modelo base `gemma4-31b-exl3` mediante steering de activaciones en las capas 15 a 20.
- Enrutado por dominio en la capa 15, con seleccion automatica de vectores segun el tipo de peticion.
- Control separado de las fases de razonamiento y de respuesta mediante los coeficientes `alpha_think` y `alpha_answer`.
- Guarda de subespacio OOD para desactivar el steering en entradas anomalas.
- Mejora reportada en seguimiento de instrucciones (IFEval) y en uso de herramientas multi-paso (Agentic-Long).
- Reduccion del consumo de tokens en la mayoria de dominios evaluados (macro -3.8%).
- No aporta capacidades nuevas por si mismo: hereda las del modelo base (generacion de texto, codigo, matematicas, tool calling, multilingueismo), que no se detallan en la informacion disponible.

## Casos de uso

- Ajuste fino de comportamiento sin reentrenar: equipos que ya sirven `gemma4-31b-exl3` con Radiance pueden cargar este bundle para modificar el estilo y la adherencia a instrucciones sin tocar los pesos ni rehacer el pipeline de despliegue.
- Asistentes con agentes multi-paso: la mejora de +16 pp en Agentic-Long (de 0.04 a 0.20) y la reduccion del 15% en tokens lo hacen candidato para orquestadores que encadenan varias llamadas a herramientas y necesitan contener el coste por tarea.
- Reduccion de coste por inferencia: el descenso macro del 3.8% en tokens, con caidas del 13.4% en BFCL y del 9.4% en SimpleQA, permite abaratar cargas de trabajo de alto volumen a costa de vigilar la calidad en esas tareas.
- Control de estilo y anti-slop: la mejora en WildBench (+0.33 pp) sugiere su uso en productos donde la naturalidad y el tono de las respuestas son criterios de aceptacion, como asistentes de redaccion.
- Experimentacion en interpretabilidad: investigadores que estudian steering de activaciones pueden usar el bundle como referencia reproducible con banda de capas, router y coeficientes documentados.
- Filtrado por dominio en produccion: el router lineal con guarda OOD permite aplicar el steering solo a peticiones dentro de distribucion, lo que facilita desplegarlo en sistemas mixtos donde no todas las consultas deben recibir la misma intervencion.

## Benchmarks y rendimiento

Resultados reportados por el autor (perfil `dev` frente al modelo base sin modificar):

| Dominio | Stock | Steered | Delta | Tokens stock | Tokens steered | Delta tokens |
|---|---:|---:|---:|---:|---:|---:|
| IFEval (Instruction Following) | 0.8000 | 0.8500 | +5.00 pp | 1.173,9 | 1.130,2 | -3,7% |
| GPQA (Graduate Science) | 0.0500 | 0.0500 | +0.00 pp | 2.041,9 | 2.045,9 | +0,2% |
| WildBench (Anti-Slop / Style) | 0.9086 | 0.9119 | +0.33 pp | 1.748,2 | 1.731,9 | -0,9% |
| BFCL (Tool Calling) | 0.8500 | 0.8000 | -5.00 pp | 284,6 | 246,6 | -13,4% |
| SimpleQA (Factual Grounding) | 0.0500 | 0.0000 | -5.00 pp | 426,1 | 386,2 | -9,4% |
| Agentic-Long (Multi-Step Tool Use) | 0.0400 | 0.2000 | +16.00 pp | 777,8 | 661,4 | -15,0% |
| Short-QA Control (Safety Gate) | 1.0000 | 1.0000 | +0.00 pp | 58,1 | 58,7 | +1,0% |
| Media macro | 0.5284 | 0.5446 | +1.62 pp | 930,1 | 894,4 | -3,8% |

Las metricas completas se referencian en el fichero `benchmark_summary.json` del repositorio. No se han publicado resultados adicionales ni comparaciones con otros bundles de control en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El consumo depende integramente del modelo base `gemma4-31b-exl3` (31B segun el nombre), no del bundle de vectores, que ocupa 0.0 GB.
- GPU recomendadas: no disponible para el bundle; para el modelo base se requeriria hardware capaz de servir un modelo de 31B, extremo no documentado en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; depende de la cuantizacion del modelo base, que no se especifica.
- Opciones de despliegue: Radiance (https://codeberg.org/StillDeadcode/radiance), la herramienta para la que se disena el bundle. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato relacionado es el consumo de tokens por dominio recogido en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Code0000/gemma4-31b-exl3-control-vectors` | Bundle de control vectors | no aplica (objetivo 31B) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| `gemma4-31b-exl3` (modelo base) | Modelo de lenguaje | 31B (segun nombre) | no disponible | no disponible | no disponible |
| Otros bundles de control vectors para Radiance | Bundle de control vectors | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre bundles alternativos de la misma categoria ni sobre modelos comparables con datos verificables, por lo que la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo base `gemma4-31b-exl3` y la herramienta Radiance no puede utilizarse.
- Dependencia de una herramienta concreta: el formato `.bin` y el router estan ligados a Radiance, lo que limita la portabilidad a otros stacks de inferencia.
- Degradacion en tool calling: BFCL cae 5 pp (de 0.85 a 0.80), un riesgo relevante para productos basados en function calling.
- Degradacion en fundamentacion factual: SimpleQA pasa de 0.05 a 0.00, es decir, el steering elimina los aciertos existentes en ese conjunto.
- Rendimiento absoluto bajo en tareas cientificas y factuales: GPQA se mantiene en 0.05 y Agentic-Long en 0.20 incluso con steering; no debe interpretarse como un modelo apto para esas tareas sin validacion adicional.
- Evaluacion limitada: siete dominios, sin datos sobre el tamano de los conjuntos, la metodologia de evaluacion ni intervalos de confianza; los deltas pequenos (por ejemplo, +0.33 pp en WildBench) pueden no ser significativos.
- Sesgos y alucinacion: no documentados para el bundle; hereda los del modelo base, sobre los que no hay informacion.
- Idiomas: no disponibles; no se especifica que idiomas cubre el steering ni si el router funciona igual en todos.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte, y el repositorio no tiene descargas ni validacion de la comunidad.
- Perfil unico (`dev`): no se documentan perfiles alternativos ni procedimientos de calibracion para otros casos de uso.

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/gemma4-31b-exl3-control-vectors
- Radiance (herramienta objetivo): https://codeberg.org/StillDeadcode/radiance
- `benchmark_summary.json`: referenciado en el repositorio, en la ruta relativa `./benchmark_summary.json`
