# hanzoai/zen-embedding-8B

## Resumen

zen-embedding-8B es un modelo de embeddings densos de texto de aproximadamente 7.567 millones de parámetros, publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation (501(c)(3)). La ficha concreta, `hanzoai/zen-embedding-8B`, es una edición de empresa y distribución agéntica derivada del maestro canónico `zenlm/zen-embedding-8B` mediante un ajuste fino sobre ese mismo modelo base.

El modelo está orientado a la extracción de características (`feature-extraction`) en tareas de búsqueda semántica, recuperación aumentada por generación (RAG) e indexación vectorial. Se distribuye con licencia Apache-2.0, pesos en `safetensors` y compatibilidad con la librería `sentence-transformers`, además de etiquetas de compatibilidad con `text-embeddings-inference` y endpoints. Su relevancia inmediata es de disponibilidad: se publica como alternativa de pesos abiertos para pipelines de recuperación que necesitan vectores de alta dimensionalidad y capacidad multilingüe limitada al inglés y al chino.

El repositorio ocupa 15,1 GB y declara 7.567.295.488 parámetros de pesos completos en los metadatos del Hub. La model card no aporta detalles de arquitectura interna, datos de entrenamiento, dimensión de los embeddings ni longitud máxima de entrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia `qwen3`; detalles internos no disponibles) |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se declara `safetensors` en precisión nativa) |
| Idiomas soportados | ingles (`en`), chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Dimensionalidad del embedding | no disponible |
| Tarea (pipeline) | feature-extraction (text-embeddings) |
| Libreria | sentence-transformers |
| Modelo base | zenlm/zen-embedding-8B (relacion: finetune) |
| Tamano del repositorio | 15,1 GB |

## Arquitectura y entrenamiento

No hay información detallada sobre la arquitectura interna en la información disponible. Las etiquetas del repositorio incluyen `qwen3`, lo que sugiere que el modelo se deriva de la familia Qwen 3 de transformadores de código abierto, pero la model card no confirma número de capas, dimensión oculta, número de cabezas de atención ni estrategia de pooling (por ejemplo, pooled output, mean pooling o last token). Tampoco se detalla la dimensionalidad de los vectores generados ni la longitud máxima de secuencia.

Respecto al entrenamiento, la única información explícita es que `hanzoai/zen-embedding-8B` es un `finetune` de `zenlm/zen-embedding-8B`, dentro de la edición Hanzo AI destinada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. No se especifican tokens de entrenamiento, composición del dataset, uso de datos sintéticos, objetivos de pérdida (contrastiva, InfoNCE, etc.), ni si hubo fases de alineación adicionales. Tampoco se documentan innovaciones técnicas como atención lineal, decodificación especulativa o truncación de embeddings (Matryoshka).

## Capacidades

