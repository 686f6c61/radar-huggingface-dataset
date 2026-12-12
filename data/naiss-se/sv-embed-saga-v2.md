# naiss-se/sv-embed-saga-v2

## Resumen

`naiss-se/sv-embed-saga-v2` es un modelo de embeddings de texto compacto especializado en sueco y lenguas escandinavas, desarrollado por Birger Moëll para la National Academic Infrastructure for Supercomputing in Sweden (NAISS) y construido sobre el modelo original `SagaEmbed/saga-embed_v1` de Niclas Hertzberg. Con 394,8 millones de parámetros y una dimensión nativa de 1024, emplea una arquitectura ModernBERT y Matryoshka Representation Learning (MRL) para permitir truncamientos de la representación a 512, 256, 128 y 64 dimensiones sin reentrenamiento.

El modelo resuelve el problema de la recuperación semántica de alta calidad en sueco sin depender de APIs externas, algo crítico para administraciones públicas, sanidad y universidades que manejan documentos sensibles. Su entrenamiento combina 214.150 tripletas suecas de recuperación, cross-lingual, STS y clustering que han pasado control de calidad ISO 2859-1, además de 250.000 muestras del dataset nórdico de DDSC, todo ello decontaminado contra MTEB Swedish y EuroEval.

Es relevante ahora porque lidera la clasificación agregada de seis tareas del MTEB sueco con 63,71 puntos, superando a modelos mucho mayores como `Qwen3-Embedding-8B` (7.567M parámetros) y a referentes multilingües como `bge-m3` o `multilingual-e5-large-instruct`. Además, su integración con ONNX y text-embeddings-inference lo hace desplegable en infraestructura propia con latencias inferiores a 10 ms en la primera capa de decisión de la pila NAISS.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 394.781.696 (~394,8M; la model card indica ~404,22M) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible explícitamente; se distribuyen pesos safetensors y ONNX, y se menciona uso en `fp16` para indexación |
| Idiomas soportados | sueco (sv), danés (da), noruego (no), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de aproximadamente 400M de parámetros con una dimensión de embedding nativa de 1024. Incorpora Matryoshka Representation Learning (MRL), lo que permite truncar las representaciones a 512, 256, 128 o 64 dimensiones manteniendo la utilidad semántica, algo útil para reducir costes de almacenamiento e índice vectorial. La model card menciona además una técnica de "prompt-dropout Matryoshka training" y fusión en el espacio de pesos (weight-space merging) como innovaciones del entrenamiento.

