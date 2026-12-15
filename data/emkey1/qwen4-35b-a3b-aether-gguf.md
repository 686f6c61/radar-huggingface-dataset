# emkey1/Qwen4-35B-A3B-Aether-GGUF

## Resumen

`emkey1/Qwen4-35B-A3B-Aether-GGUF` es un fine-tune de tipo LoRA, fusionado sobre los pesos base de `Qwen/Qwen4-35B-A3B` y cuantizado en GGUF con la receta `Q4_K_M`, especializado en generar programas en Aether, un lenguaje de programación pequeño y de tipado estático con efectos explícitos (`fx { }`), contratos (`@pre` / `@post`), registros con métodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. El autor es `emkey1` y el modelo está pensado para usarse con llama.cpp en GPUs de 24 GB de VRAM.

El modelo base es un mixture-of-experts con 256 expertos enrutados, de los cuales 8 están activos por token. Los metadatos del Hub indican 56.376.690.560 parámetros totales, de los cuales aproximadamente 20.000 millones corresponden a una tabla de embeddings de n-gramas. El repositorio ocupa 36,1 GB en un único archivo GGUF y declara licencia Apache 2.0.

Su relevancia es acotada pero clara: Aether es un lenguaje nuevo (versión 1.2, fechada el 2026-12-08) que los modelos generales no conocen, y este fine-tune introduce ese conocimiento en los pesos para evitar tener que inyectar una guía de unas 14.000 tokens en cada prompt. El autor advierte explícitamente de que se trata de un especialista en Aether y de que su rendimiento en Python no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo transformer, 256 expertos enrutados, 8 activos por token |
| Parametros totales | 56.376.690.560 (aprox. 57 mil millones, de los cuales unos 20 mil millones son una tabla de embeddings de n-gramas) |
| Parametros activos | 35B-A3B según la nomenclatura del modelo base; el número exacto de parámetros activos no está desglosado en la información disponible |
| Longitud de contexto | 32K en las mediciones publicadas (llama.cpp con 21.395 MiB de memoria GPU); la longitud máxima nativa del modelo base no está indicada |
| Tipos de cuantizacion | Q4_K_M (receta estándar de llama.cpp), 4 bits |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único de 36,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un MoE con 256 expertos enrutados y 8 activos por token. Sobre esa base se aplicó un fine-tune LoRA (publicado por separado como `emkey1/Qwen4-35B-A3B-Aether-LoRA`) orientado a la generación de código Aether, y posteriormente se fusionaron los pesos y se cuantizó el resultado con `Q4_K_M` para llama.cpp. El autor indica que los datos de entrenamiento cubren Aether 1.2 (identificador de lenguaje `2026-12-08-11`), pero no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO.

Una particularidad relevante del entrenamiento es su cobertura incompleta: el autor señala que los datos incluían casi ningún bloque `par`, escritura de archivos, contratos o métodos dentro de un tipo, y ninguna de las formas añadidas en Aether 1.1 y 1.2. Como consecuencia, sin una guía en el prompt el modelo tiende a inventar nombres inexistentes (`rename`, `create_file`, `json_parse`) o a romper las reglas de `par`. El autor recomienda servir el modelo con la guía media de Aether (unos 13.500 tokens) hasta que exista un reentrenamiento que cubra esas características. No se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de código en Aether 1.2: programas con efectos explícitos, contratos, registros con métodos, arrays, arrays bidimensionales, mapas y API de JSON/TOON.
- Procesamiento de datos TOON y de flujos de memoria (memory streams), con resultados medidos en las suites correspondientes.
- Resolución de tareas algorítmicas y de especificación dentro del dominio Aether.
- Reparación iterativa de código: el modelo aprovecha los diagnósticos del compilador y la salida observada para corregir programas en rondas sucesivas (hasta dos rondas en las mediciones publicadas).
- Conversación multi-turno (etiqueta `conversational` en los metadatos del Hub).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidad multilingüe: limitada al inglés según la model card.
- No se documentan capacidades de visión, audio, tool calling ni razonamiento multi-paso fuera del bucle de reparación con compilador.

## Casos de uso

- Generación asistida de programas Aether con el compilador en el bucle: el modelo escribe un primer programa, el compilador Aether 1.2 emite diagnósticos y el modelo corrige. En las mediciones del autor, este flujo sin guía resuelve 120 de 126 tareas frente a 105 en el primer intento, por lo que encaja en pipelines donde el compilador valida cada iteración.
- Migración o prototipado en Aether de utilidades de procesamiento de datos: las suites de TOON y de flujos de memoria son el caso donde el modelo rinde mejor tras reparación (11 de 12 en held-out de TOON/memory streams), lo que lo hace adecuado para tareas de transformación de datos estructurados en ese lenguaje.
- Despliegue local en estaciones de trabajo con GPU de 24 GB: el archivo Q4_K_M de 36,1 GB ocupa 21.395 MiB de VRAM con contexto de 32K en llama.cpp, dejando el resto de la tabla de n-gramas en memoria del sistema, lo que permite ejecutar el modelo en tarjetas consumer de gama alta.
- Evaluación y benchmarking de fine-tunes especializados: el repositorio incluye suites de test propias (core, hard, algorithms, held-out) con resultados reproducibles (temperatura 0, semilla 42), útiles como referencia para comparar otros fine-tunes de la misma serie.
- Integración en entornos de desarrollo con asistencia de código: el modelo puede servir como backend de autocompletado o generación de funciones Aether en un IDE o servidor local compatible con la API de endpoints, siempre que se incluya la guía media en el contexto.
- Investigación sobre especialización de MoE mediante LoRA: el par LoRA + GGUF fusionado permite estudiar el efecto de un fine-tune de dominio estrecho sobre un MoE grande sin necesidad de reentrenar la base.
- Generación de código en pipelines de CI/CD con validación por compilador: dado que el modelo depende del diagnóstico del compilador para alcanzar su mejor rendimiento, encaja en un paso de CI que compile y devuelva errores al modelo antes de aceptar el artefacto.

