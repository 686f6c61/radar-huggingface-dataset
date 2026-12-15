# femtoAI/femto-mini-1.0_26B_GGUF

## Resumen

femto mini 1.0 (GGUF) es una cuantización agresiva del modelo base thinkingmachines/Inkling-2-Mini, un modelo de mezcla de expertos (MoE) de 26.400 millones de parámetros totales y 3.400 millones activos. Lo publica el usuario femtoAI en Hugging Face bajo licencia Apache 2.0, con un fichero GGUF de 6,19 GB que promedia 1,90 bits por peso. El objetivo declarado es ejecutar tareas de programación agéntica sobre una GPU de 8 GB con hasta 237.568 tokens de contexto.

El modelo resuelve un problema muy concreto: el lanzamiento oficial en NVFP4 ocupa 19 GB, lo que lo deja fuera de tarjetas de gama media y de portátiles. Esta versión reduce el tamaño unas tres veces manteniendo, según el autor, el 98,3 % de la puntuación global del modelo original en su batería de benchmarks, con una decodificación de unos 71 tokens por segundo en una RTX 3070.

La relevancia actual está en la combinación de tres técnicas: expertos enrutados ternarios, una rotación de Hadamard aplicada en tiempo de ejecución y una caché KV de 3 bits para las capas de atención global. Es una ficha orientada a desarrolladores que necesitan evaluar si un modelo MoE cuantizado a menos de 2 bits por peso es viable en producción sobre hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 40 capas de ventana deslizante y 8 capas de atención global |
| Parametros totales | 26.070.385.152 (26,4B segun el autor) |
| Parametros activos | 3,4B |
| Longitud de contexto | Hasta 237.568 tokens en una GPU de 8 GB (medido por el autor); longitud maxima nativa no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0 (~1,75 bits/peso) en expertos enrutados; Q3_K en atención, embeddings y cabeza de salida; KV cache q3_0 (global) y q8_0 (ventana deslizante) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Inkling 2 Mini es un transformer de mezcla de expertos con 26,4B de parámetros totales y 3,4B activos por token. La arquitectura alterna 40 capas de atención de ventana deslizante con 8 capas de atención global, de modo que solo la caché de estas últimas crece con la longitud de contexto. Esa decisión de diseño es la que permite sostener contextos muy largos con un presupuesto de memoria reducido.

La cuantización de femto mini 1.0 no es una simple conversión posterior al entrenamiento. Los expertos enrutados se almacenan en valores ternarios {−1, 0, +1} con una escala FP16 cada 128 pesos, y los pesos se guardan en una base rotada mediante una transformación de Hadamard que llama.cpp aplica sobre las activaciones en tiempo de ejecución; los tamaños de bloque quedan registrados en los metadatos del GGUF bajo el prefijo `prism.hadamard.*`. El resto de componentes usa Q3_K estándar. Según el autor, el modelo se ajustó con compresión en el bucle de entrenamiento para igualar al original en datos agénticos y de uso general, lo que produce resultados muy superiores a una cuantización post-entrenamiento del mismo tamaño. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés.
- Programación agéntica: resolución de tareas de software de extremo a extremo, evaluada con SWE-bench Verified.
- Generación de código y matemáticas: evaluada con HumanEval+, MBPP+, MATH-500 y GSM8K.
- Uso de herramientas (tool calling / function calling), evaluado con BFCL v3.
- Razonamiento multietapa y seguimiento de instrucciones (IFEval).
- Contexto largo de hasta 237.568 tokens en 8 GB, adecuado para sesiones agénticas prolongadas.
- Solo texto: el codificador de visión del modelo base no está incluido en esta build.
- No se menciona modo de razonamiento extendido ni capacidades de audio en la información disponible.

## Casos de uso

