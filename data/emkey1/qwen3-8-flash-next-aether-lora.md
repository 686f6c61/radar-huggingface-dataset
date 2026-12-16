# emkey1/Qwen3.8-Flash-Next-Aether-LoRA

## Resumen

Qwen3.8-Flash-Next-Aether-LoRA es un adaptador LoRA (PEFT) publicado por el usuario emkey1 sobre el modelo base Qwen/Qwen3.8-Flash-Next, un transformer de mezcla de expertos (MoE) con 512 expertos enrutados, 10 activos por token y aproximadamente 180 000 millones de parametros almacenados, de los cuales 51 000 millones corresponden a una tabla de embeddings de n-gramas. El adaptador ensena al modelo a escribir programas en Aether, un lenguaje de programacion pequeno y tipado estaticamente con efectos explicitos, contratos y API integrada de JSON/TOON, sin necesidad de incluir una guia del lenguaje en el prompt.

El problema que resuelve es concreto: Aether es un lenguaje nuevo que los modelos generales no conocen, y aunque un modelo base fuerte puede generar codigo correcto con una guia de unos 14 600 tokens en cada prompt, ese coste de contexto es inviable en produccion. Este fine-tune internaliza ese conocimiento en los pesos. La version v2 (2026-12-15) se entrena sobre Aether 1.2 y sustituye a la v1 del 2026-12-10, que sigue disponible bajo la etiqueta `v1`.