Los datos de entrenamiento ascienden a 214.150 tripletas suecas de recuperación, cross-lingual, STS y clustering que han superado un control de calidad conforme a ISO 2859-1, decontaminadas contra MTEB Swedish y EuroEval y excluyendo explícitamente los conjuntos `JO`, `COURTS` y datos con PII. A ello se suman 250.000 muestras del dataset `DDSC/nordic-embedding-training-data`. El objetivo declarado es doble: cubrir sueco estándar (*klarspråk*) y datos institucionales. No se detalla en la información disponible si hubo RLHF, DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación de información.
- Recuperación bilingüe y cross-lingual entre sueco, danés, noruego e inglés.
- Truncamiento Matryoshka a 512, 256, 128 y 64 dimensiones para indexación eficiente.
- Clustering y deduplicación de corpus suecos (evaluado en SwednClustering y SwednClusteringP2P).
- Clasificación de texto (sentimiento sueco, Dalaj) mediante embeddings.
- Detección de out-of-distribution (OOD) como puerta de seguridad previa a la invocación de un LLM.
- Recuperación de precedentes administrativos (*Praxis-kNN*) mediante votación kNN sobre casos históricos.
- Compatible con `sentence-transformers`, `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling ni razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- RAG soberano para administraciones públicas: el modelo actúa como recuperador en pipelines de generación aumentada sobre documentos municipales, sanitarios o académicos sin exportar datos sensibles a APIs externas, gracias a su alto rendimiento en SweFAQ (85,56) y SwednRetrieval (86,14).
- Enrutamiento de decisiones de capa 0 en menos de 10 ms: dentro de la cascada de decisión sueca de NAISS, resuelve más de la mitad de las decisiones administrativas de alta confianza en milisegundos antes de invocar un LLM, reduciendo coste y latencia.
- Recuperación de precedentes (*Praxis-kNN*): indexar 44.000 casos históricos de agencias en 512 dimensiones Matryoshka ocupa solo 43 MB en `fp16`, permitiendo votación kNN en menos de 2 ms y alcanzando el primer puesto en el tribunal de apelación ÖNH (71,6%).
- Deduplicación y clustering de corpus: agrupa grandes volúmenes de texto sueco para eliminar duplicados y organizar colecciones documentales, con un rendimiento de 23,79 en SwednClustering.
- Minería de negativos duros para post-entrenamiento: genera pares de contraste mínimo que sirven para afinar modelos de decisión y LLMs suecos posteriores.
- Filtrado OOD como salvaguarda: detecta entradas fuera de distribución antes de pasarlas a un LLM, evitando respuestas no fundamentadas en producción.
- Búsqueda empresarial multilingüe nórdica: recuperación cross-lingual entre sueco, danés, noruego e inglés para intranets y bases de conocimiento corporativas.

## Benchmarks y rendimiento

Evaluación realizada en NVIDIA H200 (`bf16`) con el mismo harness MTEB (`mteb>=1.36`). La puntuación agregada sueca es la media de seis tareas: SweFaqRetrieval, SwednRetrieval, SwednClustering, SwednClusteringP2P, SwedishSentimentClassification y DalajClassification.

| Modelo | Params | Agregado sueco (6 tareas) | SweFaq | SwednRetrieval | SwednClustering | SwednClustP2P | SwedishSentiment | Dalaj | STSBenchmark (EN) | Bornholm (DA) | NorCourts (NO) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `naiss-se/sv-embed-saga-v2` | 404,22M | **63,71** | **85,56** | **86,14** | **23,79** | 40,83 | **95,9** | 50,03 | 83,13 | 37,73 | 94,23 |
| `SagaEmbed/saga-embed_v1` | 404M | 62,98 | 85,41 | 84,30 | 18,34 | 44,27 | 95,60 | 49,94 | 82,62 | 34,98 | 94,23 |
| `intfloat/multilingual-e5-large-instruct` | 560M | 58,63 | 69,45 | 77,21 | 18,32 | 41,37 | 95,36 | 50,07 | 85,70 | 45,93 | 92,54 |
| `Qwen/Qwen3-Embedding-8B` | 7.567M | 57,99 | 77,54 | 81,75 | 16,10 | 31,34 | 91,25 | 49,94 | **88,46** | **58,84** | 94,01 |
| `BAAI/bge-m3` | 568M | 57,96 | 76,58 | 80,99 | 15,82 | 28,64 | 95,71 | 50,00 | 84,84 | 44,05 | **94,44** |
| `google/embeddinggemma-300m` | 308M | 57,40 | 71,50 | 71,54 | 16,98 | 41,69 | 92,84 | 49,82 | 88,18 | 34,63 | 90,79 |
| `KBLab/sentence-bert-swedish-cased` | 125M | 56,06 | 73,32 | 70,68 | 18,45 | 36,57 | 87,39 | 49,98 | 82,68 | 14,32 | 72,47 |
| `microsoft/harrier-oss-v1-0.6b` | 596M | 55,40 | 66,45 | 61,36 | 18,67 | **45,07** | 90,80 | 50,03 | 82,53 | 39,69 | 92,47 |
| `Snowflake/snowflake-arctic-embed-l-v2.0` | 568M | 54,49 | 78,46 | 80,37 | 11,05 | 22,95 | 84,01 | 50,07 | 79,22 | 42,06 | 92,54 |
| `Qwen/Qwen3-Embedding-0.6B` | 596M | 52,80 | 67,23 | 68,79 | 14,85 | 31,62 | 84,14 | 50,17 | 84,63 | 53,65 | 92,03 |
| `KBLab/bert-base-swedish-cased` | 125M | 38,88 | 33,98 | 25,28 | 11,25 | 25,29 | 85,58 | **51,89** | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en `fp16` (394M parámetros × 2 bytes) y alrededor de 0,8 GB en `int8`; en `fp32` serían unos 1,6 GB adicionales.
- GPU recomendadas: NVIDIA H200 o H100 para evaluación y despliegue a gran escala; A100 40/80 GB para servicios con alto throughput; RTX 4090 o superiores para desarrollo y despliegues pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM (RTX 3060, RTX 4060, etc.) e incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (compatible con endpoints de Hugging Face), ONNX Runtime, vLLM (con soporte de embeddings), llama.cpp/Ollama (si se genera GGUF a partir de los pesos).
- Latencia y throughput: la model card cita latencias inferiores a 10 ms para la capa 0 de decisión y menos de 2 ms para votación kNN sobre 44.000 casos en 512 dimensiones. El throughput concreto de embeddings por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Agregado sueco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `naiss-se/sv-embed-saga-v2` | 404,22M | no disponible | 63,71 | no disponible | Hugging Face, safetensors y ONNX |
| `SagaEmbed/saga-embed_v1` | 404M | no disponible | 62,98 | no disponible | Hugging Face |
| `intfloat/multilingual-e5-large-instruct` | 560M | no disponible | 58,63 | MIT (según su model card pública) | Hugging Face |
| `BAAI/bge-m3` | 568M | 8.192 tokens (según su model card) | 57,96 | MIT (según su model card) | Hugging Face |
| `Qwen/Qwen3-Embedding-8B` | 7.567M | 32.768 tokens (según su model card) | 57,99 | Apache 2.0 (según su model card) | Hugging Face |

La comparativa se limita a los datos de la tabla MTEB sueca proporcionada; los datos de contexto y licencia de los modelos alternativos provienen de sus fichas públicas y deben verificarse antes de uso en producción.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; es imprescindible confirmarla con el autor antes de cualquier uso comercial.
- La longitud de contexto no está especificada, lo que impide planificar la indexación de pasajes largos sin validación empírica.
- Es un modelo de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Aunque cubre danés y noruego, su entrenamiento está claramente sesgado hacia el sueco; el rendimiento en Bornholm (danés, 37,73) es inferior al de `Qwen3-Embedding-8B` (58,84) y `bge-m3` (44,05).
- Riesgo de sesgo derivado de los datos institucionales suecos y de las muestras sintéticas de control de calidad; no se documentan auditorías de sesgo en la información disponible.
- Riesgo de alucinación no aplica directamente al ser un modelo de recuperación, pero los sistemas RAG que lo usen pueden propagar errores si el corpus indexado contiene información obsoleta o incorrecta.
- El rendimiento en tareas de clustering (SwednClustering, 23,79) es bajo en términos absolutos, aunque líder en la comparativa; conviene validar en el dominio concreto antes de confiar en el clustering como única señal.
- La model card menciona exclusión de PII y decontaminación, pero no se detalla el proceso de auditoría; en entornos regulados conviene revisar el paper completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo base: https://huggingface.co/SagaEmbed/saga-embed_v1
- Paper (PDF): https://huggingface.co/naiss-se/sv-embed-saga-v2/blob/main/paper/paper.pdf
- Modelo de decisión `sv-decision-qwen35-4b`: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo de decisión `sv-decision-gemma4-31b`: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Dataset de benchmark `swedish-decision-bench-v1`: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Dataset nórdico de entrenamiento: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Perfil del autor del modelo base: https://huggingface.co/nicher92
