# femtoAI/femto-mini-1.0_26B_GGUF

## Resumen
femto mini 1.0 es una cuantización de tipo ternario del modelo thinkingmachines/Inkling-2-Mini, un transformer de mezcla de expertos (MoE) con 26.070.385.152 parámetros totales y 3.400 millones de parámetros activos por token. Lo desarrolla femtoAI y su objetivo es claro: permitir ejecutar un modelo de 26B con capacidades de codificación agéntica en una GPU de 8 GB, manteniendo hasta 237.568 tokens de contexto. El archivo GGUF pesa 6,19 GB, lo que supone aproximadamente un tercio del tamaño de la publicación oficial en NVFP4 (19 GB).

La innovación principal es la combinación de expertos enrutados almacenados en formato ternario ({−1, 0, +1} con una escala FP16 cada 128 pesos), una rotación de Hadamard aplicada en tiempo de ejecución y una caché KV de 3 bits para las capas de atención global. Según el autor, el modelo conserva el 98,3 % de la puntuación global de la versión oficial y decodifica a unas 71 tok/s en una RTX 3070.

Es relevante ahora porque demuestra que la cuantización extrema entrenada con compresión en el bucle puede hacer viables modelos MoE de gran contexto en hardware de consumo, un nicho donde las alternativas densas de 27B se quedan sin contexto o pierden rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con 40 capas de atención de ventana deslizante y 8 capas de atención global |
| Parametros totales | 26.070.385.152 |
| Parametros activos | 3.400 millones por token |
| Longitud de contexto | 237.568 tokens en una GPU de 8 GB (medido por el autor) |
| Tipos de cuantizacion | Ternaria (PTQ1_0, ~1,75 bits por peso) en expertos enrutados; Q3_K en atención, embeddings y cabeza de salida; promedio de 1,90 bits por peso |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp con kernels propios de femto) |

## Arquitectura y entrenamiento
El modelo base, Inkling-2-Mini, es un MoE con 26,4B de parámetros totales y 3,4B activos, que combina 40 capas de atención de ventana deslizante con 8 capas de atención global. Esta mezcla hace que solo la caché de las capas globales crezca con el contexto, lo que resulta clave para alcanzar ventanas largas con memoria limitada. La cuantización de femtoAI almacena los expertos enrutados en ternario con una escala FP16 por cada 128 pesos, aplica una rotación de Hadamard en tiempo de ejecución (los pesos se guardan en una base rotada y llama.cpp rota las activaciones al vuelo) y usa Q3_K para el resto de componentes.

El detalle técnico más relevante es que no se trata de una cuantización posterior al entrenamiento: el autor indica que afinó el modelo con la compresión en el bucle para igualar al original en datos agénticos y de uso general. Además, su build de llama.cpp incorpora un tipo de caché KV de 3 bits (`q3_0`) para las capas globales, manteniendo las capas de ventana deslizante en `q8_0`, con un coste de unos 6,4 KB por token. Ese es el dato que explica que quepan 237K tokens en una tarjeta de 8 GB. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades
- Generación de texto conversacional en inglés.
- Codificación agéntica: resolución de tareas de ingeniería de software con múltiples pasos, evaluada en SWE-bench Verified.
- Razonamiento matemático (MATH-500, GSM8K) y conocimiento general (MMLU-Redux).
- Generación de código (HumanEval+, MBPP+).
- Uso de herramientas y function calling (evaluado en BFCL v3).
- Seguimiento de instrucciones (IFEval).
- Contexto largo de hasta 237.568 tokens en hardware de 8 GB, útil para sesiones agénticas prolongadas.
- Solo texto: no incluye el codificador visual del modelo base.
- No se mencionan capacidades de audio ni etiquetas think en la información disponible.

## Casos de uso
- Codificación agéntica en estaciones de trabajo modestas: el modelo puede resolver tareas de SWE-bench Verified con 74,6 puntos y mantener sesiones largas gracias a sus 237K tokens de contexto, lo que permite iterar sobre repositorios completos sin truncar el historial.
- Asistentes de programación en local con GPU de 8 GB: al decodificar a 71 tok/s en una RTX 3070, es viable integrarlo en un IDE o CLI de agente sin depender de la nube.
- Automatización de pipelines de CI/CD: su soporte de tool calling (61,8 en BFCL v3) permite encadenar acciones como leer errores de compilación, proponer parches y ejecutar pruebas dentro de un flujo automatizado.
- Atención al cliente técnica multi-turno: la ventana de 237K tokens permite arrastrar historiales largos y documentación de producto sin perder contexto, aunque el soporte se limita al inglés.
- Análisis de bases de código extensas: con contexto largo y buen rendimiento en HumanEval+ (94,0) y MBPP+ (94,2), puede resumir, documentar o refactorizar módulos grandes en una sola pasada.
- Despliegue en portátiles y equipos Apple Silicon: rinde a 27 tok/s en un MacBook Air M5 y 20,7 tok/s en un M4, lo que permite prototipado y uso personal sin GPU dedicada.
- Evaluación de agentes en investigación: su perfil de rendimiento cercano a la versión oficial con un tercio del tamaño lo hace útil para experimentos de agentes con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

