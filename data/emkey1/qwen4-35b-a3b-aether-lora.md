# emkey1/Qwen4-35B-A3B-Aether-LoRA

## Resumen

Qwen4-35B-A3B-Aether-LoRA es un adaptador LoRA (PEFT) publicado por el usuario emkey1 sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) con 256 expertos enrutados y 8 activos por token. El adaptador especializa el modelo en la generacion de programas en Aether, un lenguaje de programacion pequeno, de tipado estatico, con efectos explicitos (`fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. El objetivo es que el modelo escriba Aether sin necesidad de incluir una guia del lenguaje de unos 14.000 tokens en cada prompt.

El modelo base almacena unos 57.000 millones de parametros, de los cuales aproximadamente 20.000 millones corresponden a una tabla de embeddings de n-gramas. El adaptador tiene un tamano de repositorio de 7,8 GB y se distribuye bajo licencia Apache 2.0. La model card indica que esta entrenado sobre Aether 1.2 (lenguaje 2026-12-08-11) y que es un especialista estricto: su rendimiento en Python no se ha medido y el autor recomienda usar el modelo base para cualquier tarea que no sea Aether.

La relevancia actual del adaptador reside en su enfoque de destilacion de conocimiento de un lenguaje nuevo en los pesos del modelo, evitando el coste en tokens de contexto de inyectar una guia completa en cada peticion. El autor publica resultados medidos con el compilador de Aether 1.2 sobre el GGUF de 4 bits derivado del adaptador, con 105 de 126 tareas resueltas en el primer intento y 120 de 126 tras rondas de reparacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE) sobre el modelo base Qwen4-35B-A3B; adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 57.000 millones en el modelo base (incluye unos 20.000 millones en una tabla de embeddings de n-gramas); el adaptador LoRA tiene 7,8 GB |
| Parametros activos | 8 de 256 expertos enrutados activos por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) publicado en el repositorio derivado; el adaptador se distribuye en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF de 4 bits en el repositorio emkey1/Qwen4-35B-A3B-Aether-GGUF |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un transformer de mezcla de expertos con 256 expertos enrutados de los que se activan 8 por token. El modelo base almacena aproximadamente 57.000 millones de parametros, de los cuales unos 20.000 millones pertenecen a una tabla de embeddings de n-gramas. El adaptador LoRA se entrena para inculcar en los pesos el conocimiento del lenguaje Aether que de otro modo requeriria una guia de unos 14.000 tokens en cada prompt.

El entrenamiento se realizo sobre Aether 1.2 (lenguaje 2026-12-08-11) durante tres epocas, con 975 pasos totales. Se conservaron los puntos de control al final de cada epoca y se libero el ultimo paso (975) siguiendo una regla fijada antes de la evaluacion: se compara cada punto de control en la forma en que se distribuye (GGUF de 4 bits servido por llama.cpp, sin guia) y se publica el mas reciente que no pierde frente a uno anterior en los conjuntos principales. Los datos de entrenamiento se destilaron a partir de pares de tareas con una rotacion de categorias, y los conjuntos held-out nunca se usaron para escribir datos de entrenamiento ni para minar fallos. La model card no detalla el numero total de tokens de entrenamiento ni la composicion completa del dataset, ni menciona tecnicas de RLHF o DPO.

## Capacidades

- Generacion de programas en Aether sin guia del lenguaje en el prompt: efectos explicitos, contratos, registros con metodos, arrays y arrays bidimensionales, mapas y API de JSON/TOON.
- Procesamiento de datos TOON y flujos de memoria (memory streams), con 12 de 14 tareas resueltas en el primer intento en el conjunto hard de TOON.
- Razonamiento algoritmico: 19 de 19 tareas del conjunto de algoritmos resueltas en el primer intento.
- Reparacion iterativa de codigo: el modelo puede usar los diagnosticos del compilador y la salida observada para corregir programas en hasta dos rondas de reparacion.
- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Capacidad multilingue limitada al ingles segun la model card.
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de codigo Aether en produccion: el adaptador escribe programas en Aether sin necesidad de incluir la guia del lenguaje en el prompt, lo que reduce el consumo de tokens de contexto y simplifica la integracion en pipelines de generacion de codigo.
- Asistentes de programacion especializados: integrado en un IDE o en un servicio de autocompletado, el modelo puede generar funciones y modulos Aether completos a partir de descripciones en lenguaje natural.
- Reparacion automatica de codigo: el modelo puede recibir el diagnostico del compilador de Aether 1.2 y la salida observada para corregir programas defectuosos en rondas de reparacion, lo que lo hace adecuado para bucles de CI/CD con compilacion y test automatizados.
- Procesamiento de datos TOON: el modelo resuelve tareas de procesamiento de datos TOON (12 de 14 en el primer intento en el conjunto hard), por lo que puede emplearse en pipelines de transformacion y validacion de datos estructurados.
- Generacion de codigo algoritmico: con 19 de 19 tareas de algoritmos resueltas en el primer intento, es adecuado para generar implementaciones de algoritmos en Aether en entornos educativos o de prototipado.
- Migracion o traduccion de especificaciones a Aether: dado su conocimiento del lenguaje y de sus contratos y efectos, puede emplearse para convertir especificaciones formales o pseudocodigo en programas Aether con contratos `@pre` / `@post`.
- Evaluacion y ensenanza del lenguaje Aether: al ser un especialista entrenado sobre Aether 1.2, puede usarse como referencia para generar ejemplos y soluciones de referencia en entornos de formacion.

## Benchmarks y rendimiento

Los resultados se midieron sin guia en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion con el compilador de Aether 1.2. Todas las cifras corresponden al GGUF de 4 bits (Q4_K_M) derivado del adaptador y servido por llama.cpp; el adaptador por si solo no se evaluo. La columna muestra el primer intento y, entre parentesis, el resultado tras reparacion.

| Conjunto | Tareas | Primer intento (tras reparacion) |
|---|---:|---:|
| core | 35 | 35 (35) |
| hard: procesamiento de datos TOON | 14 | 12 (13) |
| hard: otros | 5 | 4 (4) |
| algoritmos | 19 | 19 (19) |
| **total principal** | **73** | **70 (71)** |
| held-out: superficie | 15 | 12 (14) |
| held-out: algoritmico | 14 | 9 (12) |
| held-out: especificacion | 12 | 9 (12) |
| held-out: TOON / memory streams | 12 | 5 (11) |
| **total held-out** | **53** | **35 (49)** |
| **total** | **126** | **105 (120)** |

En 196 tareas nuevas no vistas en entrenamiento, solo primer intento y sin guia, el GGUF derivado del adaptador resolvio 183. El autor senala que estas tareas son cercanas a los pares de entrenamiento y que el benchmark anterior es la prueba mas dura.

Comparacion con otros fine-tunes de la misma serie, con el mismo compilador y sin guia:

| Modelo | Total (126) |
|---|---:|
| Qwen3.8-Flash-Next-Aether (GGUF 4 bits, 101,7 GB) | 102 (122) |
| Qwen3.8-Flash-Next-Aether (adaptador) | 107 (123) |
| Qwen3.8-27B-Aether | 106 (123) |
| Qwen3.6-35B-A3B-Aether (int8) | 102 (111) |
| **Qwen4-35B-A3B-Aether-LoRA (GGUF 4 bits)** | **105 (120)** |

Seleccion de punto de control:

| Punto de control | Conjuntos principales (73) | Conjuntos held-out (53) | Total (126) |
|---|---:|---:|---:|
| fin de epoca 1 (paso 325) | 64 (69) | 28 (40) | 92 (109) |
| fin de epoca 2 (paso 650) | 68 (73) | 37 (44) | 105 (117) |
| ultimo paso (975), publicado | 70 (71) | 35 (49) | 105 (120) |

El autor advierte que las cifras provienen de una sola ejecucion de entrenamiento con una sola semilla, y que en esta serie una segunda semilla ha desplazado los resultados held-out en varias tareas, por lo que las diferencias pequenas describen este conjunto de pesos y no la receta. Las columnas de referencia (modelo base con y sin guia, GGUF con guia y base escribiendo Python) seguian midiendose en la fecha de la model card (2026-12-11).

## Requisitos de hardware

- El GGUF de 4 bits esta disenado para tarjetas graficas de 24 GB de VRAM, que es la forma en que se midieron todas las puntuaciones.
- El adaptador LoRA en safetensors ocupa 7,8 GB y requiere cargar el modelo base Qwen4-35B-A3B, de aproximadamente 57.000 millones de parametros.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; el requisito declarado es una GPU de 24 GB para el GGUF de 4 bits.
- Cabe en GPU de consumo con 24 GB de VRAM (por ejemplo, la clase de las RTX 4090) usando el GGUF de 4 bits; para el adaptador sobre el modelo base en 16 bits se necesita mucha mas memoria, no cuantificada en la model card.
- Opciones de despliegue: llama.cpp para el GGUF de 4 bits (usado en la evaluacion); PEFT para cargar el adaptador sobre el modelo base. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado (126 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aether-LoRA (GGUF 4 bits) | ~57B en el base (adaptador 7,8 GB) | no disponible | 105 (120) | apache-2.0 | Hugging Face (adaptador y GGUF) |
| Qwen3.8-Flash-Next-Aether | no disponible | no disponible | 102 (122) como GGUF 4 bits de 101,7 GB; 107 (123) como adaptador | no disponible | Hugging Face (GGUF) |
| Qwen3.8-27B-Aether | 27B (segun nombre) | no disponible | 106 (123) | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-Aether | ~35B (segun nombre) | no disponible | 102 (111) a int8 | no disponible | Hugging Face |

El autor senala que el GGUF derivado de este adaptador esta a la altura de los otros fine-tunes de la serie con aproximadamente un tercio del tamano del archivo de Flash-Next, y que unas pocas tareas de diferencia sobre 126 no separan dos modelos.

## Limitaciones y advertencias

- Es un especialista estricto en Aether: su rendimiento en Python no se ha medido y el autor recomienda usar el modelo base para cualquier tarea que no sea Aether.
- El punto debil son los primeros intentos en los conjuntos held-out: 35 de 53, y 5 de 12 en las tareas de TOON y memory streams; la reparacion eleva el total held-out a 49, por lo que conviene mantener el compilador en el bucle.
- Los resultados provienen de una sola ejecucion de entrenamiento con una sola semilla; en esta serie una segunda semilla ha desplazado los resultados held-out en varias tareas.
- No se evaluo el adaptador por si solo ni sobre una carga de 4 o 16 bits del modelo base, ni el modelo fusionado en 16 bits; todas las cifras corresponden al GGUF Q4_K_M de 4 bits servido por llama.cpp.
- Las columnas de referencia frente al modelo base no estaban disponibles en la fecha de publicacion de la model card.
- Idioma limitado al ingles segun la model card.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia Apache 2.0, que permite uso comercial; no se detallan restricciones adicionales.
- El modelo base es de gran tamano (aproximadamente 57.000 millones de parametros), lo que limita su despliegue a entornos con recursos suficientes.

## Enlaces

- Adaptador LoRA: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-LoRA
- GGUF de 4 bits: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
- Otro fine-tune de la serie (GGUF): https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Otro fine-tune de la serie: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Otro fine-tune de la serie: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
