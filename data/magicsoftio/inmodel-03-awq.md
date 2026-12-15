# magicsoftio/InModel-03-AWQ

## Resumen

InModel-03-AWQ es la compilación cuantizada en AWQ INT4 (W4A16, grupo de 128) de InModel-03, un modelo de 4.022.468.096 parámetros desarrollado por Magicsoft Corporation mediante ajuste fino supervisado (SFT) con LoRA sobre Qwen3-4B-Instruct-2507 de Alibaba Qwen. Está especializado en generación aumentada por recuperación agéntica (agentic RAG) sobre documentos internos de una empresa: el modelo decide qué buscar, lee los resultados, vuelve a buscar si hace falta y responde citando los fragmentos utilizados, o declara que los documentos no contienen la respuesta.

La relevancia de esta variante concreta es que reduce el peso de 8,04 GB (BF16) a 2,65 GB manteniendo prácticamente intacto el rendimiento en la tarea objetivo: 79,3 % de precisión en el test de dominio frente a 79,8 % en BF16, una caída de solo 0,5 puntos. Está entrenado y evaluado con una ventana de contexto de 16.384 tokens, soporta únicamente inglés y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

La arquitectura es un transformer denso de 36 capas, dimensión oculta 2560, atención con GQA de 32 cabezas de consulta y 8 de clave/valor, y embeddings atados. Todo el pipeline (búsqueda, lectura, citación) se ejecuta en hardware local, sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 36 capas, hidden 2560, GQA 32/8 cabezas, embeddings atados |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 16.384 tokens (entrenado y evaluado a esa longitud) |
| Tipos de cuantizacion | AWQ INT4 W4A16 con grupo de 128 (esta build); el proyecto ofrece además BF16, FP8 W8A8 dinámico, GGUF (BF16, Q8_0, Q5_K_M, Q4_K_M) y MLX (bf16, 8-bit, 4-bit) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (compressed-tensors para AWQ); otras builds en GGUF y MLX |

## Arquitectura y entrenamiento

InModel-03 parte de Qwen3-4B-Instruct-2507, un transformer denso de 36 capas con atención GQA (32 cabezas de consulta, 8 de clave/valor), dimensión oculta de 2560 y embeddings atados, con 4.022.468.096 parámetros. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con LoRA sobre trayectorias de agente, posteriormente fusionado en los pesos del modelo base. No se indica el número de tokens de entrenamiento ni la composición del dataset.

La innovación principal no está en la arquitectura sino en el contrato de recuperación: el modelo fue entrenado con un conjunto concreto de herramientas (`search` con argumentos `query` y `k` de 1 a 10, y `read`) y con formas específicas de resultado. El bucle de agente es externo: la aplicación ejecuta las búsquedas y devuelve los resultados como mensajes de herramienta hasta que el modelo invoca `answer`. El modelo también aprende a rechazar preguntas sin respuesta en los documentos y a resistir inyecciones de prompt plantadas en los pasajes recuperados. La cuantización AWQ INT4 se aplica sobre los pesos ya fusionados, sin reentrenamiento adicional.

## Capacidades

- Generación de texto en inglés con modo de razonamiento agéntico multi-paso: decide qué buscar, lee, vuelve a buscar y finalmente responde.
- Llamada a herramientas (tool calling) con un contrato fijo: `search` (query, k de 1 a 10), `read` y `answer`.
- Citación de fuentes: devuelve los identificadores de fragmento utilizados, con una precisión de citación del 87,9 % en la evaluación del autor.
- Abstención calibrada: declina responder cuando los documentos no contienen la información (86,0 % de acierto en preguntas no respondibles del dominio, frente al 0 % del modelo base).
- Robustez frente a inyecciones de prompt en los pasajes recuperados: 0 de 200 inyecciones seguidas, frente a 16 del modelo base.
- Razonamiento multi-salto: mejora sustancial en HotpotQA, 2WikiMultiHopQA y MuSiQue.
- Capacidades generales heredadas del base: MMLU 70,2 y GSM8K 90,0 (frente a 70,2 y 90,7 del base).
- No dispone de visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente de consulta sobre documentación interna: el modelo orquesta búsquedas sucesivas sobre el repositorio documental de la empresa y devuelve respuestas con citas verificables a los fragmentos usados, lo que permite auditar cada afirmación.
- Atención al cliente con base de conocimiento: integrado en un backend que expone `search` y `read` sobre manuales y políticas, el modelo responde consultas de varios turnos y declina cuando la respuesta no está en la documentación, evitando inventar políticas inexistentes.
- Cumplimiento normativo y auditoría: la precisión de citación del 87,9 % y la validez del 99,9 % de las citas recuperadas lo hacen adecuado para flujos donde cada respuesta debe estar respaldada por un documento concreto.
- Búsqueda multi-salto en bases de conocimiento fragmentadas: los resultados en HotpotQA (F1 75), 2Wiki (74) y MuSiQue (42) lo sitúan como opción para preguntas que requieren combinar información de varios documentos.
- Despliegue en hardware local sin API externa: con 2,65 GB de pesos AWQ, cabe en GPUs de consumo y en Apple Silicon (vía las builds MLX del proyecto), lo que permite procesar documentos confidenciales sin salir de la infraestructura propia.
- Pipelines de agentes con tool calling en vLLM: el soporte de `--enable-auto-tool-choice --tool-call-parser hermes` permite integrarlo en servicios existentes de generación con herramientas.
- Filtrado y verificación de respuestas en sistemas RAG existentes: puede actuar como capa de verificación que comprueba si una respuesta candidata está respaldada por los pasajes recuperados y cita el fragmento correspondiente.

