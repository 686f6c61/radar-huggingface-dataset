# HughieHu/SAGE-Qwen3-LoRA

## Resumen

SAGE-Qwen3-LoRA es un adaptador PEFT (LoRA) publicado por HughieHu que se aplica sobre el modelo base Qwen/Qwen3-Embedding-8B, un encoder de 8.000 millones de parámetros orientado a recuperación de información. El adaptador está diseñado específicamente para el escenario de "Query-Corpus Joint Augmentation" descrito en el artículo SAGE, centrado en mejorar la recuperación de literatura científica para agentes de investigación profunda (deep research).

El adaptador no incluye los pesos completos del modelo base: aporta 43.646.976 parámetros entrenables en 504 tensores float32 distribuidos en 36 capas, con rank 16, alpha 32 y dropout 0.05. Se entrenó durante una época con 6.465 ejemplos generados a partir de trayectorias de búsqueda de DR Tulu sobre WebShaper, usando un positivo, siete negativos duros y negativos in-batch por consulta.

Su relevancia actual radica en que acompaña a la versión v1.0.0 del dataset SAGE, que incluye embeddings precalculados para 4.937.850 pasajes aumentados en cuatro dominios, lo que permite evaluar y desplegar pipelines de búsqueda científica reproducible con el retriever `qwen3-lora`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-Embedding-8B; 36 capas adaptadas, rank 16, alpha 32, dropout 0.05 |
| Parámetros totales | 43.646.976 parámetros del adaptador (504 tensores float32); parámetros del modelo base no disponibles en la information proporcionada |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el ejemplo de carga usa truncación a 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT) + configuración del adaptador |

## Arquitectura y entrenamiento

SAGE-Qwen3-LoRA es un adaptador LoRA de bajo rango que se fusiona con el encoder Qwen3-Embedding-8B mediante `merge_and_unload()` de PEFT. El adaptador modifica 36 capas con matrices de rango 16, factor alpha de 32 y dropout de 0.05. La revisión de referencia del modelo base es `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af`, y el checksum SHA-256 de los pesos del adaptador es `170e1a28541aa29429ab43d6dfb30f4febfd770273b5a39299ae51809652e1e3`.

El entrenamiento se realizó durante una época sobre 6.465 ejemplos construidos a partir de trayectorias de búsqueda de DR Tulu en el conjunto WebShaper. Cada consulta se empareja con un ejemplo positivo, siete negativos duros y negativos adicionales in-batch. La evaluación utilizó el propio benchmark SAGE. El objetivo del adaptador es alinear la codificación de consultas en lenguaje natural con pasajes científicos enriquecidos con metadatos bibliográficos, frases vecinas y términos técnicos, de modo que ambos lados del par consulta-documento compartan una representación compatible. El checkpoint publicado corresponde al paso 404 (`swift_v2`) y se ha verificado la integridad de los tensores contra la arquitectura del modelo base; según el autor, esta verificación no constituye una nueva puntuación de benchmark.

## Capacidades

- Extracción de características y generación de embeddings para recuperación de pasajes científicos a partir de consultas en lenguaje natural.
- Codificación conjunta de consultas y corpus aumentado (metadatos bibliográficos, frases vecinas, términos científicos).
- Compatibilidad con índices de búsqueda vectorial precalculados sobre 4.937.850 pasajes del dataset SAGE v1.0.0 en cuatro dominios.
- Integración con el kit de evaluación y el código de recuperación del repositorio SAGE mediante el flag `--retriever qwen3-lora`.
- Soporte de carga mediante las librerías `transformers` (versión 4.57.6) y `peft` (versión 0.18.1).
- No dispone de capacidades de generación de texto, razonamiento conversacional, tool calling ni agentes: es exclusivamente un encoder para `feature-extraction`.

## Casos de uso

