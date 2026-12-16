# emkey1/Gemma-4-12B-Aether-LoRA

## Resumen

Gemma-4-12B-Aether-LoRA es un adaptador LoRA (PEFT) desarrollado por el usuario emkey1 que especializa el modelo base google/gemma-4-12B-it en la generacion de programas en Aether, un lenguaje de programacion pequeno, de tipado estatico, con efectos explicitos (`fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. Aether es un lenguaje nuevo, por lo que los modelos generales no lo conocen; este fine-tune incorpora ese conocimiento en los pesos en lugar de requerir una guia de aproximadamente 14 000 tokens en cada prompt.

El repositorio contiene unicamente el adaptador LoRA (525 MB), no los pesos fusionados. La version actual es v5 (2026-12-15), entrenada sobre Aether 1.2, y sustituye a v3 (2026-11-08, Aether 1.0), que permanece accesible mediante el tag `v3`. El autor publica tambien variantes derivadas: GGUF de 6 bits, modelo fusionado e int8 para Ollama. Es el modelo mas pequeno de la familia Aether del autor y esta pensado para escenarios donde los fine-tunes mayores (Qwen4-35B-A3B-Aether, Qwen3.8-Flash-Next-Aether) no caben en el hardware disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer google/gemma-4-12B-it |
| Parametros totales | Adaptador de 525 MB; el modelo base tiene 12B (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye sin cuantizar; el autor publica GGUF Q6_K e int8 en repositorios separados |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF e int8 en repositorios derivados |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango acoplado al transformer google/gemma-4-12B-it. El autor no detalla en la informacion disponible el rango, el modulo objetivo ni los hiperparametros del LoRA. El entrenamiento se realizo sobre datos de Aether 1.2; la version v5 incorpora lotes de datos nuevos respecto a la version anterior. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion principal es de dominio: el adaptador internaliza la sintaxis y la semantica de Aether (bloques de efectos, contratos, registros con metodos, mapas tipados, API JSON/TOON) para que el modelo escriba programas correctos sin incluir una guia de ~14K tokens en el prompt. El autor advierte que el rendimiento en Python no se midio para v5; en v3 cayo de 109 (125) a 68 (94) de 126 tareas frente al base sin entrenar, lo que confirma que el adaptador es un especialista de dominio y no una mejora general.

## Capacidades

- Generacion de codigo en Aether: programas con contratos `@pre`/`@post`, bloques de efectos `fx { }`, registros con metodos, arrays y arrays 2D, mapas `Map[Text, T]` y API JSON/TOON.
- Generacion de texto conversacional en ingles (pipeline `text-generation`, tag `conversational`).
- Razonamiento algoritmico: 19 de 19 tareas de algoritmos resueltas en el primer intento en el benchmark del autor.
- Procesamiento de datos TOON: 13 de 14 tareas duras resueltas en el primer intento.
- Reparacion iterativa: el benchmark permite hasta dos rondas en las que el modelo ve el diagnostico del compilador y la salida observada; el modelo aprovecha esa senal para corregir programas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (vision, audio, modo thinking): no disponibles en la informacion proporcionada.

## Casos de uso

- Generacion de programas Aether sin guia en el prompt: el modelo escribe codigo Aether directamente, lo que elimina el coste de ~14 000 tokens de guia por peticion y reduce la latencia y el consumo de contexto en pipelines de generacion masiva.
- Asistente de programacion Aether en editor o IDE: integrado con el compilador Aether 1.2 para ciclos de reparacion automatica, el modelo corrige programas a partir del diagnostico del compilador; el benchmark muestra 115 de 126 tareas resueltas tras hasta dos rondas de reparacion.
- Generacion de procesadores de datos TOON/JSON: con 13 de 14 tareas duras de procesamiento TOON resueltas en el primer intento, es adecuado para tareas de transformacion y serializacion de datos estructurados en Aether.
- Despliegue en hardware limitado: al ser el modelo mas pequeno de la familia Aether (adaptador de 525 MB sobre un base de 12B; GGUF Q6_K e int8 publicados), permite ejecutar generacion de Aether en equipos donde los fine-tunes de Qwen (24 GB o ~100 GB) no caben.
- Generacion de algoritmos y especificaciones: 19 de 19 en algoritmos y 13 de 14 en algoritmos held-out en el primer intento; util para tareas de programacion con especificacion cerrada y salida verificable.
- Evaluacion y prototipado de lenguajes nuevos: como caso de estudio de especializacion mediante LoRA en un lenguaje de programacion recien creado, sirve para comparar el coste de fine-tuning frente a prompting con guia larga.
- Integracion en pipelines de CI con compilador en el bucle: el autor recomienda mantener el compilador en el circuito; el modelo encaja en un flujo que compile, ejecute y realimente diagnosticos antes de aceptar el programa.

## Benchmarks y rendimiento

Todos los resultados corresponden al GGUF Q6_K derivado de este adaptador (no al adaptador en si), servido con llama.cpp, sin guia en el prompt, temperatura 0, semilla 42 y una muestra por tarea. El benchmark principal permite hasta dos rondas de reparacion; el resto de pruebas solo cuenta el primer intento. Columnas: primer intento (tras reparacion).

| Suite | Tareas | v5 (este adaptador, GGUF) | v3, misma forma | Datos previos, semilla 42 |
|---|---:|---:|---:|---:|
| core | 35 | 33 (35) | 33 (34) | 33 (35) |
| hard: procesamiento de datos TOON | 14 | 13 (14) | 11 (13) | 12 (12) |
| hard: otros | 5 | 4 (5) | 2 (2) | 3 (5) |
| algoritmos | 19 | 19 (19) | 19 (19) | 19 (19) |
| **total principal** | **73** | **69 (73)** | 65 (68) | 67 (71) |
| held-out: superficie | 15 | 10 (13) | 10 (14) | 11 (12) |
| held-out: algoritmico | 14 | 13 (14) | 12 (13) | 10 (10) |
| held-out: especificacion | 12 | 6 (9) | 6 (8) | 5 (8) |
| held-out: TOON / flujos de memoria | 12 | 5 (6) | 3 (5) | 5 (6) |
| **total held-out** | **53** | **34 (42)** | 31 (40) | 31 (36) |
| **total** | **126** | **103 (115)** | 96 (108) | 98 (107) |

Frente a v3, en comparacion emparejada sobre las mismas tareas: +7 tareas tras reparacion (+5,6 puntos, intervalo de confianza del 95 % [0,0; +11,1]); 103 frente a 96 en primeros intentos.

Prueba I9-F (programas abiertos a partir de especificacion, primer intento, sin reparaciones ni guia): 280 especificaciones en siete categorias, escritas por DeepSeek V4.1 Flash y validadas por Mistral Large 3 y Qwen3.8-Flash. Resultados parciales publicados en la informacion disponible:

| Categoria | v5 | v3 | Datos previos, semilla 42 |
|---|---:|---:|---:|
| procesamiento de texto | 34 | 35 | 37 |
| registros con metodos | 39 | 40 | 39 |
| JSON y TOON | 35 | 37 | 35 |
| efectos de fichero | 27 | no disponible | no disponible |

El total de I9-F para v5 es 242 de 280 segun el texto de la model card. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El modelo base tiene 12B parametros; el adaptador LoRA ocupa 525 MB. El autor publica GGUF Q6_K e int8, lo que sugiere despliegues en GPU de consumo, pero no se indican cifras de VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: el autor indica que este modelo es la opcion para cuando los fine-tunes mayores no caben; el Qwen4-35B-A3B-Aether se asocia a una tarjeta de 24 GB y el Qwen3.8-Flash-Next-Aether a ~100 GB, pero no se especifica la GPU minima para este modelo.
- Opciones de despliegue: llama.cpp (usado en la evaluacion con GGUF Q6_K), Ollama (variante int8 publicada), PEFT sobre el base (adaptador), modelo fusionado publicado por el autor. vLLM y TGI: no disponibles en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether-LoRA (este) | 12B base + LoRA de 525 MB | no disponible | 103 (115) de 126 en benchmark principal; 242 de 280 en I9-F | Apache 2.0 | Adaptador, GGUF Q6_K, fusionado, int8 |
| Qwen4-35B-A3B-Aether | 35B totales / A3B activos | no disponible | Por delante en benchmark y tareas frescas; igual en I9-F (242 de 280); por detras en formas 1.1/1.2 (76 de 124) | no disponible | GGUF |
| Qwen3.8-Flash-Next-Aether | ~100 GB (tamano del fine-tune) | no disponible | Superior en todas las pruebas del benchmark | no disponible | GGUF |
| google/gemma-4-12B-it (base) | 12B | no disponible | No conoce Aether sin guia de ~14K tokens; en Python supera al fine-tune v3 (109 frente a 68 de 126) | no disponible | Hugging Face |

## Limitaciones y advertencias

- Especialista de dominio: el rendimiento en Python empeora respecto al base (en v3, de 109 a 68 de 126 tareas). Para cualquier tarea que no sea Aether, el autor recomienda usar el modelo base.
- Punto debil en las suites held-out: 34 de 53 en primer intento y solo 5 de 12 en TOON con flujos de memoria incluso tras reparacion. El autor recomienda mantener el compilador en el bucle.
- Los resultados publicados corresponden al GGUF Q6_K derivado, no al adaptador en si, que no fue evaluado.
- Una sola ejecucion de entrenamiento con una sola semilla respalda las cifras; en esta serie, dos semillas de la misma receta han escrito primeros programas distintos en 21 de 126 tareas, por lo que diferencias pequenas describen estos pesos concretos y no la receta.
- I9-F esta juzgado por Qwen3.8-Flash, lo que puede favorecer a los modelos Qwen en esa prueba.
- Solo ingles declarado; no hay datos de soporte multilingue.
- Riesgo de alucinacion en API y detalles del lenguaje Aether: no disponible en la informacion proporcionada, pero el autor enfatiza la verificacion con el compilador.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene su propia licencia, no disponible en la informacion proporcionada; conviene verificar sus terminos antes de uso comercial.
- El adaptador requiere cargar el modelo base; no es un modelo autonomo.

## Enlaces

- Adaptador LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- GGUF 6 bits: https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF
- Modelo fusionado: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Hermano mayor Qwen4-35B-A3B-Aether-GGUF: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Hermano mayor Qwen3.8-Flash-Next-Aether-GGUF: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
