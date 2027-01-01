# ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF

## Resumen

Qwen3-VL-Reranker-2B-i1-GGUF es una cuantización GGUF del modelo Qwen3-VL-Reranker-2B de Qwen, publicada por el usuario ggufvault el 29 de diciembre de 2026. Se trata de un modelo multimodal especializado en reranking (reordenación) de resultados de búsqueda, tanto de texto como de imagen, construido sobre la arquitectura Qwen3-VL y derivado de Qwen3-VL-2B-Instruct. Con 2,13 mil millones de parámetros, resuelve el problema de ordenar candidatos recuperados por un sistema de búsqueda para mejorar la precisión en pipelines RAG y búsqueda multimodal.

La relevancia de esta versión concreta radica en que ofrece cuantizaciones de tipo iMatrix (IQ4_NL, IQ4_XS, IQ3_M) generadas con llama.cpp, lo que permite desplegar el modelo en hardware de consumo con requisitos de memoria muy reducidos, manteniendo la fidelidad mediante una calibración estratificada que combina chat, tool calling, código y razonamiento matemático. El modelo base obtiene en MMEB-v2 (Retrieval) un promedio de 75,1, y en ViDoRe (v3) un 60,8, lo que lo sitúa como una alternativa competitiva dentro de los modelos reranker multimodales de tamaño 2B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), multimodal vision-language |
| Parametros totales | 2,13 B (metadatos del Hub: 1.720.579.072 pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL, IQ4_XS, IQ3_M (iMatrix); Q8_0, Q6_K, Q5_K_M, Q4_K_M (disponibles en otro repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj para la parte visual |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-Reranker-2B pertenece a la familia Qwen3-VL y está pensado para tareas de reranking multimodal: recibe un texto de consulta y una lista de candidatos (texto o imagen-texto) y puntúa su relevancia. La arquitectura es un transformer multimodal con módulo de vision integrado (proyecto mmproj en la cuantización). El modelo se deriva de Qwen3-VL-2B-Instruct, por lo que hereda la plantilla de chat ChatML de Qwen y el formato de tool calling con etiquetas tool_call. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

La cuantización publicada por ggufvault ha sido calibrada con la metodología iMatrix v6, que emplea un corpus híbrido denominado bartowski_v6 compuesto por Bartowski calibration_datav5.txt, teknium/OpenHermes-2.5, openai/gsm8k e iamtarun/python_code_instructions_18k_alpaca. El objetivo es preservar los pesos más sensibles en dominios de chat, tool calling, razonamiento matemático y código. La cuantización es de tipo tensor-protected (vlm_mmproj_sota) y el perfil de muestreo por defecto del modelo base es temperatura 0,7, top_p 0,8, top_k 20.

## Capacidades

- Reranking multimodal: puntuación y reordenación de candidatos texto-imagen para búsqueda y recuperación.
- Reranking de texto puro: filtrado y ordenación de fragmentos textuales.
- Comprensión visual: procesamiento de imágenes junto a texto para tareas de retrieval visual.
- Generación de texto con plantilla ChatML y soporte de system prompt.
- Tool calling / function calling mediante etiquetas tool_call en XML.
- Integración con sentence-transformers y pipelines de transformers.
- Capacidad de ejecución local en llama.cpp, Ollama, LM Studio, Jan y Open WebUI.
- Prompt en formato conversacional con roles system, user y assistant.

## Casos de uso

- **Búsqueda multimodal en producción**: ordenar candidatos imagen-texto recuperados por un retriever vectorial antes de presentarlos al usuario, mejorando la precisión de los resultados de búsqueda visual en catálogos de producto.
- **Pipelines RAG de documentos**: reordenar los fragmentos recuperados de un corpus de documentos antes de alimentar el contexto a un LLM generador, reduciendo alucinaciones al priorizar pasajes más relevantes.
- **Búsqueda visual de documentos (ViDoRe)**: clasificar y priorizar páginas de documentos escaneados o capturas de pantalla en aplicaciones de document Q&A empresarial.
- **Atención al cliente con base de conocimiento**: filtrar y reordenar artículos de ayuda y respuestas frecuentes por relevancia a la consulta del usuario, como etapa previa a la generación de respuesta.
- **Recomendación de contenido**: puntuar candidatos de vídeo o imagen según la consulta textual para ordenar resultados en feeds de descubrimiento.
- **Evaluación de relevancia en e-commerce**: comparar descripciones de producto e imágenes con la intención del usuario para mejorar la ordenación de resultados de búsqueda interna.
- **Pre-filtrado de datasets**: ordenar pares imagen-texto por relevancia en tareas de curación y deduplicación de conjuntos de datos multimodales.

## Benchmarks y rendimiento

Los siguientes datos corresponden al modelo base sin cuantizar (Qwen/Qwen3-VL-Reranker-2B), copiados de la model card y aportados como referencia pre-cuantización. No se han publicado resultados de benchmarks específicos de las cuantizaciones GGUF publicadas.

| Modelo | Tamaño | MMEB-v2 (Retrieval) - Avg | MMEB-v2 - Image | MMEB-v2 - Video | MMEB-v2 - VisDoc | MMTEB (Retrieval) | JinaVDR | ViDoRe (v3) |
|---|---|---|---|---|---|---|---|---|
| Qwen3-VL-Embedding-2B | 2B | 73,4 | 74,8 | 53,6 | 79,2 | 68,1 | 71,0 | 52,9 |
| jina-reranker-m0 | 2B | no disponible | 68,2 | no disponible | 85,2 | no disponible | 82,2 | 57,8 |
| Qwen3-VL-Reranker-2B | 2B | 75,1 | 73,8 | 52,1 | 83,4 | 70,0 | 80,9 | 60,8 |
| Qwen3-VL-Reranker-8B | 8B | 79,2 | 80,7 | 55,8 | 86,3 | 74,9 | 83,6 | 66,7 |

## Requisitos de hardware

- VRAM estimada: con cuantización IQ3_M, el modelo ocupa aproximadamente 1,5–2 GB en memoria; con IQ4_XS e IQ4_NL, entre 2 y 3 GB, más la parte mmproj (visual) que añade unos cientos de MB.
- GPU recomendadas: RTX 4090, RTX 3090, A100 y H100 para despliegues de mayor concurrencia; el modelo cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB) o superiores, y en GPUs de 8 GB con cuantizaciones IQ3_M o inferiores.
- Compatibilidad en consumer GPU: sí, en la mayoría de GPUs consumer modernas con 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan, Open WebUI y transformers (los GGUF se pueden convertir o usar con la librería transformers y sentence-transformers).
- Latencia y throughput estimados: no disponible. El tamaño de 2B parámetros sugiere velocidades de decodificación interactivas en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMEB-v2 Avg | ViDoRe (v3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-VL-Reranker-2B (base) | 2B | no disponible | 75,1 | 60,8 | Apache 2.0 | Hugging Face |
| Qwen3-VL-Reranker-2B-i1-GGUF (esta versión) | 2,13B | no disponible | no disponible (cuantizado) | no disponible (cuantizado) | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-2B | 2B | no disponible | 73,4 | 52,9 | no disponible | Hugging Face |
| jina-reranker-m0 | 2B | no disponible | no disponible | 57,8 | no disponible | Hugging Face |
| Qwen3-VL-Reranker-8B | 8B | no disponible | 79,2 | 66,7 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks publicados corresponden al modelo base sin cuantizar; la cuantización iMatrix introduce pérdida de precisión que no se ha cuantificado en la documentación disponible.
- El modelo base es un reranker, no un modelo generativo general; no debe usarse como sustituto de un LLM de chat o agente.
- No se ha publicado información sobre sesgos ni sobre rendimiento en idiomas distintos del inglés; no asumir soporte multilingüe sin verificación.
- Riesgo de alucinación relevante solo si se usa en contextos generativos; en tareas de reranking el riesgo es de puntuación sesgada o incorrecta, no de generación inventada.
- El modelo no tiene contexto declarado; no se ha publicado la longitud máxima de secuencia soportada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar que el modelo base y las dependencias (mmproj, llama.cpp) mantienen compatibilidad de licencia.
- La cuantización IQ3_M es agresiva; para producción con requisitos de precisión alta se recomienda IQ4_NL o IQ4_XS, o las versiones estáticas K-quant del repo complementario.
- Dependencia de la plantilla ChatML y del formato tool_call de Qwen; no es compatible directamente con otras plantillas sin adaptación.
- Los metadatos indican 1.720.579.072 pesos, ligeramente inferior a los 2,13B anunciados; conviene verificar la consistencia antes de dimensionar infraestructura.

## Enlaces

- Hugging Face (esta verdad): https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-i1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Modelo antecedente: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Versión con K-quants estáticas: https://huggingface.co/ggufvault/Qwen3-VL-Reranker-2B-GGUF
- Perfil del autor: https://huggingface.co/ggufvault
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
