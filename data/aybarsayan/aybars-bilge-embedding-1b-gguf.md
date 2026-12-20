# aybarsayan/Aybars-Bilge-Embedding-1B-GGUF

## Resumen

Aybars-Bilge-Embedding-1B-GGUF es una conversión a formato GGUF del modelo de embeddings BILGEM-AI/Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM y adaptado por el usuario aybarsayan para su uso con llama.cpp. Se trata de un modelo de extracción de características orientado a similitud semántica de frases en turco, con 1.268.058.144 parámetros y una arquitectura de tipo transformer bidireccional.

La relevancia de esta conversión radica en que el convertidor estándar de llama.cpp no escribe en el GGUF la información de que el modelo no es causal ni de que utiliza pooling por media, lo que degradaba la calidad de búsqueda: en un conjunto de 250 preguntas sobre legislación turca, la tasa de acierto del artículo correcto en el top 5 caía del 84 % al 60 %. Esta versión aplica un parche para conservar ambos metadatos y mantiene una similitud coseno media de ~1,00 (Q8_0) y 0,992 (Q4_K_M) respecto al modelo original en bf16.

El repositorio incluye dos cuantizaciones (Q4_K_M de 0,8 GB y Q8_0 de 1,35 GB) y no contiene textos legales ni otros datos: únicamente los pesos del modelo de embeddings. La licencia es la Bilge Community License Agreement (bilge-community-1.0), de TÜBİTAK BİLGEM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (modelo de embeddings, extracción de características) |
| Parametros totales | 1.268.058.144 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (según el ejemplo de llama-server con `-c 2048`) |
| Tipos de cuantizacion | Q4_K_M (0,8 GB), Q8_0 (1,35 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (Bilge Community License Agreement, TÜBİTAK BİLGEM) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base, Bilge-embedding-1B, es un transformer bidireccional de aproximadamente 1,27 mil millones de parámetros diseñado para generar representaciones vectoriales de texto en turco. A diferencia de los modelos generativos causales, procesa la secuencia completa de forma bidireccional y agrega las representaciones mediante pooling por media (mean pooling) para producir un único vector por texto. El pipeline declarado es `sentence-similarity` y la tarea es `feature-extraction`.

La conversión a GGUF realizada por aybarsayan no modifica los pesos ni añade entrenamiento adicional: únicamente aplica un parche al convertidor para escribir las banderas de "no causal" y "mean pooling" en el archivo GGUF, de modo que llama.cpp reproduzca el comportamiento del modelo original. No se dispone de información detallada sobre el corpus de entrenamiento, el número de tokens vistos ni si se emplearon técnicas como RLHF o DPO.

## Capacidades

- Generación de embeddings de texto en turco para búsqueda semántica y similitud de frases.
- Recuperación de información (retrieval) sobre documentos propios: Word, PDF, Markdown, correo electrónico y textos legales.
- Ranking de pasajes por relevancia semántica.
- Ejecución local en CPU y GPU mediante llama.cpp con soporte de embeddings (`--embeddings`) y pooling por media (`--pooling mean`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Capacidades multilingües: únicamente turco.
- No dispone de tool calling, generación de texto libre ni modo de razonamiento, al ser un modelo de embeddings.

## Casos de uso

- Búsqueda semántica local sobre legislación turca: el modelo permite indexar artículos de leyes y recuperar el artículo más relevante para una consulta, con una tasa de acierto del 86,6 % en el top 5 sobre 149 preguntas reales y 5 leyes turcas (modelo bf16 original).
- Motor de búsqueda documental personal en el escritorio: indexación de archivos Word, PDF, Markdown y correo para consultas en lenguaje natural, ejecutándose en un MacBook M2 con 0,12 s por consulta en Q4_K_M.
- Asistente de consulta legal en dispositivos móviles: el modelo Q4_K_M funciona en un Galaxy S24+ con 0,35 s por búsqueda, adecuado para aplicaciones móviles que recuperan fragmentos normativos antes de mostrarlos al usuario.
- Despliegue en dispositivos de borde: la cuantización Q4_K_M (0,8 GB) se ejecuta en Raspberry Pi 5 con 0,48 s por consulta, útil para sistemas embebidos sin conexión a internet.
- Servicio de recuperación en servidor GPU: con llama-server y una RTX 5090, el modelo resuelve búsquedas en 0,009 s, apto para pipelines de RAG de baja latencia en producción.
- Clasificación y deduplicación de documentos en turco: comparando embeddings de pares de textos para detectar duplicados o agrupar documentos por similitud semántica.
- Evaluación de calidad de recuperación: al conservar el comportamiento bidireccional y el pooling por media, sirve como referencia para medir el impacto de cuantizaciones en tareas de retrieval.

## Benchmarks y rendimiento

| Conjunto de evaluación | Metrica | Resultado |
|---|---|---|
| 149 preguntas reales, 5 leyes turcas | Artículo correcto en top 5 (bf16 original) | 86,6 % |
| 250 preguntas, conjunto turco de leyes | Artículo correcto en top 5 (bf16 original) | 84,0 % |
| 250 preguntas, conjunto turco de leyes | Artículo correcto en top 5 (Q4_K_M) | 81,2 % |
| 250 preguntas, conjunto turco de leyes | Artículo correcto en top 5 (conversión estándar sin parche) | 60 % |
| Comparación con bf16 (similitud coseno media) | Q8_0 | ~1,00 |
| Comparación con bf16 (similitud coseno media) | Q4_K_M | 0,992 |

| Tiempo de búsqueda por consulta (Q4_K_M) | Hardware | Latencia |
|---|---|---|
| RTX 5090 | 0,009 s |
| MacBook M2 | 0,12 s |
| Galaxy S24+ | 0,35 s |
| Raspberry Pi 5 | 0,48 s |

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,8 GB con Q4_K_M y ~1,35 GB con Q8_0, más el overhead de llama.cpp y del contexto de 2048 tokens.
- GPU recomendadas: RTX 5090 (0,009 s por consulta en Q4_K_M); cualquier GPU con al menos 2 GB de VRAM puede alojar el modelo.
- Cabe en GPU de consumo: sí, incluidas GPU de gama baja con 2 GB o más de VRAM.
- También funciona en CPU y dispositivos de borde: Raspberry Pi 5 (0,48 s), Galaxy S24+ (0,35 s) y MacBook M2 (0,12 s).
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling mean -c 2048 -b 2048 -ub 2048`), integración con endpoints compatibles; requiere una versión reciente de llama.cpp (medido con 0da2b84). Las versiones antiguas fallan con `unknown pre-tokenizer type: 'bilge'`.
- Latencia y throughput: 0,009 s por consulta en RTX 5090, 0,12 s en MacBook M2, 0,35 s en Galaxy S24+, 0,48 s en Raspberry Pi 5 (Q4_K_M).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Aybars-Bilge-Embedding-1B-GGUF | 1.268.058.144 | 2048 tokens | Turco | bilge-community-1.0 | GGUF |
| BILGEM-AI/Bilge-embedding-1B | ~1,27 B | no disponible | Turco | bilge-community-1.0 | PyTorch (bf16) |
| Otros modelos de embeddings multilingües | no disponible | no disponible | Multilingüe | no disponible | no disponible |

La comparación directa es con el modelo base BILGEM-AI/Bilge-embedding-1B, del que esta versión GGUF es una conversión sin cambios en los pesos. No se dispone de datos de benchmarks frente a otros modelos de embeddings en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un recuperador, no un generador: no puede responder "no hay información" y, ante una consulta cuya respuesta no está en los documentos, devuelve igualmente el texto más cercano. Es necesario revisar el contenido recuperado.
- No es un asesor legal ni un sistema de razonamiento; su salida son vectores de similitud.
- Soporte únicamente de turco; el rendimiento en otros idiomas no está garantizado.
- La conversión estándar a GGUF degrada la calidad (del 84 % al 60 % en top 5); es imprescindible usar los archivos con el parche y una versión reciente de llama.cpp.
- La licencia bilge-community-1.0 impone condiciones de uso y redistribución: al distribuir los archivos deben mantenerse la misma licencia y la nota "Built with Bilge". "Tübitak Bilge" es marca registrada de TÜBİTAK BİLGEM.
- Esta conversión no está aprobada, probada ni soportada por TÜBİTAK ni por TÜBİTAK BİLGEM.
- El repositorio no contiene textos legales ni datos; solo los pesos del modelo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí el riesgo de recuperar pasajes irrelevantes en consultas fuera de dominio.
- El contexto está limitado a 2048 tokens según la configuración de ejemplo.

## Enlaces

- Hugging Face: https://huggingface.co/aybarsayan/Aybars-Bilge-Embedding-1B-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Guía de uso con datos propios (KENDI-VERIN.md): enlace de GitHub pendiente de publicación según la model card.
- Fuente oficial de legislación turca citada: https://mevzuat.gov.tr
