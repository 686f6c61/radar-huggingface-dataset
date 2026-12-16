# emkey1/Qwen3.8-Flash-Next-Aether-GGUF

## Resumen

Qwen3.8-Flash-Next-Aether-GGUF es un fine-tune LoRA del modelo base Qwen/Qwen3.8-Flash-Next, desarrollado por el usuario emkey1 y publicado en Hugging Face. El modelo está especializado en la generación de programas en Aether, un lenguaje de programación estático de tipado fuerte con efectos explícitos (`fx { }`), contratos (`@pre`/`@post`), registros con métodos, arrays bidimensionales, mapas (`Map[Text, T]`) y una API integrada de JSON/TOON. El objetivo es que el modelo escriba Aether correctamente sin necesidad de incluir una guía del lenguaje en el prompt, algo que los modelos generales no saben hacer por ser un lenguaje nuevo.

El modelo base es una arquitectura de mezcla de expertos (MoE) con 512 expertos enrutados, de los cuales 10 están activos por token. El repositorio contiene el fine-tune fusionado en los pesos base y cuantizado a aproximadamente 4,5 bits por peso en formato GGUF para llama.cpp, distribuido en tres archivos que suman 101,7 GB. La versión actual es v2 (2026-12-15), que reemplaza a v1 (2026-12-10) y añade las formas Aether 1.1 y 1.2, más programas con `par`, round trips de archivos, métodos de registro, contratos y navegación JSON/TOON.

