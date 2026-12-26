# koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK

## Resumen
Elanus-1 Harrier 0.6B Embedding Cantonese-HK es un modelo de embeddings de texto multilingüe de 0,6 mil millones de parámetros, publicado por el usuario koelony y afinado a partir de `microsoft/harrier-oss-v1-0.6b`, que a su vez se apoya en el backbone Qwen3-0.6B. Su propósito es la recuperación de información (retrieval) y la generación aumentada por recuperación (RAG) en cantonés de Hong Kong (`yue-HK`), chino tradicional de Hong Kong y Taiwán (`zh-HK`/`zh-TW`) y mezcla de código cantonés-inglés, manteniendo además capacidades multilingües heredadas (incluido japonés e inglés).

El modelo produce embeddings de 1024 dimensiones normalizados en L2 mediante last-token pooling, con una longitud nativa máxima de 32.768 tokens en la arquitectura Qwen3 y un truncado por defecto de 4.096 tokens configurado en `sentence_bert_config.json`. Se distribuye en BF16 (1,19 GB decimales) bajo licencia MIT y es compatible de forma directa con `sentence-transformers` y con instrucciones asimétricas idénticas a las del modelo base.

Su relevancia inmediata radica en el resultado declarado por el autor sobre el conjunto de pruebas bloqueado HK-Bench v2 (AMEND1) de 21 tareas: una puntuación global de 80,28, por encima de `BAAI/bge-m3` (+3,38 puntos), de su propio modelo base `microsoft/harrier-oss-v1-0.6b` (+3,00 puntos) y de `Qwen/Qwen3-Embedding-4B` (+1,46 puntos) pese a ser 6,7 veces más pequeño que este último. Hay que señalar que la ficha solo proporciona metadatos del Hub y un fragmento truncado de la model card, por lo que varios datos técnicos y de hardware figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (backbone Qwen3-0.6B, según model card), sentence-transformers |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens nativos (arquitectura Qwen3); truncado por defecto de 4.096 tokens en `sentence_bert_config.json` |
| Dimension de embedding | 1024, last-token pooling, normalización L2 |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | yue (cantonés), zh (chino tradicional HK/TW), en, ja, multilingual (90+ idiomas heredados del backbone Harrier/Qwen3, según model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, 1.136,9 MiB / 1,19 GB decimales); repositorio de 1,2 GB |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction (text-embeddings-inference, endpoints_compatible) |
| Modelo base | microsoft/harrier-oss-v1-0.6b |

## Arquitectura y entrenamiento
El modelo es un bi-encoder de tipo sentence-transformer construido sobre el backbone Qwen3-0.6B heredado de `microsoft/harrier-oss-v1-0.6b`. Emplea last-token pooling para obtener un vector de 1024 dimensiones normalizado en L2 y sigue el mismo protocolo de prompts asimétricos de consulta que el modelo base. La arquitectura nativa admitiría hasta 32.768 posiciones, aunque la configuración de `sentence-transformers` recorta por defecto a 4.096 tokens, longitud máxima evaluada en las pruebas del autor.

El ajuste fino se orienta al cantonés coloquial de Hong Kong, el chino tradicional escrito, la alternancia de código cantón-inglés y la recuperación cruzada entre registros (oral frente a escrito) y entre idiomas. La model card menciona que se aplicó regularización mediante repetición multilingüe sobre datos "commercial-clean" para preservar las capacidades generales del backbone. En el fragmento disponible no se detallan el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de RLHF o DPO ni técnicas específicas como decodificación especulativa. El autor afirma que todos los resultados delHK-Bench v2 se midieron con código y particiones idénticos y con despliegue "single-shot" del checkpoint final el 25 de diciembre de 2026.

## Capacidades
- Generación de embeddings de texto de 1024 dimensiones para similitud semántica, recuperación densa y clasificación en espacio vectorial.
- Recuperación de información en cantonés de Hong Kong coloquial, incluyendo transcripciones de discurso (`yt_title2transcript_test`, +4,05 puntos sobre el base) y reseñas gastronómicas locales (+5,89 puntos).
- Recuperación de documentos largos: mejora declarada en transcripciones de 4.096 tokens (clase G, +3,31 puntos sobre el base).
- Recuperación cross-register: conecta consultas en cantonés hablado y alternancia cantón-inglés con documentos formales de chino tradicional escrito, artículos legales y wikis (clase D, +1,54 puntos; `drcd_mix` +1,57, `drcd_yue` +1,55, `rthk_yue2body_test` +1,52).
- Recuperación cross-lingual: cantón-japonés (+2,46 puntos sobre el base) y HK-japonés mixto (+2,44 puntos).
- Capacidades multilingües heredadas del backbone: 90+ idiomas según la model card, con rendimiento evaluado en 8 tareas de "guardrails" de inglés, mandarín y japonés (mejora media de +0,85 puntos, de 69,37 a 70,22).
- Compatibilidad directa con `sentence-transformers` y pipelines de text-embeddings-inference.
- No es un modelo generativo: no incorpora, según la información disponible, tool calling, function calling ni modos de razonamiento; su salida es un vector por entrada.

