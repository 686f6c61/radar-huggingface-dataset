# ash-myth/e5-small-6l-ml-lecture-student

## Resumen

`e5-small-6l-ml-lecture-student` es un modelo de embeddings de frases (sentence transformer) derivado de `multilingual-e5-small` mediante poda de capas y destilación. El autor, `ash-myth`, parte del modelo afinado `ash-myth/multilingual-e5-small-ml-lecture-rag` y elimina la mitad de las capas del encoder (conserva las capas 0, 2, 4, 6, 8 y 10 de las 12 originales), obteniendo un estudiante de 6 capas y 107.006.976 parámetros de pesos.

El modelo está especializado en recuperación aumentada por generación (RAG) sobre transcripciones y apuntes de clases de machine learning en inglés, hindi e hinglish. La destilación se realizó con una combinación de pérdida coseno y pérdida MSE (0,7 / 0,3) sobre 4.800 textos de dominio (consultas de entrenamiento y pasajes de clase sin etiquetar, sin fuga de datos de test) en una GPU Kaggle T4 en aproximadamente 36 segundos.

Su relevancia radica en la eficiencia: mantiene el 90,6 % del Hit@3 multi-etiqueta del profesor de 12 capas con una codificación 1,91 veces más rápida (6,8 s frente a 13,0 s para el corpus en T4), y supera al `multilingual-e5-small` base en 5,2 puntos de Hit@3 multi-etiqueta. Está pensado para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, 6 capas; poda de capas [0, 2, 4, 6, 8, 10] del modelo base de 12 capas) |
| Parametros totales | 107.006.976 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi (incluye hinglish segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 6 capas obtenido por poda estructurada de capas del profesor `ash-myth/multilingual-e5-small-ml-lecture-rag` (12 capas, 117,7 M de parametros), conservando las capas `[0, 2, 4, 6, 8, 10]`. Se destiló manteniendo exactamente el tokenizador y el espacio de embeddings del profesor, lo que segun la model card corrige un colapso previo de destilación con MSE entre espacios distintos (que redujo el H@3 en inglés al 14,3 %).

La función de pérdida de destilación es `0.7 * cosine_loss + 0.3 * MSE_loss`, aplicada sobre 4.800 textos de dominio (consultas de entrenamiento y pasajes de clase sin etiquetar, sin fuga de test). El entrenamiento se ejecutó en una Kaggle T4 en aproximadamente 36 segundos. El uso previsto requiere prefijar las consultas con `"query: "` y los pasajes con `"passage: "`, convención heredada de la familia E5.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de pasajes.
- Recuperación multilingüe en inglés, hindi e hinglish, orientada a contenido de clases de machine learning.
- Soporte de RAG: codificación de consultas y corpus con prefijos diferenciados (`query:` / `passage:`).
- Eficiencia en CPU: etiquetado como `cpu-friendly` y con codificación 1,91 veces más rápida que el modelo de 12 capas.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica sobre apuntes y transcripciones de clases de machine learning: el modelo indexa pasajes con el prefijo `passage:` y recupera los fragmentos más relevantes ante consultas con `query:`, con buen rendimiento específico en consultas en hinglish (70,2 % de Hit@3 multi-etiqueta).
- Asistente de estudio bilingüe inglés-hindi: permite que un estudiante formule preguntas en hindi o hinglish y recupere material de clase en inglés, gracias al entrenamiento multilingüe y a la evaluación separada por idioma.
- Pipeline RAG en infraestructura sin GPU: al ser `cpu-friendly` y codificar el corpus en 6,8 s en T4 (y con coste reducido en CPU), es adecuado para prototipos y servicios de bajo presupuesto.
- Indexación de corpus docentes a gran escala: la reducción de 12 a 6 capas con solo un 9,4 % menos de parámetros y casi el doble de velocidad de codificación reduce el coste de reindexar materiales con frecuencia.
- Sistemas de preguntas y respuestas sobre documentación técnica en entornos educativos: combinado con un modelo generador, actúa como recuperador de contexto para responder preguntas sobre conceptos de ML.
- Clasificación y agrupamiento semántico de preguntas de estudiantes: los embeddings permiten agrupar consultas similares en inglés, hindi e hinglish para detectar temas frecuentes o duplicados en foros de curso.
- Evaluación comparativa de técnicas de compresión: sirve como referencia reproducible de destilación con poda de capas para experimentos de eficiencia en sentence transformers.

## Benchmarks y rendimiento

Evaluación v2.1 sobre `n=603` consultas retenidas en inglés, hinglish e hindi (datos de la model card):

| Modelo | Capas | Parametros | Codificacion corpus (T4) | Strict H@3 | Multi-label H@3 / MRR | EN ML H@3 | Hinglish ML H@3 | Hindi ML H@3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base `multilingual-e5-small` | 12 | 117,7 M | ~13 s | 37,5 % | 58,7 % / 0,502 | 77,1 % | 56,7 % | 42,3 % |
| Este modelo (`e5-small-6l-student`) | 6 | 107,0 M | 6,8 s (1,91x mas rapido) | 45,3 % | 63,9 % / 0,533 | 75,1 % | 70,2 % | 46,3 % |
| Profesor (`ft-e5-small-ours`) | 12 | 117,7 M | 13,0 s | 50,6 % | 70,5 % / 0,626 | 77,6 % | 72,1 % | 61,7 % |

Segun la model card, el estudiante retiene el 90,6 % del Hit@3 multi-etiqueta del profesor (96,8 % en inglés y 97,2 % en hinglish) y supera al `multilingual-e5-small` base en 5,2 puntos de Hit@3 multi-etiqueta (+13,5 en hinglish, +4,0 en hindi).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 107 M de parámetros en fp32 ocupa aproximadamente 0,43 GB de pesos, y en fp16 aproximadamente 0,21 GB, más el overhead de activaciones y batch.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una Kaggle T4 y la model card lo etiqueta como `cpu-friendly`, por lo que no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) con margen amplio, y también en CPU.
- Opciones de despliegue: librería `sentence-transformers` (formato nativo del modelo); no se indican otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: codificación del corpus de evaluación en 6,8 s en T4, frente a 13,0 s del profesor de 12 capas (1,91 veces más rápido). No se publican cifras de latencia por consulta ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Capas | Parametros | Multi-label H@3 | MRR | Codificacion corpus (T4) | Licencia |
|---|---:|---:|---:|---:|---:|---|
| `e5-small-6l-ml-lecture-student` (este modelo) | 6 | 107,0 M | 63,9 % | 0,533 | 6,8 s | no disponible |
| `multilingual-e5-small` base | 12 | 117,7 M | 58,7 % | 0,502 | ~13 s | no disponible |
| `ft-e5-small-ours` (profesor) | 12 | 117,7 M | 70,5 % | 0,626 | 13,0 s | no disponible |

