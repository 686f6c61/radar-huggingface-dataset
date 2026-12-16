# emkey1/Gemma-4-12B-Aether-GGUF

## Resumen

Gemma-4-12B-Aether-GGUF es un fine-tune de tipo LoRA del modelo google/gemma-4-12B-it, desarrollado por el usuario emkey1, especializado en la generacion de programas en Aether: un lenguaje de programacion pequeno, estaticamente tipado, con efectos explicitos, contratos y una API integrada de JSON/TOON. El fine-tune se ha fusionado con los pesos base y se distribuye cuantizado a 6 bits (Q6_K) en formato GGUF para llama.cpp, en un unico archivo de 9,8 GB que cabe en una GPU de 12 GB. La version actual es la v5 (15 de diciembre de 2026), entrenada sobre Aether 1.2, y sustituye a la v3.

El problema que resuelve es concreto: Aether es un lenguaje nuevo que los modelos generales no conocen, y sin una guia de unos 14.000 tokens en el prompt los modelos base fallan al escribir codigo valido. Este fine-tune incorpora ese conocimiento directamente en los pesos, de modo que el modelo escribe programas Aether sin guia en el prompt. Es el modelo mas pequeno de una familia de fine-tunes Aether del mismo autor, que incluye variantes sobre Qwen4-35B-A3B y Qwen3.8-Flash-Next.

Es relevante ahora porque demuestra un patron util para lenguajes y DSLs de nicho: especializar un modelo abierto de 12.000 millones de parametros mediante LoRA y distribuir una cuantizacion que corre en hardware de consumo, con evaluacion reproducible (compilador en el bucle, temperatura 0, seed 42) frente al modelo base y a versiones anteriores. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-12B-it; detalles internos no disponibles) |
| Parametros totales | 11.907.350.576 (~11,9 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q6_K (6 bits); el autor publica ademas una version int8 y el modelo fusionado sin cuantizar en otros repositorios |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 9,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it y se ha adaptado mediante un fine-tune LoRA (repositorio de adaptador separado: emkey1/Gemma-4-12B-Aether-LoRA) que despues se fusiona con los pesos base. La version v5 se entreno sobre "Aether 1.2" con lotes de datos nuevos respecto a la v3, que se habia entrenado sobre Aether 1.0. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal no esta en la arquitectura sino en el objetivo del fine-tune: ensenar al modelo un lenguaje de programacion nuevo (Aether, con bloques de efectos `fx { }`, contratos `@pre`/`@post`, registros con metodos, arrays 2D, mapas `Map[Text, T]` y API de JSON/TOON) sin necesidad de incluir una guia de ~14K tokens en cada prompt. La evaluacion se realiza con el compilador de Aether 1.2 (version de lenguaje 2026-12-08-11) en el bucle, permitiendo hasta dos rondas de reparacion con el diagnostico del compilador. Los resultados se midieron sobre el propio GGUF Q6_K servido con llama.cpp, a temperatura 0 y seed 42.

## Capacidades

- Generacion de codigo en Aether: programas completos a partir de especificaciones en lenguaje natural, sin guia del lenguaje en el prompt.
- Razonamiento algoritmico: 19 de 19 tareas de algoritmos resueltas en el primer intento en el benchmark del autor.
- Procesamiento de datos TOON y JSON: es la especialidad declarada del fine-tune, con tareas de procesamiento de datos y streams de memoria.
- Contratos y efectos: genera codigo con precondiciones, postcondiciones y bloques de efectos de archivo.
- Concurrencia: uso del constructo `par` para concurrencia (37 de 40 especificaciones en la categoria de concurrencia de I9-F).
- Generacion de texto conversacional y modo chat (pipeline text-generation, tag conversational).
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se menciona soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Generacion de codigo Aether en pipelines de desarrollo: el modelo escribe programas Aether a partir de especificaciones sin necesidad de inyectar una guia de 14K tokens en cada peticion, lo que reduce el coste por llamada y simplifica los prompts. Adecuado porque el conocimiento del lenguaje esta en los pesos.
- Asistente de programacion integrado en el compilador: con el compilador en el bucle (hasta dos rondas de reparacion con el diagnostico), el modelo alcanza 115 de 126 tareas del benchmark frente a 103 en primer intento. Util para herramientas de autocompletado o correccion de codigo Aether.
- Automatizacion de procesamiento de datos con TOON/JSON: el fine-tune esta especializado en tareas de procesamiento de datos TOON (13 de 14 en el suite hard de TOON), por lo que encaja en scripts de transformacion de datos generados automaticamente.
- Prototipado de contratos y efectos: la categoria de contratos es una de las mas fuertes de I9-F (38 de 40), lo que permite generar modulos con pre/postcondiciones para proyectos que adopten Aether como lenguaje de especificacion.
- Despliegue en hardware de consumo: al ser un GGUF Q6_K de 9,8 GB, cabe en una GPU de 12 GB y puede ejecutarse con llama.cpp u Ollama (el autor publica ademas una version int8 para Ollama), lo que permite usarlo en estaciones de trabajo sin datacenter.
- Generacion de codigo concurrente: el modelo produce codigo con `par` para concurrencia (37 de 40 en esa categoria), util para tareas de procesamiento paralelo de archivos o streams de datos.
- Evaluacion comparativa de fine-tunes: sirve como referencia reproducible (seed 42, temperatura 0, compilador en el bucle) para investigar tecnicas de especializacion de modelos en lenguajes de nicho.

## Benchmarks y rendimiento

Los resultados publicados por el autor corresponden al benchmark propio de Aether (126 tareas), con el compilador en el bucle y hasta dos rondas de reparacion, y al conjunto I9-F de 280 especificaciones abiertas (primer intento, sin reparaciones). Columnas: primer intento (tras reparacion).

| Suite | Tareas | v5 (este archivo) | v3, misma forma | Datos previos, seed 42 |
|---|---:|---:|---:|---:|
| core | 35 | 33 (35) | 33 (34) | 33 (35) |
| hard: TOON data processing | 14 | 13 (14) | 11 (13) | 12 (12) |
| hard: other | 5 | 4 (5) | 2 (2) | 3 (5) |
| algorithms | 19 | 19 (19) | 19 (19) | 19 (19) |
| **total principal** | **73** | **69 (73)** | 65 (68) | 67 (71) |
| held-out: surface | 15 | 10 (13) | 10 (14) | 11 (12) |
| held-out: algorithmic | 14 | 13 (14) | 12 (13) | 10 (10) |
| held-out: specification | 12 | 6 (9) | 6 (8) | 5 (8) |
| held-out: TOON / memory streams | 12 | 5 (6) | 3 (5) | 5 (6) |
| **total held-out** | **53** | **34 (42)** | 31 (40) | 31 (36) |
| **total** | **126** | **103 (115)** | 96 (108) | 98 (107) |

Resultados en I9-F (280 especificaciones abiertas, primer intento, sin reparaciones):

| Categoria | v5 | v3 | Datos previos, seed 42 |
|---|---:|---:|---:|
| text processing | 34 | 35 | 37 |
| records with methods | 39 | 40 | 39 |
| JSON and TOON | 35 | 37 | 35 |
| file effects | 27 | 12 | 16 |
| contracts | 38 | 31 | 29 |
| concurrency with `par` | 37 | 32 | 32 |
| numeric work | 30 | 32 | 34 |
| **total (de 280)** | **242** | 219 | 222 |

Notas del autor: frente a v3, la mejora tras reparacion es de +7 tareas (+5,6 puntos, intervalo de confianza al 95% [0,0, +11,1]). El punto debil son los suites held-out (34 de 53 en primer intento; TOON con streams de memoria, 5 de 12 incluso tras reparacion). Los resultados provienen de un unico entrenamiento con una sola seed. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~9,8 GB para el archivo GGUF Q6_K; el autor indica que cabe en una GPU de 12 GB. La version int8 del autor esta pensada para Ollama; el modelo fusionado sin cuantizar requiere mas memoria (no se especifica).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090). Para la version sin cuantizar o int8 se necesitaria mas VRAM (no disponible).
- Cabe en GPU de consumo: si, en modelos de 12 GB con la cuantizacion Q6_K.
- Opciones de despliegue: llama.cpp (formato nativo del archivo), Ollama (el autor publica una version int8 especifica), y cualquier runtime compatible con GGUF. No se mencionan vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether-GGUF (v5) | ~11,9 B | No disponible | 103 (115) de 126 en benchmark; 242 de 280 en I9-F | Apache 2.0 | GGUF Q6_K, 9,8 GB, cabe en 12 GB |
| Qwen4-35B-A3B-Aether-GGUF | 35 B totales (A3B, MoE) | No disponible | Por delante en benchmark y tareas frescas; nivelado en I9-F (242 de 280); por detras en formas 1.1/1.2 (76 de 124) | No disponible | GGUF, requiere GPU de 24 GB |
| Qwen3.8-Flash-Next-Aether-GGUF | No disponible (~100 GB) | No disponible | Superior en todos los tests segun el autor | No disponible | GGUF, ~100 GB |
| google/gemma-4-12B-it (base) | ~11,9 B | No disponible | Sin guia de ~14K tokens no conoce Aether; el Python del fine-tune v3 cayo de 109 a 68 de 126 frente al base | No disponible | Pesos originales del modelo base |