## Casos de uso
- Búsqueda de productos y reseñas gastronómicas locales en Hong Kong: indexar reseñas y descripciones en cantonés coloquial de forma que una consulta hablada del usuario (por ejemplo, con jerga local) recupere documentos escritos; las mejoras declaradas en `foodie_blind_test` (+5,89 puntos) indican que el modelo se ha ajustado para este dominio.
- RAG sobre transcripciones de vídeo y audio en cantonés: almacenar transcripciones de YouTube o grabaciones de 4.096 tokens en un índice vectorial y recuperar fragmentos relevantes para alimentar un sistema generativo; la ganancia en `yt_title2transcript_test` y en la clase G sugiere que el modelo tolera documentos largos y transcriptores ruidosos.
- Atención ciudadana sobre normativa y documentos oficiales: consultas en cantonés hablado contra documentos legales y wikis en chino tradicional escrito, aprovechando la recuperación cross-register (clase D) para evitar que el usuario tenga que reformular su pregunta formalmente.
- Motores de búsqueda web bilingües cantón-inglés: desplegar el modelo como bi-encoder en un servicio text-embeddings-inference para indexar páginas bilingües y resolver consultas mixtas con alternancia de código.
- Recuperación cross-lingual HK↔japonés: búsqueda de documentos japoneses desde consultas en cantonés o viceversa, con las ganancias declaradas en las tareas cantón-japonés (+2,46 puntos) y HK-japonés mixto (+2,44 puntos).
- Sistemas de clasificación y deduplicación de contenido: usar los embeddings como entrada de clasificadores de noticias locales, moderación de contenido o agrupamiento de documentos duplicados en entornos de noticias de Hong Kong (clase B, +3,05 puntos sobre el base).
- Integración como encoder de reemplazo en una pila RAG existente: al ser equivalente a `microsoft/harrier-oss-v1-0.6b` en dimensión (1024), protocolo de prompt y librería, puede sustituir al modelo base sin cambios de infraestructura, con una ganancia declarada de +3,00 puntos en el conjunto global.

## Benchmarks y rendimiento
Los datos proceden exclusivamente de la model card y del informe del autor en GitHub, medidos sobre el conjunto de pruebas bloqueado HK-Bench v2 (AMEND1) de 21 tareas con evaluación single-shot el 25 de diciembre de 2026.

