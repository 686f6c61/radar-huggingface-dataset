# Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3

## Resumen

Omega-Arsenal-31B-Final-2.88bpw-EXL3 es una cuantización EXL3 (ExLlamaV3) del modelo base ReadyArt/Omega-Arsenal-31B-Final, publicada por el usuario Alian134. Se trata de una versión cuantizada a 2,88 bits por peso construida con calibración de 13.312 tokens y perfilado de sensibilidad específico del fine-tune, orientada a ejecutar un modelo de 31B en GPU de 16 GB de VRAM. Incluye codificador de visión cuantizado a 6,00 bpw y está marcada como no apta para todas las audiencias por su uso en roleplay y contenido NSFW.

La model card documenta dos variantes principales de 2,88 bpw: la versión original, calibrada con 8k tokens y con más protección de atención global, y la 2.88bpw-v2, que recorta dicha protección para conservar más bits en las capas MLP de razonamiento y creatividad. El repositorio también incluye las variantes 2.74bpw y 2.70bpw.

Su relevancia actual reside en que las etiquetas y la documentación lo identifican como un modelo basado en Gemma 4 con soporte de visión, cuantizado de forma agresiva con métricas de auditoría KLD y tablas de contexto recomendado para tarjetas de 16 GB mediante TabbyAPI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante (atención global y local), base Gemma 4; encoder de visión SigLIP (Gemma4VisionModel) |
| Parámetros totales | 7.622.881.516 según metadatos del Hub; el nombre del modelo indica 31B, dato no coincidente y no aclarado en la model card |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Contexto máximo del modelo base: no disponible. Contextos recomendados en 16 GB con TabbyAPI: 40.960 tokens (2.88bpw, modo 6,4, escritorio estándar) hasta 54.272 tokens (techo máximo de 16 GB); 58.368–70.656 tokens en 2.74bpw; 62.464–74.752 tokens en 2.70bpw; 20.480–33.792 tokens con visión activada |
| Tipos de cuantización | EXL3 a 2.88 bpw (v1 y v2), 2.74 bpw y 2.70 bpw; cabeza de salida en 8 bits; embeddings de tokens en BF16 sin pérdida; torre de visión a 6,00 bpw (VB6) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato EXL3 para exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un Gemma 4 de 31B (según la nomenclatura del repositorio) con atención de ventana deslizante que combina capas de atención local y global, y una torre de visión SigLIP denominada Gemma4VisionModel. La cuantización EXL3 utiliza un promedio de 2,74–2,88 bits por peso (excluyendo la cabeza de salida), con escalado automático por canal de la salida que elige escalas de 8 o 16 bits por capa según el error resultante. La cabeza de salida se mantiene en 8 bits para preservar el vocabulario completo, y los embeddings de tokens quedan en BF16 sin cuantizar en RAM del sistema (0 MB de VRAM en ExLlamaV3). La torre de visión se cuantiza a 6,00 bpw (VB6), elegida tras medir similitud coseno de 0,996350, RMSE de 0,121885 y SQNR de 21,34 dB frente al BF16 original, con un equilibrio entre fidelidad visual y contexto disponible en 16 GB.

La receta de cuantización emplea 240 secuencias de 12.288 tokens (2,95 millones de tokens) mezclando roleplay multiturno, ficción creativa, fichas de personaje, lore enciclopédico, diálogo y preguntas y respuestas de instrucción y lógica. El perfilado de sensibilidad combina atribución de sensibilidad del Gemma 4 base (noise_attrib.json de Dino0040) con sondeo de error específico del fine-tune. La variante 2.88bpw-v2 recorta las protecciones de atención global para asignar más bits a las capas MLP de razonamiento y creatividad. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO).

## Capacidades

- Generación de texto y narrativa creativa, con especialización declarada en roleplay multiturno.
- Razonamiento de múltiples pasos y matemáticas, auditado con aritmética encadenada y pistas enterradas entre turnos.
- Comprensión de instrucciones complejas, incluidas restricciones negativas de formato y bloqueos de persona.
- Procesamiento de imágenes mediante la torre de visión SigLIP cuantizada a 6,00 bpw.
- Modo de pensamiento opcional, activable mediante el parámetro enable_thinking en la configuración de auditoría.
- Atención de ventana deslizante con contexto largo: hasta 53–74k tokens en 16 GB según la variante.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes: no documentadas de forma explícita; la auditoría multiturno sugiere seguimiento de instrucciones sostenido en conversaciones largas.
- Multilingüismo: no disponible.

