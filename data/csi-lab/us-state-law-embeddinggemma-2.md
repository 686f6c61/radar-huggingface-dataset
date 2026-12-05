# CSI-lab/US-State-Law-EmbeddingGemma-2

## Resumen

US-State-Law-EmbeddingGemma-2 es un modelo de embeddings especializado en recuperación de información jurídica del estado de Washington (Revised Code of Washington, RCW). Lo desarrolla el Complex Social Interactions Lab (CSI-lab) mediante un ajuste fino con LoRA sobre el modelo multimodal EmbeddingGemma 2 de Google DeepMind, posteriormente fusionado en un checkpoint completo de 16 bits. Su propósito es cerrar la brecha semántica entre consultas en lenguaje natural (por ejemplo, "que importe convierte un hurto en delito grave de primer grado") y el lenguaje estatutario formal, mapeando ambos a un espacio vectorial común de 768 dimensiones.

El modelo hereda la arquitectura de EmbeddingGemma 2: 744.371.512 parámetros totales que combinan un codificador de texto de aproximadamente 270 millones con encoders modulares de visión (unos 170 millones) y audio (unos 300 millones). Está pensado para ejecutarse en hardware de consumo, como portátiles y dispositivos móviles, con baja latencia, lo que lo hace adecuado para búsqueda semántica en dispositivo, RAG y clasificación o clustering de documentos legales.

