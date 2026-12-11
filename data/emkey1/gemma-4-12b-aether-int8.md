# emkey1/Gemma-4-12B-Aether-int8

## Resumen

Gemma-4-12B-Aether-int8 es una cuantización a int8 del modelo Gemma-4-12B-Aether, un ajuste fino mediante LoRA sobre google/gemma-4-12B-it orientado a la generación de programas en Aether, un lenguaje de programación pequeño, de tipado estático, con efectos explícitos, contratos y API integrada de JSON/TOON. El modelo lo desarrolla el usuario emkey1 y se distribuye bajo licencia Apache 2.0. Su propósito es internalizar en los pesos el conocimiento de Aether que de otro modo requeriría un guía de unos 14.000 tokens en cada prompt.

La relevancia de esta versión concreta es práctica: con 11.959.730.224 parámetros y un repositorio de 38,3 GB, la variante int8 reduce la descarga a unos 12,8 GB y está pensada para su uso con Ollama y MLX. Es el miembro más pequeño de una familia que incluye hermanos mayores como Qwen3.6-35B-A3B-Aether y Qwen3.8-27B-Aether. El autor lo posiciona explícitamente como la opción "cuando los grandes no caben", advirtiendo que el hermano MoE de 35B a 4 bits obtiene puntuaciones similares en su benchmark de 126 tareas y genera unas 5,6 veces más rápido.

Se trata de un especialista: el ajuste fino degrada notablemente su capacidad para escribir Python y, presumiblemente, otros lenguajes. Para cualquier tarea que no sea Aether, el autor recomienda usar el modelo base. La model card documenta además una revisión de pesos de noviembre de 2026 que sustituye a la primera release, con métricas comparativas detalladas sobre conjuntos de tareas principales y held-out.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (gemma4_unified), ajuste fino LoRA sobre google/gemma-4-12B-it |
| Parametros totales | 11.959.730.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (esta version); bf16 en el modelo fusionado; el autor menciona 4 y 16 bits en comparaciones |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout MLX); empaquetado para Ollama |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-12B-it, un transformer denso de unos 12.000 millones de parámetros, y se obtiene mediante un ajuste fino LoRA cuyos adaptadores se fusionan en los pesos base. La receta de entrenamiento se centra en pares de tareas de programación en Aether: la revisión de noviembre de 2026 añade 298 pares nuevos extraídos de tareas que la primera release resolvía incorrectamente. La model card no detalla el volumen total de tokens de entrenamiento, la composición completa del dataset ni si se emplearon RLHF o DPO; esos datos no están disponibles.

La innovación principal no es arquitectónica sino de especialización: el ajuste busca que el modelo escriba Aether correctamente sin el guía de ~14.000 tokens que un modelo general necesita en el prompt. El autor reconoce una incógnita abierta: no sabe si la mejora proviene de orientar los pares hacia los fallos o si cualquier par de este tipo habría producido un efecto similar. Las evaluaciones se realizan con temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparación en las que el modelo ve el diagnóstico del compilador y la salida observada, usando el compilador de Aether 1.0 (versión de lenguaje 2026-10-30-1).

## Capacidades

- Generación de programas en Aether: lenguaje de tipado estático con bloques de efectos `fx { }`, contratos `@pre`/`@post`, registros con métodos, arrays y arrays bidimensionales, mapas `Map[Text, T]` y API integrada de JSON/TOON.
- Escritura de Aether sin guía de lenguaje en el prompt, que es precisamente lo que el ajuste fino aporta frente al modelo base.
- Reparación iterativa de código a partir de diagnósticos del compilador y de la salida observada (hasta dos rondas documentadas).
- Generación de texto y conversación (pipeline text-generation, etiqueta conversational).
- Razonamiento algorítmico dentro del dominio Aether (suite de algoritmos con 19 tareas).
- Procesamiento de datos TOON y flujos de memoria (suite específica de 14 tareas duras).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; no disponible.
- Capacidad multilingüe limitada al inglés según la model card; el código generado es Aether.

## Casos de uso

- Generación de código Aether en producción: el modelo escribe programas en este lenguaje sin necesidad de incluir el guía de 14.000 tokens en cada petición, lo que reduce drásticamente el coste por token de entrada en pipelines automatizados.
- Asistente de desarrollo para el ecosistema Aether: integrado en un editor o CLI, puede proponer implementaciones de funciones con contratos `@pre`/`@post` y bloques de efectos correctos, aprovechando el conocimiento internalizado del lenguaje.
- Reparación automática de código: con el diagnóstico del compilador y la salida observada, el modelo corrige programas fallidos; la model card reporta que 55 de 132 fallos en tareas frescas se resuelven con dos rondas de reparación.
- Enseñanza y ejemplos del lenguaje: al conocer la sintaxis de Aether sin guía, sirve para generar material didáctico, ejercicios y soluciones de referencia en este lenguaje poco difundido.
- Procesamiento de datos estructurados TOON/JSON: la suite de datos TOON es una de las áreas donde el ajuste muestra mayor ventaja frente al modelo base con guía (12 de 14 frente a 3 de 14 en primer intento).
- Despliegue en hardware limitado: con unos 12,8 GB en int8 y soporte MLX/Ollama, es viable en estaciones de trabajo Apple Silicon y en GPUs de consumo con VRAM suficiente, cuando los hermanos de 27B y 35B no caben.
- Prototipado y evaluación de lenguajes DSL: útil como banco de pruebas para medir cuánto conocimiento de un lenguaje nuevo puede internalizarse mediante ajuste fino frente a la estrategia de guía en prompt.

## Benchmarks y rendimiento