| Modelo | Parametros | Global (21 tareas) | Delta vs bge-m3 | No-QPR-1 (18 tareas) | Solo publico estricto (10 tareas) | Excl. SIB200Classification.v3 (20 tareas) | Retrieval (13 tareas) | Guardrails multilingues (8 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 0,57B | 76,90 | 0,00 | 81,45 | 77,97 | 77,82 | 84,44 | 66,39 |
| microsoft/harrier-oss-v1-0.6b | 0,6B | 77,28 | +0,38 | 82,11 | 79,55 | 78,18 | 85,17 | 69,37 |
| Qwen/Qwen3-Embedding-4B | 4,0B | 78,82 | +1,92 | 83,60 | 79,32 | 79,76 | 86,97 | 72,68 |
| Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK | 0,6B | 80,28 | +3,38 | 84,90 | 81,13 | 81,19 | 88,05 | 70,22 |

Desglose de mejoras declaradas frente al modelo base `microsoft/harrier-oss-v1-0.6b`:

| Bloque | Mejora |
|---|---:|
| Clase A (habla coloquial HK y reseñas locales) | +4,97 pt |
| Clase B (noticias de Hong Kong) | +3,05 pt |
| Clase C (QA formal en chino tradicional) | +0,24 pt |
| Clase D (cross-register y alternancia de código) | +1,54 pt |
| Clase G (transcripciones largas de 4.096 tokens) | +3,31 pt |
| Clase H / QPR-1 (recuperación privada real) | +4,91 pt |
| Guardrails multilingües (8 tareas) | +0,85 pt (69,37 → 70,22) |
| STS japonés (`sts_jsts_ja`) | -0,25 pt (83,69 → 83,44) |

Advertencias sobre los números: el conjunto de evaluación es propiedad del autor, de tipo "locked" y no verificado de forma independiente según la información disponible; además, la model card del fragmento se corta a mitad de una frase sobre la comparación en la porción "Solo público estricto". No se han facilitado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K, que no aplican al formato de este modelo, ni resultados en MTEB general más allá de la mención a `sts_jsts_ja`.

## Requisitos de hardware
- VRAM estimada: con pesos en BF16 de 1.136,9 MiB, la inferencia de embeddings exige aproximadamente 1,2-1,5 GB de VRAM para el modelo más el espacio de activaciones; con cuantización a 8 bits o 4 bits (tipos concretos no documentados) se reduciría por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria libre debería poder servir el modelo; en entornos de producción se citan A100, H100 o L40S por su capacidad de batching, aunque no hay datos de rendimiento específicos.
- GPU de consumo: cabe holgadamente en RTX 4090, RTX 3090, RTX 4060 o incluso en iGPUs con memoria compartida suficiente; no se han publicado mediciones concretas.
- Opciones de despliegue: nativa en `sentence-transformers`; compatible con text-embeddings-inference (etiqueta `text-embeddings-inference` y `endpoints_compatible`); no se documenta soporte de llama.cpp, Ollama, vLLM ni TGI en la información proporcionada.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo ni latencia por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Rendimiento declarado en HK-Bench v2 | Licencia | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| BAAI/bge-m3 | 0,57B | 1024 | No disponible | 76,90 | No disponible en la información | Hugging Face |
| microsoft/harrier-oss-v1-0.6b | 0,6B | 1024 | 32.768 nativo, 4.096 por defecto | 77,28 | No disponible en la información | Hugging Face |
| Qwen/Qwen3-Embedding-4B | 4,0B | No disponible | 32.768 (backbone Qwen3) | 78,82 | No disponible en la información | Hugging Face |
| Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK | 0,6B | 1024 | 32.768 nativo, 4.096 por defecto | 80,28 | MIT | Hugging Face |

Ventajas de Elanus-1: mayor puntuación declarada en el conjunto del autor con un coste de inferencia seis veces menor que el de Qwen3-Embedding-4B, licencia MIT explícita y compatibilidad directa con el modelo base. Desventajas: menor rendimiento que Qwen3-Embedding-4B en guardrails multilingües (70,22 frente a 72,68), ligera regresión en STS japonés (-0,25 puntos) y una evaluación no validada por terceros.

## Limitaciones y advertencias
- Evaluación no independiente: las puntuaciones de HK-Bench v2 proceden del autor del modelo y de su propio repositorio de benchmarks; las tareas privadas QPR-1 y las tareas de web local (YouTube, OpenRice, RTHK, YueWiki) no son reproducibles sin los datos del autor.
- Sesgo de dominio: el ajuste fino privilegia cantonés de Hong Kong y chino tradicional de esa zona; puede degradar ligeramente tareas generales no incluidas en la evaluación, como evidencia la caída de 0,25 puntos en STS japonés.
- Riesgo de alucinación: no es un modelo generativo, pero como bi-encoder puede devolver fragmentos semánticamente próximos pero incorrectos; en RAG, la calidad depende del corpus indexado y de la etapa de reranking.
- Longitud de contexto: aunque la arquitectura soporta 32.768 tokens, la configuración por defecto trunca a 4.096; los documentos más largos requieren cambiar `model.max_seq_length` en inferencia, con el consiguiente coste de memoria.
- Idiomas: aunque declara 90+ idiomas heredados del backbone, la evaluación solo cubre cantonés, chino tradicional, inglés, mandarín y japonés; el rendimiento en otros idiomas no está documentado.
- Licencia: MIT, permisiva para uso comercial y modificación, siempre que se conserve el aviso de copyright; no se indica, en cambio, la licencia de los datos de entrenamiento, que la model card describe como "commercial-clean".
- Caveat de producción: el fragmento disponible de la model card está truncado, por lo que no se ha podido revisar el protocolo completo de prompts, los datos de entrenamiento ni las condiciones de evaluación; cualquier despliegue en producción debería validarse previamente con datos propios.
- Cuantización y despliegue fuera de `sentence-transformers`: no hay evidencia de compatibilidad certificada con formatos GGUF u otros motores de inferencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/koelony/Elanus-1-Harrier-0.6B-Embedding-Cantonese-HK
- Modelo base: https://huggingface.co/microsoft/harrier-oss-v1-0.6b
- Informe de benchmarks: https://github.com/koelony/koel-embed-elanus/blob/main/benchmarks/REPORT_ELANUS1_GATE4_20261225.md
- Resultados JSON: https://github.com/koelony/koel-embed-elanus/blob/main/benchmarks/RESULTS_ELANUS1_GATE4_20261225.json
- Repositorio del proyecto: https://github.com/koelony/koel-embed-elanus