Es relevante ahora porque demuestra un patron util para lenguajes y DSLs de nicho: adaptadores LoRA pequenos (5,7 GB) sobre bases MoE grandes que igualan o superan al modelo base guiado, con la salvedad de que es un especialista puro en Aether y su rendimiento en Python no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer; 512 expertos enrutados, 10 activos por token |
| Parametros totales | ~180 000 millones almacenados en el modelo base (51 000 millones en una tabla de embeddings de n-gramas); adaptador LoRA de 5,7 GB |
| Parametros activos | ~51 000 millones (10 de 512 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GGUF publicado en repositorio hermano; el adaptador se distribuye en safetensors (PEFT) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `qwen-community-1.0` (etiquetada como `other` en la model card) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF 4-bit en repositorio separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de gran escala con 512 expertos enrutados y 10 activos por token, lo que situa los parametros activos en torno a 51 000 millones. El adaptador es un LoRA de 5,7 GB entrenado con PEFT sobre ese base, y el autor publica ademas una version 4-bit en GGUF que resulta de fusionar el adaptador con el base y cuantizar; todas las puntuaciones de la v2 corresponden a ese GGUF, no al adaptador aislado.

El entrenamiento es un fine-tune de una sola ejecucion con una sola semilla sobre datos de Aether 1.2 (lenguaje 2026-12-08-11). La v2 amplia el recetario de la v1 con las formas que anadieron Aether 1.1 y 1.2 y con mas programas que usan `par`, ida y vuelta de ficheros, metodos de registro, contratos y navegacion JSON/TOON. No se mencionan RLHF ni DPO. El autor advierte que en esta serie dos semillas de una misma receta han escrito primeros programas distintos en 21 de 126 tareas, por lo que las diferencias pequenas describen este conjunto de pesos concreto y no la receta.

## Capacidades

- Generacion de codigo en Aether: escribe programas con efectos explicitos (`fx { }`), contratos (`@pre` / `@post`), registros con metodos, arrays y arrays 2D, mapas (`Map[Text, T]`) y la API integrada de JSON/TOON.
- Generacion de codigo sin guia del lenguaje en el prompt: el conocimiento de Aether esta en los pesos.
- Reparacion iterativa: el modelo aprovecha el diagnostico del compilador y la salida observada para corregir programas, con hasta dos rondas de reparacion en la evaluacion.
- Procesamiento de datos TOON y flujos de memoria en streaming.
- Algoritmia general: la suite de algoritmos obtiene 19 de 19 en primera tentativa.
- Conversacional y generacion de texto (pipeline `text-generation`).
- No hay evidencia de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Generacion de codigo Aether en produccion: el modelo escribe programas completos sin guia en el prompt, lo que elimina el coste de ~14 600 tokens de contexto por peticion que exige el modelo base guiado. Adecuado para pipelines que generan y compilan codigo Aether de forma automatizada.
- Reparacion automatica de codigo con el compilador en el bucle: el modelo alcanza 124 de 126 tareas tras hasta dos rondas de reparacion usando el diagnostico del compilador. Util en un servicio que compile, capture el error y vuelva a pedir la correccion.
- Procesamiento de datos TOON: la suite especifica de procesamiento de datos TOON obtiene 14 de 14 en primera tentativa, por lo que es adecuado para tareas de transformacion y navegacion de estructuras TOON.
- Generacion de programas a partir de especificaciones abiertas: el conjunto I9-F de 280 especificaciones en lenguaje natural refleja el uso previsto; sirve para convertir requisitos en programas Aether sin ejemplos de entrada/salida.
- Flujos de memoria en streaming: las suites held-out de TOON y flujos de memoria son un area cubierta por el entrenamiento, util para procesar secuencias de datos en memoria acotada.
- Evaluacion y desarrollo del propio lenguaje Aether: como especialista que conoce la sintaxis 1.2, sirve para generar casos de prueba y programas de ejemplo que alimenten el compilador.
- No se recomienda para generacion de codigo en Python u otros lenguajes: el autor indica explicitamente que su Python no se ha medido y que los fine-tunes anteriores de la serie perdieron buena parte del suyo.

## Benchmarks y rendimiento

Todas las puntuaciones usan temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion con el diagnostico del compilador. Se evaluan con el compilador de Aether 1.2 (lenguaje 2026-12-08-11). Las columnas muestran primera tentativa (tras reparacion).

| Suite | Tareas | Base sin guia | GGUF v2 (este adaptador), sin guia | GGUF v1, sin guia | Base + guia | Base escribiendo Python |
|---|---:|---:|---:|---:|---:|---:|
| core | 35 | 0 (6) | 34 (35) | 33 (35) | 34 (35) | 31 (33) |
| hard: procesamiento de datos TOON | 14 | 0 (0) | 14 (14) | 14 (14) | 13 (14) | 12 (13) |
| hard: otros | 5 | 0 (1) | 5 (5) | 4 (4) | 5 (5) | 5 (5) |
| algoritmos | 19 | 0 (5) | 19 (19) | 18 (19) | 18 (19) | 19 (19) |
| total principal | 73 | 0 (12) | 72 (73) | 69 (72) | 70 (73) | 67 (70) |
| held-out: superficie | 15 | 0 (0) | 12 (15) | 10 (13) | 15 (15) | 14 (15) |
| held-out: algoritmico | 14 | 0 (0) | 12 (13) | 9 (13) | 12 (13) | 13 (14) |
| held-out: especificacion | 12 | 0 (1) | 10 (11) | 8 (12) | 11 (11) | 10 (12) |
| held-out: TOON / flujos de memoria | 12 | 0 (0) | 8 (12) | 6 (12) | 11 (12) | 11 (12) |
| total held-out | 53 | 0 (1) | 42 (51) | 33 (50) | 49 (51) | 48 (53) |
| total | 126 | 0 (13) | 114 (124) | 102 (122) | 119 (124) | 115 (123) |

- Tras reparacion y sin guia, resuelve 124 de 126: iguala al base escribiendo Aether con guia (124) y supera en una tarea al base escribiendo Python (123).
- En primera tentativa obtiene 114, frente a 119 del base con guia y 115 del base en Python.
- Frente a la v1, en comparacion emparejada sobre las mismas tareas: 12 primeras tentativas mas, +9,5 puntos con intervalo de confianza al 95 % de [+3,2, +16,7]; tras reparacion, +2 tareas con intervalo [-2,4, +5,6]. La mayor parte de la mejora esta en las suites held-out (42 de 53 en primera tentativa frente a 33).
- Punto debil: la primera tentativa en las suites held-out (42 de 53 frente a 49 del base guiado). La reparacion cierra la brecha, por lo que conviene mantener el compilador en el bucle.
- Las suites held-out nunca se usaron para escribir datos de entrenamiento ni para extraer fallos, y no intervinieron en la eleccion de la version.
- Los resultados provienen de una sola ejecucion de entrenamiento con una sola semilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene ~180 000 millones de parametros almacenados, por lo que la inferencia en precision completa o 16 bits es inviable en hardware de consumo; el repositorio hermano en GGUF 4-bit es la via practica.
- GPU recomendadas: no se especifican en la informacion disponible. Por el tamano del base, el despliegue realista requiere GPUs de centro de datos (A100, H100 o equivalentes) o configuraciones multi-GPU.
- GPU de consumo: no es probable que quepa en una RTX 4090 ni en tarjetas de consumo de 24 GB, dado el numero de parametros almacenados; no hay datos publicados que lo confirmen.
- Opciones de despliegue: llama.cpp con el GGUF 4-bit publicado (es la ruta que el autor recomienda y con la que se obtuvieron las puntuaciones); PEFT para cargar el adaptador sobre el base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Aether 1.2 (126 tareas, tras reparacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Aether-LoRA v2 (este) | ~180 000 M almacenados, ~51 000 M activos | no disponible | 124/126 sin guia | qwen-community-1.0 | Adaptador PEFT + GGUF 4-bit |
| Qwen3.8-Flash-Next (base) con guia | ~180 000 M almacenados | no disponible | 124/126 | qwen-community-1.0 | Modelo base oficial |
| Qwen3.8-Flash-Next (base) sin guia | ~180 000 M almacenados | no disponible | 13/126 | qwen-community-1.0 | Modelo base oficial |
| Qwen3.8-Flash-Next-Aether v1 | ~180 000 M almacenados | no disponible | 122/126 sin guia | qwen-community-1.0 | Etiqueta `v1` del repositorio |
| Qwen3.6-35B-A3B-Aether | no disponible | no disponible | no disponible | no disponible | Repositorio de emkey1 |

Frente a la v1, la v2 mejora 12 primeras tentativas y 2 tareas tras reparacion sobre las mismas 126 tareas. Frente al base sin guia, la diferencia es de 13 a 124 tareas resueltas tras reparacion. Los modelos comparables de la misma categoria (fine-tunes de emkey1 sobre Qwen) no publican cifras en la informacion disponible.

## Limitaciones y advertencias

- Es un especialista en Aether: su rendimiento en Python no se ha medido y los fine-tunes anteriores de la serie perdieron buena parte del suyo. Para cualquier tarea que no sea Aether, usar el modelo base.
- Riesgo de alucinacion en la primera tentativa sobre las suites held-out: 42 de 53 frente a 49 del base guiado. Mantener el compilador en el bucle de reparacion es imprescindible en produccion.
- Los resultados provienen de una sola ejecucion con una sola semilla; en esta serie, dos semillas de una misma receta han producido primeros programas distintos en 21 de 126 tareas, por lo que las diferencias pequenas no son atribuibles a la receta.
- Las puntuaciones de la v2 corresponden al GGUF 4-bit fusionado, no al adaptador aislado, que no fue evaluado.
- Idioma: solo ingles (`en`). No hay soporte multilingue declarado.
- Licencia `qwen-community-1.0` (etiquetada como `other` en la model card): hay que revisar el fichero LICENSE antes de cualquier uso comercial, ya que no es una licencia permisiva estandar.
- El modelo base es muy grande en disco (~180 000 millones de parametros almacenados, 51 000 millones de ellos en una tabla de embeddings de n-gramas), lo que condiciona el despliegue.
- No hay informacion sobre sesgos, longitud de contexto maxima ni latencias.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-LoRA
- Repositorio GGUF 4-bit: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Fine-tune anterior Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Fine-tune anterior Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
