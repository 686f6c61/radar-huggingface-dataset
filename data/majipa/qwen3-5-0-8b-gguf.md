# Majipa/Qwen3.5-0.8B-GGUF

## Resumen

Qwen3.5-0.8B es un modelo de lenguaje de tipo transformer decoder-only desarrollado por Alibaba Qwen, con 772.845.888 parámetros totales (aproximadamente 0,77 mil millones). Esta ficha describe la colección de cuantizaciones GGUF publicada por el usuario Majipa bajo el identificador Majipa/Qwen3.5-0.8B-GGUF, que permite ejecutar el modelo base localmente mediante llama.cpp en hardware modesto, incluido un portátil con GPU de 4 GiB de VRAM.

El interés de esta publicación no reside en el modelo en sí, sino en la exhaustividad de su trabajo de cuantización: ofrece 31 variantes desde 1 hasta 8 bits, con mediciones propias de velocidad de prompt y generación en un Intel Core i5-9300H con GTX 1650, además de métricas de calidad (entropía cruzada y divergencia KL frente a BF16) sobre WikiText-2. Esto permite elegir el formato con una relación calidad/tamaño/velocidad documentada en lugar de estimada.

El modelo base está pensado para generación de texto conversacional, con modo de razonamiento (thinking) reportado por el editor en los benchmarks MMLU-Redux, IFEval y BFCL v4. Su tamaño reducido lo hace adecuado para prototipado, clasificación, extracción de información y tareas de agente ligero en entornos con recursos limitados. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parámetros totales | 772.845.888 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 tokens en los benchmarks del editor; contexto nativo del modelo base no disponible |
| Tipos de cuantización | IQ1_M, IQ1_S, Q1_0, TQ1_0, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, Q2_0, Q2_K, Q2_K_S, TQ2_0, IQ3_M, IQ3_S, IQ3_XS, IQ3_XXS, Q3_K_L, Q3_K_M, Q3_K_S, IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_M, Q4_K_S, Q5_0, Q5_1, Q5_K_M, Q5_K_S, Q6_K, Q8_0 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales del modelo base presumiblemente en safetensors |
| Tamaño del repositorio | 14,6 GB (conjunto completo de cuantizaciones) |
| Tamaño por archivo | Desde 280,8 MiB (Q1_0) hasta 0,78 GiB (Q8_0) |
| Imatrix | Sí, para las variantes IQ1, IQ2, IQ3, IQ4 y Q2_K_S, generada con WikiText-2 train |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.5-0.8B en la documentación proporcionada: no se especifica si emplea atención lineal, decodificación especulativa, número de capas, dimensión oculta ni composición del dataset de entrenamiento. El editor de las cuantizaciones no incluye estos datos y la model card solo referencia la página del modelo original.

Lo que sí está documentado es el proceso de cuantización. Las variantes IQ (importance matrix) se construyeron con una imatrix calculada sobre el conjunto de entrenamiento de WikiText-2, lo que reduce la pérdida de calidad en comparación con las cuantizaciones "plain" del mismo bit-depth. Las variantes Q1_0, TQ1_0, Q2_0, TQ2_0, Q2_K, Q3_K_* y Q4_0/Q4_1 se generaron sin imatrix. El modelo base se distribuye en BF16 y fue la referencia para calcular entropía cruzada y divergencia KL. No se menciona RLHF, DPO ni proceso de alineación en la información disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Modo de razonamiento (thinking): el editor cita benchmarks del modelo base medidos "in thinking mode", lo que implica soporte de etiquetas think para cadena de pensamiento.
- Function calling / tool use: el benchmark BFCL v4 (Berkeley Function Calling Leaderboard) reportado por Qwen sugiere soporte de llamada a herramientas, aunque la puntuación de 25,3 es baja.
- Seguimiento de instrucciones: evaluado con IFEval (44,0).
- Conocimiento general y razonamiento: evaluado con MMLU-Redux (59,5).
- Capacidades multilingües: no disponibles en la documentación.
- Sin soporte de visión ni audio indicado.
- Ejecutable en CPU pura y con offload parcial a GPU mediante llama.cpp.

## Casos de uso

- Prototipado rápido en portátil: con Q4_K_M (0,50 GiB) el modelo se ejecuta en un i5-9300H a unos 128 tok/s de generación, suficiente para iterar sobre prompts y flujos conversacionales sin infraestructura dedicada.
- Clasificación y etiquetado de texto en local: el tamaño reducido permite procesar lotes de documentos en CPU manteniendo los datos en la máquina, útil en entornos con requisitos de privacidad.
- Extracción de información estructurada: con soporte de tool calling (BFCL v4) se puede integrar en pipelines que conviertan texto libre en JSON o llamadas a funciones, aceptando la tasa de error propia de un modelo de 0,8B.
- Asistente de autocompletado o chat embebido: la variante Q8_0 (0,78 GiB) cabe en GPUs de 4 GiB como la GTX 1650 y ofrece la mayor fidelidad respecto a BF16 (KL 0,0013), adecuada para demos y aplicaciones de escritorio.
- Evaluación de pipelines de cuantización: la tabla completa de entropía cruzada y KL por formato sirve como referencia para comparar el impacto de cada esquema de cuantización en un modelo pequeño antes de aplicarlo a modelos mayores.
- Despliegue en dispositivos de borde: las variantes de 1-2 bits (280-410 MiB) permiten ejecutar el modelo en Raspberry Pi o sistemas con menos de 1 GiB de RAM libre, a costa de una degradación severa de calidad (entropía cruzada de hasta 15,34 en Q1_0).
- Generación de texto de relleno o borradores: para tareas donde la coherencia fina no es crítica, las variantes IQ2/IQ3 ofrecen un equilibrio razonable entre tamaño (0,33-0,44 GiB) y calidad (KL 0,15-0,78).