- Generación de representaciones vectoriales de texto para similitud semántica y recuperación.
- Búsqueda semántica y ordenación por relevancia sobre corpus documentales.
- Recuperación aumentada por generación (RAG): indexación de fragmentos y consulta de vecinos cercanos.
- Construcción de índices vectoriales para motores como FAISS, Milvus, Qdrant o pgvector (compatibilidad no documentada explícitamente).
- Integración con `sentence-transformers`: carga directa mediante `SentenceTransformer` y método `encode`.
- Compatibilidad declarada con `text-embeddings-inference` y con despliegue mediante endpoints.
- Capacidad multilingüe limitada a inglés y chino (`en`, `zh`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes multi-paso. El modelo es exclusivamente de extracción de características.

## Casos de uso

- Búsqueda semántica en base documental corporativa: se codifican los documentos en lotes con `SentenceTransformer.encode` y se almacenan los vectores en un índice (FAISS o similar); las consultas en inglés o chino se embeben con el mismo modelo y se recuperan los vecinos más cercanos por similitud coseno.
- Recuperación para RAG en asistentes conversacionales: fragmentación del corpus en pasajes, embedding con zen-embedding-8B e inyección de los fragmentos recuperados en el contexto de un LLM generador, con el modelo funcionando como retriever en pipelines que requieran solo inglés y chino.
- Deduplicación y agrupación de documentos o tickets de soporte: cálculo de embeddings por registro y clustering (K-means o DBSCAN) sobre los vectores para detectar duplicados y temas recurrentes en entornos de atención al cliente.
- Motor de recomendación basado en contenido: vectorización de artículos, productos o fichas y recuperación por similitud entre ítems o frente a una consulta del usuario.
- Clasificación zero-shot por prototipos: construcción de embeddings de etiquetas y asignación de la etiqueta más cercana a cada texto, útil cuando no hay datos supervisados etiquetados.
- Moderación y detección de similitud semántica: comparación de mensajes entrantes contra una colección de ejemplos de referencia para señalar contenidos cercanos a patrones conocidos.
- Indexación vectorial en plataformas gestionadas: uso con la etiqueta `endpoints_compatible` y `text-embeddings-inference` para desplegar el modelo como servicio HTTP de embeddings dentro de una infraestructura de inferencia gestionada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card y los metadatos del Hub no incluyen valores de MTEB, MIRACL, BEIR, C-MTEB ni de ninguna otra evaluación de recuperación o similitud.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión nativa (presumiblemente FP16/BF16, dado el tamaño de 15,1 GB del repositorio para 7.567 M de parámetros), unos 15–16 GB de VRAM para los pesos más el espacio para activaciones y lotes. La model card no confirma el tipo exacto de precisión.
- GPU recomendadas: A100 40 GB, H100, L40S, A6000 48 GB o RTX 4090 24 GB; los modelos de 8B en FP16 suelen encajar en GPU de 24 GB con lotes moderados o con `encode` en modo de bajo consumo de memoria.
- Encaje en GPU de consumo: sí, previsiblemente en RTX 4090 (24 GB) y GPUs equivalentes de gama alta; en tarjetas de 12–16 GB será necesario reducir el tamaño de lote, y para tarjetas de 8 GB se requeriría cuantización, que no está documentada en la model card.
- Opciones de despliegue: `sentence-transformers` (recomendada por el repositorio), `text-embeddings-inference` (etiqueta `endpoints_compatible`), y en general cualquier runtime que cargue `safetensors` en un pipeline de feature-extraction; no se documentan conversiones a GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; no se aportan medidas de tokens por segundo ni de tiempo por lote.
- El modelo no tiene parámetros activos reducibles por ser denso, según la información disponible; no se declara arquitectura MoE.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-embedding-8B | 7,567 M | no disponible | en, zh | Apache-2.0 | Finetune de zenlm/zen-embedding-8B; distribución Hanzo |
| zenlm/zen-embedding-8B | no disponible (mismo maestro) | no disponible | en, zh | Apache-2.0 | Modelo canonico citado como base |
| Alternativas de embedding de ~8B | no disponible | no disponible | no disponible | no disponible | No se han identificado en la información proporcionada |

No se dispone en la información proporcionada de datos de otros modelos comparables de embeddings densos de ~8B (como BGE-M3, Qwen3-Embedding-8B, E5-Mistral-7B o jina-embeddings-v3) para construir una comparativa con parámetros, contexto, rendimiento y disponibilidad verificados. Si se requiere esa comparativa, debería elaborarse a partir de las fichas y benchmarks de esos modelos, que no forman parte de los datos facilitados.

## Limitaciones y advertencias

- Idiomas: la cobertura declarada se limita a inglés y chino (`en`, `zh`). El uso con otros idiomas, incluido el español, no está validado y puede degradar la calidad de los embeddings.
- Ausencia de benchmarks: no hay resultados publicados de MTEB, BEIR ni MIRACL, por lo que no es posible cuantificar su calidad frente a alternativas en recuperación o similitud semántica.
- Arquitectura y entrenamiento no documentados: no se conocen longitud máxima de secuencia, dimensionalidad del embedding, estrategia de pooling ni datos de entrenamiento, lo que complica reproducir el pipeline y dimensionar los índices vectoriales.
- No se documenta cuantización: el único formato disponible en el repositorio es `safetensors`; el despliegue en hardware limitado (menos de 16 GB de VRAM) requeriría conversión manual a formatos cuantizados, no soportados de forma explícita.
- Riesgo de alucinación y sesgos: intrínseco a los modelos de embeddings densos, aunque no se documentan sesgos específicos ni análisis de sesgo o toxicidad; los embeddings pueden reproducir sesgos presentes en los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución con atribución y cumplimiento de los términos; la model card remite a los archivos `LICENSE` y `NOTICE` del repositorio, que deben revisarse antes de producción.
- Deriva de la distribución: al tratarse de un finetune de la edición Hanzo AI orientado a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`, puede diferir del maestro `zenlm/zen-embedding-8B` y ser relevante elegir uno de los dos según el despliegue.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin evidencia pública de validación comunitaria ni pruebas de producción.
- No sirve para generación de texto: es un modelo de extracción de características; cualquier tarea generativa requiere otro componente del stack.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/hanzoai/zen-embedding-8B
- Modelo base canónico: https://huggingface.co/zenlm/zen-embedding-8B
- Colección Zen Embedding (semantic search): https://huggingface.co/collections/zenlm/zen-embedding-semantic-search
- Sitio del proyecto Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo Cloud: https://hanzo.ai
- Endpoint API: `api.hanzo.ai` (referenciado en la model card; sin URL completa documentada)
- CEO (LinkedIn): https://www.linkedin.com/in/antje-worring/
- Founding CTO (LinkedIn): https://www.linkedin.com/in/zeekay/