- Programación agéntica en estación de trabajo con GPU de 8 GB: el modelo puede ejecutar sesiones de resolución de incidencias sobre repositorios reales gracias a sus 237K tokens de contexto, que absorben trayectorias largas de edición y lectura de ficheros sin truncar.
- Asistente de código integrado en el IDE local: con 71 tok/s en una RTX 3070 y un fichero de 6,2 GB, es viable mantener el modelo residente en memoria mientras se trabaja, sin depender de API externas ni de conexión.
- Automatización de revisión de pull requests: el soporte de tool calling (BFCL v3 de 61,8) permite encadenar llamadas a herramientas de lectura de diff, ejecución de tests y consulta de documentación dentro de un pipeline de CI.
- Agentes de terminal y búsqueda web: la aplicación Femto Chat empaqueta el modelo con una terminal y búsqueda web como herramientas, un escenario de uso directo para tareas de investigación y automatización local.
- Prototipado en portátiles Apple Silicon: con 20,7 tok/s en un MacBook Air M4 y 27,0 tok/s en un M5, sirve para desarrollo y pruebas de agentes fuera de un servidor.
- Despliegue en hardware con memoria unificada: en un DGX Spark de 128 GB rinde 62,1 tok/s, útil para servir el modelo a un equipo pequeño con contexto largo.
- Evaluación comparativa de cuantizaciones: como referencia reproducible para medir cuánto se pierde al bajar de NVFP4 (19 GB) a menos de 2 bits por peso, con datos públicos por capacidad.

## Benchmarks y rendimiento

Datos publicados por el autor, evaluados con el mismo arnés; SWE-bench Verified sobre las 500 tareas.

| Capacidad | femto 1.0 KV global BF16 | femto 1.0 KV global int3 | Unsloth UD-IQ1_S | Release NVFP4 | Bonsai 2.5 27B (base Qwen3.8-27B) |
|---|---:|---:|---:|---:|---:|
| SWE-bench Verified (agéntico) | 74,6 | 73,6 | 72,4 | 75,6 | 74,8 |
| MMLU-Redux (media de 7 QA) | 73,8 | 73,9 | 76,0 | 78,1 | 74,9 |
| HumanEval+ / MBPP+ | 94,0 | 94,2 | 93,4 | 95,6 | 93,6 |
| MATH-500 / GSM8K | 89,8 | 88,3 | 91,1 | 92,0 | 84,9 |
| IFEval | 91,5 | 88,5 | 90,4 | 90,4 | 93,0 |
| BFCL v3 (tool use) | 61,8 | 60,9 | 61,1 | 62,3 | 74,4 |
| Media de las seis | 80,9 | 79,9 | 80,7 | 82,3 | 82,6 |
| Peso de los ficheros | 6,2 GB | 6,2 GB | 7,76 GB | 19 GB | 5,9 GB |
| Cabe en 8 GB con contexto largo | Sí | Sí, 237K | No | No | Sí, 90K |

Retención respecto al lanzamiento oficial: 98,3 % de la puntuación global con KV global en BF16 y 97,1 % con KV global en int3. La mayor pérdida con BF16 es en conocimiento (−4,3); la mayor pérdida al pasar a int3 es en seguimiento de instrucciones.

Impacto del límite de contexto en 8 GB (SWE-bench Verified recortado al contexto máximo que cada modelo sostiene en 8 GB):

| Modelo | Contexto maximo en 8 GB | SWE-bench Verified | SWE-bench Verified con recorte a 8 GB |
|---|---:|---:|---:|
| femto 1.0 | 237K | 74,6 | 74,2 |
| Bonsai 2.5 27B | 90K | 74,8 | 60,6 |

Con 237K tokens solo 2 de 373 tareas resueltas se quedan sin espacio; con 90K, 71 de 374.

Velocidad de decodificación en flujo único (batch 1):

| Hardware | Memoria | tok/s |
|---|---|---:|
| NVIDIA RTX PRO 4000 Blackwell | 24 GB GDDR7 | 98,5 (98,0 con KV global int3) |
| NVIDIA GeForce RTX 3070 | 8 GB GDDR6 | 71,0 |
| NVIDIA DGX Spark | 128 GB unificada | 62,1 |
| NVIDIA GeForce RTX 4070 Laptop | 8 GB GDDR6 | 60 |
| Apple MacBook Air M5 | 16 GB unificada | 27,0 |
| Apple MacBook Air M4 | 24 GB unificada | 20,7 |