La relevancia de este modelo radica en su enfoque especializado: demuestra que un fine-tune sobre un modelo MoE de gran tamaño puede internalizar un lenguaje de programación nuevo y poco conocido, alcanzando resultados comparables o superiores al modelo base con guía en el prompt en tareas de generación de código Aether. Sin embargo, es un especialista: su rendimiento en Python no se ha medido y los fine-tunes anteriores de esta serie perdieron capacidades en ese lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 512 expertos enrutados, 10 activos por token |
| Parametros totales | 179.551.050.368 (~180 mil millones) |
| Parametros activos | 10 de 512 expertos por token (no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF a ~4,5 bits por peso (tres archivos, 101,7 GB en total) |
| Idiomas soportados | inglés (en) |
| Licencia | qwen-community-1.0 (licencia "other") |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer de mezcla de expertos con 512 expertos enrutados y 10 activos por token. El fine-tune se realizó mediante LoRA sobre este base y posteriormente se fusionó en los pesos y se cuantizó a ~4,5 bits por peso. El entrenamiento se realizó sobre datos que incluyen las formas del lenguaje Aether 1.1 y 1.2, programas que usan `par`, round trips de archivos, métodos de registro, contratos y navegación JSON/TOON. La versión v2 se entrenó con más datos que v1, lo que resultó en 12 tareas adicionales resueltas en el primer intento en el benchmark de 126 tareas y 12 especificaciones adicionales en el conjunto de 280 programas abiertos.

El modelo está entrenado sobre Aether 1.2 (lenguaje 2026-12-08-11). La model card indica que se trata de un especialista en Aether y que su rendimiento en Python no se ha medido; los fine-tunes anteriores de esta serie perdieron gran parte de sus capacidades en Python, por lo que se recomienda usar el modelo base para cualquier tarea que no sea Aether. No se mencionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de código en el lenguaje Aether con tipado estático, efectos explícitos (`fx { }`), contratos (`@pre`/`@post`), registros con métodos, arrays y arrays bidimensionales, mapas (`Map[Text, T]`) y API integrada de JSON/TOON.
- Generación de programas Aether sin necesidad de incluir una guía del lenguaje en el prompt (el modelo ha internalizado el conocimiento en los pesos).
- Capacidad de reparación de programas: el modelo puede recibir el diagnóstico del compilador y la salida observada para corregir errores en hasta dos rondas de reparación.
- Procesamiento de datos TOON y flujos de memoria (memory streams).
- Navegación y manipulación de JSON/TOON.
- Programas con paralelismo (`par`), round trips de archivos y métodos de registro.
- Capacidades algorítmicas y de especificación de programas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (en).
- Capacidades especiales: no se mencionan modos de pensamiento (thinking mode), visión ni audio.

## Casos de uso

- Generación de código Aether en producción: el modelo puede escribir programas Aether completos a partir de especificaciones en lenguaje natural sin necesidad de incluir una guía del lenguaje en el prompt, lo que reduce la longitud del contexto y simplifica la integración en pipelines de generación de código.
- Reparación automática de programas Aether: el modelo puede recibir el diagnóstico del compilador y la salida observada para corregir errores en hasta dos rondas de reparación, lo que lo hace adecuado para integrarse en un bucle de compilación-corrección dentro de un pipeline de CI/CD.
- Procesamiento de datos TOON: el modelo está entrenado específicamente en navegación y manipulación de JSON/TOON, lo que lo hace adecuado para tareas de transformación y análisis de datos estructurados en este formato.
- Generación de programas con paralelismo (`par`): el modelo puede escribir programas Aether que utilizan construcciones de paralelismo, útil para tareas que requieren concurrencia explícita.
- Round trips de archivos: el modelo puede generar programas que leen y escriben archivos en Aether, adecuado para tareas de automatización de procesamiento de ficheros.
- Implementación de contratos y métodos de registro: el modelo puede generar código Aether que utiliza contratos `@pre`/`@post` y métodos de registro, útil para generar código con verificación de precondiciones y postcondiciones.
- Especificación de programas abiertos: el modelo puede generar programas Aether a partir de especificaciones en lenguaje natural sin guía, lo que lo hace adecuado para prototipado rápido y generación de código a partir de descripciones.

## Benchmarks y rendimiento

Los resultados se obtuvieron con temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparación. La columna "primer intento" cuenta las tareas resueltas por el primer programa; "tras reparación" cuenta las tareas resueltas dentro de las reparaciones. La evaluación se realizó con el compilador Aether 1.2 (lenguaje 2026-12-08-11). La columna "guía" usa la guía media de la versión 1.2 (aproximadamente 14.600 tokens para este modelo).

| Suite | Tareas | Base sin guía | Este archivo (v2), sin guía | GGUF v1, sin guía | Base + guía | Base escribiendo Python |
|---|---:|---:|---:|---:|---:|---:|
| core | 35 | 0 (6) | **34 (35)** | 33 (35) | 34 (35) | 31 (33) |
| hard: TOON data processing | 14 | 0 (0) | **14 (14)** | 14 (14) | 13 (14) | 12 (13) |
| hard: other | 5 | 0 (1) | **5 (5)** | 4 (4) | 5 (5) | 5 (5) |
| algorithms | 19 | 0 (5) | **19 (19)** | 18 (19) | 18 (19) | 19 (19) |
| **main total** | **73** | **0 (12)** | **72 (73)** | 69 (72) | **70 (73)** | **67 (70)** |
| held-out: surface | 15 | 0 (0) | **12 (15)** | 10 (13) | 15 (15) | 14 (15) |
| held-out: algorithmic | 14 | 0 (0) | **12 (13)** | 9 (13) | 12 (13) | 13 (14) |
| held-out: specification | 12 | 0 (1) | **10 (11)** | 8 (12) | 11 (11) | 10 (12) |
| held-out: TOON / memory streams | 12 | 0 (0) | **8 (12)** | 6 (12) | 11 (12) | 11 (12) |
| **held-out total** | **53** | **0 (1)** | **42 (51)** | 33 (50) | **49 (51)** | **48 (53)** |
| **all** | **126** | **0 (13)** | **114 (124)** | 102 (122) | **119 (124)** | **115 (123)** |

- Tras reparación y sin guía, el modelo resuelve 124 de 126 tareas, igualando al base escribiendo Aether con guía en cada prompt (124) y superando al base escribiendo Python (123). En el primer intento resuelve 114, frente a 119 y 115 respectivamente.
- Frente a v1, en las mismas tareas: 12 primeros intentos más, +9,5 puntos con un intervalo de confianza del 95% de [+3,2, +16,7]; tras reparación, +2 tareas, [-2,4, +5,6]. La mayor ganancia está en los conjuntos held-out (42 primeros intentos de 53 frente a 33).
- El punto débil sigue siendo el primer intento en los conjuntos held-out: 42 de 53, frente a 49 del base con guía. La reparación cierra la brecha, por lo que se recomienda mantener el compilador en el bucle.
- Los conjuntos held-out nunca se usaron para escribir datos de entrenamiento ni para extraer fallos, y no participaron en la elección de la versión.
- Los resultados provienen de una única ejecución de entrenamiento con una sola semilla. En esta serie, dos semillas de una misma receta han escrito primeros programas diferentes en 21 de 126 tareas, por lo que las diferencias pequeñas describen este conjunto de pesos y no la receta.

Para el conjunto de programas abiertos (I9-F): 280 especificaciones, 40 en cada una de siete categorías, escritas por una tercera familia de modelos (DeepSeek V4.1 Flash, ni bajo prueba ni juez) y conservadas solo donde dos modelos jueces (Mistral Large 3 y Qwen3.8-Flash) obtuvieron la misma salida esperada. El conjunto se congeló antes de que ningún modelo bajo prueba lo viera. Se ejecutó un programa por especificación, solo primer intento, sin reparaciones y sin guía. Un programa pasa cuando compila, se ejecuta limpiamente e imprime la salida confirmada. Los resultados numéricos de este conjunto no están completos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio GGUF ocupa 101,7 GB en tres archivos a ~4,5 bits por peso. Se necesita al menos esa cantidad de VRAM para cargar el modelo completo, más overhead para el contexto y el runtime de llama.cpp.
- GPU recomendadas: no disponible en la información proporcionada. Por el tamaño del modelo (101,7 GB en GGUF), se requiere hardware de gama alta con al menos 128 GB de VRAM (por ejemplo, A100 80GB en configuración multi-GPU, H100 80GB en multi-GPU, o GPUs con 128 GB o más).
- ¿Cabe en consumer GPU? No, el modelo a ~4,5 bits ocupa 101,7 GB, lo que excede la VRAM de cualquier GPU de consumo actual (RTX 4090 con 24 GB, etc.).
- Opciones de despliegue: llama.cpp (el repositorio está específicamente formateado como GGUF para llama.cpp). Otras opciones como vLLM, Ollama o TGI no se mencionan en la información proporcionada.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (benchmark Aether) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Aether-GGUF (v2) | ~180B totales (MoE, 10/512 activos) | no disponible | 114 (124) de 126 sin guía | qwen-community-1.0 | Hugging Face (GGUF, 101,7 GB) |
| Qwen3.8-Flash-Next (base) | ~180B totales (MoE) | no disponible | 0 (13) de 126 sin guía; 119 (124) con guía | qwen-community-1.0 | Hugging Face |
| Qwen3.8-Flash-Next-Aether-GGUF v1 | ~180B totales (MoE) | no disponible | 102 (122) de 126 sin guía | qwen-community-1.0 | Hugging Face (tag v1) |
| Qwen3.8-Flash-Next-Aether-LoRA | ~180B totales (MoE) + adaptador LoRA | no disponible | no disponible | qwen-community-1.0 | Hugging Face (adaptador) |

La comparativa se limita a variantes del mismo modelo base y fine-tunes de la misma serie, ya que no se proporcionan datos de modelos comparables de otros desarrolladores en la misma categoría (especialistas en lenguajes de programación nuevos). El modelo base sin guía obtiene 0 (13) de 126, mientras que el fine-tune v2 obtiene 114 (124) sin guía, lo que demuestra la eficacia del fine-tune para internalizar el lenguaje Aether. Frente a v1, v2 mejora en 12 primeros intentos y 2 tareas tras reparación.

## Limitaciones y advertencias

- Es un especialista en Aether: su rendimiento en Python no se ha medido y los fine-tunes anteriores de esta serie perdieron gran parte de sus capacidades en Python. Para cualquier tarea que no sea Aether, se recomienda usar el modelo base.
- El punto débil es el primer intento en los conjuntos held-out: 42 de 53, frente a 49 del base con guía. La reparación cierra la brecha, por lo que se recomienda mantener el compilador en el bucle de generación.
- Los resultados provienen de una única ejecución de entrenamiento con una sola semilla. En esta serie, dos semillas de una misma receta han escrito primeros programas diferentes en 21 de 126 tareas, por lo que las diferencias pequeñas describen este conjunto de pesos y no la receta.
- El modelo solo soporta inglés (en) según los metadatos.
- La licencia es qwen-community-1.0 (licencia "other"), con restricciones que no se detallan en la información proporcionada. Es necesario revisar el archivo LICENSE del repositorio para conocer las restricciones de uso comercial.
- El tamaño del modelo (101,7 GB en GGUF a ~4,5 bits) requiere hardware de gama alta con al menos 128 GB de VRAM, lo que limita su despliegue en entornos con recursos limitados.
- No se proporcionan datos sobre sesgos conocidos, riesgo de alucinación, latencia, throughput ni longitud de contexto.
- La cuantización a ~4,5 bits puede introducir pérdidas de precisión respecto al modelo en precisión completa, aunque los benchmarks publicados se obtuvieron con los archivos GGUF tal como se publican, servidos por llama.cpp de la misma manera.
- El modelo está entrenado sobre Aether 1.2 (lenguaje 2026-12-08-11); cambios posteriores en el lenguaje podrían requerir un nuevo fine-tune.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-GGUF
- Adaptador LoRA: https://huggingface.co/emkey1/Qwen3.8-Flash-Next-Aether-LoRA
- Fine-tunes anteriores: https://huggingface.co/emkey1/Qwen3.8-27B-Aether y https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Lenguaje Aether (repositorio GitHub): https://github.com/emkey1/aether
- Licencia: archivo LICENSE en el repositorio de Hugging Face
