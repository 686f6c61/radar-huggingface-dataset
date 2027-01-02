# hanzoai/zen-reranker-4B-GGUF

## Resumen

Zen Reranker 4B GGUF es un modelo de reranking de tipo cross-encoder publicado en formato GGUF por Hanzo AI como edición empresarial derivada del modelo canónico `zenlm/zen-reranker-4B-GGUF`, desarrollado conjuntamente por Hanzo AI y Zoo Labs Foundation bajo el paraguas de Zen LM. Su función es puntuar pares consulta-documento para ordenar resultados en pipelines de recuperación y generación aumentada por recuperación (RAG), una pieza crítica cuando el recall inicial del retriever es alto pero la precisión del top-k debe refinarse antes de pasar el contexto al LLM.

El modelo cuenta con aproximadamente 4.410 millones de parámetros, se distribuye en cuantizaciones GGUF (repositorio de 2,7 GB) y está etiquetado como `text-classification` en el Hub. Está orientado a inglés y chino, lo que encaja con el perfil del ecosistema Qwen 3 del que hereda su arquitectura (la etiqueta `qwen3` aparece en los tags del repositorio). Su relevancia actual radica en que ofrece una alternativa de pesos abiertos bajo licencia Apache-2.0 para la etapa de reranking, que tradicionalmente ha estado dominada por servicios cerrados o modelos mucho más pequeños (cross-encoders de 100-500M parámetros).

La edición de Hanzo está pensada para distribución agentica y en la nube: incluye integración con `hanzo-engine`, `api.hanzo.ai` y una invitación explícita a servir el modelo vía su stack propio. Al ser un fork de cuantizaciones del modelo canónico, el interés principal para desarrolladores es disponer de pesos GGUF listos para `llama.cpp` o servidores compatibles con el formato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (tags indican qwen3); no se detalla en la model card |
| Parametros totales | 4.410.057.216 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio contiene cuantizaciones GGUF; no se listan los niveles concretos, repo de 2,7 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste. Los tags del repositorio (`qwen3`, `reranker`, `text-classification`, `retrieval`) permiten inferir que se trata de un cross-encoder derivado de una familia Qwen 3, ajustado para scoring de relevancia en tareas de recuperación, pero no se publica información sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas concretas.

Sí se documenta la relación con el modelo base: esta edición de Hanzo AI es un finetune/derivado de `zenlm/zen-reranker-4B-GGUF`, y el pipeline declarado en el Hub es `text-classification`. Tampoco se especifica la longitud máxima de secuencia para los pares consulta-documento, dato que en cross-encoders de reranking es crítico y que habría que verificar en el `config.json` del modelo base o mediante inspección del GGUF.

## Capacidades

- Reranking de pasajes o documentos dada una consulta, en el pipeline `text-classification` (scoring de relevancia consulta-documento).
- Integración en pipelines de recuperación y RAG como etapa de refinamiento tras un retriever inicial (BM25, embeddings, búsqueda híbrida).
- Multilingüe limitado a inglés y chino según los metadatos de idioma del Hub.
- Formato GGUF, lo que facilita su ejecución en `llama.cpp` y servidores compatibles con GGUF.
- El tag `conversational` aparece en los metadatos del Hub, aunque la tarea principal declarada es clasificación de texto; no se documentan capacidades de generación ni de tool calling.
- No se documentan capacidades de visión, audio, agentes ni modo de razonamiento extendido.

## Casos de uso

