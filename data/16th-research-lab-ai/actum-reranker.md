# 16th-research-lab-ai/actum-reranker

## Resumen

Actum-reranker es un modelo de reranking (clasificación de pares consulta-documento) desarrollado por 16th-research-lab-ai. Se construye sobre la arquitectura XLM-RoBERTa y se distribuye en formato sentence-transformers, lo que permite integrarlo directamente en pipelines de recuperación de información de dos etapas (retrieval + rerank). El modelo tiene 567.755.777 parámetros y está orientado a entornos multilingües, según declara su model card.

Su relevancia radica en que los rerankers son la pieza que mejora la precisión de sistemas RAG y motores de búsqueda: tras una primera fase de recuperación densa o léxica, el reranker reordena los candidatos en función de la relevancia real respecto a la consulta. Al estar basado en XLM-RoBERTa, hereda una cobertura de más de 100 idiomas, algo útil para corpus multilingües.

El modelo está publicado bajo licencia Apache 2.0, pero su acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo. No se han publicado resultados de benchmarks ni detalles de entrenamiento en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, clasificación de pares) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; cuantización posible vía herramientas externas) |
| Idiomas soportados | multilingüe (más de 100 idiomas por herencia de XLM-RoBERTa) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2.3 GB) |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingüe. La tarea es text-classification aplicada a pares (consulta, documento): el modelo recibe ambos textos concatenados con los tokens especiales correspondientes y produce una puntuación de relevancia. Este esquema es el estándar en cross-encoders de reranking y ofrece mayor precisión que los bi-encoders a costa de un coste computacional superior por par evaluado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. La model card no documenta el procedimiento de entrenamiento ni los datos utilizados. Tampoco se detalla si se aplicó destilación, hard negatives mining u otras técnicas habituales en el entrenamiento de rerankers.

## Capacidades

- Reranking de pares consulta-documento: asigna una puntuación de relevancia a cada par, permitiendo reordenar listas de candidatos recuperados.
- Clasificación de texto: pipeline text-classification de transformers.
- Soporte multilingüe: cobertura de más de 100 idiomas por herencia de XLM-RoBERTa.
- Integración con sentence-transformers y con text-embeddings-inference (TEI) para despliegue en servidor.
- Compatibilidad con endpoints de Hugging Face.
- Tool calling / function calling: no disponible.
- Capacidades de agente o razonamiento multi-paso: no disponible (el modelo es un encoder de clasificación, no generativo).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- RAG (Retrieval-Augmented Generation): tras recuperar los N documentos más similares con un bi-encoder o búsqueda léxica, el reranker reordena los candidatos y se seleccionan los K mejores como contexto para el LLM generador. Mejora la precisión del contexto y reduce alucinaciones.
- Búsqueda empresarial multilingüe: en corpus con documentos en varios idiomas, el modelo puntúa la relevancia real de cada documento frente a la consulta, superando las limitaciones de la similitud vectorial pura.
- Atención al cliente con base de conocimiento: reordenar artículos de ayuda y FAQs recuperados antes de mostrarlos al agente o al usuario, priorizando los más relevantes.
- Filtrado de resultados en motores de búsqueda internos: segunda etapa de ranking sobre los resultados de Elasticsearch/OpenSearch para mejorar la relevancia final.
- Deduplicación y selección de evidencia: puntuar y ordenar pasajes extraídos de documentos largos para quedarse con los fragmentos más informativos respecto a una pregunta.
- Evaluación de calidad de recuperación: usar las puntuaciones del reranker como métrica de relevancia en pipelines de evaluación de sistemas de búsqueda.
- Sistemas de recomendación de contenido textual: puntuar la afinidad entre el perfil del usuario (consulta) y documentos candidatos (artículos, noticias).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 567,8 M de parámetros, en fp16 ocupa aproximadamente 1,1 GB de pesos; en fp32, unos 2,3 GB. Añadiendo buffers de activación para lotes de pares, se recomienda al menos 4-6 GB de VRAM para inferencia en fp16 con batches moderados.
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4090) es suficiente. Para alto throughput en producción, A10G, L4, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 8 GB o más (RTX 3060 en adelante).
- Opciones de despliegue: text-embeddings-inference (TEI), sentence-transformers, transformers con pipeline text-classification, vLLM (soporte de rerankers según versión), FastAPI + transformers para servicio propio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| actum-reranker | 567,8 M | no disponible | multilingüe | Apache 2.0 | gated |
| bge-reranker-v2-m3 | ~568 M | 8192 tokens | multilingüe | Apache 2.0 | abierto |
| jina-reranker-v2-base-multilingual | ~278 M | 1024 tokens | multilingüe | CC BY-NC 4.0 | abierto |
| mxbai-rerank-base-v1 | ~184 M | 512 tokens | inglés principalmente | Apache 2.0 | abierto |

No se dispone de datos de rendimiento comparativo del actum-reranker frente a estas alternativas. La comparativa se limita a parámetros, contexto declarado, licencia y disponibilidad. Los datos de los modelos alternativos provienen de sus model cards públicas y pueden variar.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar el modelo, lo que puede complicar pipelines automatizados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas consolidadas; validar en el dominio concreto antes de adoptarlo en producción.
- Sin documentación de entrenamiento: se desconoce la composición del dataset, lo que impide evaluar sesgos de dominio o de idioma.
- Riesgo de sesgos: al heredar XLM-RoBERTa, puede reproducir sesgos presentes en los datos de preentrenamiento del modelo base y en los datos de ajuste (no documentados).
- Longitud de contexto: no confirmada; si se limita a 512 tokens (típico de XLM-RoBERTa), los documentos largos deberán trocearse antes del reranking.
- Modelo no generativo: no produce texto, solo puntuaciones de relevancia; no sustituye a un LLM en tareas de generación.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated en Hugging Face.
- Comunidad reducida: 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación externa y soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-reranker
- Paper de XLM-RoBERTa (arquitectura base): https://arxiv.org/abs/1911.02116
- Documentación de sentence-transformers: https://www.sbert.net/
- Documentación de text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
