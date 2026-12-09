# afsharid/turkactuary-embed-0.6b-GGUF

## Resumen

turkactuary-embed-0.6b-GGUF es un modelo de embeddings especializado en recuperación de información (retrieval) sobre legislación turca de seguros y material actuarial. Lo desarrolla el usuario afsharid como componente del proyecto TurkActuary MCP, un servidor MCP orientado a consultas sobre normativa actuarial turca. Se trata de un fine-tuning del modelo Qwen3-Embedding-0.6B de Alibaba, orientado a mejorar la recuperación semántica en un dominio muy concreto: textos legales consolidados turcos y apuntes docentes del sector asegurador.

El modelo parte de la arquitectura transformer de Qwen3-Embedding-0.6B (595.776.512 parámetros, embeddings de 1024 dimensiones) y se distribuye exclusivamente en formato GGUF con cuantización Q8_0, lo que reduce el peso a unos 610 MB. Su entrenamiento se realizó con la pérdida contrastiva MultipleNegativesRankingLoss sobre 1.329 pares filtrados por fuga de datos, restringidos a legislación oficial aprobada y sin texto de decisiones del Yargıtay (Tribunal de Casación turco).

Su relevancia radica en que demuestra que un modelo de 0,6B fine-tuneado puede superar a alternativas más grandes en un dominio vertical: en el corpus de evaluación de 896 fragmentos, alcanza un Recall@4 denso de 0,7250 frente al 0,5993 del modelo base y al 0,6936 de BAAI/bge-m3, acercándose al Qwen3-Embedding-4B (0,7744) con una séptima parte del tamaño. Está pensado para integrarse en pipelines de búsqueda aumentada (RAG) y en el servidor MCP TurkActuary.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-Embedding-0.6B), pooling de último token (`qwen3.pooling_type = 3`) |
| Parametros totales | 595.776.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens (configuración de referencia en llama.cpp) |
| Tipos de cuantizacion | Q8_0 (única publicada en el repo) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |
| Dimension de embedding | 1024 |
| Tamano del repo | 0,6 GB (archivo GGUF Q8_0 de ~610 MB) |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3-Embedding-0.6B (commit 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-Embedding-0.6B, empleada aquí como extractor de características con pooling de último token (tipo 3 en la terminología de llama.cpp). Produce vectores densos de 1024 dimensiones. No se documenta en la información disponible ningún cambio estructural respecto al modelo base; la adaptación es exclusivamente mediante fine-tuning.

El entrenamiento se realizó con la función de pérdida contrastiva MultipleNegativesRankingLoss sobre 1.329 pares de consulta-documento. El corpus de entrenamiento se restringió estrictamente a legislación oficial consolidada turca con `training_permission == "approved"` y a apuntes docentes, excluyendo por completo texto de decisiones del Yargıtay y aplicando una verificación de fuga de datos que garantiza 0 solapamiento de 5-gramas con las consultas de evaluación. El corpus de recuperación evaluado consta de 896 fragmentos. Los detalles sobre número total de tokens de entrenamiento, composición exacta del dataset y uso de RLHF/DPO no están disponibles en la información proporcionada.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para búsqueda semántica y recuperación de documentos.
- Recuperación especializada en legislación turca de seguros y material actuarial.
- Soporte bilingüe turco-inglés para consultas y documentos.
- Compatible con búsqueda híbrida (densa + léxica): el autor reporta métricas específicas para el modo híbrido v5 del servidor MCP.
- Integración nativa con el servidor TurkActuary MCP (versión 0.2.0 o superior), que incluye 896 vectores precalculados que coinciden con el hash SHA256 del GGUF publicado.
- Compatible con LM Studio (búsqueda por nombre del repo) y con llama.cpp mediante `llama-server --embedding`.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por sí mismo; su función es exclusivamente de feature-extraction.

## Casos de uso

- Búsqueda de normativa en un asistente actuarial: el modelo indexa los 896 fragmentos de legislación consolidada y devuelve los pasajes más relevantes para una consulta del usuario, con un Recall@4 denso de 0,7250 medido sobre 198 casos de oro. Es adecuado porque su fine-tuning está alineado con el vocabulario legal y actuarial turco.
- RAG sobre seguros en producción: integrado en el servidor TurkActuary MCP, permite activar la recuperación híbrida v5 de forma inmediata gracias a los vectores precalculados, sin necesidad de reindexar el corpus.
- Verificación de cobertura normativa: un analista formula una pregunta sobre requisitos de solvencia o cláusulas contractuales y el modelo recupera los artículos relevantes para su revisión manual contra mevzuat.gov.tr.
- Asistencia a estudiantes de actuaría: recuperación de apuntes docentes y textos legales para responder dudas sobre terminología y obligaciones regulatorias en turco.
- Despliegue local en estaciones de trabajo: con 610 MB en Q8_0 cabe en cualquier equipo y se sirve con LM Studio o llama.cpp sin GPU dedicada, lo que facilita prototipos y demos sin infraestructura en la nube.
- Evaluación comparativa de embeddings verticales: sirve como referencia para medir cuánto gana un modelo pequeño fine-tuneado frente a alternativas genéricas más grandes (bge-m3, Qwen3-Embedding-4B) en un dominio jurídico concreto.
- Filtrado previo en pipelines de compliance: recuperar pasajes normativos candidatos antes de pasarlos a un LLM generativo, reduciendo el contexto enviado y el coste por consulta.

## Benchmarks y rendimiento

Datos publicados por el autor sobre un corpus de 896 fragmentos:

| Modelo | Dim | Recall@4 denso (198 casos de oro, 891 hechos) | Recall@4 híbrido v5 | Recall@4 denso (12 consultas de nueva legislación) | Tamano |
|---|---:|---:|---:|---:|---:|
| Qwen3-Embedding-4B-Q8_0 | 2560 | 0,7744 | 0,7980 | 0,9167 | ~4,3 GB |
| turkactuary-embed-0.6b-Q8_0 | 1024 | 0,7250 | 0,7811 | 0,9167 | 610 MB |
| BAAI/bge-m3 | 1024 | 0,6936 | 0,7710 | 0,8333 | ~1,1 GB |
| Qwen3-Embedding-0.6B-Q8_0 (base) | 1024 | 0,5993 | 0,7609 | 0,6667 | 610 MB |

El fine-tuning aporta una mejora de +0,1257 en Recall@4 denso sobre el modelo base y de +0,0314 sobre bge-m3, y empata con Qwen3-Embedding-4B en las 12 consultas de nueva legislación (0,9167). No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 0,6-0,8 GB para el GGUF Q8_0 en inferencia, más el espacio de activaciones para lotes de hasta 8192 tokens.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; funciona en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad, ya que el modelo es muy pequeño.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna e incluso en CPU (inferencia viable en portátiles).
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), LM Studio (servidor local en `http://127.0.0.1:1234`), y el servidor TurkActuary MCP con `uvx turkactuary-mcp doctor`. No se documenta soporte explícito para vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Dim | Contexto | Recall@4 denso (dominio turco) | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| turkactuary-embed-0.6b | 595.776.512 | 1024 | 8192 | 0,7250 | Apache-2.0 | GGUF |
| Qwen3-Embedding-0.6B (base) | 595.776.512 | 1024 | 8192 | 0,5993 | Apache-2.0 | safetensors, GGUF |
| Qwen3-Embedding-4B | ~4B | 2560 | 8192 | 0,7744 | Apache-2.0 | safetensors, GGUF |
| BAAI/bge-m3 | ~568M | 1024 | 8192 | 0,6936 | MIT | safetensors, GGUF |

