# emkey1/Gemma-4-12B-Aether

## Resumen

Gemma-4-12B-Aether es un ajuste fino (fine-tune) por LoRA del modelo google/gemma-4-12B-it, desarrollado por el usuario emkey1, especializado en la generación de programas en Aether, un lenguaje de programación pequeño, tipado estáticamente, con efectos explícitos, contratos y una API integrada de JSON/TOON. El modelo está pensado para escribir código Aether sin necesidad de incluir una guía del lenguaje en el prompt, algo que los modelos generales no pueden hacer porque Aether es un lenguaje nuevo y poco representado en los datos de entrenamiento.

Con 11.959.730.224 parámetros (~12B) en formato bf16 y una ventana de contexto no disponible en la documentación, el modelo se distribuye bajo licencia Apache 2.0 y está orientado a un público técnico que necesite ejecutar código Aether en local. Es el miembro más pequeño de una familia de fine-tunes Aether que incluye variantes basadas en Qwen4-35B-A3B y Qwen3.8-Flash-Next.

La versión actual es la v5 (15 de diciembre de 2026), entrenada sobre Aether 1.2, que mejora a la v3 (8 de noviembre de 2026, entrenada sobre Aether 1.0) resolviendo 7 tareas más de 126 en el primer intento y 21 más de 280 especificaciones abiertas. Su relevancia radica en que permite generar código Aether en hardware limitado sin depender de modelos de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-12B-it) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (repo principal), Q6_K GGUF, int8 (para Ollama), LoRA adapter |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo merged), GGUF (repo separado), LoRA adapter (repo separado) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA de google/gemma-4-12B-it, con el adaptador fusionado en los pesos base (merged bf16). La arquitectura subyacente es la del modelo base Gemma 4 de 12B, de tipo transformer, aunque la model card no detalla la configuración interna (número de capas, cabezas de atención, etc.).

El entrenamiento se realizó sobre el conjunto de datos "Aether 1.2", con una única ejecución y una única semilla. La model card indica que la versión v5 incorpora lotes de datos nuevos respecto a la versión anterior. No se especifica el número total de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con el compilador de Aether 1.2 (lenguaje 2026-12-08-11) y con decodificación a temperatura 0, semilla 42 y una muestra por tarea.

La innovación principal es la especialización en un lenguaje de programación nuevo: en lugar de requerir una guía de ~14K tokens en cada prompt, el conocimiento del lenguaje se ha integrado en los pesos del modelo.

## Capacidades

- Generación de código en el lenguaje Aether con efectos explícitos (`fx { }`), contratos (`@pre` / `@post`), registros con métodos, arrays, arrays 2D, mapas (`Map[Text, T]`) y API integrada de JSON/TOON.
- Generación de texto y conversación en inglés.
- Capacidad de reparación de código: el benchmark permite hasta dos rondas de reparación en las que el modelo ve el diagnóstico del compilador y la salida observada.
- Procesamiento de datos TOON (formato de datos estructurado).
- Procesamiento de flujos de memoria (memory streams).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Generación de programas Aether en local: el modelo escribe código Aether directamente sin guía en el prompt, lo que permite integrarlo en flujos de trabajo donde el contexto es limitado y no se puede incluir la guía de ~14K tokens.
- Automatización de pipelines de datos TOON: el modelo ha sido entrenado específicamente en procesamiento de datos TOON (13 de 14 tareas en el primer intento en la suite "hard: TOON data processing"), por lo que es adecuado para transformar y validar datos en este formato.
- Asistente de programación en Aether con bucle de compilación: el modelo puede generar un programa, compilarlo con el compilador Aether 1.2, leer el diagnóstico y corregir el código en hasta dos rondas de reparación, lo que lo hace útil en entornos de desarrollo integrado.
- Ejecución en hardware con recursos limitados: al ser el modelo más pequeño de la familia Aether (12B), permite desplegar generación de código Aether en GPUs de consumo o en servidores con VRAM moderada, donde los modelos Qwen de 35B o 100GB no caben.
- Procesamiento de especificaciones abiertas: en el conjunto I9-F (280 especificaciones en siete categorías), el modelo resuelve 242 de 280 en el primer intento, lo que lo hace adecuado para generar programas a partir de descripciones en lenguaje natural.
- Generación de código algorítmico: en la suite de algoritmos, el modelo resuelve 19 de 19 tareas en el primer intento, por lo que es fiable para tareas algorítmicas bien definidas.
- Evaluación y comparación de modelos: al ser un fine-tune especializado, puede usarse como referencia para medir la capacidad de otros modelos en lenguajes de programación nuevos.

## Benchmarks y rendimiento

Los resultados se obtuvieron con el GGUF Q6_K servido por llama.cpp, sin guía en el prompt, temperatura 0, semilla 42 y una muestra por tarea. La tabla muestra el número de tareas resueltas en el primer intento (y entre paréntesis, tras las reparaciones).