El autor advierte que Qwen3.8-Flash actua como juez en I9-F, lo que podria favorecer a los modelos Qwen en esa evaluacion. Para tareas distintas de Aether, recomienda usar el modelo base.

## Limitaciones y advertencias

- Es un especialista en Aether: el autor indica que para cualquier cosa que no sea Aether se use el modelo base. El rendimiento en Python no se midio para la v5; en la v3 cayo de 109 (125) a 68 (94) de 126 frente al modelo base sin entrenar.
- Punto debil en los suites held-out: 34 de 53 en primer intento y 5 de 12 en TOON con streams de memoria incluso tras reparacion. El autor recomienda mantener el compilador en el bucle.
- Los resultados provienen de un unico entrenamiento con una sola seed; en esta serie, dos seeds de la misma receta han escrito primeros programas distintos en 21 de 126 tareas, por lo que las diferencias pequenas describen estos pesos concretos y no la receta.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; al ser un fine-tune sobre un lenguaje nuevo, es esperable que genere construcciones Aether invalidas fuera de los patrones entrenados, de ahi la necesidad de validacion con el compilador.
- Idioma: solo ingles; no hay soporte multilingue declarado.
- Contexto: la longitud de contexto no esta disponible en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene su propia licencia que no se detalla en la informacion disponible; conviene verificar los terminos del modelo base antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente (creado el 15 de diciembre de 2026) sin validacion independiente de la comunidad.
- El benchmark y el conjunto I9-F son propios del autor; I9-F fue juzgado por modelos de la familia Qwen, lo que puede introducir sesgo en la comparativa con los modelos Qwen.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF
- Adaptador LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Modelo fusionado: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Version int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Hermano mayor Qwen4-35B-A3B: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Hermano mayor Qwen3.8-Flash-Next: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
