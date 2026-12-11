# emkey1/Qwen4-35B-A3B-Aether-GGUF

## Resumen

Qwen4-35B-A3B-Aether es un ajuste fino mediante LoRA del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario emkey1. Su proposito es ensenar al modelo a escribir programas en Aether, un lenguaje de programacion pequeno, de tipado estatico, con efectos explicitos (bloques `fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. Aether es un lenguaje nuevo, por lo que los modelos generalistas no lo conocen; este fine-tune internaliza ese conocimiento en los pesos en lugar de depender de una guia de aproximadamente 14K tokens en cada prompt.

El repositorio distribuye el fine-tune fusionado con los pesos base y cuantizado con la receta estandar `Q4_K_M` en un unico archivo GGUF de 36,1 GB, pensado para llama.cpp y para tarjetas graficas de 24 GB. El modelo base es una arquitectura de mezcla de expertos (MoE) con 256 expertos enrutados, de los cuales 8 se activan por token, y almacena unos 56.400 millones de parametros totales, de los cuales cerca de 20.000 millones corresponden a una tabla de embeddings de n-gramas.

La relevancia de esta ficha es doble: por un lado documenta un caso de especializacion vertical sobre un MoE grande en formato GGUF; por otro, advierte de que se trata de un especialista estricto en Aether cuyo rendimiento en Python no se ha medido y que, segun el propio autor, degrada capacidades generales respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, 256 expertos enrutados con 8 activos por token |
| Parametros totales | 56.376.690.560 (aprox. 56,4 B); el autor indica que unos 20 B son una tabla de embeddings de n-gramas |
| Parametros activos | 8 de 256 expertos por token (el autor no publica el numero exacto de parametros activos) |
| Longitud de contexto | 32K tokens (probado con llama.cpp a 32K de contexto) |
| Tipos de cuantizacion | Q4_K_M (4 bits, receta estandar de llama.cpp); el autor menciona tambien un adaptador LoRA y otras variantes de la serie en int8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un unico archivo de 36,1 GB); el adaptador LoRA se distribuye por separado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 256 expertos enrutados y 8 activos por token. Sobre esa base se aplico un ajuste fino LoRA orientado a la generacion de codigo Aether, y posteriormente se fusionaron los pesos y se cuantizaron a Q4_K_M con la receta estandar de llama.cpp. El autor senala que una parte muy considerable del total de parametros (unos 20 B) corresponde a una tabla de embeddings de n-gramas, lo que explica en parte el tamano del archivo y su comportamiento en memoria.

El entrenamiento se realizo sobre Aether 1.2 (version de lenguaje 2026-12-08-11) durante tres epocas (975 pasos en total). Se conservaron los checkpoints de fin de cada epoca y se aplico una regla fijada antes de puntuar: se libera el checkpoint mas reciente que no pierda frente a uno anterior en los suites principales, evaluado en la forma en que se distribuye (GGUF de 4 bits con llama.cpp y sin guia en el prompt). La perdida de evaluacion sobre una porcion reservada de los datos de entrenamiento fue de 0,089, 0,092 y 0,103 al final de cada epoca, es decir, aumento tras la primera. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni la composicion exacta del dataset de entrenamiento.

## Capacidades

- Generacion de codigo en Aether sin guia de lenguaje en el prompt: el conocimiento del lenguaje reside en los pesos.
- Manejo de construcciones especificas de Aether: efectos explicitos, contratos `@pre` / `@post`, registros con metodos, arrays y arrays bidimensionales, mapas y API de JSON/TOON.
- Procesamiento de datos TOON y flujos de memoria (memory streams), con rendimiento medido en los suites del autor.
- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del repositorio).
- Capacidad de reparacion iterativa: el modelo puede ver el diagnostico del compilador y la salida observada y corregir el programa en rondas posteriores (hasta dos rondas de reparacion en la evaluacion).
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito.

## Casos de uso

- Generacion de programas Aether en produccion: el modelo escribe codigo Aether directamente a partir de una especificacion, sin necesidad de inyectar una guia de 14K tokens en cada prompt, lo que reduce coste de contexto y latencia frente a usar el modelo base con guia.
- Pipeline de compilacion con reparacion automatica: integrar el modelo en un bucle en el que el compilador Aether 1.2 valide la salida y devuelva diagnosticos al modelo para que corrija el programa; en la evaluacion del autor, la reparacion eleva el total de tareas resueltas de 105 a 120 sobre 126.
- Migracion o prototipado rapido en Aether: util para equipos que exploran este lenguaje nuevo y necesitan generar ejemplos funcionales, tests o esqueletos de programas sin conocer la sintaxis a fondo.
- Procesamiento de datos TOON: el modelo tiene un suite especifico de procesamiento de datos TOON (12 de 14 en primer intento en el conjunto principal), adecuado para tareas de transformacion y serializacion de datos en ese formato.
- Asistente de desarrollo en local sobre GPU de 24 GB: al caber en tarjetas como la RTX 4090 con contexto de 32K (21.395 MiB de memoria de GPU segun el autor, con el resto del archivo en memoria del sistema), permite desplegar un especialista de codigo en estaciones de trabajo sin infraestructura de centro de datos.
- Generacion de codigo asistida con validacion por contratos: el soporte de contratos `@pre` / `@post` permite generar funciones con precondiciones y postcondiciones explicitas, util en entornos donde se exige verificación formal ligera.
- Evaluacion y comparacion de fine-tunes especializados: el repositorio documenta una metodologia de evaluacion reproducible (temperatura 0, semilla 42, una muestra por tarea, suites principales y reservados) que sirve como referencia para equipos que quieran replicar el proceso con sus propios dominios.

## Benchmarks y rendimiento

Resultados publicados por el autor para este archivo (GGUF de 4 bits), servido con llama.cpp, sin guia en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. La columna muestra el primer intento y, entre parentesis, las tareas resueltas tras reparacion.

| Suite | Tareas | Este archivo (4 bits, sin guia) |
|---|---:|---:|
| Core | 35 | 35 (35) |
| Hard: procesamiento de datos TOON | 14 | 12 (13) |
| Hard: otros | 5 | 4 (4) |
| Algoritmos | 19 | 19 (19) |
| **Total principal** | **73** | **70 (71)** |
| Reservado: superficie | 15 | 12 (14) |
| Reservado: algoritmico | 14 | 9 (12) |
| Reservado: especificacion | 12 | 9 (12) |
| Reservado: TOON / flujos de memoria | 12 | 5 (11) |
| **Total reservado** | **53** | **35 (49)** |
| **Total** | **126** | **105 (120)** |

Resultados en 196 tareas nuevas (solo primer intento, sin guia): 183 resueltas. Para comparar, el GGUF de 4 bits de Qwen3.8-Flash-Next-Aether tambien resolvio 183, y su adaptador 188.

Comparacion con otros fine-tunes de la misma serie, con el mismo compilador y sin guia:

| Modelo | Total (126) |
|---|---:|
| Qwen3.8-Flash-Next-Aether (GGUF 4 bits, 101,7 GB) | 102 (122) |
| Qwen3.8-Flash-Next-Aether (adaptador) | 107 (123) |
| Qwen3.8-27B-Aether | 106 (123) |
| Qwen3.6-35B-A3B-Aether (int8) | 102 (111) |
| **Este archivo (Q4_K_M, 36,1 GB)** | **105 (120)** |

El autor advierte de que las columnas de referencia frente al modelo base (con y sin guia, y el base escribiendo Python) aun se estaban midiendo en la fecha de la model card, por lo que no hay comparacion medida con el base en la informacion disponible. Tambien senala que una diferencia de pocas tareas sobre 126 no separa dos modelos y que los resultados provienen de un unico entrenamiento con una sola semilla.

## Requisitos de hardware

- VRAM estimada: con contexto de 32K, llama.cpp retuvo 21.395 MiB de memoria de GPU; el resto del archivo (incluida una tabla de n-gramas) permanece en memoria del sistema.
- GPU objetivo: tarjetas de 24 GB, como la RTX 4090. No se documentan pruebas en A100, H100 ni otras GPU de centro de datos en la informacion disponible.
- Cabe en GPU de consumo de 24 GB; en tarjetas con menos VRAM seria necesario reducir contexto o descargar capas a CPU, extremo no documentado por el autor.
- Opciones de despliegue: llama.cpp (unico runtime mencionado y usado para las evaluaciones); el repositorio esta etiquetado como `endpoints_compatible`. No se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total (126, sin guia) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B-Aether (este archivo) | 56,4 B totales (MoE, 8/256 activos) | 32K | 105 (120) | Apache 2.0 | GGUF 4 bits, 36,1 GB |
| Qwen3.8-Flash-Next-Aether (GGUF 4 bits) | no disponible | no disponible | 102 (122) | no disponible en la informacion | GGUF 4 bits, 101,7 GB |
| Qwen3.8-27B-Aether | 27 B (por el nombre) | no disponible | 106 (123) | no disponible en la informacion | no disponible |
| Qwen3.6-35B-A3B-Aether (int8) | 35 B (por el nombre) | no disponible | 102 (111) | no disponible en la informacion | int8 |

La comparacion con el modelo base Qwen/Qwen4-35B-A3B no esta disponible: el autor indica que las columnas de referencia seguian midiendose en la fecha de publicacion.

## Limitaciones y advertencias

- Es un especialista estricto en Aether: el autor declara que su rendimiento en Python no se ha medido y que los fine-tunes anteriores de la serie perdieron buena parte de sus capacidades en Python; para cualquier tarea que no sea Aether recomienda usar el modelo base.
- Punto debil en el primer intento sobre suites reservados: 35 de 53 en total y solo 5 de 12 en las tareas de TOON y flujos de memoria; la reparacion con el compilador eleva el total reservado a 49, por lo que conviene mantener el compilador en el bucle.
- Resultados basados en un unico entrenamiento con una sola semilla; el autor indica que una segunda semilla ha movido los resultados reservados varias tareas, por lo que diferencias pequenas no son concluyentes.
- La perdida de evaluacion aumento tras la primera epoca (0,089, 0,092, 0,103), lo que sugiere cierto sobreajuste; el checkpoint liberado es el ultimo paso (975), elegido por regla predefinida.
- Solo idioma ingles declarado; no se documenta soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero es esperable en un modelo de lenguaje; la validacion con el compilador Aether 1.2 mitiga el riesgo en codigo.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0, que permite uso comercial; no obstante, el modelo base Qwen/Qwen4-35B-A3B tiene su propia licencia, no detallada en la informacion disponible, que conviene verificar antes de un despliegue comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de terceros.
- El formato GGUF esta pensado para llama.cpp; el soporte en otros motores de inferencia no esta documentado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Adaptador LoRA: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Otro fine-tune de la serie (Qwen3.8-Flash-Next-Aether-GGUF): https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Otro fine-tune de la serie (Qwen3.8-27B-Aether): https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Otro fine-tune de la serie (Qwen3.6-35B-A3B-Aether): https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
