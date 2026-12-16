# emkey1/Gemma-4-12B-Aether-int8

## Resumen
Gemma-4-12B-Aether-int8 es una cuantizacion en 8 bits del fine-tune Gemma-4-12B-Aether, un ajuste LoRA de google/gemma-4-12B-it orientado a generar programas en Aether, un lenguaje de programacion pequeno, estaticamente tipado, con efectos explicitos (`fx { }`), contratos (`@pre`/`@post`), registros con metodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. Lo desarrolla el autor emkey1 y se distribuye con licencia Apache 2.0.

El valor del modelo es que Aether es un lenguaje nuevo que los modelos generales no conocen: sin un guia de ~14K tokens en el prompt, un modelo base fuerte rinde peor. Este fine-tune internaliza ese conocimiento en los pesos, de modo que el modelo escribe programas Aether sin guia en el prompt. Esta version concreta (v5, 2026-12-15) se entrena sobre Aether 1.2 y sustituye a la v3 (Aether 1.0), que permanece en el repositorio bajo el tag `v3`.

Es relevante ahora porque ocupa el extremo pequeno de una familia de fine-tunes Aether (junto a Qwen4-35B-A3B-Aether y Qwen3.8-Flash-Next-Aether) y porque esta empaquetado como int8 para Ollama sobre Apple Silicon (descarga de 12,8 GB), con una alternativa GGUF de 6 bits para llama.cpp en otro hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune LoRA de google/gemma-4-12B-it; tag `gemma4_unified`) |
| Parametros totales | no disponible (el nombre indica 12B, dato no verificado) |
| Parametros activos | no aplica (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (este repo, 8 bits); GGUF de 6 bits en repo hermano |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en layout MLX (libreria mlx); GGUF en el repo hermano |

## Arquitectura y entrenamiento
No se detalla la arquitectura interna en la informacion disponible. Se sabe que el modelo es un ajuste LoRA de google/gemma-4-12B-it, fusionado posteriormente, y que la cuantizacion int8 se aplica sobre los tensores resultantes en layout MLX estandar. El repo hermano ofrece la version GGUF de 6 bits generada a partir de los mismos pesos fusionados.

El entrenamiento de la v5 se realizo sobre Aether 1.2. Frente a la v3 (Aether 1.0), la v5 resuelve 21 especificaciones de programa abiertas mas de 280 y mejora en tareas de benchmark. La seleccion de la release se hizo con dos reglas fijadas antes de conocer las puntuaciones, comparando la v5 con una ejecucion no publicada con semilla 42 del mismo receta sobre datos anteriores; se libera el ultimo paso de entrenamiento. Las cifras provienen de una unica ejecucion de entrenamiento con una sola semilla, y el autor advierte que dos semillas de una misma receta han producido primeros programas distintos en 21 de 126 tareas.

## Capacidades
- Generacion de codigo en Aether: escribe programas con efectos explicitos, contratos `@pre`/`@post`, registros con metodos, arrays, arrays 2-D, mapas y la API JSON/TOON sin guia de lenguaje en el prompt.
- Razonamiento de especificaciones: traduce especificaciones abiertas a programas ejecutables (evaluado en la suite I9-F de 280 especificaciones congeladas antes de evaluar).
- Reparacion iterativa: capacidad demostrada de corregir programas tras ver el diagnostico del compilador y la salida observada (hasta dos rondas de reparacion en las evaluaciones).
- Procesamiento de datos TOON: suite especifica de "TOON data processing" con 14/14 en primer intento y 14/14 tras reparacion.
- Algoritmia: 19/19 en la suite de algoritmos, tanto en primer intento como tras reparacion.
- Capacidades multilingues: limitadas al ingles segun la metadata (`en`).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Generacion de Python: no medida para esta version; el autor reporta que en la v3 cayo de 109 (125) a 68 (94) de 126 frente al base sin entrenar.

## Casos de uso
- Generacion de programas Aether en pipelines de desarrollo: el modelo escribe codigo Aether directamente desde una especificacion en lenguaje natural, sin necesidad de inyectar el guia de ~14K tokens en cada prompt, lo que reduce el coste de contexto y simplifica la integracion en herramientas de autoria.
- Reparacion automatica de codigo Aether en CI: dado un fallo del compilador Aether 1.2 y la salida observada, el modelo puede generar una segunda version del programa; el autor reporta mejoras sustanciales tras hasta dos rondas de reparacion (por ejemplo, de 104 a 115 tareas resueltas de 126 en el total).
- Procesamiento de datos TOON: tareas de transformacion y manipulacion de datos en formato TOON, donde el modelo obtiene 14/14 en primer intento en la suite especifica.
- Algoritmia en Aether: implementacion de algoritmos (19/19 en la suite correspondiente), util para generar ejercicios, pruebas o componentes de biblioteca.
- Asistencia en entornos Apple Silicon con Ollama: el formato int8 y el tamano de descarga (12,8 GB) permiten servir el modelo localmente en un Mac con Apple Silicon mediante Ollama, sin cuantizacion adicional.
- Evaluacion de especificaciones formales: el modelo maneja contratos `@pre`/`@post` y efectos `fx { }`, adecuado para prototipar codigo con anotaciones formales a partir de descripciones.
- Generacion de programas con efectos de fichero: la v5 mejora especialmente en efectos de fichero (27 de 40 frente a 12 de la v3), util para tareas que requieren lectura/escritura de archivos en Aether.

## Benchmarks y rendimiento
Resultados del modelo int8 servido por Ollama, sin guia en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion, evaluados con el compilador Aether 1.2 (lenguaje 2026-12-08-11). Columnas: primer intento (tras reparacion).

| Suite | Tareas | Este modelo, int8 | v5, GGUF 6-bit | v3, GGUF 6-bit |
|---|---:|---:|---:|---:|
| core | 35 | 34 (35) | 33 (35) | 33 (34) |
| hard: TOON data processing | 14 | 14 (14) | 13 (14) | 11 (13) |
| hard: other | 5 | 4 (4) | 4 (5) | 2 (2) |
| algorithms | 19 | 19 (19) | 19 (19) | 19 (19) |
| **total principal** | **73** | **71 (72)** | 69 (73) | 65 (68) |
| held-out: surface | 15 | 11 (15) | 10 (13) | 10 (14) |
| held-out: algorithmic | 14 | 13 (14) | 13 (14) | 12 (13) |
| held-out: specification | 12 | 6 (10) | 6 (9) | 6 (8) |
| held-out: TOON / memory streams | 12 | 3 (4) | 5 (6) | 3 (5) |
| **total held-out** | **53** | **33 (43)** | 34 (42) | 31 (40) |
| **total** | **126** | **104 (115)** | 103 (115) | 96 (108) |

Otras pruebas realizadas sobre el GGUF de 6 bits (mismos pesos fusionados, no sobre este archivo):
- Programas abiertos (I9-F): 240 de 280 frente a 219 de la v3 (+7,5 puntos, intervalo del 95 % [+2,5, +12,5]).
- Formas Aether 1.1 y 1.2: 87 de 124 frente a 79 de la v3 (+6,5 puntos, [-1,6, +14,5]).
- Tareas frescas: 737 de 826 frente a 714 de la v3 (+2,8 puntos, [+0,5, +5,1]).

El autor senala que 8 bits y 6 bits estan al mismo nivel (9 primeros intentos difieren, 5 a 4; 6 tareas reparadas, 3 cada uno), aunque ambos difieren tambien en el stack de servicio. Frente a la v3, los primeros intentos favorecen a la v5 en 11 tareas a 3, y tras reparacion 9 a 2.

## Requisitos de hardware
- Descarga en int8: 12,8 GB segun la model card (el repositorio ocupa 51,1 GB, probablemente por incluir otras revisiones o ficheros).
- VRAM estimada para inferencia: no disponible de forma explicita; el autor indica que el int8 esta pensado para Ollama en Apple Silicon, y que en otro hardware se use el GGUF de 6 bits con llama.cpp.
- GPU recomendadas: no disponible. La model card menciona que el fine-tune hermano Qwen4-35B-A3B-Aether cabe en una tarjeta de 24 GB, pero no detalla requisitos de este modelo.
- Cabe en GPU consumer: no disponible de forma explicita; por tamano de descarga (12,8 GB) seria compatible con GPUs consumer de 16 GB o mas, pero no se confirma en la informacion.
- Opciones de despliegue: Ollama (formato int8 para Apple Silicon); llama.cpp con el GGUF de 6 bits en otro hardware.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether-int8 (este) | no disponible (nombre: 12B) | no disponible | 104 (115) de 126 en total | Apache 2.0 | Hugging Face, Ollama |
| Qwen4-35B-A3B-Aether | no disponible | no disponible | Por delante en benchmark y tareas frescas; empate en I9-F (242/280); por detras en formas 1.1/1.2 (76/124) | no disponible | Repo hermano GGUF |
| Qwen3.8-Flash-Next-Aether | no disponible | no disponible | Puntuacion superior en todas las pruebas; ~100 GB | no disponible | Repo hermano GGUF |
| google/gemma-4-12B-it (base) | 12B (segun nombre) | no disponible | No conoce Aether sin guia de ~14K tokens en prompt; Python 109 (125) de 126 en v3 | no disponible | Hugging Face |

## Limitaciones y advertencias
- Es un especialista en Aether: el autor recomienda usar el modelo base para cualquier tarea que no sea Aether. El rendimiento en Python no se midio para esta version y en la v3 cayo de 109 (125) a 68 (94) de 126 frente al base sin entrenar.
- Punto debil en las suites held-out: 33 primeros intentos de 53, y TOON con memory streams solo 3 de 12 (4 tras reparacion). El autor recomienda mantener el compilador en el bucle.
- Las cifras provienen de una unica ejecucion de entrenamiento con una sola semilla; el autor advierte que dos semillas de la misma receta han producido primeros programas distintos en 21 de 126 tareas, por lo que las diferencias pequenas describen este conjunto de pesos y no la receta.
- El juez de la suite I9-F es Qwen3.8-Flash, lo que puede favorecer a los modelos Qwen en esa prueba.
- Idiomas: solo ingles segun la metadata; no se declara soporte multilingue.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base google/gemma-4-12B-it puede tener sus propias condiciones que conviene revisar.
- No se dispone de datos sobre tool calling, agentes, modo thinking, vision, contexto maximo ni sesgos conocidos.
- El modelo esta pensado para Aether 1.2; la v3 (Aether 1.0) permanece en el repositorio bajo el tag `v3`.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- GGUF 6-bit: https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF
- Adapter LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Modelo fusionado: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Hermano Qwen4-35B-A3B-Aether-GGUF: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Hermano Qwen3.8-Flash-Next-Aether-GGUF: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio Aether: https://github.com/emkey1/aether