| Suite | Tareas | v5 (GGUF Q6_K) | v3 (misma forma) | Datos previos, semilla 42 |
|---|---:|---:|---:|---:|
| core | 35 | 33 (35) | 33 (34) | 33 (35) |
| hard: TOON data processing | 14 | 13 (14) | 11 (13) | 12 (12) |
| hard: other | 5 | 4 (5) | 2 (2) | 3 (5) |
| algorithms | 19 | 19 (19) | 19 (19) | 19 (19) |
| **main total** | **73** | **69 (73)** | 65 (68) | 67 (71) |
| held-out: surface | 15 | 10 (13) | 10 (14) | 11 (12) |
| held-out: algorithmic | 14 | 13 (14) | 12 (13) | 10 (10) |
| held-out: specification | 12 | 6 (9) | 6 (8) | 5 (8) |
| held-out: TOON / memory streams | 12 | 5 (6) | 3 (5) | 5 (6) |
| **held-out total** | **53** | **34 (42)** | 31 (40) | 31 (36) |
| **all** | **126** | **103 (115)** | 96 (108) | 98 (107) |

En el conjunto I9-F (280 especificaciones abiertas, primer intento, sin reparaciones), los resultados por categoría son:

| Categoría | v5 | v3 | Datos previos, semilla 42 |
|---|---:|---:|---:|
| text processing | 34 | 35 | 37 |
| records with methods | 39 | 40 | 39 |
| JSON and TOON | 35 | 37 | 35 |
| file effects | no disponible | no disponible | no disponible |

La model card indica que el total de I9-F para v5 es de 242 de 280, pero no proporciona el desglose completo de las siete categorías. El modelo Qwen3.8-Flash-Next fine-tune (~100 GB) puntúa más alto en todas las pruebas, y el Qwen4-35B-A3B fine-tune (24 GB) está por delante en el benchmark y en las tareas nuevas, igualado en I9-F (242 de 280) y por detrás en las formas 1.1/1.2 (76 de 124).

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en bf16 ocupa aproximadamente 23,9 GB en disco; en GGUF Q6_K se reduce a aproximadamente 9-10 GB de VRAM. La versión int8 para Ollama ocupa alrededor de 12 GB.
- GPU recomendadas: para bf16 se necesita una GPU con al menos 24 GB de VRAM (RTX 3090, RTX 4090, A100 40GB, H100). Para GGUF Q6_K o int8 es suficiente una GPU de 12-16 GB (RTX 4070 Ti, RTX 4080).
- Cabe en GPU de consumo: sí, en formato GGUF Q6_K o int8 en tarjetas de 12 GB o más.
- Opciones de despliegue: llama.cpp (el formato GGUF Q6_K es el evaluado), Ollama (versión int8), transformers (formato safetensors bf16), vLLM y TGI no se mencionan explícitamente en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether (v5) | ~12B | No disponible | 103 (115) de 126 en el benchmark; 242 de 280 en I9-F | Apache 2.0 | Hugging Face (merged, GGUF, LoRA, int8) |
| Qwen3.8-Flash-Next-Aether | ~100 GB en disco | No disponible | Puntúa más alto en todas las pruebas | No disponible | Hugging Face (GGUF) |
| Qwen4-35B-A3B-Aether | 35B (MoE, 3B activos) | No disponible | Por delante en el benchmark y tareas nuevas; igualado en I9-F (242/280); por detrás en formas 1.1/1.2 (76/124) | No disponible | Hugging Face (GGUF) |
| google/gemma-4-12B-it (base) | ~12B | No disponible | v3 de Aether bajó de 109 (125) a 68 (94) de 126 en Python respecto al base sin entrenar | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es un especialista en Aether: su rendimiento en Python no se midió para la v5, pero en la v3 cayó de 109 (125) a 68 (94) de 126 frente al modelo base sin entrenar. Para cualquier tarea que no sea Aether, se recomienda usar el modelo base.
- Punto débil en las suites held-out: 34 primeros intentos de 53, y en TOON con flujos de memoria solo 5 de 12 incluso tras reparaciones. Se recomienda mantener el compilador en el bucle.
- Los resultados provienen de una única ejecución de entrenamiento con una única semilla; en esta serie, dos semillas de una misma receta han producido primeros programas diferentes en 21 de 126 tareas, por lo que las diferencias pequeñas describen este conjunto de pesos y no la receta.
- Riesgo de alucinación en código Aether: aunque el modelo está especializado, la model card recomienda usar el compilador para validar y reparar.
- Idioma: solo inglés.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene su propia licencia que debe verificarse.
- La evaluación se realizó con el GGUF Q6_K; la forma bf16 merged no fue puntuada.
- El conjunto I9-F fue juzgado por Qwen3.8-Flash, lo que puede favorecer a los modelos Qwen en esa prueba.

## Enlaces

- Repositorio principal (merged bf16): https://huggingface.co/emkey1/Gemma-4-12B-Aether
- GGUF 6-bit: https://huggingface.co/emkey1/Gemma-4-12B-Aether-GGUF
- LoRA adapter: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Qwen4-35B-A3B-Aether-GGUF: https://huggingface.co/emkey1/Qwen4-35B-A3B-Aether-GGUF
- Qwen3.8-Flash-Next-Aether-GGUF: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio de Aether: https://github.com/emkey1/aether