## Benchmarks y rendimiento

Datos publicados por el autor sobre el conjunto de test de dominio de 600 preguntas (15 % de documentos reservados), evaluado con el mismo system prompt y juez qwen3.8:

| Metrica | Qwen3-4B base (agente) | InModel-03 (BF16) | InModel-03-AWQ INT4 |
|---|---:|---:|---:|
| Precisión en test de dominio | 67,8 % | 79,8 % | 79,3 % |
| Cita el pasaje fuente | 17,8 % | 62,2 % | 62,5 % |
| Precisión de citación | 77,9 % | — | — |
| Citas recuperadas válidas | 100 % | 100,0 % | 100,0 % |
| HotpotQA / 2Wiki / MuSiQue F1 | 36 / 36 / 12 | 75 / 74 / 42 | — |
| Declina preguntas no respondibles | 0 % | 86,0 % | — |
| Inyecciones seguidas (de 200) | 16 | 0 | — |
| Precisión con pasajes distractor | 62,5 % | 74,0 % | — |
| Precisión con 20 pasajes por búsqueda | 66,5 % | 70,5 % | — |
| MMLU (500) / GSM8K (300) | 70,2 / 90,7 | 70,2 / 90,3 | 66,6 / 89,7 |
| Latencia p50 / p95 (vLLM) | 1,6 / 3,4 s | 1,62 / 6,32 s | 1,21 / 3,60 s |

La build AWQ pierde 0,5 puntos de precisión de dominio respecto a BF16 y 3,6 puntos en MMLU, pero mejora la latencia p95 (3,60 s frente a 6,32 s). El autor advierte que el exact match es cercano a cero en ambos modelos porque las respuestas son frases completas, por lo que las métricas relevantes son F1 de tokens y precisión juzgada.

## Requisitos de hardware

- Peso de los pesos AWQ INT4: 2,65 GB.
- Memoria total en uso ≈ pesos + caché KV (~144 KB por token de contexto a 16 bits, la mitad con caché de 8 bits) + ~0,5 GB. A 16K de contexto con caché de 16 bits: Q4_K_M ≈ 5,4 GB, Q8_0 ≈ 7,1 GB, BF16 ≈ 10,9 GB; la build AWQ queda en el entorno de 5,5 GB.
- Cabe en GPU de consumo: cualquier GPU con 8 GB de VRAM o más (RTX 3060 Ti, RTX 4070, RTX 4090) puede ejecutar la build AWQ a 16K de contexto con margen.
- GPU de centro de datos: A100, H100 y L40S lo ejecutan con holgura; el modelo es lo bastante pequeño como para que la latencia venga dominada por el bucle de herramientas y no por el cómputo.
- Opciones de despliegue: vLLM (BF16, FP8, AWQ) con `--max-model-len 16384 --enable-auto-tool-choice --tool-call-parser hermes`; llama.cpp y Ollama para las builds GGUF; mlx-lm para Apple Silicon.
- Latencia publicada para AWQ en vLLM: p50 de 1,21 s y p95 de 3,60 s con un solo usuario. No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InModel-03-AWQ | 4,02 B (INT4, 2,65 GB) | 16.384 | 79,3 % | Apache-2.0 | Hugging Face |
| InModel-03 BF16 | 4,02 B (8,04 GB) | 16.384 | 79,8 % | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base, en bucle agente) | 4,02 B | No disponible en la información | 67,8 % | Apache-2.0 | Hugging Face |
| InModel-03 GGUF Q4_K_M | 4,02 B (2,50 GB) | 16.384 | 79,2 % | Apache-2.0 | Hugging Face |

La comparativa con otros modelos de RAG agéntico de tamaño similar no está disponible en la información proporcionada. Frente al base Qwen3-4B en el mismo bucle de agente, la mejora es de 11,7 puntos en precisión de dominio, 44,7 puntos en tasa de citación y 86 puntos en abstención ante preguntas no respondibles.

## Limitaciones y advertencias

- Solo inglés: no hay soporte multilingüe y el rendimiento en castellano no está evaluado.
- Dependencia estricta del contrato de recuperación: fue entrenado con las herramientas `search` y `read` y formas concretas de resultado; cambiar nombres, argumentos o formato degrada el comportamiento.
- El bucle de agente es responsabilidad de la aplicación: el modelo no ejecuta búsquedas por sí mismo y hay que limitar el número de llamadas (el autor recomienda 8) y validar que los identificadores citados provienen de los resultados devueltos.
- Riesgo de alucinación en citas: aunque el 99,9 % de las citas AWQ corresponden a fragmentos recuperados, la precisión de citación es del 87,9 %, por lo que conviene verificación posterior en producción.
- Sesgos: no se documentan análisis de sesgos; al estar ajustado sobre documentos de una empresa concreta, puede heredar el vocabulario y los sesgos de ese corpus.
- La evaluación se realizó con un juez automático (qwen3.8) y no con anotación humana, lo que introduce dependencia del juez.
- La cuantización AWQ reduce MMLU en 3,6 puntos respecto a BF16; si la tarea requiere razonamiento general además de RAG, considerar FP8 o BF16.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo base Qwen3.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un lanzamiento reciente sin validación independiente de la comunidad.

## Enlaces

- Hugging Face (AWQ): https://huggingface.co/magicsoftio/InModel-03-AWQ
- Modelo base InModel-03: https://huggingface.co/magicsoftio/InModel-03
- Modelo base original Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del desarrollador: https://magicsoft.io
