# emkey1/Qwen4-35B-A3B-Aether-LoRA

## Resumen

Qwen4-35B-A3B-Aether-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario emkey1 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 8 activos por token. El adaptador especializa el modelo base en la generacion de programas en Aether, un lenguaje de programacion pequeno y tipado estaticamente con efectos explicitos, contratos y una API integrada de JSON/TOON, que los modelos generales no conocen.

El repositorio contiene unicamente el adaptador LoRA (7,8 GB en safetensors), no los pesos completos. El autor indica que la via practica para ejecutarlo localmente es la version GGUF de 4 bits que publica en un repositorio hermano, disenada para tarjetas graficas de 24 GB de VRAM. El modelo fue entrenado sobre Aether 1.2 (version de lenguaje 2026-12-08-11) y esta pensado como especialista de un solo dominio.

Es relevante ahora porque demuestra el patron de especializacion por LoRA en lenguajes nuevos: en lugar de inyectar una guia de ~14K tokens en cada prompt, el conocimiento del lenguaje se destila en los pesos. El autor advierte explicitamente de que el modelo es un especialista de Aether y que su rendimiento en Python no se midio, recomendando el modelo base para cualquier otra tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) sobre transformer; 256 expertos enrutados, 8 activos por token |
| Parametros totales | ~57 mil millones en el modelo base (~20 mil millones corresponden a una tabla de embeddings de n-gramas) |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del nombre sugiere ~3B activos, sin confirmar en la informacion proporcionada |
| Longitud de contexto | No disponible en la model card; la medicion con guia se hizo con 32K de contexto |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) publicado en repositorio hermano; el adaptador se distribuye en safetensors de 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (adaptador); GGUF Q4_K_M en el repositorio hermano |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 256 expertos enrutados, de los cuales 8 se activan por token. Almacena aproximadamente 57.000 millones de parametros, de los cuales unos 20.000 millones son una tabla de embeddings de n-gramas. El adaptador LoRA se entrena sobre los pesos del modelo base y se fusiona con ellos en 16 bits antes de cuantizar a GGUF Q4_K_M para las evaluaciones.

