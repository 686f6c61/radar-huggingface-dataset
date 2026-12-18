# femtoAI/femto-mini-1.0_26B_GGUF

## Resumen

femto mini 1.0 (GGUF) es una cuantización extrema del modelo thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y aproximadamente 3,4B activos. Lo publica el usuario femtoAI y reduce el peso del release oficial NVFP4 (19 GB) a un único fichero GGUF de 6,19 GB, es decir, unas 3 veces menos, manteniendo según el autor el 98,3 % de la puntuación global del modelo original.

La propuesta es ejecutar un modelo de codificación agéntica de 26B en una GPU de 8 GB con hasta 237.568 tokens de contexto. Para lograrlo combina expertos enrutados ternarios (valores −1, 0, +1 con una escala FP16 cada 128 pesos, alrededor de 1,75 bits por peso), una rotación Hadamard aplicada en tiempo de ejecución sobre las activaciones, cuantización Q3_K en atención, embeddings y cabeza de salida, y una caché KV de 3 bits (`q3_0`) únicamente en las capas de atención global.

El modelo es relevante porque demuestra que la cuantización entrenada con compresión en el bucle (no un simple redondeo posterior) permite conservar capacidades de razonamiento agéntico en hardware de consumo. Es un modelo solo de texto, en inglés, con licencia Apache 2.0 y orientado a llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida: 40 capas de ventana deslizante y 8 capas de atención global |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | Aproximadamente 3,4B |
| Longitud de contexto | Hasta 237.568 tokens en una GPU de 8 GB (medido en RTX 3070); la longitud máxima nativa del modelo base no está disponible |
| Tipos de cuantizacion | Expertos enrutados ternarios `PTQ1_0` (~1,75 bits/peso); resto en `Q3_K`; media de 1,90 bits por peso; caché KV global `q3_0` (3 bits) y ventana deslizante `q8_0` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 (igual que el modelo base) |
| Formato de pesos | GGUF (`femto-mini-1.0_26B.gguf`, 6,19 GB) |

## Arquitectura y entrenamiento

El modelo base, Inkling-2-Mini de thinkingmachines, es un transformer de mezcla de expertos con 26,4B de parámetros totales y 3,4B activos. La atención está repartida en 40 capas de ventana deslizante y 8 capas de atención global, de modo que solo la caché de las capas globales crece con la longitud de contexto. El modelo base original incluye un codificador de visión que esta versión GGUF no incorpora: la modalidad resultante es únicamente texto.

La cuantización de femtoAI no es un redondeo posterior al entrenamiento. Según la model card, se hizo un ajuste fino con la compresión dentro del bucle de entrenamiento sobre datos agénticos y de uso general, lo que produce resultados muy superiores a la cuantización post-entrenamiento al mismo tamaño. Los expertos enrutados se almacenan en base ternaria con una escala FP16 cada 128 pesos y se guardan en una base rotada mediante Hadamard; llama.cpp aplica la rotación a las activaciones en tiempo de ejecución, con los tamaños de bloque registrados en los metadatos `prism.hadamard.*` del GGUF. La atención, los embeddings y la cabeza de salida usan `Q3_K` estándar de llama.cpp. El build de llama.cpp del autor añade un tipo de caché KV de 3 bits para las capas globales, que cuesta unos 6,4 KB por token y es lo que permite encajar 237K tokens en 8 GB.

## Capacidades

- Generación de texto en inglés con modo conversacional.
- Codificación agéntica: resolución de tareas de software de extremo a extremo (SWE-bench Verified).
- Razonamiento y conocimiento general (MMLU-Redux).
- Generación de código y matemáticas (HumanEval+, MBPP+, MATH-500, GSM8K).
- Seguimiento de instrucciones (IFEval).
- Uso de herramientas y function calling (BFCL v3).
- Contexto largo de hasta 237.568 tokens en GPU de 8 GB, adecuado para sesiones agénticas multi-paso.
- Solo texto: el codificador de visión del modelo base no está incluido.
- No se mencionan capacidades de audio ni etiquetas think en la información disponible.

## Casos de uso

- Agente de codificación en estación de trabajo local: con 237K tokens de contexto y 74,6 en SWE-bench Verified, puede mantener sesiones largas de edición de repositorio (lectura de ficheros, parches, ejecución de tests) en una GPU de 8 GB sin recurrir a la nube.
- Asistente de programación integrado en el IDE: el soporte de tool calling (BFCL v3 de 61,8) permite invocar herramientas de búsqueda, ejecución y edición desde un plugin local.
- Automatización de revisión de código en CI: el modelo cabe en runners con GPU modesta y puede analizar diffs y sugerir correcciones dentro de un pipeline.
- Atención al cliente o asistencia técnica en inglés: conversaciones multi-turno con contexto largo, ejecutables en hardware de consumo y con los datos en local.
- Prototipado de agentes multi-paso: útil para investigadores que necesitan evaluar flujos agénticos con contexto extenso sin presupuesto de GPU de datacenter.
- Despliegue en portátiles Apple Silicon: a 20,7-27 tok/s en MacBook Air M4/M5 con memoria unificada, sirve para uso interactivo individual.
- Generación de código y matemáticas en entornos educativos o de análisis: 94,0 en HumanEval+/MBPP+ y 89,8 en MATH-500/GSM8K con un fichero de 6,2 GB.

## Benchmarks y rendimiento

Evaluados con el mismo harness; SWE-bench Verified sobre las 500 tareas.

