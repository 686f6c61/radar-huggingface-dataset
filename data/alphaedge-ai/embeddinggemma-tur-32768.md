# alphaedge-ai/embeddinggemma-tur-32768

## Resumen

embeddinggemma-tur-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, especializado en turco mediante reducción de vocabulario (trimming). Lo publica el usuario alphaedge-ai en Hugging Face y reduce el vocabulario original de 262.144 tokens a 32.768, lo que recorta el tamaño del modelo un 57,27% (de 307,5 M a 131,4 M de parámetros). El resultado es un encoder de frases ligero, orientado a similitud semántica y recuperación de información en turco.

La relevancia de este modelo radica en que permite desplegar búsqueda semántica y RAG en turco con un coste computacional y de almacenamiento muy inferior al del modelo base, manteniendo la arquitectura Gemma 3 text y la interfaz de sentence-transformers. Es una opción práctica para equipos que necesitan embeddings multilingües pero solo operan en turco y quieren minimizar el footprint en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (gemma3_text), derivado de EmbeddingGemma |
| Parámetros totales | 126.702.336 (metadatos del Hub); 131.420.928 según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con cuantización posterior) |
| Idiomas soportados | turco (tr) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un encoder de texto basado en la arquitectura gemma3_text diseñado para generar representaciones vectoriales de frases. Sobre esa base se aplica la técnica de trimming: se reduce el vocabulario de 262.144 a 32.768 tokens, lo que elimina la matriz de embedding de gran tamaño y reduce el número de parámetros en un 57,27%. El proceso de selección de tokens se realizó con 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientado al idioma turco.

No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset de preentrenamiento original ni si hubo etapas de ajuste con RLHF o DPO. La model card no detalla innovaciones adicionales como decodificación especulativa o atención lineal; el cambio principal respecto al modelo base es exclusivamente la reducción de vocabulario.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica.
- Recuperación de información y ranking de documentos mediante similitud coseno.
- Soporte de codificación separada de consultas y documentos (encode_query / encode_document).
- Integración con la librería sentence-transformers.
- Compatible con text-embeddings-inference y endpoints compatibles.
- Especialización en turco; no se documentan capacidades multilingües más allá del idioma declarado.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales.

## Casos de uso

- Búsqueda semántica en turco: indexar documentos turcos y recuperar los más relevantes para una consulta mediante similitud coseno, aprovechando el modelo reducido para bajar costes de almacenamiento de vectores.
- RAG sobre corpus turcos: generar embeddings de chunks y consultas para alimentar un sistema de recuperación aumentada en pipelines de preguntas y respuestas.
- Clasificación y clustering de textos turcos: agrupar noticias, reseñas o tickets por similitud semántica sin necesidad de etiquetas.
- Deduplicación de contenidos: detectar documentos o fragmentos casi idénticos en grandes colecciones turcas comparando embeddings.
- Motor de recomendación basado en contenido: representar ítems y perfiles de usuario como vectores para sugerir contenidos similares.
- Filtrado de spam o moderación: calcular la similitud de mensajes entrantes con patrones conocidos de abuso en turco.
- Evaluación de calidad de traducción: comparar embeddings de frases originales y traducidas para medir proximidad semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (131,4 M de parámetros); aproximadamente 0,5 GB en fp16 y menos de 0,3 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU.
- Cabe en GPU consumer sin problemas; el tamaño del repo es de 0,5 GB.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles; no se documenta soporte explícito de llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-tur-32768 | 126,7 M | no disponible | turco | Gemma Terms of Use | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingüe | Gemma Terms of Use | Hugging Face |
| Otros modelos de embeddings en turco | no disponible | no disponible | turco | no disponible | no disponible |

El modelo trimmed reduce un 57,27% los parámetros respecto a google/embeddinggemma-300m, a costa de perder cobertura de vocabulario fuera del turco. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El vocabulario reducido a 32.768 tokens puede degradar la calidad en textos con caracteres, símbolos o idiomas distintos del turco.
- No se han publicado benchmarks que validen la pérdida de rendimiento frente al modelo base.
- Riesgo de alucinación no aplica directamente al ser un modelo de embeddings, pero sí puede producir representaciones poco fiables en dominios alejados de los datos de minería.
- La licencia Gemma Terms of Use impone restricciones de uso comercial que deben revisarse antes de desplegar en producción.
- El modelo no está afiliado ni respaldado por Google.
- La longitud de contexto no está documentada; conviene verificar el límite real antes de indexar documentos largos.
- El número de descargas (25) y likes (1) es bajo, por lo que la validación comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-tur-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
