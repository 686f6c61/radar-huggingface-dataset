# Kta-jpn/llm2026-qwen3-c153-clean-cross5

## Resumen

llm2026-qwen3-c153-clean-cross5 es un modelo de reranking derivado de Qwen/Qwen3-Reranker-0.6B, publicado por el usuario Kta-jpn en Hugging Face. Se trata de un fine-tuning sobre el reranker base de Qwen3, con pesos fusionados (merged weights) en formato safetensors y sin adaptador LoRA separado, lo que lo convierte en un modelo autónomo de arquitectura idéntica al original. Su función es puntuar la relevancia de pares consulta-documento dentro de pipelines de recuperación de información (RAG, búsqueda semántica).

El modelo tiene 595.776.512 parámetros (aproximadamente 0,6 mil millones) y un tamaño de repositorio de 1,2 GB. Está entrenado sobre un conjunto de datos en japonés compuesto por NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos de Wikipedia japonesa, además de datos sintéticos generados con Qwen/Qwen3.5-0.8B. La licencia es CC BY-SA 4.0, heredada en parte de las fuentes de datos.

Es relevante por su especialización: un reranker compacto de 0,6B parámetros permite añadir una etapa de reordenación de alta precisión a sistemas RAG sin el coste computacional de un cross-encoder de mayor tamaño. Su origen en un pipeline de competición ("competition pipeline") y el escaso número de descargas (34) indican que es un artefacto experimental más que un modelo de producción consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-Reranker-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (datos de entrenamiento mayoritariamente en japonés) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-Reranker-0.6B, un transformer decoder-only de aproximadamente 0,6B parámetros adaptado para la tarea de reranking mediante puntuación de pares consulta-documento. Los pesos se publican como "standalone merged weights", es decir, la fusión del adaptador de fine-tuning con el modelo base, sin `adapter_config.json`; esto implica que la arquitectura es idéntica al modelo base y que no requiere PEFT para su carga.

El entrenamiento se realizó sobre un corpus en japonés compuesto por conjuntos de QA y comprensión lectora: NIILC QA, cl-nagoya/auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos distribuidos de Wikipedia japonesa (bumbuboon/llm-course-final-2026), complementados con datos sintéticos autogenerados mediante Qwen/Qwen3.5-0.8B. El autor indica que los datos fueron filtrados y reformateados para el entrenamiento. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. El sufijo "cross5" sugiere una configuración de cross-encoder con cinco negativos o cinco pliegues, pero no se documenta su significado exacto.

## Capacidades

- Reranking de pares consulta-documento: puntúa la relevancia de un documento respecto a una consulta, pensado para reordenar resultados de un retriever inicial.
- Comprensión lectora y QA extractivo: entrenado sobre datasets de QA (JaQuAD, JSQuAD, JEMHopQA, NIILC QA), por lo que maneja preguntas con respuesta localizada en el contexto.
- Procesamiento de texto en japonés: el corpus de entrenamiento es predominantemente japonés, incluyendo Wikipedia y QA multilingüe (TyDi QA).
- Integración en pipelines RAG: al ser un cross-encoder compacto, puede insertarse como segunda etapa de recuperación.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles más allá de lo que aporte el modelo base y TyDi QA; no confirmadas por el autor.

## Casos de uso

- Reranking en sistemas RAG sobre documentación en japonés: el modelo reordena los fragmentos recuperados por un retriever vectorial o BM25 antes de pasarlos al generador, mejorando la precisión del contexto inyectado. Es adecuado por su tamaño reducido y su entrenamiento específico en QA japonés.
- Búsqueda semántica en bases de conocimiento corporativas: se usa como cross-encoder para puntuar pares pregunta-respuesta interna, filtrando falsos positivos del retriever inicial.
- Atención al cliente automatizada con base documental: integrado en un pipeline de FAQ, puntúa qué artículos de ayuda responden mejor a la consulta del usuario antes de generar la respuesta.
- Evaluación de calidad de respuestas generadas: puede puntuar la relevancia de una respuesta candidata frente a una pregunta, sirviendo como métrica automática en evaluación de sistemas de QA.
- Filtrado de contexto en pipelines de resumen: selecciona los pasajes más relevantes de un documento largo para alimentar un modelo generador con contexto más limpio y corto.
- Investigación en recuperación de información en japonés: como modelo de 0,6B con pesos abiertos y licencia CC BY-SA 4.0, permite experimentar con fine-tuning y comparativas de rerankers sin grandes requisitos de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB de pesos más overhead de activaciones y KV cache; en la práctica, entre 1,5 y 2,5 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,6-0,8 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,3-0,4 GB de pesos (si se generan cuantizaciones propias; el autor no las publica).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090); para serving de alto throughput, A100 o H100 permiten batches grandes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs modernas con 4 GB o más.
- Opciones de despliegue: transformers (carga directa de safetensors), vLLM y TGI para serving; llama.cpp/Ollama requerirían conversión a GGUF no publicada por el autor.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 0,6B, se espera latencia de milisegundos por par en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm2026-qwen3-c153-clean-cross5 | 595.776.512 | no disponible | Reranking (japonés) | cc-by-sa-4.0 | Hugging Face, 34 descargas |
| Qwen/Qwen3-Reranker-0.6B | no disponible (aprox. 0,6B) | no disponible | Reranking multilingüe | no disponible en esta ficha | Hugging Face (modelo base) |
| BAAI/bge-reranker-base | no disponible en esta ficha | no disponible | Reranking multilingüe | no disponible en esta ficha | Hugging Face |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | no disponible en esta ficha | no disponible | Reranking en inglés | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: 34 descargas y 0 likes sugieren un artefacto de competición o curso, sin validación comunitaria ni benchmarks publicados.
- Sesgo lingüístico: el entrenamiento es predominantemente japonés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- Riesgo de alucinación: como reranker, el riesgo se manifiesta como puntuaciones de relevancia erróneas, no como texto inventado; aun así, puede sobrevalorar documentos superficialmente similares.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; además, las fuentes de datos incluyen JaQuAD bajo CC BY-SA 3.0, lo que puede imponer condiciones adicionales de atribución.
- Sin información sobre longitud de contexto: no se puede garantizar el manejo de documentos largos sin truncado.
- Sin cuantizaciones publicadas: desplegarlo en llama.cpp u Ollama requiere conversión manual.
- Sin model card detallada sobre hiperparámetros, número de tokens ni metodología de evaluación; la reproducibilidad es limitada.
- No apto como modelo generativo: es un reranker, no un LLM de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-qwen3-c153-clean-cross5
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset de fragmentos de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
