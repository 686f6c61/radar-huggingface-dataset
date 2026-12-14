# Gamb3/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje multimodal (texto e imagen) con arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. Este repositorio concreto, Gamb3/Qwen4-35B-A3B-GGUF, es una cuantizacion GGUF realizada por el usuario Gamb3 sobre los pesos oficiales sin modificar, pensada para ejecucion en llama.cpp. El modelo completo en bf16 ocupa 113 GB; esta cuantizacion lo reduce a un unico fichero de 30 GB que cabe en una GPU de 16 GB manteniendo los pesos de algunos expertos en RAM del sistema.

La relevancia practica del artefacto es que permite ejecutar un MoE de 35B parametros totales con solo 3B activos por token en hardware de consumo, con una divergencia KL de 0,048 frente a bf16 y una coincidencia del 93,5% en el token mas probable. La matriz de importancia (imatrix) se ha calculado con 1,15 millones de tokens de conversaciones de codigo y razonamiento del propio modelo, incluyendo trazas de pensamiento, lo que orienta la cuantizacion hacia esos dominios.

El modelo base incluye capacidad de vision a traves de un proyector multimodal opcional (mmproj) y soporta modo de razonamiento extendido, con presupuestos de hasta 95k tokens de pensamiento. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; modelo base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (aproximadamente 56,4B segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | Hasta 95k tokens de presupuesto de razonamiento en benchmarks; configuracion de ejemplo a 32k (`-c 32768`); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | GGUF IQ4_XS (fichero principal); proyector de vision en f16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero unico de 30 GB, sin shards); mmproj separado en f16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas MoE de 35B parametros totales y 3B activos por token (segun la nomenclatura A3B). Incluye una cabeza MTP (multi-token prediction) incorporada en la actualizacion oficial del 7 de diciembre de 2026, y un proyector de vision que habilita la entrada image-text-to-text. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La cuantizacion de Gamb3 emplea una importance matrix generada a partir de 1,15 millones de tokens de conversaciones de codigo y razonamiento del propio modelo, incluidas las trazas de pensamiento. El resultado es un unico fichero GGUF de 30 GB que, segun el autor, mantiene una divergencia KL de 0,048 en codigo reservado, coincide con bf16 en el top token el 93,5% de las veces y obtiene HumanEval 83,5 frente a 86,3 de bf16. La ejecucion usa `--n-cpu-moe 16` para mantener los pesos de algunos expertos en RAM del sistema, con 13,7 GiB de VRAM a 32k de contexto incluyendo el proyector de vision.

## Capacidades

- Generacion de texto y razonamiento extendido con modo de pensamiento (etiquetas think) y esfuerzo de razonamiento configurable (por defecto alto; existe modo xhigh).
- Generacion de codigo y resolucion de problemas de programacion competitiva.
- Razonamiento matematico de competicion (AIME).
- Razonamiento cientifico de nivel de posgrado (GPQA Diamond).
- Entrada multimodal image-text-to-text mediante el fichero mmproj opcional.
- Soporte de conversacion multi-turno (tag conversational) y plantilla Jinja (`--jinja`).
- Compatibilidad con endpoints (tag endpoints_compatible).
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento de codigo en local: el modelo resuelve problemas de programacion competitiva y tareas de codigo complejas con un presupuesto de pensamiento de hasta 95k tokens, ejecutable en una GPU de 16 GB, adecuado para equipos que no pueden enviar codigo a APIs externas.
- Asistente de desarrollo integrado en el IDE: con 3B parametros activos por token, la latencia por token es baja y permite autocompletado y explicacion de codigo en una estacion de trabajo con 32 GB de RAM y una GPU de consumo.
- Analisis de imagenes tecnicas: con el proyector mmproj cargado, el modelo procesa capturas de pantalla, diagramas o imagenes de error junto a texto, util para soporte tecnico o documentacion.
- Razonamiento matematico y cientifico asistido: adecuado para verificacion de derivaciones, problemas de fisica o quimica de nivel avanzado, dado su rendimiento en AIME y GPQA Diamond.
- Prototipado de agentes con razonamiento multi-paso: el modo de pensamiento extendido y la plantilla Jinja permiten construir pipelines de varios pasos en llama.cpp sin dependencia de la nube.
- Evaluacion e investigacion de cuantizaciones: el repositorio publica scripts, salidas crudas y metodologia en `benchmarks/`, lo que lo convierte en una referencia reproducible para estudiar el impacto de IQ4_XS en un MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local con licencia Apache 2.0, encaja en escenarios donde los datos no pueden salir de la infraestructura propia.

