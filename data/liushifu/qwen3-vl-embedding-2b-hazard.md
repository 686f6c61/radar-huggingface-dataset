# liushifu/qwen3-vl-embedding-2b-hazard

## Resumen

`liushifu/qwen3-vl-embedding-2b-hazard` es un modelo de embeddings de retrieval textual obtenido por ajuste fino (finetune) del modelo base `Qwen/Qwen3-VL-Embedding-2B`, publicado por el usuario liushifu. El modelo está especializado en la recuperación semántica sobre una base de normativa de peligros y seguridad (hazard), tal como indica el autor en la model card en chino y en su proyecto asociado HazardRAG.

El propósito del modelo es codificar consultas de búsqueda como vectores densos normalizados para recuperar documentos de una base de normativa de riesgos mediante similitud coseno. Con 2.127.532.032 parámetros almacenados en el repo de Hugging Face y pesos en safetensors (4.3 GB de repositorio), se trata de un modelo de 2B parámetros orientado a tareas de sentence-similarity en el pipeline de Hugging Face.

Su relevancia actual es limitada pero concreta: demuestra el patrón de adaptar un modelo de embeddings multimodal de Qwen3-VL a un dominio muy específico (normativa de hazard, términos técnicos en chino como "压差计 渗航煤") para construir un sistema RAG (HazardRAG) sobre este tipo de legislación o procedimientos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_vl (familia Qwen3-VL; embeddings de texto sobre backbone Qwen3-VL) |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh); el resto no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL del base `Qwen/Qwen3-VL-Embedding-2B` y se usa a través de la clase `Qwen3VLModel` de `transformers` junto con `AutoProcessor`. El procedimiento de inferencia descrito en la model card consiste en formatear la consulta con un system prompt fijo (`Represent the user's input.`), procesar la secuencia, extraer el hidden state del último token y aplicar normalización L2 para obtener un vector. No se emplea decodificación generativa sino pooling por último token sobre la última hidden state.

El modelo es un ajuste fino del base Qwen3-VL-Embedding-2B (tags `base_model:finetune`), orientado a un corpus de normativa de hazard y con datos en chino. No hay información pública en la model card sobre número de tokens de entrenamiento, composición del dataset, técnicas de alineación (RLHF, DPO, contrastiva) ni hiperparámetros del finetune. Tampoco se describe ninguna innovación técnica adicional más allá del uso del último token como representación.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica (pipeline `sentence-similarity`).
- Recuperación en la base de normativa de hazard (HazardRAG) mediante similitud coseno de vectores normalizados con L2.
- Manejo de consultas en chino con terminología técnica del dominio de riesgos/peligros.
- Codificación con system prompt configurable (`Represent the user's input.`) mediante plantilla de chat.
- Integración con `transformers` (`AutoProcessor` y `Qwen3VLModel`).
- No se documentan capacidades de tool calling, agentes, visión, audio, math o razonamiento explícito en la información disponible; las capacidades multimodales del base Qwen3-VL-Embedding-2B no están confirmadas en el ajuste publicado.

## Casos de uso

- Búsqueda semántica sobre normativa de hazard: el modelo codifica la consulta del operario (por ejemplo, "压差计 渗航煤") y recupera fragmentos relevantes de una base normativa mediante similitud coseno, usando la normalización L2 descrita por el autor.
- Asistente RAG (HazardRAG) para técnicos de seguridad: integrar el modelo como componente de recuperación en un pipeline donde un LM generativo responde preguntas citando normativa recuperada.
- Onboarding y consulta interna de procedimientos: indexar el corpus de normas de seguridad y permitir búsqueda en lenguaje natural sobre el vocabulario específico del sector, aprovechando el ajuste al dominio.
- Verificación de cumplimiento: dada una descripción de situación o defecto, recuperar las cláusulas aplicables antes de redactar informes o acciones correctivas.
- Clasificación y agrupación de incidencias: usar los embeddings para agrupar incidentes o hallazgos similares (clustering) y detectar patrones recurrentes en registros históricos.
- Construcción de índices vectoriales de dominio en chino: poblar bases vectoriales (FAISS, Milvus, Qdrant, etc.) con documentos y recuperar por top-k para downstream tasks de extracción o resumen.
- Sistema de soporte a auditorías: recuperar simultáneamente cláusulas de normativa próxima a una observación de auditoría para apoyar la redacción de hallazgos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; con 2.1B parámetros, una inferencia en bf16 ocuparía aproximadamente 4-5 GB de pesos más overhead (cálculo orientativo del analista, no un dato del autor).
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con consumer GPU: no disponible de forma oficial; por tamaño de pesos (~2B) sería candidato razonable a GPUs consumer con suficiente VRAM.
- Opciones de despliegue: inference con `transformers` (según la model card, con `AutoProcessor` y `Qwen3VLModel`); no se documentan configuraciones para vLLM, llama.cpp, Ollama, TGI u otros.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dominio hazard | Licencia | Notas |
|---|---|---|---|---|---|
| liushifu/qwen3-vl-embedding-2b-hazard | 2.127.532.032 | no disponible | no disponible | apache-2.0 | Ajustado a normativa de hazard en chino |
| Qwen/Qwen3-VL-Embedding-2B (base) | no disponible en la informacion | no disponible | no disponible (genérico) | no disponible en la informacion | Modelo base genérico de embeddings |
| Alternativas BGE-M3 / E5 / Qwen3-Embedding (referencia general) | no disponible | no disponible | no disponible | no disponible | Alternativas generales de retriever; no se dispone de comparación numérica |

No disponible información adicional para establecer una comparativa cuantitativa fiable con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo ajustado a un dominio muy estrecho (normativa de hazard) y específicamente en chino; su rendimiento fuera de ese corpus y idioma no está documentado.
- Solo se declara el idioma chino (`language: zh`); el soporte multilingüe no está garantizado tras el finetune.
- Riesgo de alucinación de similitud en consultas fuera de dominio: el modelo está diseñado para embeddings, no para verificación factual; la salida de ranking debe considerarse una heurística de recuperación.
- Úsase siempre el system prompt `Represent the user's input.` y el pool del último token con normalización L2 tal como indica el autor; otro setup de pooling degradaría la calidad.
- Licencia apache-2.0 para uso comercial, pero el modelo base tiene sus propias condiciones; verificar la licencia aplicable del base `Qwen/Qwen3-VL-Embedding-2B` antes de uso en producción.
- Número de descargas bajo (44) y sin likes en la información proporcionada; el modelo carece de validación pública y de benchmarks que permitan evaluar su fiabilidad en producción.
- No se documenta ni el contexto efectivo, ni la cuantización, ni el rendimiento latencia/throughput, lo que dificulta su dimensionamiento para despliegues reales.

## Enlaces

- Hugging Face: https://huggingface.co/liushifu/qwen3-vl-embedding-2b-hazard
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Repositorio del proyecto (HazardRAG): https://github.com/liushifu12138/HazardRAG
