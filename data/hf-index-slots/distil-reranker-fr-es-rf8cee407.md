# hf-index-slots/distil-reranker-fr-es-rf8cee407

## Resumen

`hf-index-slots/distil-reranker-fr-es-rf8cee407` es un cross-encoder pequeño destilado de `BAAI/bge-reranker-v2-m3`, especializado en reordenar candidatos de búsqueda en centros de ayuda para francés y español, incluyendo pares translingües fr-es. Lo publica la cuenta `hf-index-slots`, un índice derivado del Hub, y se registra con la librería `sentence-transformers` y el pipeline `text-ranking`.

Su interés práctico no está en generar texto, sino en afinar una primera fase de recuperación: se carga con `sentence_transformers.CrossEncoder("hf-index-slots/distil-reranker-fr-es-rf8cee407")` sin `trust_remote_code`, usa la arquitectura estándar `XLMRobertaForSequenceClassification` con pesos safetensors y ocupa aproximadamente 0,1 GB en el repositorio. El modelo tiene alrededor de 14,6 millones de parámetros, con cinco capas transformer y un tamaño oculto de 384, lo que lo hace muy adecuado para despliegues con latencia estricta o poca memoria.

El contexto disponible no incluye la longitud máxima de secuencia, los datos de entrenamiento ni resultados de evaluación, de modo que cualquier decisión de producción debe basarse en una prueba local con el corpus real de consultas y artículos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en `XLMRobertaForSequenceClassification` |
| Parametros totales | ~14.595.073 |
| Parametros activos | No aplica; no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; se publican pesos safetensors en precisión estándar |
| Idiomas soportados | Francés (`fr`) y español (`es`), incluyendo pares translingües según la model card |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` |
| Pipeline | `text-ranking` |
| Libreria | `sentence-transformers` |
| Tarea | Reranking de candidatos de búsqueda en ayuda al cliente |
| Tamano del repositorio | ~0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder con backbone XLM-Roberta. En lugar de producir embeddings separados para consulta y documento, recibe la pareja conjunta y devuelve una puntuación de relevancia. La configuración descrita en la model card indica cinco capas transformer y una dimensión oculta de 384, con un vocabulario francés/español compacto. Los pesos se almacenan en safetensors y se integran directamente en la API `CrossEncoder` de `sentence-transformers`.

Según la model card, el modelo se obtuvo por destilación de `BAAI/bge-reranker-v2-m3` para reordenar candidatos de búsqueda en centros de ayuda en francés y español, incluidos pares translingües. El formato de entrada documentado es consulta más artículo, compuesto por título, salto de línea y cuerpo; los candidatos deben ordenarse por puntuación predicha descendente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset, el proceso de destilación empleado ni el uso de técnicas de alineación como RLHF o DPO. Tampoco se documenta un tokenizador concreto más allá de la referencia al vocabulario compacto.

## Capacidades

- Reranking de documentos o artículos de ayuda relevantes para una consulta.
- Puntuación de pares consulta-artículo dentro de un pipeline de búsqueda en dos fases.
- Soporte de pairs translingües entre francés y español, según la model card.
- Integración con `sentence_transformers.CrossEncoder`, sin necesidad de `trust_remote_code`.
- Compatibilidad con `text-embeddings-inference` y endpoints, según las etiquetas del Hub.
- No es un modelo generativo: no produce respuestas ni texto libre.
- No se documenta tool calling, function calling, uso de agentes ni modo de razonamiento.
- No se documentan capacidades de visión, audio ni matemáticas.

## Casos de uso

- Reranking de búsqueda interna en un centro de ayuda: se recuperan los 50 o 100 artículos candidatos con BM25 o un retriever bi-encoder y el cross-encoder puntúa cada par consulta-artículo para colocar arriba el documento más útil.
- Atención al cliente en español y francés: un mismo equipo puede reutilizar el rótulo de relevancia para consultas escritas en una lengua y artículos disponibles en otra, reduciendo la necesidad de traducir el contenido antes de buscar.
- Asistencia a agentes humanos: el sistema propone artículos ordenados por relevancia para que el agente consulte rápidamente la información interna durante una conversación.
- Enrutado de tickets: la puntuación de los candidatos puede ayudar a asignar un ticket al equipo o flujo de trabajo correspondiente según el artículo más relevante.
- Búsqueda en base de conocimiento de producto: se usa como segunda etapa tras una recuperación vectorial o legal para mejorar la precisión de los resultados en un corpus documental mediano.
- Evaluación de calidad de búsqueda: permite comparar rankings de recuperación y ordenar pares consulta-documento en pruebas A/B sin desplegar un modelo grande.
- Descubrimiento de contenidos FAQ: se puntúan articulaciones o preguntas frecuentes para mostrar recomendaciones contextuales junto a un formulario o chatbot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de MMLU, HumanEval, GSM8K, MTEB, BEIR ni de tareas de reranking en la model card ni en los metadatos del Hub.

## Requisitos de hardware

- Con ~14,6 millones de parámetros, el peso en memoria es reducido; en precisión de 16 bits se espera aproximadamente 30 MB de pesos, antes de contar activaciones y overhead del runtime.
- Cabe en GPU de consumo muy básicas y también en CPU, aunque el funcionamiento en CPU depende del número de pares a puntuar y de la longitud de las secuencias.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, tarjetas como RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 pueden ejecutarlo, aunque las tarjetas profesionales no son necesarias para ese volumen.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference` y cualquier runtime que cargue safetensors con el formato de clasificación de secuencias de XLM-Roberta. No se documenta compatibilidad con GGUF, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles. La puntuación debe medirse con el hardware, la longitud de entrada y el tamaño del batch reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hf-index-slots/distil-reranker-fr-es-rf8cee407` | ~14,6 M | No disponible | fr, es | Apache 2.0 | Hugging Face, `sentence-transformers` |
| `BAAI/bge-reranker-v2-m3` | No disponible en la información proporcionada | No disponible | Multilingüe según el modelo de origen | No disponible en esta ficha | Hugging Face; origen declarado de la destilación |
| Otros cross-encoders multilingües | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia principal frente al modelo del que se destila es el tamaño: este cross-encoder compacto está pensado para puntuar pares con menos coste de memoria y cómputo, a cambio de una capacidad de representación menor. No hay datos públicos en la información disponible para comparar calidad de ranking.

## Limitaciones y advertencias

- No se documenta el contexto máximo de entrada; las consultas y artículos largos deben truncarse o dividirse antes de puntuarse.
- El modelo está orientado a francés y español; no hay evidencia en la información disponible de un buen rendimiento en otros idiomas.
- Es un cross-encoder de ranking, no un generador de respuestas; no debe usarse para producir texto ni para responder directamente al usuario.
- No hay benchmarks publicados, por lo que no se puede asumir su calidad frente a otros rerankers sin una evaluación local.
- La licencia Apache 2.0 permite uso comercial y modificación, pero conviene mantener el aviso de licencia y revisar las obligaciones del modelo de origen si se redistribuye.
- Los sesgos y el riesgo de alucinación no están evaluados en la información disponible. Al ser una puntuación de relevancia, su principal riesgo es ordenar mal candidatos o favorecer artículos superficialmente similares.
- El modelo se publica con cero descargas y cero likes en el momento de la consulta; no hay señales de uso en producción ni soporte comunitario documentado.
- No hay información sobre calibración de puntuaciones, umbrales recomendados ni estabilidad ante cambios de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/distil-reranker-fr-es-rf8cee407
- Modelo de origen citado en la model card: `BAAI/bge-reranker-v2-m3`
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