## Benchmarks y rendimiento

Resultados medidos sobre este mismo fichero GGUF por el autor:

| Benchmark | Presupuesto 95k tokens | Presupuesto 38k tokens |
|---|---|---|
| LiveCodeBench v6 (175 problemas) | 68,0 (facil 93,0 / medio 71,2 / dificil 52,5) | 60,0 |
| AIME 2025 + 2026 (60 problemas) | 95,8 | 88,3 |
| GPQA Diamond (198 preguntas) | 81,8 | 79,8 |

Comparativa en LiveCodeBench v6 sobre los mismos 175 problemas (leaderboard oficial):

| Modelo | LiveCodeBench v6 |
|---|---|
| Este GGUF (3B activos) | 68,0 |
| DeepSeek-R1-0528 (37B activos) | Referencia superior segun el autor; cifra exacta no disponible |
| Modelos densos de razonamiento de 32B | Referencia inferior segun el autor; cifra exacta no disponible |
| Qwen3-235B-A22B | 58,9 |
| Claude Opus 4 (thinking) | 51,4 |
| o3 | 72,0 |

Cifras de terceros (Vals AI, seleccion de problemas distinta, archivado 2026-09-01): Claude Opus 4.8 87,8; Inkling Small 85,9; Qwen3.8-27B 84,0; gpt-oss-120B 83,2; gpt-oss-20B 80,4. El autor advierte que estas cifras no son comparables con las del leaderboard oficial (los modelos presentes en ambas listas puntuan 12-19 puntos mas alto en Vals AI).

## Requisitos de hardware

- VRAM: 13,7 GiB a 32k de contexto con el proyector de vision cargado y `--n-cpu-moe 16`.
- RAM del sistema: 32 GB recomendados para alojar los expertos que no caben en VRAM.
- GPU: cabe en tarjetas de 16 GB (por ejemplo RTX 4080, RTX 4060 Ti 16 GB, RTX 5070 Ti); en A100 o H100 se puede aumentar `-ngl` y reducir el offload de expertos a CPU.
- Almacenamiento: 30 GB para el fichero GGUF principal mas el mmproj f16.
- Despliegue: llama.cpp (compilacion con soporte Qwen4, medida en `b3dceab`), mediante `llama-server`; compatible con endpoints.
- Flags recomendados: `-ngl 99 --n-cpu-moe 16 -c 32768 -fa on --jinja`; omitir `--mmproj` para uso solo de texto.
- Throughput y latencia exactos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | LiveCodeBench v6 | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GGUF (este) | 56,4B | 3B | 95k presupuesto | 68,0 | Apache 2.0 |
| Qwen3-235B-A22B | 235B | 22B | No disponible | 58,9 | No disponible |
| Modelos densos de razonamiento 32B | 32B | 32B | No disponible | Inferior a 68,0 segun el autor | No disponible |
| Claude Opus 4 (thinking) | No disponible | No disponible | No disponible | 51,4 | Propietaria |

## Limitaciones y advertencias

- Riesgo de contaminacion de benchmarks: los problemas de LiveCodeBench, AIME y GPQA son anteriores al lanzamiento del modelo (diciembre de 2026), por lo que pueden estar en sus datos de entrenamiento. Las cifras deben leerse como "competitivo con modelos de razonamiento de mediados de 2025 en estos problemas", no como prueba de superioridad.
- Los resultados de GPQA Diamond del modelo base y de Claude Opus 4.8 estan reportados por sus fabricantes con ajustes no declarados; la barra de este GGUF se midio con una sola muestra, temperatura 0,6 y presupuesto de 95k, mientras Qwen recomienda temperatura 1,0 en modo pensamiento. Parte de la diferencia puede deberse al arnes de evaluacion y no a la cuantizacion.
- La cuantizacion IQ4_XS introduce perdida respecto a bf16: HumanEval 83,5 frente a 86,3, divergencia KL de 0,048 y coincidencia del 93,5% en el token mas probable.
- El modelo necesita presupuestos de contexto muy altos para rendir en problemas dificiles: con 38k tokens pierde 15 puntos en codigo dificil y 7,5 en AIME respecto a 95k.
- El rendimiento depende de la compilacion de llama.cpp; se requiere una version con soporte Qwen4.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Soporte de tool calling no confirmado en la informacion disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gamb3/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Leaderboard oficial de LiveCodeBench: https://livecodebench.github.io/leaderboard.html
- Benchmarks y salidas crudas del autor: benchmarks/README.md dentro del repositorio
