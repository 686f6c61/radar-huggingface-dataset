# APLUX-Pandora/Qwen3-Reranker-0.6B

## Resumen

APLUX-Pandora/Qwen3-Reranker-0.6B es una adaptación del modelo de reranking Qwen/Qwen3-Reranker-0.6B (0,6 mil millones de parámetros, derivado de la familia Qwen3) publicada por APLUX-Pandora. El modelo resuelve el problema de reordenar documentos candidatos según su relevancia respecto a una consulta, que es la segunda etapa típica de un pipeline de recuperación (retrieval + rerank) en sistemas RAG y motores de búsqueda.

La particularidad de esta publicación no está en una mejora de calidad del modelo base, sino en el formato de distribución: los pesos se empaquetan en ficheros `.pnpu` cifrados y cuantizados a Q8_0, cargados mediante el SDK de Pandora sobre NPUs de Qualcomm (SoCs QCS8550, QCS9075/IQ9, QCS8625 y QCS8275/IQ8) con el runtime Aidlux LMS. El repositorio ocupa 2,3 GB e incluye un repositorio de demostración con API Python `RerankerModel` que expone `rerank(query, documents, top_n)`.

Es relevante ahora porque muestra una vía de despliegue de rerankers en hardware de borde con NPU en lugar de GPU, un patrón en crecimiento para búsqueda y RAG en dispositivos. No obstante, la ficha pública no aporta datos de entrenamiento, benchmarks, idiomas ni evaluación propia, y la licencia es una licencia de adaptaciones propia de APLUX-Pandora que convive con la Apache-2.0 del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3 (modelo base Qwen/Qwen3-Reranker-0.6B); detalles internos no disponibles |
| Parametros totales | 0,6 mil millones (según nombre del modelo; recuento exacto no disponible) |
| Parametros activos | No aplica (no es un modelo MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (único paquete publicado en formato PNPU); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | `aplux-pandora-model-adaptations` (licencia propia de APLUX-Pandora); el modelo base y el tokenizer conservan Apache-2.0 |
| Formato de pesos | `.pnpu` cifrado (empaquetado propio de Pandora sobre NPU Qualcomm); safetensors/GGUF no disponibles en este repositorio |

Datos adicionales del repositorio: pipeline `text-ranking`, tamaño del repo 2,3 GB, 0 descargas y 0 likes en el momento de la consulta, creado el 2026-12-04 y actualizado el 2026-12-29. Los ficheros por SoC listados en la model card son `targets/pnpu/Qwen3-Reranker-0.6B-Q8_0.pnpu` para QCS8550, QCS9075 (IQ9), QCS8625 y QCS8275 (IQ8).

## Arquitectura y entrenamiento

El modelo es una adaptación del reranker Qwen3-Reranker-0.6B de Qwen, un transformer de 0,6B parámetros especializado en puntuar pares consulta-documento y producir una puntuación de relevancia. La model card no describe la arquitectura interna, la composición del dataset, el número de tokens de entrenamiento, ni si hubo etapas de RLHF, DPO o ajuste supervisado específico; toda esa información figura como no disponible en la documentación publicada.

La innovación técnica destacable de esta publicación es de despliegue, no de modelado: los pesos se distribuyen en un paquete `.pnpu` cifrado, cuantizado a Q8_0, ejecutable sobre NPUs de Qualcomm mediante el SDK de Pandora y el runtime Aidlux LMS (comprobable con `sudo lms check`). La API Python expone `RerankerModel.from_pretrained(...)` y `model.rerank(query, documents, top_n=...)`, devolviendo `index` y `relevance_score` por documento. No se documenta decodificación especulativa, atención lineal ni otras optimizaciones algorítmicas.

## Capacidades

- Reranking de documentos: puntúa la relevancia de una lista de documentos frente a una consulta y devuelve el orden con puntuaciones (`relevance_score`).
- Selección top-n: parámetro `top_n` para truncar el conjunto reordenado.
- Integración en pipelines de recuperación en dos etapas (retrieval + rerank).
- Ejecución en NPU de Qualcomm (QCS8550, QCS9075/IQ9, QCS8625, QCS8275/IQ8) con paquete Q8_0.
- API Python mediante el paquete/servicio de demostración `pandora_qwen3_reranker_0_6b`.
- Generación de texto libre, tool calling, agentes, visión, audio y modo de razonamiento: no disponibles en esta publicación, que está etiquetada únicamente como `text-ranking`.
- Capacidades multilingües: no disponibles (idiomas no declarados).

## Casos de uso

- RAG en servidor de búsqueda corporativa: el modelo reordena los 20-100 fragmentos devueltos por un retriever (BM25 o embeddings) y entrega solo los `top_n` más relevantes al LLM generador, reduciendo ruido en el contexto.
- Búsqueda documental en dispositivos de borde: al ejecutarse sobre NPUs Qualcomm con un paquete Q8_0 de 0,6B, puede desplegarse en equipos embebidos o pasarelas industriales con SoC QCS8550/IQ8 sin GPU dedicada.
- Filtrado de resultados en asistentes de atención al cliente: puntúa respuestas candidatas de una base de conocimiento y ordena las más pertinentes antes de componer la respuesta final.
- Deduplicación y priorización en agregadores de noticias: reordena artículos candidatos frente a la consulta del usuario para construir un boletín o resumen.
- Recuperación en motores de búsqueda vertical: reordenación de fichas de producto, patentes o registros técnicos tras la fase de recuperación léxica.
- Evaluación offline de retrievers: usar las puntuaciones de relevancia como señal para comparar configuraciones de chunking o modelos de embeddings en un conjunto de validación.
- Pipelines de RAG en entornos con requisitos de cifrado de artefactos: el formato `.pnpu` cifrado permite distribuir pesos a dispositivos gestionados sin exponer el binario en claro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de APLUX-Pandora no incluye MMLU, BEIR, MTEB, nDCG, MRR ni ninguna otra métrica de calidad, ni latencia o throughput medidos sobre las NPUs soportadas.

## Requisitos de hardware

- VRAM estimada: no aplica para el despliegue documentado; el paquete Q8_0 de 0,6B ocupa del orden de cientos de MB en NPU (el repositorio completo son 2,3 GB). Requisitos exactos de memoria del dispositivo no disponibles.
- GPU recomendadas: no disponibles; el paquete publicado está destinado a NPUs de Qualcomm, no a GPU NVIDIA o AMD.
- Hardware objetivo documentado: SoCs Qualcomm QCS8550, QCS9075 (IQ9), QCS8625 y QCS8275 (IQ8), con runtime Aidlux LMS instalado (`sudo lms check` debe devolver verdadero).
- Cabe en GPU de consumo: no hay artefactos safetensors/GGUF publicados que permitan ejecutarlo directamente con llama.cpp o vLLM; no disponible.
- Opciones de despliegue: SDK de Pandora (repositorio de demostración `APLUX-Pandora/qwen3-reranker-0.6b-demo`) con API Python `RerankerModel`; vLLM, llama.cpp, Ollama y TGI no están soportados según la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-Reranker-0.6B | 0,6B | no disponible | `.pnpu` cifrado (NPU Qualcomm) | `aplux-pandora-model-adaptations` + Apache-2.0 del base | Hugging Face (repo APLUX-Pandora) |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | no disponible en la información | Pesos estándar de Hugging Face (no especificados aquí) | Apache-2.0 (según la model card de la adaptación) | Hugging Face (repositorio de Qwen) |
| Otros rerankers de la misma categoría (p. ej. familia BGE/Cross-Encoder de 0,3B-0,6B) | no disponible | no disponible | safetensors/ONNX (según modelo) | no disponible | no disponible |

La comparación queda limitada a la relación de derivación: esta publicación es una adaptación de Qwen/Qwen3-Reranker-0.6B orientada a NPU Qualcomm, sin métricas de calidad comparativas publicadas. Cualquier afirmación sobre rendimiento relativo frente a alternativas sería especulativa y no se incluye.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al ser una adaptación de Qwen3-Reranker-0.6B hereda las características del base, que tampoco se detallan aquí.
- Riesgo de alucinación: el uso es de ranking/scoring, no de generación, pero las puntuaciones de relevancia pueden ser poco calibradas; no se publican métricas de calibración.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni la lista de idiomas están declaradas; asumir cobertura multilingüe sin verificación sería incorrecto.
- Restricciones de licencia: la licencia indicada es `aplux-pandora-model-adaptations` con enlace al acuerdo Pandora (`LICENSES/Pandora-Model-SDK.en.txt`), aplicable, según la model card, solo a las contribuciones que APLUX tiene derecho a licenciar. El modelo base y el tokenizer conservan Apache-2.0. Es imprescindible revisar `NOTICE` y `LICENSES/` antes de uso comercial.
- Dependencia de hardware y runtime: los pesos `.pnpu` son cifrados y solo se cargan con el SDK de Pandora y el runtime Aidlux LMS sobre NPUs Qualcomm listadas; no hay ruta de despliegue en GPU estándar en esta publicación.
- Acoplamiento a una versión concreta del SDK: el paquete es específico para SoCs enumerados; cambios de runtime o de firmware pueden afectar la carga.
- Estado del repositorio: 0 descargas y 0 likes, sin grabación de demostración publicada ("reserved for a post-release recording"), lo que limita la evidencia de uso en producción.
- Fecha de creación reciente (2026-12-04) con actualización el 2026-12-29: el ecosistema y la documentación pueden cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Repositorio de demostración: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo
- Instalación del SDK (demo): https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo#1-install
- API Python: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo/blob/main/sdk/PYTHON_API.md
- Ejemplos: https://github.com/APLUX-Pandora/qwen3-reranker-0.6b-demo/blob/main/examples/README.md
- Acuerdo de licencia Pandora: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B/blob/main/LICENSES/Pandora-Model-SDK.en.txt
- Licencia Apache-2.0 del modelo base: https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B/blob/main/LICENSES/Apache-2.0.txt
- Aviso (NOTICE): https://huggingface.co/APLUX-Pandora/Qwen3-Reranker-0.6B/blob/main/NOTICE
