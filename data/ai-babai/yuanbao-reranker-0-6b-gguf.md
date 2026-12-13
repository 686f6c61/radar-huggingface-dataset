# ai-babai/Yuanbao-Reranker-0.6B-GGUF

## Resumen

Yuanbao-Reranker-0.6B-GGUF es la cuantización en formato GGUF del modelo de reranking Yuanbao-Reranker-0.6B, desarrollado originalmente por Yuanbao-Search (Tencent) y portado a llama.cpp por el usuario ai-babai. Se trata de un modelo de cross-encoder para reranking de documentos en pipelines de recuperación de información (RAG), construido mediante fine-tuning de Qwen3-0.6B sobre datos multilingües de búsqueda. Su función es reordenar los documentos devueltos por un retriever inicial según su relevancia respecto a una consulta, mejorando la precisión del contexto que finalmente recibe un LLM generador.

El modelo cuenta con 595.778.560 parámetros (aproximadamente 0,6 mil millones) y está orientado a despliegue local: las cuantizaciones Q8_0 (0,64 GB) y Q4_K_M (0,40 GB) caben en memoria unificada de Apple Silicon o en GPU de consumo, y se sirven mediante `llama-server` con el flag `--reranking`. Soporta ruso, inglés, chino y otros idiomas, con especial énfasis en el rendimiento en ruso según los benchmarks publicados.

Su relevancia actual radica en que ofrece reranking de calidad competitiva (nDCG@10 de 0,848 en el piloto RuBQ) en un paquete de menos de 1 GB, sin necesidad de GPU dedicada, integrándose con herramientas como QMD, Open WebUI y node-llama-cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en Qwen3-0.6B (transformer denso) |
| Parametros totales | 595.778.560 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q4_K_M, F16 (en este repo); edicion ONNX con proyecciones ternarias y Q4 |
| Idiomas soportados | ru, en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de Qwen3-0.6B, fine-tuneado por Tencent para tareas de búsqueda multilingüe y RAG. A diferencia de los bi-encoders, procesa conjuntamente consulta y documento para producir una puntuación de relevancia, lo que permite capturar interacciones semánticas más finas a costa de mayor coste computacional por par. La arquitectura subyacente es un transformer denso de aproximadamente 0,6 mil millones de parámetros.

Los detalles concretos sobre el número de tokens de entrenamiento, la composición del dataset y si se empleó RLHF o DPO no están disponibles en la información proporcionada. El paper de Tencent (arXiv:2611.10405) es la referencia técnica del modelo base. La versión GGUF ha sido generada mediante conversión y cuantización con llama.cpp, y el autor documenta un build de llama.cpp probado para la conversión.

## Capacidades

- Reranking de documentos: asigna una puntuación de relevancia a cada par consulta-documento y devuelve los índices ordenados de mayor a menor puntuación.
- Multilingüe: cubre ruso, inglés, chino y otros idiomas, con validación específica en ruso sobre RuBQ.
- Integración con pipelines RAG: diseñado para reordenar los resultados de un retriever inicial antes de pasarlos a un LLM generador.
- Servicio vía API compatible con `/v1/rerank`: se sirve con `llama-server --reranking` y acepta peticiones JSON con `query`, `documents` y `top_n`.
- Compatibilidad con herramientas: probado en QMD 2.9.0 y Open WebUI 0.13.4; también soportado por node-llama-cpp.
- Ejecución local en Apple Silicon (Metal) y CPU.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible (el modelo está especializado exclusivamente en ranking).
- Generación de texto: no disponible (no es un modelo generativo).

## Casos de uso

- Reranking en pipelines RAG: tras la recuperación inicial por similitud vectorial o BM25, el modelo reordena los candidatos y coloca los pasajes más relevantes en las primeras posiciones, mejorando la calidad del contexto que recibe el LLM generador. Adecuado por su bajo coste (0,64 GB en Q8_0) y su integración directa con `llama-server`.
- Atención al cliente con base de conocimiento: en un sistema de soporte que recupera artículos de ayuda, el reranker distingue entre pasajes temáticamente cercanos (por ejemplo, "cómo cancelar la suscripción" frente a "cómo cambiar la contraseña"), como demuestra el ejemplo de la model card con puntuaciones de 0,943 frente a 0,0005.
- Búsqueda multilingüe en ruso, inglés y chino: útil en organizaciones con documentación en varios idiomas donde se necesita ordenar resultados por relevancia real respecto a la consulta del usuario.
- Despliegue en estaciones de trabajo sin GPU: gracias a las cuantizaciones Q4_K_M y Q8_0, puede ejecutarse en CPU o en Apple Silicon, lo que permite montar un servicio de reranking local sin infraestructura de GPU dedicada.
- Integración en Open WebUI: añadir una capa de reranking a las búsquedas documentales de una instancia de Open WebUI, aprovechando la guía específica publicada por el autor.
- Filtrado de candidatos en sistemas de preguntas y respuestas sobre corpus técnicos: reducir el número de documentos que se envían al modelo generativo, ahorrando tokens de contexto y mejorando la precisión de las respuestas.
- Evaluación y prototipado de sistemas de recuperación: usar el modelo como componente de referencia para medir la ganancia de un reranker frente a un retriever puro en un corpus propio.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el piloto RuBQ Horizon (150 consultas, 3.656 pares, split test, revisión f2eac2f1f82445938af650c2a285a34dd77a16eb). Los valores no están verificados de forma independiente (`verified: false`).

