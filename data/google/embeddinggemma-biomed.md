# google/embeddinggemma-biomed

## Resumen

`google/embeddinggemma-biomed` es un modelo de embeddings multimodales desarrollado por Google, afinado a partir de `google/embeddinggemma-2` para el dominio biomédico y sanitario. Su tarea principal es la extracción de características (*feature-extraction*): convierte texto e imágenes en vectores densos comparables mediante similitud coseno, lo que permite construir sistemas de búsqueda semántica, recuperación aumentada (RAG) y clasificación sobre corpus clínicos y científicos.

El modelo tiene 744.371.512 parámetros (aproximadamente 744 millones), se distribuye en formato `safetensors` bajo la librería `transformers` y ocupa 1,5 GB en el repositorio de Hugging Face. Está etiquetado como multilingüe y multimodal (texto e imagen), y su acceso es restringido: requiere aceptar las condiciones de la licencia `health-ai-developer-foundations` antes de descargarlo.

Su relevancia actual radica en que cubre un nicho poco servido por los modelos de embeddings generalistas: la representación conjunta de texto clínico e imágenes médicas con un modelo compacto (menos de 1.000 millones de parámetros), desplegable en una sola GPU de consumo y con salida compatible con *endpoints* de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `embedding_gemma2` (modelo de embeddings basado en transformer, multimodal texto-imagen) |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue |
| Licencia | `health-ai-developer-foundations` (acceso restringido, gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `embedding_gemma2` y se obtiene por *fine-tuning* del modelo base `google/embeddinggemma-2`. La arquitectura es de tipo transformer orientada a la producción de embeddings, con soporte multimodal declarado en las etiquetas del repositorio (`multimodal-embedding`, `vision`, `image-feature-extraction`), lo que indica que genera representaciones tanto de texto como de imágenes en un espacio vectorial compartido. El pipeline declarado es `feature-extraction` y es compatible con `sentence-transformers` y con los *endpoints* de Hugging Face.

No se dispone de información pública en la documentación consultada sobre el número de tokens de entrenamiento, la composición del dataset biomédico utilizado en el *fine-tuning*, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se detallan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). La información disponible se limita a los metadatos del repositorio y a la relación de dependencia con `google/embeddinggemma-2`.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud de frases (`sentence-similarity`).
- Extracción de características de imagen (`image-feature-extraction`) y embeddings multimodales texto-imagen en un espacio común.
- Recuperación de información y ranking de documentos por similitud vectorial.
- Soporte multilingüe declarado en los metadatos del modelo.
- Integración con `sentence-transformers` y con la librería `transformers`.
- Compatibilidad con *endpoints* gestionados de Hugging Face (`endpoints_compatible`).
- No se declara soporte de *tool calling*, agentes, modo de razonamiento (*thinking*) ni generación de texto libre: el modelo está orientado exclusivamente a representación vectorial.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos de PubMed o guías clínicas como vectores y recuperar los fragmentos más relevantes para una consulta en lenguaje natural, aprovechando el ajuste específico al dominio sanitario.
- RAG sobre historiales clínicos: generar embeddings de notas clínicas y protocolos para alimentar un sistema de recuperación aumentada que asista a profesionales sanitarios en la consulta de información relevante.
- Recuperación multimodal en radiología: usar la capacidad de `image-feature-extraction` para indexar imágenes médicas junto a sus informes asociados y permitir búsquedas cruzadas texto-imagen.
- Clasificación y agrupamiento de documentos sanitarios: calcular embeddings de informes, resúmenes o abstracts y aplicar clustering o clasificación supervisada ligera sobre los vectores resultantes.
- Deduplicación y detección de similitud en corpus clínicos: identificar registros duplicados o casi duplicados en bases de datos de pacientes o ensayos mediante similitud coseno.
- Sistemas de recomendación de contenido científico: recomendar artículos o casos clínicos similares a partir de la similitud entre embeddings de consultas y documentos.
- Filtrado de contenido en plataformas de salud: puntuar la relevancia de preguntas de usuarios frente a una base de respuestas verificadas antes de mostrarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 744 millones de parámetros en `safetensors` (probablemente fp32 o bf16), la inferencia en bf16 requiere aproximadamente 1,5-2 GB de VRAM, más el *overhead* de activaciones y del procesador de imágenes; en cuantización de 8 bits o 4 bits (si estuviera disponible, no confirmado) bajaría por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100, H100 o L4 para despliegues por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores; también en GPUs integradas con suficiente memoria compartida para cargas pequeñas.
- Opciones de despliegue: `transformers`, `sentence-transformers`, *endpoints* de Hugging Face; no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|
| `google/embeddinggemma-biomed` | 744 M | no disponible | Si (texto e imagen) | `health-ai-developer-foundations` (gated) | Hugging Face, acceso restringido |
| `google/embeddinggemma-2` (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| `sentence-transformers` biomédicos (p. ej. BioLORD, MedCPT) | no disponible | no disponible | No (solo texto) | variable segun modelo | Hugging Face |

La comparativa se limita a los datos disponibles: el modelo base `google/embeddinggemma-2` y otros embeddings biomédicos de texto no multimodal. No se dispone de cifras de rendimiento comparadas en la información consultada.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia `health-ai-developer-foundations` en Hugging Face antes de la descarga; no es de uso libre inmediato.
- Licencia específica para el ámbito sanitario: las condiciones de `health-ai-developer-foundations` pueden imponer restricciones adicionales al uso comercial o clínico que deben revisarse antes de producción.
- No es un modelo generativo: no produce texto ni respuestas, solo vectores; no debe usarse como sustituto de un LLM en tareas de generación.
- Riesgo de sesgo y alucinación en recuperación: los embeddings pueden devolver documentos semánticamente cercanos pero clínicamente irrelevantes; en contextos sanitarios se requiere validación humana y umbrales de similitud calibrados.
- Longitud de contexto no documentada: se desconoce el máximo de tokens por fragmento, lo que afecta al diseño del *chunking* en pipelines RAG.
- Idiomas: aunque se declara multilingüe, no se especifica la cobertura real ni el rendimiento por idioma.
- Datos de entrenamiento no públicos: no se puede evaluar la composición del corpus biomédico ni posibles sesgos de dominio.
- No se confirma soporte de cuantización ni de motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp), lo que limita el despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/google/embeddinggemma-biomed
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Licencia `health-ai-developer-foundations`: no disponible (referenciada en los metadatos del repositorio)
- Paper, blog o repositorio adicional: no disponible en la información consultada
