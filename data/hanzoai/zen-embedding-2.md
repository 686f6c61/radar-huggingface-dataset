# hanzoai/zen-embedding-2

## Resumen

Zen Embedding 2 es un modelo de embeddings densos de texto, distribuido como edición de empresa por Hanzo AI a partir del modelo canónico `zenlm/zen-embedding-2` de Zen LM, proyecto co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Su propósito es la extracción de características para búsqueda semántica, generación aumentada por recuperación (RAG) e indexación vectorial, y se integra en el ecosistema de Hanzo Cloud y `hanzo-engine`.

El modelo se publica bajo licencia Apache-2.0, con pesos en formato safetensors (1,5 GB en el repositorio) y 744.371.512 parámetros totales según los metadatos del Hub. La model card lo etiqueta como multimodal (visión, audio, vídeo) y multilingüe, y lo asocia a `embedding_gemma2` en los tags del Hub, aunque la documentación proporcionada no detalla la arquitectura interna ni los idiomas concretos cubiertos.

Su relevancia radica en que ofrece una alternativa de pesos abiertos y licencia permisiva para infraestructuras de recuperación semántica de nivel empresarial, sin restricciones de uso comercial, dentro de una suite de modelos propia (Zen LM).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (tags del Hub: `embedding_gemma2`) |
| Parámetros totales | 744.371.512 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de la etiqueta `embedding_gemma2` presente en los tags del Hub, que sugiere una base derivada de la familia Gemma 2 adaptada a tareas de embedding. El modelo es un ajuste fino (`base_model_relation: finetune`) del checkpoint canónico `zenlm/zen-embedding-2`, y está pensado para extracción de características (`feature-extraction`) mediante la librería `sentence-transformers`.

No se publican detalles sobre el número de tokens de entrenamiento, la composición del dataset, la función de pérdida, técnicas de contraste o si hubo ajustes posteriores (RLHF, DPO u otros), ya que no es habitual en modelos de embedding. Tampoco se documentan innovaciones técnicas específicas ni estrategias de pooling o normalización.

## Capacidades

- Generación de embeddings densos de texto para búsqueda semántica y recuperación.
- Extracción de características mediante `sentence-transformers`.
- Etiquetado como multimodal: visión, audio y vídeo (capacidad declarada en los tags; sin detalles de implementación).
- Soporte multilingüe declarado.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se declara soporte de tool calling, agentes ni razonamiento multi-paso (no es su propósito).
- No se declara modo de pensamiento ni capacidades de generación de texto.

## Casos de uso

- Búsqueda semántica sobre corpus documentales: indexar documentos largos en una base vectorial y recuperar los fragmentos más relevantes para una consulta, aprovechando la salida de embeddings del modelo.
- RAG en asistentes conversacionales: generar embeddings de fragmentos de conocimiento para alimentar un sistema de recuperación previo a la generación con un LLM, manteniendo separadas las fases de recuperación y generación.
- Recomendación de contenido: representar ítems (noticias, productos, artículos) como vectores y calcular similitud coseno para sugerencias personalizadas.
- Clasificación y deduplicación de documentos: agrupar documentos por similitud semántica o detectar duplicados en pipelines de ingesta de datos.
- Búsqueda en bases de conocimiento multilingües: gracias al soporte multilingüe declarado, recuperar documentos en distintos idiomas a partir de consultas en un idioma distinto (verificar calidad empíricamente).
- Detección de anomalías y análisis de similitud: monitorizar conjuntos de textos mediante distancias entre embeddings para identificar contenido atípico en flujos de datos.
- Integración con `hanzo-engine` y `api.hanzo.ai`: desplegar el modelo como parte de la infraestructura Hanzo para flujos de recuperación gestionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; el tamaño del repositorio es de 1,5 GB en safetensors, lo que indica que el modelo puede cargarse en GPUs de gama media-alta y, previsiblemente, en tarjetas de consumo con 8-16 GB de VRAM (estimación orientativa no confirmada por el autor).
- GPU recomendadas: no disponibles. Los modelos de ~744 M de parámetros suelen ejecutarse en GPUs como A100, H100, L40S o RTX 4090, pero no hay datos del autor.
- Cabe en GPU de consumo: probablemente sí en GPUs con al menos 8 GB de VRAM (no confirmado).
- Opciones de despliegue: `sentence-transformers` (método oficial), endpoints compatibles del Hub; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-embedding-2 | 744.371.512 | no disponible | Apache-2.0 | Hugging Face | Edición Hanzo del modelo de Zen LM; etiqueta multimodal |
| zenlm/zen-embedding-2 | no disponible | no disponible | Apache-2.0 (según model card) | Hugging Face | Modelo base canónico; esta edición es un finetune |
| Otros modelos de embedding de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la información proporcionada |

## Limitaciones y advertencias

- La model card no publica datos sobre sesgos, cobertura idiomática real ni evaluación de calidad; debe validarse empíricamente antes de usarlo en producción.
- Riesgo de alucinación no aplica directamente (modelo de embedding sin generación), pero sí riesgo de recuperación irrelevante o falsos positivos si el espacio de embeddings no está bien alineado con el dominio.
- No se especifica la longitud máxima de entrada; entradas más largas que el contexto interno (desconocido) pueden ser truncadas.
- La etiqueta multimodal (visión, audio, vídeo) aparece en los tags pero no hay documentación sobre cómo procesar esas modalidades; tratar como no verificado.
- No hay benchmarks publicados, por lo que la comparación con alternativas establecidas no está respaldada por datos.
- La licencia Apache-2.0 permite uso comercial y modificación; revisar `LICENSE` y `NOTICE` en el repositorio para obligaciones de atribución.
- Al ser una derivación de otro modelo, conviene verificar la procedencia y los términos del modelo base (`zenlm/zen-embedding-2`).
- El modelo se describe como "edición de empresa" orientada a Hanzo Cloud; puede haber dependencias implícitas de su ecosistema.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-embedding-2
- Modelo base canónico: https://huggingface.co/zenlm/zen-embedding-2
- Colección Zen Embedding: https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador: https://www.linkedin.com/in/zeekay/
- API de Hanzo: `api.hanzo.ai` (según la model card)