La comparativa se limita al dominio evaluado por el autor (legislación turca de seguros); las cifras no son extrapolables a benchmarks generales de retrieval. El contexto de 8192 tokens se deduce de la configuración de referencia de llama.cpp y no de una especificación explícita en la model card.

## Limitaciones y advertencias

- Evaluación exclusivamente automatizada: el autor advierte que no ha habido revisión por expertos legales o actuariales humanos; el modelo es soporte a la decisión y el texto estatutario debe verificarse siempre contra fuentes oficiales (mevzuat.gov.tr).
- Dominio muy restringido: entrenado solo con legislación turca consolidada y apuntes docentes; su rendimiento fuera de ese ámbito (otros países, otras ramas del derecho, texto general) no está medido y probablemente sea inferior al de modelos genéricos.
- Cobertura limitada de jurisprudencia: el entrenamiento excluye explícitamente el texto de decisiones del Yargıtay, por lo que no debe usarse para recuperar jurisprudencia.
- Idiomas: solo turco e inglés; no hay evidencia de calidad en castellano ni en otras lenguas.
- Corpus pequeño: la evaluación se basa en 896 fragmentos y 198 casos de oro, lo que limita la significación estadística de las diferencias frente a otros modelos.
- Única cuantización disponible (Q8_0); no se ofrecen variantes Q4 o Q5 para entornos con menos memoria.
- Riesgo de alucinación en el pipeline completo: aunque el modelo de embeddings no genera texto, un LLM que consuma sus resultados puede producir afirmaciones no respaldadas por la normativa recuperada; conviene citar siempre el fragmento fuente.
- Licencia Apache-2.0 permisiva para uso comercial, heredada del modelo base, sin restricciones adicionales documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/afsharid/turkactuary-embed-0.6b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio del servidor MCP: https://github.com/afsharid/turkactuary-mcp
- Portal oficial de legislación turca: https://mevzuat.gov.tr
