# kiel2/Kiel-2-Vector

## Resumen

Kiel-2-Vector es un modelo de embeddings densos en inglés derivado mediante ajuste fino de `BAAI/bge-small-en-v1.5`, un transformer de tipo BERT de 22,7 millones de parámetros publicado por el usuario kiel2 en Hugging Face. Su función es transformar frases y párrafos en vectores de 384 dimensiones normalizados, listos para calcular similitud coseno y alimentar tareas de búsqueda semántica, recuperación de información, agrupamiento y clasificación.

El modelo se distribuye en formato `sentence-transformers` con pesos `safetensors` y una licencia Apache 2.0 permisiva, lo que facilita su integración en pipelines de producción. Su principal atractivo es el tamaño reducido (unos 0,1 GB de repositorio) y una ventana de contexto de 256 tokens, que lo hacen adecuado para despliegues con requisitos de latencia estrictos y recursos limitados, aunque no para documentos largos.

La relevancia actual reside en que los modelos de embeddings pequeños como este permiten construir sistemas RAG (generación aumentada por recuperación) y motores de búsqueda semántica en CPU o GPU de gama baja, sin depender de modelos de gran tamaño. No obstante, la información pública disponible sobre este modelo concreto es escasa y no incluye datos de entrenamiento ni benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (BertModel) con capas de pooling por media y normalización L2 |
| Parámetros totales | 22.713.216 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original; compatible con cuantización estándar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | No disponible en los metadatos; el modelo base es de inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Sentence-BERT: un backbone `BertModel` que produce `last_hidden_state`, seguido de una capa de pooling por media (`pooling_mode: mean`, con `include_prompt: True`) y una normalización final que devuelve embeddings de 384 dimensiones. La similitud entre vectores se calcula con distancia coseno.

El modelo es un ajuste fino de `BAAI/bge-small-en-v1.5`, pero la model card no documenta el conjunto de datos de entrenamiento, el número de tokens utilizados, la composición del corpus ni si se aplicaron técnicas de aprendizaje contrastivo, RLHF o DPO. La model card cita los artículos de Sentence-BERT (Reimers y Gurevych, 2019) y de Contrastive Predictive Coding (van den Oord et al., 2019), lo que sugiere el uso de objetivos contrastivos, aunque no se detalla el procedimiento exacto. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings densos de 384 dimensiones para frases y párrafos cortos (hasta 256 tokens).
- Similitud textual semántica y recuperación de pasajes relevantes.
- Búsqueda semántica y minería de paráfrasis.
- Clasificación de texto y agrupamiento (clustering) mediante representaciones vectoriales.
- Extracción de características (`feature-extraction`) para pipelines de NLP.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades distintas de texto.
- Capacidades multilingües no documentadas; el modelo base es de inglés.

## Casos de uso

- Búsqueda semántica en bases de conocimiento internas: el modelo indexa fragmentos de hasta 256 tokens y permite recuperar documentos por similitud coseno con baja latencia, adecuado para catálogos y FAQs.
- Sistemas RAG en producción: al ser un modelo de 22,7 millones de parámetros, puede ejecutarse en CPU y servir como recuperador en pipelines de generación aumentada sin consumir GPU.
- Deduplicación y agrupamiento de tickets de soporte: los embeddings permiten agrupar consultas similares y detectar duplicados en colas de atención al cliente.
- Clasificación de textos cortos: entrenando un clasificador ligero sobre los vectores de 384 dimensiones se pueden etiquetar reseñas, correos o titulares.
- Minería de paráfrasis y detección de similitud: útil para comparar preguntas de usuarios o detectar contenido duplicado en foros y bases de datos.
- Filtrado previo en motores de recomendación: los embeddings de descripciones cortas permiten recuperar ítems candidatos antes de un ranking más costoso.
- Evaluación de calidad de respuestas: comparar la similitud entre una respuesta generada y una referencia para detectar desviaciones semánticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MTEB, MMLU ni de tareas de recuperación, y no se dispone de comparaciones cuantitativas con otros modelos de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en precisión FP32 (22,7 millones de parámetros, unos 91 MB de pesos); en FP16 alrededor de 45 MB.
- GPU recomendadas: cualquier GPU consumer sirve; funciona sin problemas en RTX 3060, RTX 4090, T4, A100 o H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU consumer y también en CPU; es adecuado para entornos sin acelerador.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (TGI), endpoints de Hugging Face, y exportación a ONNX o cuantización mediante herramientas estándar de la librería.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos por lote en GPU y de decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Vector | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face |
| BAAI/bge-small-en-v1.5 | 33,4 M (aprox.) | 512 tokens | 384 | MIT | Hugging Face |
| all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Hugging Face |
| intfloat/e5-small-v2 | 33,4 M (aprox.) | 512 tokens | 384 | MIT | Hugging Face |

Kiel-2-Vector comparte tamaño y dimensión con `all-MiniLM-L6-v2` y se basa en `bge-small-en-v1.5`, pero con una ventana de contexto reducida a 256 tokens frente a los 512 del modelo base. No hay datos de rendimiento publicados que permitan establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de un modelo entrenado principalmente en inglés, hereda los sesgos del corpus de origen.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir recuperaciones erróneas si los textos superan los 256 tokens o si el dominio es muy especializado.
- Limitación de contexto: 256 tokens es insuficiente para documentos largos; es necesario trocear el texto antes de generar embeddings.
- Limitación de idioma: los metadatos no declaran idiomas soportados y el modelo base es de inglés; el rendimiento en castellano no está garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: el modelo tiene muy pocas descargas (50) y un solo like en el momento de la consulta, lo que sugiere poca validación comunitaria; la model card referencia un repositorio distinto (`kieltech-models/Kiel-2-Vector`) al ID publicado (`kiel2/Kiel-2-Vector`), lo que puede indicar inconsistencias en la distribución. No se han publicado evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Vector
- Modelo base: https://huggingface.co/BAAI/bge-small-en-v1.5
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084
- Paper Contrastive Predictive Coding: https://arxiv.org/abs/1807.03748