## Casos de uso

- Roleplay y ficción interactiva: el modelo está ajustado y auditado específicamente en conversaciones multiturno con fichas de personaje y bloqueos de persona, y los contextos de 40k–70k tokens en 16 GB permiten mantener personajes y tramas largas sin recortar el historial.
- Aplicaciones de chat con personajes en local: con 12,1–12,8 GB de pesos en GPU y configuración de TabbyAPI documentada, cabe en tarjetas de 16 GB de consumo, lo que permite desplegar asistentes conversacionales privados sin servicios en la nube.
- Escritura creativa de largo aliento: la variante 2.88bpw-v2 prioriza bits en las MLP creativas, y el contexto de hasta 53k tokens (modo estándar, techo de 16 GB) permite trabajar con novelas o guiones extensos como referencia.
- Asistente de instrucciones con base documental: el modo de pensamiento y la ventana de contexto larga permiten respuestas con razonamiento sobre documentos extensos en un entorno local.
- Análisis de imágenes en local: con la torre de visión VB6 activada (vision_offload: false) se obtienen hasta 33.792 tokens de contexto visual en 16 GB, útil para descripción de imágenes o moderación de contenido visual en entornos privados.
- Evaluación de cuantizaciones por desarrolladores: el repositorio ofrece métricas KLD, coincidencia top-1 y auditorías de contexto que sirven como referencia para decidir el equilibrio entre bpw, contexto y fidelidad en hardware de 16 GB.
- Integración en TabbyAPI para pipelines de generación: la model card detalla parámetros concretos (max_batch_size: 1, chunk_size: 2048, cache_mode: 6,4, EXL3_QC_STAGING=0) que facilitan un despliegue reproducible con latencias de prefill conocidas (EXL3_QC_STAGING=0 ralentiza el prefill un 30 % aproximadamente).

## Benchmarks y rendimiento

La model card proporciona una auditoría KLD sobre 16 filas no vistas (131.056 tokens, 16 secuencias de 8.192 tokens, vocabulario completo de 262.144 en float32) frente a log-probabilidades caching BF16. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

| Cuantización | KLD global (16 filas) | Coincidencia top-1 | Roleplay (fila 1) | Instrucción (fila 10) | Matemáticas / lógica (fila 14) |
|---|---|---|---|---|---|
| 2.88bpw-v2 | 0,501140 | 79,18 % | 0,483139 | 0,749804 | 0,535066 |
| 2.74bpw | 0,591784 | 77,37 % | 0,578722 | 0,896300 | 0,714237 |
| 2.88bpw | 0,525276 | 78,94 % | 0,497416 | 0,818724 | 0,581806 |
| 2.70bpw | 0,598519 | 76,82 % | 0,564447 | 0,918146 | 0,743610 |
| i1-IQ4_XS | 0,475880 | 78,93 % | 0,493473 | 0,651682 | 0,464633 |

Calidad de la torre de visión frente a BF16:

| Tasa de bits | Similitud coseno | RMSE | SQNR | Contexto visual en 16 GB |
|---|---|---|---|---|
| VB4 (4,02 bpw) | 0,952367 | 0,438280 | 10,23 dB | 39.936 (39k) |
| VB6 (6,00 bpw, seleccionado) | 0,996350 | 0,121885 | 21,34 dB | 34.816 (34k) |
| VB8 (8,00 bpw) | 0,999677 | 0,037616 | 31,55 dB | 29.696 (29k) |

## Requisitos de hardware