## Benchmarks y rendimiento

Resultados del modelo base reportados por Qwen (modo thinking), citados por el editor:

| Benchmark | Puntuación |
|---|---:|
| MMLU-Redux | 59,5 |
| IFEval | 44,0 |
| BFCL v4 | 25,3 |

Rendimiento de las cuantizaciones medido por el editor (Intel i5-9300H, 4 hilos CPU, GTX 1650 4 GiB con offload Vulkan, contexto 2048, 32 tokens de prompt / 16 generados):

| Formato | Tamaño (GiB) | Prompt (tok/s) | Generación (tok/s) | Entropía cruzada | KL vs BF16 |
|---|---:|---:|---:|---:|---:|
| BF16 (ref.) | — | — | — | 2,7851 | 0,0000 |
| Q1_0 | 0,27 | 1021,44 | 149,04 | 15,3402 | 12,2463 |
| IQ2_M | 0,36 | 742,34 | 120,23 | 3,3980 | 0,6083 |
| Q2_K_S | 0,39 | 782,69 | 136,57 | 3,5285 | 0,6553 |
| IQ3_M | 0,43 | 694,34 | 106,15 | 2,8370 | 0,1534 |
| Q3_K_M | 0,44 | 679,75 | 118,32 | 2,9755 | 0,2108 |
| IQ4_XS | 0,48 | 747,62 | 110,79 | 2,8289 | 0,0498 |
| Q4_K_M | 0,50 | 677,76 | 128,72 | 2,8179 | 0,0684 |
| Q5_K_M | 0,55 | 604,95 | 120,27 | 2,8232 | 0,0184 |
| Q6_K | 0,60 | 524,27 | 113,39 | 2,7926 | 0,0065 |
| Q8_0 | 0,78 | 551,39 | 97,86 | 2,7892 | 0,0013 |

Observaciones: las cuantizaciones de 1 bit (Q1_0, TQ1_0, Q2_0, TQ2_0) destruyen la distribución de salida (KL superior a 12), por lo que no son utilizables para generación coherente. A partir de IQ3_M la KL baja de 0,16 y la entropía cruzada se mantiene por debajo de 3,0. Q4_K_M ofrece el mejor equilibrio práctico: 0,50 GiB, 128,72 tok/s de generación y KL de 0,0684.

## Requisitos de hardware

- VRAM estimada: desde ~0,3 GiB (variantes de 1 bit) hasta ~0,9 GiB (Q8_0) incluyendo overhead de contexto y caché KV a 2048 tokens.
- GPU recomendadas: cualquier GPU con 2 GiB o más de VRAM para Q4_K_M o superior; GTX 1650 (4 GiB) validada por el editor con offload Vulkan.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GiB libre para las variantes de 4-8 bits; también en CPU pura.
- Despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier frontend compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con la API de endpoints de Hugging Face.
- Throughput medido: 97-149 tok/s de generación en el hardware del editor, con variaciones notables según el formato (Q1_0 el más rápido por menor ancho de banda, Q8_0 el más lento). El prompt processing oscila entre 376 y 1021 tok/s.
- Con 4 hilos de CPU y offload parcial, el modelo es viable en portátiles de gama media-baja; en GPU completa el throughput sería sustancialmente mayor, aunque no se proporcionan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B (este) | 0,77B | no disponible (2048 en benchmarks) | Apache 2.0 | GGUF, 31 variantes | Cuantizaciones con imatrix y mediciones de calidad |
| Qwen2.5-0.5B | 0,49B | 32K (según familia Qwen2.5) | Apache 2.0 | safetensors, GGUF comunitario | Alternativa de tamaño similar de la generación anterior; datos de contexto del base no verificados en esta ficha |
| SmolLM2-1.7B | 1,7B | 8K (según familia SmolLM2) | Apache 2.0 | safetensors, GGUF | Mayor tamaño y contexto; requiere más VRAM |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información proporcionada; las cifras de contexto de las alternativas son orientativas y deben verificarse en sus model cards.

## Limitaciones y advertencias

- Con 0,77B parámetros, la tasa de alucinación es alta en tareas de conocimiento factual; no apto para producción sin verificación externa.
- BFCL v4 de 25,3 indica un soporte de tool calling frágil; las llamadas a funciones pueden ser incorrectas o incompletas.
- IFEval de 44,0 refleja un seguimiento de instrucciones limitado, especialmente en restricciones de formato complejas.
- Las cuantizaciones de 1 bit y Q2_0/TQ2_0 tienen divergencia KL superior a 12 y entropía cruzada superior a 15: producen texto incoherente y no deberían usarse salvo para pruebas de infraestructura.
- El contexto evaluado es de 2048 tokens; no se confirma el contexto nativo del modelo base, por lo que ventanas mayores podrían degradar la calidad.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria de las cuantizaciones.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base podría tener términos adicionales no reflejados en esta ficha; conviene revisar la model card de Qwen/Qwen3.5-0.8B.
- El editor no proporciona datos de arquitectura interna, dataset de entrenamiento ni proceso de alineación, lo que limita la evaluación de sesgos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Majipa/Qwen3.5-0.8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Model card del base (referencia de benchmarks): https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/README.md#benchmark-results
- CSV de benchmarks de velocidad: benchmarks.csv (incluido en el repositorio)
- CSV de calidad: quality.csv (incluido en el repositorio)
- Gráfica de calidad: quality-chart.png (incluida en el repositorio)
- llama.cpp: https://github.com/ggml-org/llama.cpp