Es relevante ahora porque la recuperación jurídica exige precisión terminológica que los modelos de embeddings genéricos no alcanzan, y porque ofrece una alternativa ligera y de licencia Apache 2.0 frente a soluciones propietarias de mayor coste computacional. El ajuste fino se realizó sobre el dataset CSI-lab/RCW_2025_Positive_Query_Pairs con la pérdida MultipleNegativesRankingLoss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (transformer multimodal con encoders de texto, visión y audio) |
| Parametros totales | 744.371.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 16 bits (modelo base); GGUF q4_k_m en variante separada |
| Idiomas soportados | ingles (dominio juridico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en la variante cuantizada |
| Dimension del embedding | 768 |
| Funcion de similitud | similitud coseno |
| Modelo base | google/embeddinggemma-2 |
| Metodo de ajuste | LoRA fusionado en precision completa de 16 bits |
| Libreria | transformers |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

El modelo parte de EmbeddingGemma 2, un modelo de embeddings multimodal que proyecta texto (incluido código), imágenes, vídeo y audio, y combinaciones de ellos, en un único espacio vectorial de 768 dimensiones. La variante ajustada conserva esa arquitectura y ese espacio de representación, pero especializa las representaciones para el corpus legal de Washington. El ajuste se realizó con Low-Rank Adaptation (LoRA), un método de ajuste eficiente en parámetros que reduce el coste de entrenamiento, y los adaptadores se fusionaron después en un checkpoint completo de 16 bits para simplificar el despliegue.

El entrenamiento utilizó el dataset CSI-lab/RCW_2025_Positive_Query_Pairs, compuesto por pares positivos de consulta y documento, con la función de pérdida MultipleNegativesRankingLoss, habitual en el entrenamiento de modelos de similitud de frases. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas adicionales de RLHF o DPO. Tampoco se especifica la innovación técnica concreta más allá de la herencia arquitectónica de EmbeddingGemma 2 y del ajuste LoRA.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información en el dominio jurídico de Washington.
- Mapeo de consultas en lenguaje natural, escenarios legales y borradores de documentos a los estatutos RCW correspondientes.
- Recuperación aumentada por generación (RAG) en asistentes legales.
- Clasificación y clustering de documentos legales por similitud semántica.
- Capacidad multimodal heredada de EmbeddingGemma 2: representación conjunta de texto, imágenes, vídeo y audio en el mismo espacio vectorial de 768 dimensiones.
- Soporte de similitud coseno para comparación de embeddings.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso, al ser un modelo de extracción de características y no generativo.

## Casos de uso

- Búsqueda semántica de estatutos: un usuario plantea una consulta en lenguaje natural y el modelo recupera los artículos del RCW relevantes gracias a su ajuste específico sobre pares consulta-estatuto.
- Asistentes legales con RAG: el modelo actúa como recuperador en un pipeline que alimenta a un LLM generativo con los fragmentos legales pertinentes, reduciendo alucinaciones al fundamentar las respuestas en texto estatutario.
- Análisis de preempción legal: la model card menciona esta tarea, de modo que el modelo puede emplearse para comparar y relacionar disposiciones normativas entre distintos niveles administrativos.
- Clasificación de documentos jurídicos: despachos y organismos pueden agrupar borradores, demandas o memorandos por similitud temática usando los embeddings de 768 dimensiones.
- Despliegue en dispositivo: al caber en hardware de consumo, permite búsqueda legal offline en portátiles o aplicaciones móviles sin depender de la nube.
- Detección de duplicados y clustering normativo: utilidades para identificar estatutos redundantes o agrupar secciones del RCW por contenido semántico.
- Filtrado previo en pipelines de compliance: recuperación rápida de normativa aplicable antes de un análisis más profundo con modelos generativos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el dataset CSI-lab/RCW_2025_Positive_Query_Pairs (validación RCW). No están verificados de forma independiente.

| Metrica | Valor |
|---|---|
| Accuracy@1 | 0,3994 |
| Accuracy@3 | 0,2595 |
| Accuracy@5 | 0,7156 |
| Accuracy@10 | 0,8789 |
| Precision@10 | 0,0879 |
| Recall@10 | 0,8789 |
| NDCG@10 | 0,6464 |
| MRR@10 | 0,5709 |
| MAP@100 | 0,5757 |

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos alternativos en tareas estándar como MMLU o HumanEval, que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 1,5 GB para los pesos, más memoria para activaciones y el tokenizador; en la práctica, entre 2 y 3 GB según el tamaño de lote.
- La variante GGUF q4_k_m reduce el requisito a alrededor de 0,5 GB, apta para CPU y entornos con poca VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también tarjetas de datacenter como A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo y en portátiles; el diseño apunta explícitamente a dispositivos móviles y portátiles.
- Opciones de despliegue: transformers, sentence-transformers, llama.cpp u Ollama para la variante GGUF, y servidores de embeddings compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la model card indica baja latencia en hardware de consumo sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| US-State-Law-EmbeddingGemma-2 | 744 M | 768 | no disponible | Apache 2.0 | Hugging Face |
| EmbeddingGemma 2 (base) | 740 M | 768 | no disponible | Apache 2.0 | Hugging Face |
| CSI-lab/Washington-state-law-embedding-model-Large | no disponible | 1024 | no disponible | no disponible | Hugging Face |
| CSI-lab/Washington-state-law-embedding-model-Base | no disponible | 768 | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Especialización geográfica y lingüística: solo cubre el derecho del estado de Washington y está entrenado únicamente en inglés; no es adecuado para otras jurisdicciones ni para consultas en castellano.
- Sesgos potenciales derivados del corpus RCW y del dataset de pares consulta-documento, que pueden infrarrepresentar ciertos tipos de consulta.
- Riesgo de recuperación incompleta: aunque Recall@10 es alto (0,8789), Accuracy@1 es moderada (0,3994), por lo que el primer resultado no siempre es el correcto.
- No es un modelo generativo: no produce respuestas ni razonamiento; debe combinarse con un LLM para tareas de respuesta.
- La licencia Apache 2.0 permite uso comercial, pero la model card enlaza simultáneamente a la licencia de Gemma 4 de Google, lo que conviene verificar antes de un despliegue en producción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se documentan la longitud de contexto ni el comportamiento en textos legales muy largos.
- Alucinación: como modelo de embeddings no genera texto, pero puede devolver documentos poco relevantes si la consulta queda fuera de su dominio de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CSI-lab/US-State-Law-EmbeddingGemma-2
- Variante GGUF: https://huggingface.co/CSI-lab/US-state-law-EmbeddingGemma-2-GGUF
- Variante Large: https://huggingface.co/CSI-lab/Washington-state-law-embedding-model-Large
- Variante Base: https://huggingface.co/CSI-lab/Washington-state-law-embedding-model-Base
- GitHub del laboratorio: https://github.com/ComplexSocialInteractionsLab
- Blog de lanzamiento: https://complexsocialinteractionslab.github.io/Initiatives/US_State_Law_EmbeddingGemma_2.html
- Documentación de EmbeddingGemma: https://ai.google.dev/gemma/docs/embeddinggemma
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset: https://huggingface.co/datasets/CSI-lab/RCW_2025_Positive_Query_Pairs
- Paper MultipleNegativesRankingLoss: https://arxiv.org/abs/1908.10084
- Paper LoRA: https://arxiv.org/abs/2106.09685
- Paper referenciado (arXiv 2509.20354): https://arxiv.org/abs/2509.20354