- RAG empresarial con corpus documental: tras recuperar 50-100 candidatos con un retriever de embeddings, el reranker puntúa cada par consulta-pasaje y deja los 3-5 mejores para el LLM generador, reduciendo alucinaciones por contexto irrelevante. El tamaño 4B ofrece más capacidad de razonamiento semántico que cross-encoders pequeños como bge-reranker-base.
- Búsqueda semántica en catálogos de productos: ordenar resultados de una búsqueda de texto libre según relevancia real al término consultado, útil cuando las descripciones de producto son largas y heterogéneas.
- Búsqueda en bases de conocimiento internas (wiki, tickets de soporte, documentación técnica): combinar BM25 o embeddings con el reranker para localizar los artículos exactos que resuelven una incidencia.
- Selección de contexto para agentes con memoria: cuando un agente acumula decenas de fragmentos recuperados de herramientas o ficheros, el reranker prioriza los que responden mejor a la pregunta actual antes de construir el prompt.
- Filtrado previo en motores de búsqueda de código o documentación: rankear fragmentos de código o documentación recuperados por similitud densa y descartar los que no abordan la consulta del desarrollador.
- Evaluación y benchmark de retrievers: usar el modelo como juez de relevancia offline para generar etiquetas de relevancia o comparar la calidad de dos retrievers sobre un mismo conjunto de consultas.
- Deduplicación y triage de documentos en pipelines de ingesta: puntuar candidatos duplicados frente a una consulta de referencia y conservar sólo el más relevante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9-10 GB con la cuantización a 16 bits y en torno a 2,5-3 GB para la cuantización Q4_K_M (coherente con un repo de 2,7 GB que contiene la distribución GGUF). No se documenta la ocupación exacta por cuantización.
- GPU recomendadas: para cuantizaciones Q4-Q8, una RTX 3090 o RTX 4090 (24 GB) permite servir el modelo con margen amplio; para FP16 completo, se recomienda A100 40 GB o H100. En setups multi-instancia conviene vLLM o servidores GGUF con `llama.cpp` y batches dinámicos.
- Cabe en GPU de consumo: sí, en cualquier GPU con 8 GB o más usando Q4_K_M (RTX 3060 12 GB, RTX 4070, RTX 4090); en 6 GB es ajustado.
- Opciones de despliegue: `llama.cpp`, `llama-server`, `Ollama` (si se sube a la librería), `hanzo-engine serve -m hanzoai/zen-reranker-4B-GGUF --port 36900` (stack propio del autor), y en principio cualquier servidor compatible con GGUF; vLLM y TGI no consumen GGUF de forma nativa, por lo que haría falta el modelo en safetensors del repo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Idiomas |
|---|---|---|---|---|---|
| zen-reranker-4B-GGUF (Hanzo) | ~4,4B | no disponible | GGUF | Apache-2.0 | en, zh |
| zenlm/zen-reranker-4B-GGUF (modelo base) | ~4,4B | no disponible | GGUF | Apache-2.0 | en, zh |
| bge-reranker-v2-m3 | ~0,6B | hasta 8K típicos | safetensors/ONNX | MIT | multilingüe |
| jina-reranker-v2-base-multilingual | ~0,28B | hasta 8K típicos | safetensors | CC-BY-NC-4.0 (revisar) | multilingüe |

No se dispone de resultados de benchmarks que permitan comparar calidad de ranking frente a estas alternativas; la comparación es únicamente estructural. La ventaja diferencial del modelo frente a las alternativas ligeras es su tamaño (4B), que en teoría permite mayor precisión en consultas complejas, a costa de más cómputo por par consulta-documento.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados, lo que impide validar su calidad frente a cross-encoders establecidos; cualquier evaluación de despliegue requiere medir nDCG/MRR en un conjunto propio antes de integrarlo.
- Idiomas limitados a inglés y chino: no apto para castellano, catalán u otros idiomas sin ajuste o evaluación previa.
- Es un modelo de clasificación cross-encoder, no generativo; no debe utilizarse como LLM generador aunque comparta familia con Qwen 3.
- Contexto máximo no documentado, lo que impide planificar cortes de chunk en pipelines de RAG sin inspeccionar el GGUF o el modelo base.
- Riesgo de sesgo de entrenamiento en datos de recuperación (si los hay); no se documenta la procedencia de los datos de ajuste.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay comunidad que reporte problemas de cuantización, compatibilidad con servidores GGUF ni calidad real.
- La model card no detalla archivos ni niveles de cuantización disponibles; hay que comprobar la pestaña de archivos del repo en el Hub.
- Licencia Apache-2.0 (permite uso comercial con atribución y condiciones estándar), pero conviene revisar los ficheros `LICENSE` y `NOTICE` del propio repositorio por si el fork añade condiciones.
- La edición Hanzo está orientada a su propio stack (`hanzo-engine`, `api.hanzo.ai`); no hay documentación independiente sobre el proceso de conversión a GGUF ni su equivalencia con el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hanzoai/zen-reranker-4B-GGUF
- Modelo base: https://huggingface.co/zenlm/zen-reranker-4B-GGUF
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Colección Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Endpoint de servicio: https://api.hanzo.ai
