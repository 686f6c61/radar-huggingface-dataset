# f4roukb/denserepr-code-48M-EN-v1.1-matryoshka

## Resumen

denserepr-code-48M-EN-v1.1-matryoshka es un modelo de embeddings especializado en recuperación de codigo (code retrieval y code search), desarrollado por el usuario f4roukb. Se trata de un fine-tune del checkpoint denserepr-code-48M-pretrain-EN-v1, construido sobre una arquitectura ModernBERT con 47,6 millones de parametros, embeddings de 384 dimensiones y una ventana de contexto de 8.192 tokens. Su proposito es convertir fragmentos de codigo y consultas en lenguaje natural en vectores densos comparables por similitud coseno, de modo que un indice vectorial pueda resolver busquedas semanticas sobre bases de codigo.

La innovacion principal es el entrenamiento Matryoshka: el modelo aprende representaciones anidadas de forma que los primeros 128 dimensiones de cada embedding siguen siendo utiles por si solos, lo que permite reducir el tamano del indice aproximadamente 3x a costa de unos 3,5 puntos de nDCG@10 en CoIR (67,89 frente a 71,45 a 384 dimensiones). El modelo se entreno sobre 4,4 millones de muestras de recuperacion de codigo con negativos duros minados y destilacion desde google/embeddinggemma-2.