En una RTX 3070, femto 1.0 decodifica aproximadamente el doble de rápido que Bonsai 2.5 27B: 71,0 frente a 35,1 tok/s con contexto vacío, y 47,9 frente a 22,2 a 64K de contexto, gracias a leer solo 3,4B de parámetros activos por token.

## Requisitos de hardware

- VRAM estimada: el fichero ocupa 6,19 GB en disco; con caché KV de 3 bits en las capas globales y q8_0 en las de ventana deslizante, el coste es de unos 6,4 KB por token, lo que permite 237.568 tokens dentro de una tarjeta de 8 GB.
- GPU recomendadas: RTX 3070 (8 GB) como referencia principal; también RTX PRO 4000 Blackwell (24 GB), DGX Spark (128 GB unificada) y RTX 4070 Laptop (8 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB o más, con contexto largo. En Apple Silicon, con 16 GB unificadas (MacBook Air M5) rinde 27 tok/s.
- Opciones de despliegue: llama.cpp con los kernels de femto (imprescindible para la rotación de Hadamard y el tipo KV q3_0), la aplicación Femto Chat para Windows, Mac y Linux, y Open WebUI como interfaz. No se menciona soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 98,5 tok/s en RTX PRO 4000 Blackwell, 71,0 en RTX 3070, 62,1 en DGX Spark, 60 en RTX 4070 Laptop, 27,0 en MacBook Air M5 y 20,7 en MacBook Air M4, todos en batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto en 8 GB | Media de benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| femto mini 1.0 26B GGUF | 26,4B totales / 3,4B activos | 237K | 80,9 (BF16 KV) / 79,9 (int3) | Apache 2.0 | GGUF en Hugging Face, 6,2 GB |
| Inkling 2 Mini (release NVFP4) | 26,4B totales / 3,4B activos | No cabe en 8 GB | 82,3 | Apache 2.0 | Lanzamiento oficial, 19 GB |
| Unsloth UD-IQ1_S | 26,4B totales / 3,4B activos | No cabe en 8 GB | 80,7 | Apache 2.0 | GGUF cuantizado, 7,76 GB |
| Bonsai 2.5 27B (base Qwen3.8-27B) | 27B densos | 90K | 82,6 | No disponible | 5,9 GB |

Las diferencias clave: femto 1.0 es la única de las tres cuantizaciones del modelo base que cabe en 8 GB con contexto largo, y multiplica por más de dos el contexto disponible frente a Bonsai 2.5 27B en la misma tarjeta. Bonsai 2.5 27B supera a femto 1.0 en tool use (74,4 frente a 61,8) y en IFEval, pero cae en picado cuando el contexto se recorta a 8 GB (60,6 frente a 74,2 en SWE-bench Verified).

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay datos de rendimiento en castellano ni en otros idiomas.
- Solo texto: el codificador de visión del modelo base no está incluido, por lo que no admite entradas de imagen.
- Pérdida de conocimiento: la mayor caída respecto al lanzamiento oficial está en MMLU-Redux (−4,3 puntos con KV global en BF16), lo que afecta a tareas de recuerdo factual.
- Tool use más débil que alternativas: BFCL v3 de 61,8 frente a 74,4 de Bonsai 2.5 27B; conviene validar el encadenamiento de herramientas antes de llevarlo a producción.
- Dependencia de un fork: la rotación de Hadamard en tiempo de ejecución y el tipo KV q3_0 requieren la build de llama.cpp de femto; con llama.cpp estándar el modelo puede no cargar o no funcionar correctamente.
- Contexto máximo dependiente del hardware: los 237K tokens están medidos en una RTX 3070 de 8 GB; con menos VRAM o sin el tipo KV de 3 bits el contexto disponible se reduce.
- Riesgo de alucinación: inherente a modelos de este tamaño y agravado por la cuantización ternaria; no se han publicado tasas de alucinación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de ajuste del autor.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Fecha de publicación: los metadatos del Hub indican creación el 2026-12-11 y actualización el 2026-12-14; el modelo es muy reciente y cuenta con 2.535 descargas y 8 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Descarga de Femto Chat: https://www (enlace incompleto en la información proporcionada)