Resultados de la model card: sin guía en el prompt, temperatura 0, semilla 42, una muestra por tarea, hasta dos rondas de reparación. Formato: primer intento (tras reparación).

| Suite | Tareas | Base sin entrenar, sin guía | Fusionado bf16 | Este modelo int8 | Base sin entrenar + guía 14K |
|---|---:|---:|---:|---:|---:|
| core | 35 | 0 (3) | 33 (34) | 33 (34) | 29 (35) |
| hard: TOON | 14 | 0 (0) | 13 (14) | 12 (14) | 3 (11) |
| hard: otros | 5 | 0 (0) | 0 (3) | 0 (2) | 2 (4) |
| algorithms | 19 | 0 (1) | 19 (19) | 18 (18) | 14 (17) |
| **total principal** | **73** | **0 (4)** | **65 (70), 89%** | **63 (68), 86%** | **48 (67)** |
| held-out: superficie | 15 | 0 (0) | 10 (12) | 10 (11) | 10 (13) |
| held-out: algorítmico | 14 | 0 (0) | 11 (11) | 10 (11) | 6 (11) |
| held-out: especificación | 12 | 0 (0) | 8 (9) | 8 (8) | 6 (8) |
| held-out: TOON / flujos | 12 | 0 (0) | 4 (5) | 4 (4) | 4 (9) |
| **total held-out** | **53** | **0 (0)** | **33 (37), 62%** | **32 (34), 60%** | **26 (41)** |

Datos adicionales de la model card:

| Métrica | Valor |
|---|---|
| Tareas frescas (1.026, corregido a 1.022) | 134 y 141 fallos en primer intento (dos ejecuciones) frente a 188 y 163 de la primera release; ~3,7 puntos menos de media |
| Reparación sobre fallos frescos | 55 de 132 fallos resueltos con dos rondas (15 en primer intento, 40 por reparación) |
| Benchmark de 126 tareas | 95 primer intento / 102 tras reparación (frente a 93/106 de la primera release; diferencias no significativas) |
| Comparación con hermano MoE 35B a 4 bits | Puntuación similar en las 126 tareas, ~5,6 veces más rápido en el mismo Mac |
| Memoria en pasada de scoring | 29 GB frente a 21 GB de la primera release a 8 bits |

## Requisitos de hardware

- VRAM estimada para inferencia: unos 12,8 GB para los pesos int8, más overhead de contexto y runtime; el autor reporta 29 GB de uso de memoria en una pasada de scoring, lo que sugiere margen adicional considerable en la práctica.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPUs con 16 GB o más de VRAM; el autor menciona ejecución en Mac con MLX.
- GPU de consumo: viable en tarjetas con 16 GB o más (por ejemplo, RTX 4080/4090 o equivalentes); no confirmado explícitamente en la model card.
- Opciones de despliegue: MLX (librería declarada), Ollama (empaquetado int8 de 12,8 GB), safetensors en layout MLX para integración con el stack de Apple.
- Latencia y throughput: el autor indica que el hermano MoE de 35B a 4 bits genera unas 5,6 veces más rápido en el mismo Mac; no se publican cifras absolutas de tokens por segundo para este modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato / cuantización | Contexto | Rendimiento en tareas Aether | Licencia |
|---|---|---:|---|---|---|
| **Gemma-4-12B-Aether-int8** (este) | 11,96B | int8, ~12,8 GB | no disponible | 63 (68) en total principal; 32 (34) en held-out | Apache 2.0 |
| Gemma-4-12B-Aether (fusionado bf16) | 11,96B | bf16 | no disponible | 65 (70) en total principal; 33 (37) en held-out | Apache 2.0 |
| Qwen3.6-35B-A3B-Aether | 35B (MoE, A3B) | 4 bits, ~20,9 GB | no disponible | Similar en las 126 tareas; ~5,6x más rápido; mejor a tamaño completo en held-out | no disponible |
| Qwen3.8-27B-Aether | 27B | no disponible | no disponible | no disponible | no disponible |
| google/gemma-4-12B-it (base) | 12B | bf16 | no disponible | 0 (4) sin guía; 48 (67) con guía de 14K tokens | no disponible |

## Limitaciones y advertencias

- Especialista estricto en Aether: el ajuste fino degrada notablemente la escritura de Python y probablemente de otros lenguajes; para uso general debe emplearse el modelo base.
- Idioma limitado al inglés según la model card; no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto no documentada; no es posible planificar aplicaciones que dependan de ventanas largas sin verificación empírica.
- Riesgo de alucinación de sintaxis o semántica de Aether en construcciones poco representadas en los datos de entrenamiento, dado que el lenguaje es nuevo y el corpus de ajuste es reducido (298 pares adicionales en la última revisión).
- Selección de pesos sesgada: los pesos publicados fueron elegidos sobre las mismas 1.026 tareas frescas usadas para reportar la mejora, lo que sobrestima la diferencia frente a la release anterior según el propio autor.
- Cuatro de las 1.026 tareas frescas son defectuosas (enunciado contradictorio con la salida esperada); las otras 826 no han sido revisadas.
- Incertidumbre estadística: con dos ejecuciones por receta, el tamaño real de la mejora es incierto; diferencias de pocas tareas entre configuraciones carecen de significado.
- Mayor consumo de memoria en scoring que la primera release (29 GB frente a 21 GB), lo que puede afectar a despliegues con VRAM ajustada.
- Sin datos publicados de sesgos, tool calling, agentes o seguridad; no disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la especialización del modelo desaconsejan su uso en producción fuera del dominio Aether.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Modelo fusionado: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Adaptador LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Hermano MoE: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Hermano 27B: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
