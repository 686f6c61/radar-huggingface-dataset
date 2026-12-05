# nakotsuko13/ruri-v3-reranker-310m-rag-sft

## Resumen

Ruri v3 reranker 310m rag sft es un modelo de reranking (reordenación de resultados de recuperación) desarrollado por el usuario nakotsuko13, publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un ajuste fino supervisado (SFT) del modelo base Ruri v3 en su variante de 310 millones de parámetros, orientado específicamente a tareas de generación aumentada por recuperación (RAG). El nombre del repositorio indica que el ajuste se ha realizado sobre el reranker de la familia Ruri v3, un modelo de la estirpe ModernBERT según los tags del repositorio.

El modelo cuenta con 315.203.329 parámetros reales según los pesos en safetensors, lo que lo sitúa en la gama de modelos compactos aptos para despliegue en hardware modesto. Su función principal es tomar un par consulta-documento y emitir una puntuación de relevancia que permita reordenar los candidatos devueltos por un recuperador inicial (retriever), mejorando la precisión del contexto que finalmente se inyecta en un LLM generador dentro de un pipeline RAG.

La relevancia de este modelo radica en su especialización: frente a rerankers genéricos, ha sido ajustado específicamente para el flujo RAG, lo que potencialmente mejora la calidad de las respuestas en sistemas de búsqueda aumentada. Sin embargo, la información pública disponible es muy escasa: la model card no incluye detalles sobre datos de entrenamiento, benchmarks ni idiomas soportados, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (según tags del repositorio) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura corresponde a ModernBERT, según los tags del repositorio de Hugging Face. ModernBERT es una familia de modelos encoder basados en transformer con mejoras de eficiencia respecto a BERT clásico, incluyendo atención con RoPE, alternancia de capas de atención local y global, y soporte para secuencias largas. El modelo tiene 315 millones de parámetros, lo que lo sitúa en la variante de 310M de la familia Ruri v3.

El ajuste se realizó mediante SFT (supervised fine-tuning) sobre el reranker base de Ruri v3, orientado a tareas RAG. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del ajuste. La model card pública no aporta detalles adicionales más allá de la licencia Apache 2.0.

## Capacidades

- Reranking de pares consulta-documento: el modelo puntúa la relevancia de un documento respecto a una consulta, permitiendo reordenar los resultados de un recuperador inicial.
- Integración en pipelines RAG: diseñado específicamente para la fase de reordenación dentro de sistemas de generación aumentada por recuperación.
- Procesamiento de texto en formato encoder: al estar basado en ModernBERT, procesa secuencias de entrada y produce representaciones o puntuaciones, no generación autoregresiva.
- Soporte de tool calling / function calling: no disponible (no es un modelo generativo).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible; la model card no especifica idiomas.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Reordenación en pipelines RAG: tras una primera fase de recuperación por similitud vectorial (por ejemplo, con embeddings), el modelo reordena los N candidatos según relevancia real respecto a la consulta, mejorando la precisión del contexto inyectado al LLM generador.
- Búsqueda documental empresarial: en un sistema de búsqueda sobre documentación interna, el reranker filtra y ordena los fragmentos recuperados para que el usuario reciba primero los más relevantes, reduciendo ruido en los resultados.
- Atención al cliente con base de conocimiento: en un chatbot que consulta artículos de soporte, el modelo reordena los artículos recuperados antes de que el LLM redacte la respuesta, disminuyendo alucinaciones por contexto irrelevante.
- Sistemas de preguntas y respuestas sobre corpus técnicos: para consultas sobre documentación de APIs o manuales, el reranker prioriza los pasajes que contienen la respuesta exacta frente a pasajes tangencialmente relacionados.
- Filtrado de candidatos en motores de búsqueda semántica: integrado como segunda etapa tras un retriever bi-encoder, mejora la calidad del top-k devuelto al usuario final en aplicaciones de búsqueda.
- Evaluación y depuración de pipelines RAG: el modelo puede usarse para medir la calidad de la recuperación (puntuando pares consulta-documento) y detectar fallos en la fase de recuperación antes de llegar al generador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 0,6-0,7 GB solo para pesos (315M parámetros × 2 bytes), más overhead de activaciones y batch; en la práctica, 1-2 GB para lotes pequeños.
- VRAM estimada en cuantización INT8: aproximadamente 0,3-0,4 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16 con lotes moderados; A100/H100 no son necesarias pero aceleran el throughput en producción.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU para volúmenes bajos.
- Opciones de despliegue: al ser un modelo encoder con pesos safetensors, puede servirse con Text Embeddings Inference (TEI) de Hugging Face, con vLLM (soporte de modelos de embedding/reranking limitado según versión), con ONNX Runtime o mediante PyTorch nativo. llama.cpp/Ollama no son la vía habitual para rerankers encoder, aunque podrían convertirse a GGUF.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nakotsuko13/ruri-v3-reranker-310m-rag-sft | 315M | no disponible | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568M | 8192 tokens | Apache 2.0 | Hugging Face |
| jinaai/jina-reranker-v2-base-multilingual | ~278M | 1024 tokens | CC BY-NC 4.0 | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22M | 512 tokens | Apache 2.0 | Hugging Face |

La comparativa se basa en características públicas de modelos de reranking de propósito general; no se dispone de datos de rendimiento del modelo evaluado para comparar numéricamente. El modelo de nakotsuko13 se distingue por su especialización en RAG y su licencia permisiva, pero carece de documentación pública sobre contexto máximo e idiomas, a diferencia de bge-reranker-v2-m3 y jina-reranker-v2.

## Limitaciones y advertencias

- Información pública muy limitada: la model card no documenta datos de entrenamiento, benchmarks, idiomas ni longitud de contexto, lo que dificulta evaluar su idoneidad antes de desplegarlo.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de ajuste, no puede evaluarse el sesgo introducido.
- Riesgo de alucinación: al ser un modelo de reranking (encoder), no genera texto, por lo que el riesgo de alucinación se traslada al LLM generador del pipeline, no al reranker.
- Limitaciones de contexto o idioma: no documentadas; se desconoce si el ajuste SFT se realizó en japonés (la familia Ruri es de origen japonés) o en otros idiomas, lo que es crítico para su uso en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene verificar que el modelo base Ruri v3 tenga la misma licencia compatible.
- Caveat para producción: con solo 150 descargas y sin likes, el modelo tiene validación comunitaria mínima; se recomienda evaluarlo en el dominio objetivo antes de sustituir un reranker establecido.
- Al ser un ajuste SFT específico para RAG, puede degradarse en tareas de reranking fuera de ese dominio (por ejemplo, búsqueda web general).

## Enlaces

- Hugging Face: https://huggingface.co/nakotsuko13/ruri-v3-reranker-310m-rag-sft
- Repositorio del modelo base Ruri v3: no disponible en la información proporcionada
- Paper o blog del ajuste: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