- VRAM estimada para pesos: 12,8 GB en las variantes 2.88bpw y 2.88bpw-v2; 12,3 GB en 2.74bpw; 12,1 GB en 2.70bpw. El codificador de visión VB6 ocupa unos 490 MB adicionales.
- GPU objetivo: tarjetas con 16 GB de VRAM. Las cifras de contexto recomendadas presuponen ese límite; con más VRAM el contexto sería mayor, aunque no se documentan cifras para otras GPUs.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB (la model card no enumera modelos concretos; no se dispone de datos para RTX 4090, A100 o H100).
- Opciones de despliegue: ExLlamaV3 con TabbyAPI como runtime documentado; no se mencionan llama.cpp, Ollama, vLLM ni TGI (el formato EXL3 es específico de ExLlamaV3).
- Configuración recomendada en TabbyAPI: max_batch_size: 1 (los valores por defecto de 4 impiden cargar en 16 GB incluso con 2k de contexto), chunk_size: 2048, vision_offload: false, cache_mode: 6,4, EXL3_QC_STAGING=0 (recupera unos 3–4k tokens extra a cambio de un prefill un 30 % más lento).
- Latencia y throughput: no se publican números absolutos; solo la variación relativa del prefill con EXL3_QC_STAGING=0.
- Contexto recomendado en 16 GB (cache_mode 6,4, chunk_size 2048, sin visión): 2.88bpw 40.960 tokens en escritorio estándar y 54.272 en techo máximo; 2.74bpw 58.368 y 70.656; 2.70bpw 62.464 y 74.752; con visión activada, 20.480 y 33.792.

## Comparativa con modelos similares

La comparativa disponible se limita a las demás cuantizaciones del mismo modelo base y a una referencia GGUF citada en la auditoría KLD:

| Modelo | Bits por peso | KLD global | Coincidencia top-1 | Contexto en 16 GB | Licencia |
|---|---|---|---|---|---|
| Omega-Arsenal-31B 2.88bpw-v2 (este) | 2,88 | 0,501140 | 79,18 % | 40k–54k | Apache 2.0 |
| Omega-Arsenal-31B 2.74bpw | 2,74 | 0,591784 | 77,37 % | 58k–70k | Apache 2.0 |
| Omega-Arsenal-31B 2.70bpw | 2,70 | 0,598519 | 76,82 % | 62k–74k | Apache 2.0 |
| i1-IQ4_XS | no disponible en la model card | 0,475880 | 78,93 % | no disponible | no disponible |

Modelos comparables de otros autores (mismo tamaño o misma tarea): no disponible en la información proporcionada.

## Limitaciones y advertencias

- Contenido marcado como not-for-all-audiences y etiquetado como NSFW: no es apto para todos los públicos ni para despliegues sin filtrado de contenido.
- Modelo "unaligned": es probable que no aplique rechazos de seguridad habituales; el operador asume la responsabilidad de moderación.
- Riesgo de alucinación: propio de modelos de lenguaje, agravado por la cuantización agresiva a 2,88 bpw (KLD entre 0,50 y 0,60 y coincidencia top-1 por debajo del 80 %).
- Limitaciones de idioma: los idiomas soportados no están documentados en la model card.
- Cuantización agresiva: las capacidades de razonamiento e instrucción degradan más que en cuantizaciones de mayor precisión; la variante 2.88bpw original incluye protecciones de atención global que la model card describe como causantes de recortes en las MLP de razonamiento.
- Restricciones de licencia: se declara Apache 2.0, pero el modelo base y el fine-tune no se han verificado en la información disponible; conviene revisar los términos de ReadyArt/Omega-Arsenal-31B-Final antes de uso comercial.
- Dependencia de runtime: los pesos son específicos de ExLlamaV3 y no son portables a otros motores sin reconversión; la configuración por defecto de TabbyAPI requiere cambios para cargar en 16 GB.
- Los límites de contexto recomendados asumen un escritorio estándar con unos 1 GB libre; con más aplicaciones abiertas, el contexto efectivo se reduce.
- Discrepancia de tamaño: el nombre del modelo indica 31B pero los metadatos del Hub informan 7.622.881.516 parámetros; debe verificarse en el modelo base antes de planificar recursos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-2.88bpw-EXL3
- Modelo base: https://huggingface.co/ReadyArt/Omega-Arsenal-31B-Final
- Rama 2.74bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.74bpw?not-for-all-audiences=true
- Rama 2.88bpw (build original): https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.88bpw?not-for-all-audiences=true
- Rama 2.70bpw: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/2.70bpw?not-for-all-audiences=true
- Variante 2.88bpw-v2: https://huggingface.co/Alian134/Omega-Arsenal-31B-Final-EXL3/tree/main?not-for-all-audiences=true
- Paper, blog, demo o repositorio de código adicionales: no disponibles en la información proporcionada.