## Benchmarks y rendimiento

Resultados publicados por el autor para este archivo GGUF de 4 bits servido con llama.cpp, sin guía en el prompt, temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparación. La columna muestra el primer intento y, entre paréntesis, el resultado tras reparación.

| Suite | Tareas | Este archivo (4-bit GGUF), sin guía |
|---|---:|---:|
| core | 35 | 35 (35) |
| hard: procesamiento de datos TOON | 14 | 12 (13) |
| hard: otros | 5 | 4 (4) |
| algorithms | 19 | 19 (19) |
| **total principal** | **73** | **70 (71)** |
| held-out: surface | 15 | 12 (14) |
| held-out: algorítmico | 14 | 9 (12) |
| held-out: especificación | 12 | 9 (12) |
| held-out: TOON / memory streams | 12 | 5 (11) |
| **total held-out** | **53** | **35 (49)** |
| **total** | **126** | **105 (120)** |

Con la guía media en el prompt, el autor reporta las siguientes cifras para el GGUF de 4 bits, primer intento, evaluadas con el compilador de Aether 1.2:

| Prueba | Sin guía | Con guía media |
|---|---:|---:|
| Suite de características Aether 1.1/1.2, 124 tareas: superadas | 76 | 100 |
| Programas abiertos especificados por el propio modelo, 140: compilan | 75 | 118 |
| ... los 20 programas `par`: compilan | 0 | 12 |
| ... los programas de archivo: compilan | 5 de 19 | 19 de 20 |

Comparación con otros fine-tunes de la misma serie, evaluados con el mismo compilador y sin guía: `Qwen3.8-Flash-Next-Aether` obtiene 102 (122) como GGUF de 4 bits de 101,7 GB y 107 (123) como adaptador; `Qwen3.8-27B-Aether` obtiene 106 (123); y `Qwen3.6-35B-A3B-Aether` a int8 obtiene 102 (111). El autor señala que las columnas de referencia frente al modelo base (con y sin guía, y escribiendo Python) estaban pendientes de medición en la fecha de la model card, y que las cifras provienen de un único entrenamiento con una sola semilla.

## Requisitos de hardware

- VRAM estimada: 21.395 MiB de memoria GPU con contexto de 32K en llama.cpp para el archivo Q4_K_M; el resto del archivo (la tabla de n-gramas) permanece en memoria del sistema.
- GPU recomendadas: tarjetas de 24 GB de VRAM, que es el objetivo declarado del autor; no se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU consumer: sí, en el segmento de 24 GB según la afirmación del autor; no se detallan otros modelos.
- Opciones de despliegue: llama.cpp (formato GGUF, método usado en las mediciones); el Hub marca el repositorio como `endpoints_compatible`. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (126 tareas, sin guía) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Aether-GGUF (este) | 56,4 mil millones totales (MoE 35B-A3B) | 32K en mediciones | 105 (120) | Apache 2.0 | GGUF de 36,1 GB |
| Qwen3.8-Flash-Next-Aether-GGUF | no disponible | no disponible | 102 (122) como GGUF 4-bit; 107 (123) como adaptador | no disponible | GGUF de 101,7 GB |
| Qwen3.8-27B-Aether | no disponible | no disponible | 106 (123) | no disponible | no disponible |
| Qwen3.6-35B-A3B-Aether | no disponible | no disponible | 102 (111) a int8 | no disponible | int8 |

El autor concluye que este archivo está a la altura de los otros fine-tunes de la serie con aproximadamente un tercio del tamaño del archivo Flash-Next, y advierte de que diferencias de pocas tareas sobre 126 no separan dos modelos.

## Limitaciones y advertencias

- Es un especialista en Aether: el autor indica que su Python no se ha medido y que los fine-tunes anteriores de la serie perdieron buena parte de su capacidad en Python, por lo que recomienda usar el modelo base para cualquier tarea fuera de Aether.
- Cobertura de entrenamiento incompleta: sin guía en el prompt, el modelo inventa nombres inexistentes y rompe las reglas de `par`; el autor recomienda servir siempre con la guía media (unos 13.500 tokens) hasta que exista un reentrenamiento.
- Punto débil en held-out: 35 de 53 en primer intento, y solo 5 de 12 en TOON y memory streams; la reparación con compilador eleva el total a 49, por lo que el compilador debe permanecer en el bucle.
- Las métricas provienen de un único entrenamiento con una sola semilla; el autor advierte de que una segunda semilla ha movido los resultados held-out varias tareas en esta serie.
- No hay comparación medida con el modelo base en la model card (columnas de referencia pendientes en la fecha de publicación).
- Idioma: solo inglés declarado; no se documenta soporte multilingüe.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el modelo base y los datos de entrenamiento de Aether pueden tener condiciones propias no detalladas en la información disponible.
- No se documentan sesgos conocidos ni tasas de alucinación fuera del dominio Aether; el riesgo de alucinación de API o nombres inexistentes está confirmado por el propio autor.
- El repositorio tiene 592 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Adaptador LoRA: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fine-tunes relacionados: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF, https://huggingface.co/emkey1/Qwen3.8-27B-Aether, https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Lenguaje Aether (repositorio): https://github.com/emkey1/aether
- Guía media de Aether para contextos medianos: https://github.com/emkey1/aether/blob/1.2/docs/aether_for_llms_medium_contexts.md
