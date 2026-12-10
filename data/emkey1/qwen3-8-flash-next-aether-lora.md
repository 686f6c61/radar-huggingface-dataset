# emkey1/Qwen3.8-Flash-Next-Aether-LoRA

## Resumen

Qwen3.8-Flash-Next-Aether-LoRA es un adaptador LoRA de tipo PEFT publicado por el usuario emkey1 sobre el modelo base Qwen/Qwen3.8-Flash-Next. Su propósito es enseñar al modelo a escribir programas en Aether, un lenguaje de programación pequeño, de tipado estático, con efectos explícitos (bloques `fx { }`), contratos (`@pre` / `@post`), registros con métodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. Aether es un lenguaje nuevo, por lo que los modelos generalistas no lo conocen; el adaptador internaliza en los pesos el conocimiento que de otro modo requeriría un manual de unos 14.600 tokens en cada prompt.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 512 expertos enrutados y 10 activos por token, con aproximadamente 180.000 millones de parámetros almacenados, de los cuales unos 51.000 millones corresponden a una tabla de embeddings de n-gramas. El adaptador en sí pesa 5,7 GB y se entrenó y evaluó con el release FP8 del base cargado a 4 bits mediante Unsloth. Está entrenado sobre Aether 1.2 (lenguaje 2026-12-08-11).

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un especialista de dominio entrenado para un único lenguaje. El autor advierte explícitamente que su rendimiento en Python no se midió y que los fine-tunes anteriores de la serie perdieron buena parte de esa capacidad, por lo que recomienda usar el modelo base para cualquier tarea que no sea Aether. La licencia es qwen-community-1.0, heredada del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; adaptador LoRA (PEFT) sobre Qwen3.8-Flash-Next |
| Parametros totales | ~180.000 millones en el modelo base (51.000 millones en tabla de embeddings de n-gramas); adaptador LoRA de 5,7 GB |
| Parametros activos | 10 de 512 expertos enrutados activos por token (número total de parámetros activos no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (GGUF para llama.cpp, publicado en repo separado); FP8 en el release del base; int8 mencionado para fine-tunes previos de la serie |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (adaptador PEFT); GGUF 4 bits en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-Flash-Next, un modelo de mezcla de expertos con 512 expertos enrutados y 10 activos por token. El adaptador LoRA se entrenó y evaluó con el release FP8 del base cargado a 4 bits mediante Unsloth, y el adaptador se adjuntó sobre esa carga; el autor indica explícitamente que el adaptador no se evaluó sobre una carga de 16 bits del base. El fine-tune se realizó sobre Aether 1.2 (identificador de lenguaje 2026-12-08-11) y el objetivo era que el modelo escribiera programas Aether sin manual en el prompt.

El conjunto de evaluación incluye suites principales (core, hard: procesamiento de datos TOON, hard: otros, algoritmos) y suites held-out (superficie, algorítmica, especificación, TOON/flujos de memoria) que, según el autor, nunca se usaron para escribir datos de entrenamiento ni para minar fallos, y no participaron en la elección del checkpoint. La evaluación usó temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparación en las que el modelo ve el diagnóstico del compilador y la salida observada. El autor señala que los resultados provienen de una única ejecución de entrenamiento con una sola semilla, y que en esta serie una segunda semilla ha movido los resultados held-out varios tasks, por lo que las diferencias pequeñas describen este conjunto de pesos y no la receta.

## Capacidades

- Generación de código en Aether: escribe programas con efectos explícitos, contratos, registros con métodos, arrays y arrays bidimensionales, mapas y uso de la API JSON/TOON.
- Generación de código sin manual en el prompt: el conocimiento del lenguaje está en los pesos, lo que elimina la necesidad de inyectar ~14.600 tokens de guía en cada petición.
- Reparación guiada por compilador: aprovecha los diagnósticos del compilador de Aether y la salida observada para corregir programas en rondas de reparación.
- Procesamiento de datos TOON: resuelve tareas de la suite hard: TOON data processing con 14 de 14 tras reparación.
- Algoritmos: resuelve las 19 tareas de la suite de algoritmos (19 de 19 tras reparación).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado; el resto no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de programas Aether en pipelines de compilación: el adaptador escribe código Aether directamente y el compilador actúa como verificador; encaja en flujos donde cada programa generado se compila y, si falla, se reintenta con el diagnóstico. El autor recomienda mantener el compilador en el bucle porque la reparación cierra la mayor parte de la brecha en los held-out.
- Migración o traducción de especificaciones a Aether: dado que el modelo entiende contratos `@pre`/`@post` y bloques `fx { }`, puede generar implementaciones a partir de especificaciones formales, útil en entornos donde se exige verificación de precondiciones y postcondiciones.
- Procesamiento de datos TOON: la suite hard: TOON data processing se resuelve al 100 % tras reparación, por lo que el modelo sirve para tareas de transformación y serialización de datos en formato TOON dentro de herramientas internas.
- Generación de código algorítmico en Aether: la suite de algoritmos se resuelve al completo (19 de 19 tras reparación), lo que lo hace adecuado para prototipar estructuras de datos y algoritmos en este lenguaje.
- Asistente de desarrollo para un lenguaje interno: si un equipo adopta Aether, el adaptador puede servir como autocompletado o generador de fragmentos en el editor, con el compilador como red de seguridad.
- Evaluación de modelos sobre lenguajes nuevos: el adaptador y sus suites sirven como referencia para medir cuánto conocimiento de un lenguaje se puede inyectar con LoRA frente a la alternativa de incluir una guía larga en el prompt.
- Despliegue local con GGUF 4 bits: el repo GGUF separado permite ejecutar el modelo fusionado y cuantizado en llama.cpp, con un coste medido de cinco primeros intentos y una tarea reparada por debajo del adaptador en las suites principales.

## Benchmarks y rendimiento

Resultados del autor, temperatura 0, semilla 42, una muestra por tarea, hasta dos rondas de reparación. Columnas: primer intento (tras reparación).

| Suite | Tareas | Base sin guía | Adaptador sin guía | GGUF 4 bits sin guía | Base + guía | Adaptador + guía | Base escribiendo Python |
|---|---:|---:|---:|---:|---:|---:|---:|
| core | 35 | 0 (6) | 33 (35) | 33 (35) | 34 (35) | 33 (35) | 31 (33) |
| hard: TOON data processing | 14 | 0 (0) | 14 (14) | 14 (14) | 13 (14) | 14 (14) | 12 (13) |
| hard: otros | 5 | 0 (1) | 4 (5) | 4 (4) | 5 (5) | 4 (5) | 5 (5) |
| algorithms | 19 | 0 (5) | 19 (19) | 18 (19) | 18 (19) | 18 (19) | 19 (19) |
| total principal | 73 | 0 (12) | 70 (73) | 69 (72) | 70 (73) | 69 (73) | 67 (70) |
| held-out: surface | 15 | 0 (0) | 13 (14) | 10 (13) | 15 (15) | 15 (15) | 14 (15) |
| held-out: algorithmic | 14 | 0 (0) | 9 (13) | 9 (13) | 12 (13) | 14 (14) | 13 (14) |
| held-out: specification | 12 | 0 (1) | 8 (11) | 8 (12) | 11 (11) | 10 (12) | 10 (12) |
| held-out: TOON / memory streams | 12 | 0 (0) | 7 (12) | 6 (12) | 11 (12) | 8 (11) | 11 (12) |
| total held-out | 53 | 0 (1) | 37 (50) | 33 (50) | 49 (51) | 47 (52) | 48 (53) |
| total | 126 | 0 (13) | 107 (123) | 102 (122) | 119 (124) | 116 (125) | 115 (123) |

Datos adicionales aportados por el autor:

- Tras reparación y sin guía, resuelve 123 de 126 tareas. El base escribiendo Python resuelve 123 y el base escribiendo Aether con guía en cada prompt resuelve 124. En primer intento el adaptador queda por detrás de ambos: 107 frente a 115 y 119.
- El punto débil son los primeros intentos en las suites held-out: 37 de 53, frente a 49 del base con guía.
- Con la guía en el prompt, el adaptador obtiene 116 (125), a la par que el base con guía 119 (124); la guía eleva sus primeros intentos held-out de 37 a 47 de 53 y no cambia nada en las suites principales.
- El GGUF 4 bits queda cinco primeros intentos y una tarea reparada por debajo del adaptador. En las suites principales la diferencia pareada es de -1,4 puntos con intervalo del 95 % de [-6,9, +2,7], y en las tareas frescas de -2,6 puntos [-6,1, +1,0].
- Frente a fine-tunes anteriores de la serie, reevaluados con el mismo compilador y sin guía: Qwen3.8-27B-Aether 106 (123) y Qwen3.6-35B-A3B-Aether en int8 102 (111). El adaptador está a la par del 27B, no por delante.
- En 196 tareas frescas no vistas en entrenamiento, solo primer intento y sin guía: el adaptador resuelve 188 y el base escribiendo Python resuelve 189 (diferencia pareada de 7 tareas, según el texto truncado de la model card).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El adaptador solo pesa 5,7 GB, pero requiere cargar el modelo base MoE de ~180.000 millones de parámetros almacenados; el autor lo ejecutó con el release FP8 del base cargado a 4 bits mediante Unsloth.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del base (MoE de ~180B almacenados), no es un modelo apto para GPU de consumo en precisión completa.
- ¿Cabe en GPU de consumo? El adaptador por sí solo no basta; el GGUF 4 bits del repo separado está pensado para llama.cpp y es la vía más sencilla para ejecución local según el autor, aunque no se especifican requisitos de VRAM.
- Opciones de despliegue: PEFT sobre el base (con Unsloth para la carga a 4 bits), llama.cpp con el GGUF 4 bits. vLLM, TGI y Ollama no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Aether (total, sin guía) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Aether-LoRA (este) | Base MoE ~180B almacenados; adaptador 5,7 GB | no disponible | 107 (123) | qwen-community-1.0 | Hugging Face, adaptador PEFT |
| Qwen3.8-27B-Aether | 27B (según nombre) | no disponible | 106 (123) | no disponible | Hugging Face |
| Qwen3.6-35B-A3B-Aether (int8) | 35B totales, 3B activos (según nombre) | no disponible | 102 (111) | no disponible | Hugging Face |
| Qwen/Qwen3.8-Flash-Next (base sin guía) | MoE ~180B almacenados | no disponible | 0 (12) | qwen-community-1.0 | Hugging Face |

El autor indica que este adaptador está a la par del 27B, no por delante, y que el base sin guía no resuelve prácticamente ninguna tarea en primer intento (0 de 126).

## Limitaciones y advertencias

- Es un especialista de Aether: el autor advierte que su Python no se midió y que los fine-tunes anteriores de la serie perdieron buena parte de esa capacidad; para cualquier tarea que no sea Aether recomienda usar el modelo base.
- Punto débil en primeros intentos sobre tareas held-out: 37 de 53 sin guía, frente a 49 del base con guía. La reparación con compilador cierra la mayor parte de la brecha, por lo que en producción conviene mantener el compilador en el bucle.
- Los resultados provienen de una única ejecución de entrenamiento con una sola semilla; en esta serie una segunda semilla ha movido los resultados held-out varios tasks, así que las diferencias pequeñas describen este conjunto de pesos y no la receta.
- El adaptador se evaluó únicamente sobre una carga a 4 bits del release FP8 del base con Unsloth; no se evaluó sobre una carga de 16 bits.
- El GGUF 4 bits pierde rendimiento respecto al adaptador: cinco primeros intentos y una tarea reparada menos, con una diferencia pareada de -1,4 puntos en las suites principales y -2,6 en las tareas frescas (intervalos que incluyen el cero).
- Solo se declara inglés como idioma soportado.
- Licencia qwen-community-1.0 (etiquetada como "other"): conviene revisar los términos del modelo base antes de uso comercial; no se detallan restricciones en la información disponible.
- Riesgo de alucinación y sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-LoRA
- GGUF 4 bits: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Fine-tune previo Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Fine-tune previo Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