| Capacidad | femto 1.0 (KV global BF16) | femto 1.0 (KV global int3) | Unsloth UD-IQ1_S | Release NVFP4 | Bonsai 2.5 27B |
|---|:-:|:-:|:-:|:-:|:-:|
| Codificación agéntica: SWE-bench Verified | 74,6 | 73,6 | 72,4 | 75,6 | 74,8 |
| Conocimiento: MMLU-Redux (media 7-QA) | 73,8 | 73,9 | 76,0 | 78,1 | 74,9 |
| Código: HumanEval+, MBPP+ | 94,0 | 94,2 | 93,4 | 95,6 | 93,6 |
| Matemáticas: MATH-500, GSM8K | 89,8 | 88,3 | 91,1 | 92,0 | 84,9 |
| Seguimiento de instrucciones: IFEval | 91,5 | 88,5 | 90,4 | 90,4 | 93,0 |
| Uso de herramientas: BFCL v3 | 61,8 | 60,9 | 61,1 | 62,3 | 74,4 |
| Global (media de las seis) | 80,9 | 79,9 | 80,7 | 82,3 | 82,6 |
| Pesos | 6,2 GB | 6,2 GB | 7,76 GB | 19 GB | 5,9 GB |
| Cabe en 8 GB con contexto largo | Sí | Sí, 237K | No | No | Sí, 90K |

En SWE-bench Verified con el contexto limitado a lo que cabe en 8 GB, femto 1.0 obtiene 74,2 frente a 60,6 de Bonsai 2.5 27B, porque a 237K tokens solo 2 de 373 tareas resueltas se quedan sin espacio, frente a 71 de 374 a 90K. En velocidad, en una RTX 3070 decodifica a 71,0 tok/s con contexto vacío y 47,9 tok/s a 64K, frente a 35,1 y 22,2 de Bonsai 2.5 27B. Otras medidas del autor: 98,5 tok/s en RTX PRO 4000 Blackwell, 62,1 en DGX Spark, 60 en RTX 4070 Laptop y 27,0 en MacBook Air M5.

## Requisitos de hardware
- VRAM estimada: 6,19 GB de pesos; con la caché KV int3 para capas globales, unos 6,4 KB por token, lo que permite 237.568 tokens en una GPU de 8 GB.
- GPU recomendadas: RTX 3070 (8 GB) como referencia mínima; RTX PRO 4000 Blackwell (24 GB) para máximo rendimiento; DGX Spark (128 GB unificados); RTX 4070 Laptop (8 GB).
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como la RTX 3070 o la RTX 4070 Laptop; también en Apple Silicon con memoria unificada (M4, M5).
- Opciones de despliegue: exclusivamente llama.cpp con los kernels de femto. La model card advierte que llama.cpp estándar, Ollama y LM Studio rechazarán el archivo o darán salida incorrecta, porque el tipo ternario `PTQ1_0`, la rotación de Hadamard y la caché KV `q3_0` no están en la versión principal.
- Latencia y throughput: 71,0 tok/s en RTX 3070 con contexto vacío, 47,9 tok/s a 64K; 98,5 tok/s en RTX PRO 4000 Blackwell; 62,1 en DGX Spark; 60 en RTX 4070 Laptop; 27,0 en MacBook Air M5; 20,7 en MacBook Air M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto en 8 GB | SWE-bench Verified | Global | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| femto mini 1.0 26B | 26,07B totales / 3,4B activos | 237K | 74,6 | 80,9 | Apache 2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (release NVFP4) | 26,4B totales / 3,4B activos | No cabe | 75,6 | 82,3 | Apache 2.0 | Publicación oficial |
| Unsloth UD-IQ1_S | No disponible | No cabe | 72,4 | 80,7 | No disponible | GGUF en Hugging Face |
| Bonsai 2.5 27B (base Qwen3.8-27B) | 27B densos | 90K | 74,8 | 82,6 | No disponible | No disponible |

## Limitaciones y advertencias
- Solo texto: no incluye el codificador visual de Inkling 2 Mini.
- El conocimiento es la capacidad que más pierde respecto a la versión oficial: 73,8 frente a 78,1 en MMLU-Redux, una caída de 4,3 puntos.
- La caché KV int3 reduce la puntuación global en un punto adicional (79,9 frente a 80,9), sobre todo en seguimiento de instrucciones (88,5 frente a 91,5).
- Solo soporta inglés, lo que limita su uso en producción para usuarios hispanohablantes.
- Requiere una build específica de llama.cpp; las herramientas estándar (Ollama, LM Studio, llama.cpp principal) no cargan el archivo o producen salida incorrecta.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los kernels de femto, cuyo enlace público aún no estaba disponible en el momento de la publicación.
- El rendimiento en BFCL v3 (61,8) es notablemente inferior al de Bonsai 2.5 27B (74,4), lo que desaconseja su uso en flujos de tool calling complejos.
- No se han publicado detalles sobre la composición del dataset de entrenamiento ni sobre posibles sesgos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/femtoAI/femto-mini-1.0_26B_GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Kernels de llama.cpp de femto: no disponible (la model card indica que se publicarán pronto)
- Paper, blog o demo: no disponible
