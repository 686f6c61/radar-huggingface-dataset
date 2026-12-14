# alphaedge-ai/embeddinggemma-amh-32768

## Resumen

`embeddinggemma-amh-32768` es un modelo de embeddings de texto derivado de `google/embeddinggemma-300m`, publicado por el usuario `alphaedge-ai` y especializado en amárico (código ISO `am`). Se ha obtenido mediante la técnica de *trimming* de vocabulario: se reduce el vocabulario original de 262.144 tokens a 32.768 tokens (una reducción del 87,50 %), lo que rebaja el número de parámetros de 307.581.696 a 131.420.928 (un 57,27 % menos) y el tamaño del repositorio a 0,5 GB.

El modelo conserva la arquitectura del modelo base (`gemma3_text`, un transformer de tipo encoder para generación de representaciones vectoriales) y se distribuye en formato `safetensors` bajo la librería `sentence-transformers`. Está pensado para tareas de similitud semántica y recuperación de información en amárico, un idioma con recursos limitados en el ecosistema de modelos abiertos.

Su relevancia radica en que demuestra cómo el *trimming* de vocabulario permite adaptar un modelo multilingüe grande a un idioma concreto reduciendo drásticamente el coste computacional y de almacenamiento, manteniendo la utilidad para búsqueda semántica y sistemas RAG en amárico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`gemma3_text`, derivado de EmbeddingGemma) |
| Parametros totales | 131.420.928 (metadatos del Hub: 126.702.336) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el modelo base tiene variantes cuantizadas, pero no se detallan para esta versión) |
| Idiomas soportados | Amárico (`am`) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 262.144 del original) |
| Dimension de embedding | No disponible |
| Tamano del repositorio | 0,5 GB |

## Arquitectura y entrenamiento

El modelo parte de `google/embeddinggemma-300m`, un modelo de embeddings de texto de tipo transformer encoder (`gemma3_text`) diseñado para producir representaciones vectoriales densas de frases y documentos. Sobre esa base se aplica el método de *trimming* descrito en el blog de Hugging Face: se seleccionan los 32.768 tokens más relevantes para el amárico y se recortan las filas correspondientes de la matriz de embeddings, reduciendo el vocabulario un 87,50 % y el total de parámetros un 57,27 %.

El proceso de selección de tokens se realizó mediante minería sobre 200.000 textos del conjunto de datos `lbourdois/fineweb-2-trimming`. No se detallan en la información disponible el número de tokens de entrenamiento adicional, la composición exacta del corpus ni si hubo etapas de ajuste fino, RLHF o DPO posteriores al recorte. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de información en amárico.
- Codificación separada de consultas (`encode_query`) y documentos (`encode_document`), orientada a sistemas de búsqueda y ranking.
- Cálculo de similitudes entre consultas y documentos mediante la API de `sentence-transformers`.
- Soporte de pipeline `sentence-similarity` y compatibilidad con `text-embeddings-inference` y endpoints.
- Capacidad multilingüe limitada al amárico en esta versión (el modelo base es multilingüe, pero el recorte de vocabulario está optimizado para `am`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.

## Casos de uso

- Búsqueda semántica en amárico: indexar documentos en amárico y recuperar los más relevantes para una consulta mediante similitud coseno entre embeddings de consulta y documento, aprovechando la reducción de tamaño para desplegar el modelo en infraestructura modesta.
- Sistemas RAG para contenido en amárico: generar embeddings de fragmentos de documentos y consultas para alimentar un pipeline de recuperación aumentada, con un modelo de 0,5 GB que cabe en memoria de GPU consumer.
- Clasificación y agrupamiento de textos en amárico: usar los embeddings como características para clustering de noticias, deduplicación de documentos o clasificación temática.
- Motor de recomendación de contenido: calcular similitudes entre ítems textuales en amárico para sugerir artículos o documentos relacionados.
- Detección de duplicados y near-duplicates: comparar embeddings de documentos para identificar contenido repetido en corpus en amárico.
- Evaluación de calidad de traducciones: comparar embeddings de textos originales y traducidos para medir similitud semántica en flujos de control de calidad.
- Filtrado de moderación semántica: comparar embeddings de mensajes de usuario con embeddings de referencia de contenido no deseado para detectar coincidencias semánticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión completa (tamaño del repositorio); menos aún si se cuantiza a FP16/BF16 o int8, aunque no se detallan cuantizaciones específicas para esta versión.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre; el modelo es lo suficientemente pequeño para ejecutarse en GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y en muchos entornos de CPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` (compatible con endpoints), y potencialmente `llama.cpp`/`Ollama` si se generan conversiones GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/embeddinggemma-amh-32768` | 131.420.928 | 32.768 | No disponible | Gemma Terms of Use | Hugging Face |
| `google/embeddinggemma-300m` | 307.581.696 | 262.144 | No disponible | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings para amárico | No disponible | No disponible | No disponible | No disponible | No disponible |

El modelo base `google/embeddinggemma-300m` es la referencia directa: esta versión reduce parámetros un 57,27 % y vocabulario un 87,50 %, a cambio de especializarse en amárico. No se dispone de información sobre modelos alternativos específicos para embeddings en amárico.

## Limitaciones y advertencias

- El recorte de vocabulario está optimizado para amárico; el rendimiento en otros idiomas puede degradarse significativamente respecto al modelo base.
- No se han publicado benchmarks que validen la calidad de los embeddings tras el trimming, por lo que el rendimiento real en tareas de recuperación no está cuantificado.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo base y del proceso de minería de 200.000 textos.
- Riesgo de alucinación no aplica directamente a un modelo de embeddings, pero la calidad de las representaciones puede verse afectada por la reducción de vocabulario.
- Restricciones de licencia: el uso está sujeto a los Gemma Terms of Use; es necesario revisar las condiciones para uso comercial y atribución.
- El modelo no está afiliado ni respaldado por Google, según indica la model card.
- No se documentan la longitud de contexto, la dimensión de embedding ni los tipos de cuantización soportados, lo que dificulta la planificación de despliegues en producción.
- El número de descargas (19) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-amh-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