| Capacidad | femto 1.0 BF16 KV global | femto 1.0 int3 KV global | Unsloth UD-IQ1_S | Release NVFP4 | Bonsai 2.5 27B (base Qwen3.8-27B) |
|---|:-:|:-:|:-:|:-:|:-:|
| SWE-bench Verified | 74,6 | 73,6 | 72,4 | 75,6 | 74,8 |
| MMLU-Redux (media de 7 QA) | 73,8 | 73,9 | 76,0 | 78,1 | 74,9 |
| HumanEval+, MBPP+ | 94,0 | 94,2 | 93,4 | 95,6 | 93,6 |
| MATH-500, GSM8K | 89,8 | 88,3 | 91,1 | 92,0 | 84,9 |
| IFEval | 91,5 | 88,5 | 90,4 | 90,4 | 93,0 |
| BFCL v3 | 61,8 | 60,9 | 61,1 | 62,3 | 74,4 |
| Media de las seis | 80,9 | 79,9 | 80,7 | 82,3 | 82,6 |
| Peso | 6,2 GB | 6,2 GB | 7,76 GB | 19 GB | 5,9 GB |
| Cabe en 8 GB con contexto largo | Sí | Sí, 237K | No | No | Sí, 90K |

Con la caché KV global en int3 se pierde aproximadamente un punto global (97,1 % del release), sobre todo en seguimiento de instrucciones, a cambio de encajar el contexto en 8 GB.

Contexto limitado a lo que cabe en 8 GB en SWE-bench Verified: femto 1.0 obtiene 74,2 con 237K de contexto (solo 2 de 373 tareas resueltas se quedan sin espacio), frente a 60,6 de Bonsai 2.5 27B con 90K (71 de 374 tareas sin espacio).

Velocidad de decodificación en un solo flujo (batch 1):

| Hardware | Memoria | tok/s |
|---|---|:-:|
| NVIDIA RTX PRO 4000 Blackwell | 24 GB GDDR7 | 98,5 (98,0 con KV global int3) |
| NVIDIA GeForce RTX 3070 | 8 GB GDDR6 | 71,0 |
| NVIDIA DGX Spark | 128 GB unificada | 62,1 |
| NVIDIA GeForce RTX 4070 Laptop | 8 GB GDDR6 | 60 |
| Apple MacBook Air M5 | 16 GB unificada | 27,0 |
| Apple MacBook Air M4 | 24 GB unificada | 20,7 |

En RTX 3070, femto 1.0 decodifica unas 2 veces más rápido que Bonsai 2.5 27B: 71,0 frente a 35,1 tok/s con contexto vacío y 47,9 frente a 22,2 a 64K.

## Requisitos de hardware

- VRAM: el fichero pesa 6,19 GB; con la caché KV int3 global (unos 6,4 KB por token) cabe en una GPU de 8 GB con hasta 237.568 tokens de contexto.
- GPU recomendadas: RTX 3070 (8 GB) como referencia medida; RTX 4070 Laptop (8 GB); RTX PRO 4000 Blackwell (24 GB) para mayor velocidad; DGX Spark.
- Consumer GPU: sí, en tarjetas de 8 GB o más. También en Apple Silicon con memoria unificada (MacBook Air M4/M5).
- Despliegue: llama.cpp con los kernels de femto (build propio con tipo de caché KV `q3_0`); app Femto Chat para Windows, Mac y Linux (incluye llama.cpp precompilado, Open WebUI y ajustes recomendados); compatible con endpoints.
- Latencia y throughput: 71,0 tok/s en RTX 3070 con contexto vacío y 47,9 tok/s a 64K; 98,5 tok/s en RTX PRO 4000 Blackwell; 20,7-27,0 tok/s en MacBook Air M4/M5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto en 8 GB | SWE-bench Verified | Media de seis benchmarks | Licencia | Peso |
|---|---|---|---|---|---|---|
| femto 1.0 (int3 KV) | 26,07B totales / 3,4B activos | 237K | 73,6 | 79,9 | Apache 2.0 | 6,2 GB |
| Release NVFP4 de Inkling-2-Mini | 26,4B / 3,4B activos | No cabe | 75,6 | 82,3 | Apache 2.0 | 19 GB |
| Unsloth UD-IQ1_S | 26,4B / 3,4B activos | No cabe | 72,4 | 80,7 | Apache 2.0 | 7,76 GB |
| Bonsai 2.5 27B (base Qwen3.8-27B) | 27B densos | 90K | 74,8 | 82,6 | no disponible | 5,9 GB |

La ventaja diferencial de femto 1.0 es la combinación de contexto de 237K en 8 GB y velocidad de decodificación MoE; su principal desventaja frente a Bonsai 2.5 27B es el uso de herramientas (BFCL v3 de 61,8 frente a 74,4) y el conocimiento (73,8 frente a 74,9).

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe declarado.
- Solo texto: el codificador de visión del modelo base no está incluido.
- La cuantización a 1,90 bits por peso degrada especialmente el recuerdo de conocimiento (MMLU-Redux cae 4,3 puntos frente al release) y el seguimiento de instrucciones al activar la caché KV int3 (91,5 a 88,5 en IFEval).
- Riesgo de alucinación inherente a modelos de este tamaño y a la cuantización agresiva; no se han publicado evaluaciones de calibración ni de tasas de alucinación.
- Requiere el build de llama.cpp de femto para el tipo de caché KV `q3_0`; con llama.cpp estándar no se obtiene el contexto de 237K en 8 GB.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (thinkingmachines/Inkling-2-Mini), también Apache 2.0 según la model card.
- El uso de herramientas (BFCL v3 de 61,8) es notablemente inferior al de alternativas como Bonsai 2.5 27B; para flujos agénticos con muchas llamadas a herramientas conviene validar el comportamiento en producción.
- No se dispone de datos sobre sesgos, toxicidad ni evaluaciones de seguridad en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de la model card: https://cdn-uploads.huggingface.co/production/uploads/64f0dffc1fe61d697758e382/ODolsOOhV6XKNZDMgHUGq.png