| Cuantizacion | nDCG@10 | MRR@10 |
|---|---|---|
| Q8_0 | 0,8480 | 0,8408 |
| Q4_K_M | 0,8488 | 0,8391 |
| F16 | 0,8476 | 0,8408 |

Según la model card, en las 150 preguntas rusas de RuBQ el modelo Q8_0 colocó un pasaje relevante en primera posición en 113 casos, frente a 102 de Qwen3-Reranker-0.6B Q8_0, con nDCG@10 de 0,848 frente a 0,812. La cuantización Q4_K_M cambió el pasaje principal en 10 de las 150 preguntas respecto a Q8_0.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,64 GB para Q8_0, 0,40 GB para Q4_K_M y 1,20 GB para F16, más el overhead del runtime.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en Apple Silicon vía Metal. En GPU dedicada, cualquier tarjeta con al menos 2 GB de memoria libre es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060 y superiores, por ejemplo) y en memoria unificada de Apple Silicon.
- Opciones de despliegue: llama.cpp (`llama-server --reranking`), QMD, Open WebUI, node-llama-cpp. Existe además una edición ONNX para ONNX Runtime (grafo nativo de 352 MB).
- Latencia y throughput: en Apple M4 Pro, una petición de reranking con dos documentos devolvió puntuaciones de 0,94275 y 0,00046; no se publican cifras de latencia o throughput agregados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (RuBQ piloto) | Licencia | Formato |
|---|---|---|---|---|---|
| Yuanbao-Reranker-0.6B GGUF | 595.778.560 | no disponible | 0,848 (Q8_0) | apache-2.0 | GGUF |
| Qwen3-Reranker-0.6B Q8_0 | ~0,6 mil millones | no disponible | 0,812 (según model card) | no disponible | GGUF |
| Yuanbao-Reranker-0.6B (base, safetensors) | 595.778.560 | no disponible | no disponible en esta ficha | apache-2.0 | safetensors |

La comparación con Qwen3-Reranker-0.6B procede de la propia model card del autor y se limita al piloto RuBQ en ruso; no se dispone de datos comparativos en otros idiomas o benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son un piloto de 150 consultas en ruso, no verificados de forma independiente; la generalización a otros dominios e idiomas no está demostrada.
- El rendimiento en idiomas distintos del ruso no está cuantificado en la información disponible, pese a declararse soporte multilingüe.
- La cuantización Q4_K_M alteró el pasaje principal en 10 de 150 preguntas respecto a Q8_0; para producción se recomienda Q8_0 como opción por defecto.
- Q4_K_M no ha sido probado en QMD ni en Open WebUI según la model card.
- Al ser un cross-encoder, el coste computacional crece linealmente con el número de pares consulta-documento; no es adecuado para ranking sobre corpus completos sin una etapa de recuperación previa.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia.
- No se documentan sesgos específicos ni tasas de alucinación (no aplica al no generar texto), pero la puntuación de relevancia puede verse afectada por sesgos del corpus de entrenamiento del modelo base, no detallados.
- Licencia apache-2.0, que permite uso comercial; conviene verificar las condiciones del modelo base Yuanbao-Search/Yuanbao-Reranker-0.6B por si añadiera restricciones adicionales.
- La longitud máxima de contexto no está publicada; conviene validar el truncado de documentos largos antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF
- Modelo base: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Paper de Tencent: https://arxiv.org/abs/2611.10405
- Repositorio GitHub del port GGUF: https://github.com/ai-babai/yuanbao-reranker-gguf
- Resultados RuBQ: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF/blob/v0.1.1/results/rubq-pilot.md
- Edición ONNX: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-ONNX
- Guía QMD: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF/blob/main/docs/qmd.md
- Guía Open WebUI: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF/blob/main/docs/open-webui.md
- Notas para agentes: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF/blob/main/AGENTS.md
- Model card en ruso: https://huggingface.co/ai-babai/Yuanbao-Reranker-0.6B-GGUF/blob/main/README.ru.md