Es relevante porque, segun el autor, a fecha de 2026-12-02 ningun modelo del leaderboard MTEB CoIR con menos de 149M de parametros supera su puntuacion de 71,45. Eso lo situa como una opcion muy eficiente en coste computacional para indexacion masiva de repositorios, con licencia Apache 2.0 y exportaciones listas para ONNX Runtime y OpenVINO que corren en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con sliding-window attention) |
| Parametros totales | 47.662.464 (47,6M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (se distribuyen pesos fp32 en safetensors, ONNX fp32 y OpenVINO fp32; el runtime OpenVINO admite hint bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (fp32), OpenVINO (xml + bin fp32) |
| Dimension de embedding | 384 (truncable a 128 via Matryoshka) |
| Funcion de pooling | token CLS |
| Normalizacion | L2 (re-normalizar tras truncar) |
| Prompt / instrucciones | ninguno (queries y documentos se codifican igual) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 48M de parametros que produce un vector de 384 dimensiones a partir del token CLS. ModernBERT sustituye la atencion global completa por atencion de ventana deslizante calculada por bloques, lo que mantiene el coste manejable en secuencias largas: segun la model card, un texto de 8.192 tokens tarda 2,2 s en 8 nucleos de CPU con la exportacion ONNX optimizada, frente a 5,8 s con una exportacion estandar. No emplea prompts ni instrucciones asimetricas: consultas y documentos pasan por la misma ruta de codificacion.

El entrenamiento parte del checkpoint de preentrenamiento denserepr-code-48M-pretrain-EN-v1 y se realiza un fine-tune sobre 4,4 millones de muestras de recuperacion de codigo, con negativos duros minados (hard negatives) y destilacion desde google/embeddinggemma-2. La etapa final entrena conjuntamente los embeddings de 384 y 128 dimensiones bajo el esquema Matryoshka, de modo que los prefijos truncados conservan calidad. Las fuentes de datos citadas incluyen lightonai/cornstack, CoIR-Retrieval (CodeSearchNet, cosqa, apps, codefeedback, codetrans, synthetic-text2sql), codefuse-ai/F2LLM-v2, seeklhy/SynSQL-2.5M, microsoft/rStar-Coder, thinkerhui/CoSQA_Plus, deepmind/code_contests, BAAI/TACO, open-r1/codeforces y mteb/StackOverflowQA. La model card no detalla el numero total de tokens vistos ni si hubo fases de RLHF o DPO (no aplicables en un modelo de embeddings).

## Capacidades

- Generacion de embeddings densos de codigo y de lenguaje natural para similitud semantica y recuperacion.
- Busqueda de codigo a partir de descripciones en lenguaje natural (text-to-code retrieval).
- Recuperacion de codigo a codigo (code-to-code), util para deduplicacion, clon detection y busqueda de fragmentos similares.
- Recuperacion text-to-SQL: el modelo se entreno con datasets de sintesis SQL (synthetic-text2sql, SynSQL-2.5M), por lo que maneja consultas en lenguaje natural contra esquemas y sentencias SQL.
- Embeddings Matryoshka: truncables a 128 dimensiones con re-normalizacion L2, manteniendo calidad util para indices mas pequenos.
- Contexto largo de 8.192 tokens, adecuado para funciones y ficheros completos.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de recuperacion, no un modelo generativo.
- Sin capacidades de vision ni audio.
- Solo ingles; no hay soporte multilingue declarado.

## Casos de uso

- Busqueda semantica en repositorios internos: indexar funciones y ficheros con embeddings de 384 (o 128) dimensiones y resolver consultas en lenguaje natural como "leer un CSV en una lista de diccionarios", devolviendo los fragmentos de codigo mas cercanos por similitud coseno.
- Deduplicacion y deteccion de clones de codigo: comparar embeddings code-to-code para identificar funciones duplicadas o casi identicas entre repositorios, con un indice 3x mas pequeno si se usan 128 dimensiones.
- Asistentes de codigo con RAG: recuperar contexto relevante del codebase antes de pasarlo a un LLM generativo, reduciendo tokens de contexto y mejorando la precision de las respuestas.
- Recuperacion text-to-SQL: dado un esquema de base de datos y una pregunta en lenguaje natural, recuperar las tablas y columnas relevantes o las consultas SQL candidatas, gracias al entrenamiento sobre datasets text-to-SQL.
- Indexacion masiva en CPU: con la exportacion OpenVINO y precision bf16, un texto de 8.192 tokens se procesa en 0,5 s en 8 nucleos con AVX-512 BF16 o AMX, lo que permite indexar grandes volumenes sin GPU.
- Busqueda en documentacion tecnica y foros: el entrenamiento incluye StackOverflowQA, por lo que puede emparejar preguntas de desarrolladores con respuestas y fragmentos de codigo existentes.
- Filtrado previo en pipelines de CI/CD: detectar si un cambio introduce codigo semanticamente duplicado de otro modulo antes de fusionar, usando similitud coseno con umbral configurable.

## Benchmarks y rendimiento

| Benchmark | Dimension | Puntuacion |
|---|---|---|
| MTEB CoIR | 384 | 71,45 |
| MTEB CoIR | 128 | 67,89 |
| RTEB(Code) | 384 | 59,26 |
| RTEB(Code) | 128 | 54,63 |

Comparativas citadas en la model card (CoIR, medido localmente por el autor):

| Modelo | Parametros | CoIR |
|---|---|---|
| denserepr-code-48M-EN-v1.1-matryoshka | 48M | 71,45 (384d) / 67,89 (128d) |
| denserepr-code-48M-EN-v1 | 48M | 68,86 |
| denserepr-code-48M-pretrain-EN-v1 | 48M | 64,84 |
| LateOn-Code | 149M | 73,40 |
| UltraBERT-Embed-150M | 151M | 72,73 |

Nota: las cifras del leaderboard proceden del repositorio de resultados de MTEB; las del modelo se midieron localmente. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) porque no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (47,6M de parametros, aproximadamente 190 MB de pesos mas activaciones); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; cualquier GPU con al menos 2 GB de VRAM es suficiente. El modelo esta disenado para funcionar tambien en CPU.
- Cabe en GPU consumer: si, en todas las GPU modernas, incluidas integradas con soporte de OpenVINO.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (onnx/model.onnx), OpenVINO (openvino/openvino_model.xml), text-embeddings-inference (tag text-embeddings-inference y endpoints_compatible en el repo).
- Latencia medida: ONNX fp32, 8.192 tokens, 8 nucleos de CPU: 2,2 s por texto (frente a 5,8 s con exportacion estandar). OpenVINO fp32: 0,8 s; OpenVINO bf16 con AVX-512 BF16 o AMX: 0,5 s. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoIR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| denserepr-code-48M-EN-v1.1-matryoshka | 48M | 8.192 | 71,45 (384d) | Apache 2.0 | Hugging Face |
| LateOn-Code | 149M | no disponible | 73,40 | no disponible | Hugging Face |
| UltraBERT-Embed-150M | 151M | no disponible | 72,73 | no disponible | Hugging Face |
| denserepr-code-48M-EN-v1 | 48M | no disponible | 68,86 | Apache 2.0 | Hugging Face |

El modelo ofrece una relacion calidad/parametros notable: con un tercio de los parametros de LateOn-Code queda a menos de 2 puntos en CoIR, y con embeddings de 128 dimensiones iguala o supera a modelos bastante mayores en eficiencia de indice. No se dispone de datos de contexto ni licencia de los competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; las consultas en castellano u otros idiomas no estan cubiertas por el entrenamiento y degradaran la recuperacion.
- Es un modelo de embeddings, no generativo: no produce texto, codigo ni razonamiento; no admite tool calling ni agentes.
- Riesgo de falsos positivos en similitud: fragmentos sintacticamente parecidos pero semanticamente distintos pueden puntuar alto; conviene calibrar umbrales con datos propios.
- Al truncar a 128 dimensiones hay que re-normalizar L2 el vector (o usar similitud coseno); de lo contrario las puntuaciones se desvian.
- En la ruta ONNX/OpenVINO es imprescindible aplicar `.strip()` al texto antes de tokenizar, como hace sentence-transformers; sin ello las puntuaciones de recuperacion pueden desviarse hasta 0,3 nDCG@10.
- Los datos de CoIR del modelo fueron medidos localmente por el autor, no verificados de forma independiente en el leaderboard; tratar las cifras con cautela.
- El modelo se publico el 2026-11-30 y tiene 87 descargas y 1 like en el momento de la consulta: comunidad muy reducida, sin validacion externa amplia.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de datos de entrenamiento de terceros (CoIR, cornstack, etc.) cuyas condiciones no se detallan en la model card.
- No hay informacion sobre sesgos especificos ni sobre el impacto de la destilacion desde embeddinggemma-2 en dominios fuera del codigo.

## Enlaces

- Hugging Face: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1.1-matryoshka
- Modelo base (preentrenamiento): https://huggingface.co/f4roukb/denserepr-code-48M-pretrain-EN-v1
- Version sin Matryoshka: https://huggingface.co/f4roukb/denserepr-code-48M-EN-v1
- Modelo profesor de destilacion: https://huggingface.co/google/embeddinggemma-2
- Leaderboard MTEB CoIR: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