- Búsqueda de literatura científica en un pipeline de deep research: el adaptador codifica consultas naturales y pasajes enriquecidos con metadatos, lo que permite recuperar fragmentos relevantes sobre una colección de casi cinco millones de pasajes indexados.
- Motor de recuperación para agentes de investigación: integrar el adaptador como retriever en bucles de búsqueda iterativa, donde cada paso del agente genera una consulta que se codifica y se compara contra el índice SAGE.
- Reproducción de benchmarks de recuperación científica: usar el adaptador junto con el dataset SAGE v1.0.0 y el código de evaluación para comparar resultados frente al retriever base con pasajes aumentados idénticos.
- Construcción de índices personalizados para dominios científicos: emplear el adaptador para codificar pasajes propios (artículos, preprints, resúmenes) y almacenar sus embeddings en una base vectorial para búsqueda semántica.
- Sistemas de revisión bibliográfica asistida: indexar una bibliografía y consultar con preguntas en lenguaje natural para localizar citas o fragmentos relevantes.
- Evaluación de pipelines de RAG científico: sustituir el retriever base por el adaptador y medir el impacto en métricas de recuperación antes de desplegar en producción.
- Clasificación y deduplicación semántica de documentos científicos: reutilizar los embeddings normalizados para agrupar pasajes similares o detectar duplicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card indica explícitamente que las verificaciones de la release cubren el checksum de los pesos y la carga de todos los tensores del adaptador contra la arquitectura base, pero que no establecen una nueva puntuación de benchmark. El adaptador forma parte del benchmark SAGE descrito en el artículo asociado, aunque los números concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador suma 43.646.976 parámetros, por lo que el peso del LoRA en float32 ronda los 175 MB; una vez fusionado, el coste de inferencia es el del modelo base Qwen3-Embedding-8B en bfloat16, que se sitúa aproximadamente entre 16 y 17 GB de VRAM (estimación estándar para 8.000 millones de parámetros a 2 bytes por parámetro, no confirmada en la información proporcionada).
- GPU recomendadas: GPUs con 24 GB o más de VRAM para inferencia en bfloat16 sin cuantización; A100, H100 o RTX 4090 son opciones razonables, aunque no hay recomendaciones explícitas del autor.
- Consumer GPU: puede caber en RTX 4090 de 24 GB en bfloat16; en GPUs de 16 GB requeriría cuantización o carga por capas, dato no disponible en la documentación.
- Opciones de despliegue: carga vía `transformers` + `peft` (`PeftModel.from_pretrained` con `low_cpu_mem_usage=True` y `merge_and_unload()`), tal como muestra el ejemplo oficial. No hay referencias a vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SAGE-Qwen3-LoRA (este) | 43.646.976 (adaptador) sobre Qwen3-Embedding-8B | no disponible (ejemplo a 512 tokens) | Retrieval científico | no disponible | Hugging Face (33 descargas, 1 like) |
| Qwen3-Embedding-8B (base) | 8.000 millones (según tamaño del modelo base) | no disponible | Embeddings generales | no disponible | Hugging Face |
| Alternativas de retrieval científico | no disponible | no disponible | – | – | – |

No se dispone de datos de otros adaptadores o encoders científicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Restricciones de licencia: la licencia no está disponible, por lo que no puede confirmarse si se permite el uso comercial del adaptador ni cómo interactúa con la licencia del modelo base Qwen/Qwen3-Embedding-8B.
- Sesgos conocidos: no disponibles; el adaptador se entrenó sobre trayectorias de búsqueda de DR Tulu en WebShaper, por lo que puede heredar los sesgos de esos datos.
- Riesgo de alucinación: no aplica directamente a un encoder, pero los resultados de recuperación dependen de la calidad del índice y de las consultas; el adaptador puede devolver pasajes irrelevantes si la consulta está fuera de su distribución de entrenamiento.
- Limitaciones de contexto e idioma: no hay información explícita sobre la ventana de contexto efectiva del adaptador ni sobre los idiomas soportados; el ejemplo de inferencia trunca a 512 tokens.
- Caveats de producción: el adaptador debe usarse con la revisión de referencia del modelo base `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af` y las versiones `transformers==4.57.6` y `peft==0.18.1` para reproducir el ejemplo; el adaptador no incluye los pesos del codificador y requiere descargar el modelo base por separado.
- El checkpoint ha sido verificado estructuralmente, pero el autor advierte de que esa verificación no acredita una métrica de rendimiento.
- El número de descargas (33) y likes (1) es muy bajo, lo que sugiere un uso limitado y poca validación comunitaria.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/HughieHu/SAGE-Qwen3-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset SAGE: https://huggingface.co/datasets/HughieHu/SAGE
- Índices de embeddings del dataset: https://huggingface.co/datasets/HughieHu/SAGE/tree/v1.0.0/indices/qwen3-lora/augmented
- Repositorio del código SAGE: https://github.com/HughieHu/Sage
- Guía de recuperación: https://github.com/HughieHu/Sage/blob/main/docs/retrieval.md
- Guía de recuperación (v1.0.0): https://github.com/HughieHu/Sage/blob/v1.0.0/docs/retrieval.md#search-with-the-sage-adapter