El estudiante mejora al base en todos los agregados multi-etiqueta y en hinglish e hindi, aunque queda ligeramente por debajo del base en inglés (75,1 % frente a 77,1 %). Frente al profesor pierde 6,6 puntos de Hit@3 multi-etiqueta, con la mayor brecha en hindi (46,3 % frente a 61,7 %).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la recuperación puede devolver pasajes irrelevantes; el Strict H@3 es del 45,3 %, lo que implica que en más de la mitad de las consultas el primer resultado relevante no está entre los tres primeros con criterio estricto.
- Limitaciones de idioma: el rendimiento en hindi es notablemente inferior al de inglés y hinglish (46,3 % frente a 75,1 % y 70,2 % de Hit@3 multi-etiqueta), y el modelo está especializado en contenido de clases de machine learning, por lo que su rendimiento fuera de ese dominio no está documentado.
- Restricciones de licencia: la licencia no está disponible en los metadatos, por lo que no se puede confirmar el uso comercial sin consultar al autor.
- Caveats para producción: el modelo exige los prefijos `query: ` y `passage: ` para funcionar según lo previsto; la longitud máxima de contexto no está documentada; el modelo tiene 0 descargas y 0 likes en el Hub, sin señales de validación externa; el autor no publica pipeline ni datos de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ash-myth/e5-small-6l-ml-lecture-student
- Modelo base (profesor afinado): https://huggingface.co/ash-myth/multilingual-e5-small-ml-lecture-rag
- Dataset de evaluación: https://huggingface.co/datasets/ash-myth/multilingual-ml-lecture-rag-bench