El entrenamiento se realizo sobre Aether 1.2, con datos que, segun el autor, contienen casi ningun bloque `par`, escrituras de fichero, contratos o metodos dentro de un tipo, y ninguna de las formas anadidas en Aether 1.1 y 1.2. Esta carencia se refleja en los resultados: sin guia en el prompt, el modelo tiende a inventar nombres inexistentes (`rename`, `create_file`, `json_parse`) o a romper las reglas de `par`. El autor indica que un modelo reentrenado con datos que cubran estas caracteristicas esta en curso. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo en Aether, lenguaje tipado estaticamente con efectos explicitos (`fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays y arrays 2D, mapas (`Map[Text, T]`) y API integrada de JSON/TOON.
- Generacion de texto conversacional y de codigo en general, segun los tags del repositorio.
- Reparacion iterativa de codigo: el modelo puede leer el diagnostico del compilador y la salida observada y corregir el programa en rondas sucesivas (hasta dos rondas en las mediciones).
- Especializacion en un dominio concreto (Aether), no un modelo de proposito general.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de programas Aether en pipelines de desarrollo: el modelo escribe programas que compilan con el compilador de Aether 1.2, por lo que puede integrarse en un flujo que genere codigo, lo compile y reinyecte el diagnostico para una segunda pasada de reparacion, tal como se midio en las evaluaciones.
- Asistente de codigo dentro de un IDE para Aether: con la guia media (~13.500 tokens) en el prompt y una ventana de 32K, el modelo puede completar y corregir programas Aether en el editor, aprovechando que el conocimiento del lenguaje ya reside en los pesos.
- Migracion o traduccion de especificaciones a Aether: el modelo puede generar programas a partir de especificaciones en lenguaje natural, como demuestran las pruebas de "programas abiertos que especifico el mismo" (118 de 140 compilan con guia media).
- Procesamiento de datos TOON y flujos de memoria: el modelo tiene capacidad especifica para tareas de procesamiento de datos TOON y flujos de memoria, aunque es su punto debil en primer intento (5 de 12 en held-out con TOON/flujos de memoria sin guia).
- Evaluacion y benchmarking de lenguajes nuevos: el adaptador sirve como referencia para comparar como un modelo MoE de ~57B parametros aprende un lenguaje de programacion nuevo mediante LoRA frente a inyeccion de guia en el prompt.
- Despliegue local en estacion de trabajo con GPU de 24 GB: la version GGUF Q4_K_M esta disenada para tarjetas de 24 GB, lo que permite ejecutar el especialista en una RTX 4090 o similar mediante llama.cpp, sin necesidad de infraestructura de servidor.
- Generacion de codigo con bucle de compilacion en CI: el modelo puede usarse en un pipeline que genere, compile y repare programas Aether automaticamente, con el compilador como juez.

## Benchmarks y rendimiento

Las puntuaciones se obtuvieron sin guia en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion con el diagnostico del compilador y la salida observada. Todas las cifras corresponden al GGUF de 4 bits (Q4_K_M) generado a partir de este adaptador y servido con llama.cpp; el adaptador por si solo no se puntuo. La columna muestra primer intento (tras reparacion).

| Suite | Tareas | 4-bit GGUF, sin guia |
|---|---:|---:|
| core | 35 | 35 (35) |
| hard: procesamiento de datos TOON | 14 | 12 (13) |
| hard: otros | 5 | 4 (4) |
| algoritmos | 19 | 19 (19) |
| **total principal** | **73** | **70 (71)** |
| held-out: superficie | 15 | 12 (14) |
| held-out: algoritmico | 14 | 9 (12) |
| held-out: especificacion | 12 | 9 (12) |
| held-out: TOON / flujos de memoria | 12 | 5 (11) |
| **total held-out** | **53** | **35 (49)** |
| **total** | **126** | **105 (120)** |

Con guia media en el prompt (medido con el GGUF de 4 bits, primer intento, compilador de Aether 1.2):

| Prueba | Sin guia | Guia media |
|---|---:|---:|
| Suite de caracteristicas Aether 1.1/1.2, 124 tareas: aprobadas | 76 | 100 |
| Programas abiertos especificados por el modelo, 140: compilan | 75 | 118 |
| ... los 20 programas `par`: compilan | 0 | 12 |
| ... los programas de fichero: compilan | 5 de 19 | 19 de 20 |

Comparacion con otros fine-tunes de la misma serie, mismo compilador y sin guia: Qwen3.8-Flash-Next-Aether 102 (122) como GGUF de 4 bits de 101,7 GB y 107 (123) como adaptador; Qwen3.8-27B-Aether 106 (123); Qwen3.6-35B-A3B-Aether en int8 102 (111). El GGUF de este adaptador esta a la par con ellos con aproximadamente un tercio del tamano del fichero de Flash-Next. El autor indica que las columnas de referencia (modelo base sin entrenar con y sin guia, GGUF con guia, base escribiendo Python) estaban aun midiendose en la fecha de la model card y no se incluyen.

## Requisitos de hardware

- VRAM estimada: la version GGUF Q4_K_M esta disenada para tarjetas de 24 GB de VRAM, segun el autor. El adaptador LoRA en safetensors ocupa 7,8 GB, pero requiere cargar el modelo base (~57B parametros) para ejecutarse.
- GPU recomendadas: RTX 4090 (24 GB) o equivalente para el GGUF de 4 bits; para el modelo base en 16 bits o el adaptador sin cuantizar se necesitarian GPUs de mayor memoria (A100, H100), aunque no se especifican requisitos exactos en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (usado en las mediciones), con el GGUF de 4 bits; el adaptador PEFT puede cargarse con las librerias de PEFT/Hugging Face sobre el modelo base, aunque no se documenta el procedimiento exacto en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Aether, sin guia) | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-Aether-LoRA (este) | ~57B totales (MoE, 256 expertos, 8 activos) | No disponible (medido con 32K) | 105 (120) de 126 | Apache 2.0 | Adaptador PEFT + GGUF 4-bit |
| Qwen3.8-Flash-Next-Aether | No disponible | No disponible | 102 (122) GGUF 4-bit (101,7 GB); 107 (123) adaptador | No disponible | GGUF y adaptador |
| Qwen3.8-27B-Aether | No disponible | No disponible | 106 (123) | No disponible | Adaptador |
| Qwen3.6-35B-A3B-Aether | No disponible | No disponible | 102 (111) en int8 | No disponible | Adaptador |

Los cuatro modelos pertenecen a la misma serie de fine-tunes de emkey1 y se evaluaron con el mismo compilador de Aether 1.2 y sin guia. El de este repositorio iguala a los demas con aproximadamente un tercio del tamano del fichero GGUF de Flash-Next. El autor senala que diferencias de unas pocas tareas sobre 126 no son significativas.

## Limitaciones y advertencias

- Es un especialista de Aether: el autor advierte de que su Python no se midio y que los fine-tunes anteriores de la serie perdieron buena parte del suyo, por lo que recomienda el modelo base para cualquier tarea que no sea Aether.
- Sin guia en el prompt, el modelo tiende a inventar nombres inexistentes (`rename`, `create_file`, `json_parse`) y a romper las reglas de `par`; el autor recomienda usar la guia media (~13.500 tokens) hasta que un modelo reentrenado lo sustituya.
- Punto debil en el primer intento sobre las suites held-out: 35 de 53, y solo 5 de 12 en TOON y flujos de memoria; la reparacion con el compilador eleva el total held-out a 49, por lo que conviene mantener el compilador en el bucle.
- Los datos de entrenamiento no cubren las formas anadidas en Aether 1.1 y 1.2 (bloques `par`, escrituras de fichero, contratos, metodos dentro de un tipo), lo que explica el bajo rendimiento en esas areas.
- Solo soporta ingles como idioma declarado.
- No se han publicado comparaciones medidas con el modelo base (sin entrenar) en la model card; las columnas de referencia estaban pendientes en la fecha de publicacion.
- Las mediciones se hicieron unicamente con el GGUF Q4_K_M servido por llama.cpp; ni el adaptador sobre el base en 4 o 16 bits ni el modelo fusionado en 16 bits se puntuaron, por lo que el rendimiento en otras configuraciones es desconocido.
- Riesgo de alucinacion en API y nombres de funciones del lenguaje cuando no se proporciona la guia, dado que Aether es un lenguaje nuevo y poco representado en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia; no se documentan restricciones adicionales en la informacion disponible.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-LoRA
- Repositorio GGUF 4-bit: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
- Guia media para LLMs (tag 1.2): https://github.com/emkey1/aether/blob/1.2/docs/aether_for_llms_medium_contexts.md
- Fine-tune hermano Qwen3.8-Flash-Next-Aether-GGUF: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Fine-tune hermano Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Fine-tune hermano Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
