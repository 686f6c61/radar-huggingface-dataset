# hanzoai/zen-embedding-4B

## Resumen

Zen Embedding 4B es un modelo de embeddings de texto denso orientado a búsqueda semántica, generación aumentada por recuperación (RAG) e indexación vectorial. Lo publica Hanzo AI como edición empresarial ("Hanzo AI Edition") derivada del modelo maestro canónico `zenlm/zen-embedding-4B`, un proyecto de Zen LM co-desarrollado por Hanzo AI, Inc. (San Francisco) y la Zoo Labs Foundation. La ficha de Hugging Face corresponde a `hanzoai/zen-embedding-4B`, con relación de fine-tuning respecto al modelo base.

Con 4.021.774.336 parámetros (~4B) y etiquetado con el tag `qwen3`, el modelo se distribuye en formato safetensors para la librería `sentence-transformers` y la tarea `feature-extraction`. Su función es convertir texto en vectores densos para recuperación de información; el pipeline declarado es de extracción de características, no de generación de texto.

Su relevancia actual reside en que ofrece una alternativa de pesos abiertos bajo licencia Apache-2.0 para pipelines de RAG y búsqueda vectorial en entornos empresariales, con soporte declarado de inglés y chino, y compatibilidad con `text-embeddings-inference` y endpoints. El repositorio ocupa 8,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3 (tag `qwen3`); detalles internos no disponibles |
| Parametros totales | 4.021.774.336 (~4B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería `sentence-transformers`) |

Datos adicionales: pipeline `feature-extraction`, tamaño del repositorio 8,1 GB, modelo base `zenlm/zen-embedding-4B` (relación `finetune`), compatibilidad declarada con `text-embeddings-inference` y endpoints.

## Arquitectura y entrenamiento

El modelo es un encoder transformer denso cuya arquitectura interna se corresponde con la familia Qwen3, según el tag `qwen3` de la ficha. Se emplea como modelo de embeddings mediante la librería `sentence-transformers`, lo que implica una capa de pooling y normalización gestionada por la configuración de sentence-transformers. El modelo base es `zenlm/zen-embedding-4B` y esta edición de Hanzo AI se presenta como un fine-tuning derivado del mismo.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de alineamiento (RLHF, DPO u otras) ni innovaciones técnicas específicas como atención lineal o decodificación especulativa. Tampoco se detalla la dimensión del vector de embedding resultante ni la función de pooling utilizada.

## Capacidades

- Generación de representaciones vectoriales densas de texto para búsqueda semántica y recuperación.
- Indexación y consulta en bases de datos vectoriales.
- Soporte de RAG: codificación de documentos y consultas para recuperación aumentada.
- Multilingüe limitado a inglés y chino según la ficha.
- Compatibilidad con `sentence-transformers`, `text-embeddings-inference` y endpoints compatibles.
- No es un modelo generativo: no realiza chat, tool calling, razonamiento multi-paso ni generación de código.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en documentación técnica: el modelo codifica documentos y consultas en vectores densos que se indexan en una base vectorial (por ejemplo, FAISS, Qdrant o pgvector); el tamaño de ~4B ofrece mayor capacidad de representación que modelos de embeddings pequeños en corpus con vocabulario técnico.
- RAG sobre bases de conocimiento internas: se usa como recuperador para seleccionar fragmentos relevantes antes de pasarlos a un LLM generador, con soporte de inglés y chino.
- Atención al cliente multilingüe (inglés/chino): recuperación de respuestas desde una base de FAQs o tickets históricos para un asistente que atiende en esos dos idiomas.
- Clasificación y deduplicación de documentos: los embeddings permiten agrupar documentos similares, detectar duplicados o alimentar clasificadores sobre vectores.
- Búsqueda en catálogos de producto: indexación de descripciones de producto en inglés y chino para búsqueda semántica en comercio electrónico.
- Filtrado de candidatos en pipelines de anotación: recuperación previa de ejemplos similares para acelerar revisión humana o etiquetado asistido.
- Despliegue en infraestructura empresarial: la compatibilidad con `text-embeddings-inference` y endpoints permite servirlo como microservicio de embeddings dentro de Hanzo Cloud o en infraestructura propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha de Hugging Face no incluye tabla de métricas (MTEB, BEIR, MIRACL u otras) ni comparativas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (fp16/bf16): aproximadamente 8-9 GB para los pesos de 4B parámetros, más memoria para activaciones y batch; el repositorio ocupa 8,1 GB en safetensors.
- En cuantización de 8 bits: en torno a 4-5 GB de VRAM; en 4 bits: en torno a 2,5-3 GB, aunque la ficha no publica variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para servir con alto throughput y batches grandes; L40S, A10G o RTX 4090 (24 GB) para despliegue en producción con batch moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de 8 GB si se cuantiza.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (declarado compatible en la ficha) y endpoints compatibles; no se declara soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-embedding-4B | ~4B | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes en la ficha) | Edición Hanzo AI del modelo `zenlm/zen-embedding-4B`; idiomas en/zh |
| zenlm/zen-embedding-4B | No disponible | No disponible | No disponible en la ficha | Hugging Face (modelo base canónico) | Origen del fine-tuning; la ficha de hanzoai declara relación `finetune` |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han incluido otros modelos comparables en la información proporcionada |

No se dispone de datos de benchmarks ni de fichas de modelos competidores en la información suministrada, por lo que no es posible una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en otros idiomas, incluido el español, no está documentado.
- No se han publicado benchmarks (MTEB u otros), por lo que la calidad de recuperación frente a alternativas no está verificada de forma pública.
- La ficha indica 0 descargas y 0 likes en el momento de la consulta; se trata de una publicación muy reciente (creada el 1 de enero de 2027) y con escasa validación comunitaria.
- Es una edición derivada de un modelo base (`zenlm/zen-embedding-4B`) con relación de fine-tuning; las diferencias concretas respecto al original no se detallan.
- No se especifica la dimensión del embedding ni la longitud máxima de secuencia, datos críticos para dimensionar un índice vectorial.
- Riesgo de alucinación: no aplica como modelo generativo, pero sí existe el riesgo de recuperar fragmentos semánticamente cercanos pero irrelevantes si la configuración de recuperación no está ajustada.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación de avisos; conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- Los requisitos de VRAM y las opciones de cuantización son estimaciones basadas en el número de parámetros, no valores publicados por el autor.

## Enlaces

- [Modelo en Hugging Face: hanzoai/zen-embedding-4B](https://huggingface.co/hanzoai/zen-embedding-4B)
- [Modelo base canónico: zenlm/zen-embedding-4B](https://huggingface.co/zenlm/zen-embedding-4B)
- [Colección Zen Embedding / Semantic Search](https://huggingface.co/collections/zenlm/zen-embedding-semantic-search)
- [Zen LM](https://zenlm.io)
- [Hanzo AI](https://hanzo.ai)
- [Zoo Labs Foundation](https://zoo.ngo)
