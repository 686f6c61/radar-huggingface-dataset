# chunsu1002/qwen3.5-0.8b-rag-gsft2b

## Resumen

`chunsu1002/qwen3.5-0.8b-rag-gsft2b` es un modelo de generación de respuestas para sistemas de recuperación aumentada (RAG), desarrollado por el usuario chunsu1002 como trabajo final del curso "LLM講座2 2026". Se trata de un ajuste fino del modelo `chunsu1002/qwen3.5-0.8b-rag-grpo6-s0028-a050`, que a su vez deriva de la familia Qwen3.5-0.8B. El modelo está especializado en una tarea muy concreta: dado un par pregunta + resultados de búsqueda (chunks de documentación), producir una salida JSON con la forma `{"answer": ..., "chunk_id": ...}`.

La arquitectura subyacente es la de Qwen3.5-0.8B, con 873.438.784 parámetros totales (aproximadamente 0,87 mil millones). Sobre esa base se aplicó un LoRA con rango 16 y alpha 32 sobre las capas de atención y MLP, entrenado durante una época y posteriormente fusionado en los pesos base. El resultado es un modelo denso de tamaño reducido, orientado a entornos con recursos limitados y a tareas de respuesta extractiva sobre contexto recuperado.

Su relevancia radica en que ejemplifica el patrón de ajuste fino especializado sobre modelos pequeños para tareas RAG en japonés, con un pipeline de datos sintéticos generado íntegramente por modelos derivados del propio modelo base, sin intervención humana ni de otros LLM en la creación o selección de datos. La licencia Apache 2.0 facilita su reutilización, aunque las limitaciones de idioma y de dominio son considerables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-0.8B), con LoRA r16/alpha32 fusionado sobre atención y MLP |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo con safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (los datos de entrenamiento son en japonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `chunsu1002/qwen3.5-0.8b-rag-grpo6-s0028-a050` (revisión `fe05e55a`), que a su vez encadena varios ajustes: un SFT inicial (`rag-sft003c`), dos rondas de GRPO (`grpo5` y `grpo6`) y finalmente este SFT adicional. La estructura es idéntica a la de Qwen/Qwen3.5-0.8B. Sobre el modelo de partida se añadió un LoRA nuevo (r16, alpha 32, sobre atención y MLP), se entrenó durante una época y se fusionó en los pesos del modelo de partida.

Los datos de entrenamiento de esta etapa son sintéticos y generados por modelos derivados del propio Qwen3.5-0.8B: un modelo "hacedor de preguntas" (entrenado con LoRA sobre auto-wiki-qa) genera preguntas de primer paso a partir de chunks y nombres de artículos, que se combinan con preguntas de segundo paso de auto-wiki-qa mediante reglas de cadena fijas. La selección de ejemplos se hizo con reglas mecánicas y comparando la respuesta del modelo generador con el nombre del artículo, sin intervención humana ni de otros modelos. El conjunto por época incluye 512 preguntas de dos pasos con material construido a partir del nombre correcto, 2092 con material construido a partir de la salida real del paso de nombres, 387 preguntas de repaso no sí/no, 198 de repaso sí/no y 466 preguntas sí/no generadas por reglas con evidencia en el material. Las fuentes de datos son JEMHopQA (CC BY-SA 4.0), cl-nagoya/auto-wiki-qa (CC BY-SA 4.0) y un conjunto de chunks derivado de Wikipedia japonesa (CC BY-SA 4.0).

## Capacidades

- Generación de respuestas extractivas en formato JSON estricto: `{"answer": ..., "chunk_id": ...}` a partir de una pregunta y un conjunto de resultados de búsqueda.
- Identificación del chunk de evidencia que sustenta la respuesta, una capacidad poco habitual en modelos de este tamaño.
- Manejo de preguntas de dos pasos (composición de dos preguntas encadenadas) y de preguntas de comparación.
- Respuesta a preguntas de tipo sí/no.
- Entrenamiento y evaluación en japonés, sobre dominios de Wikipedia y QA multihop.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de respuestas en un pipeline RAG en japonés: el modelo recibe la pregunta del usuario y los chunks recuperados por el retriever y devuelve la respuesta junto con el identificador del chunk que la respalda, lo que permite citar la fuente de forma automática.
- Sistemas de pregunta-respuesta sobre Wikipedia japonesa: adecuado para dominios enciclopédicos y preguntas de comparación o composición de dos saltos, que son precisamente los tipos presentes en JEMHopQA y auto-wiki-qa.
- Verificación de citas en asistentes documentales: al devolver el `chunk_id`, permite construir interfaces que enlazan cada afirmación con el fragmento exacto de la documentación recuperada.
- Evaluación de retrievers: el modelo puede actuar como juez de si un chunk recuperado contiene la evidencia necesaria para responder, gracias a su entrenamiento con preguntas sí/no y con comparación de respuestas.
- Despliegue en entornos con recursos muy limitados: con menos de 900 millones de parámetros, cabe en GPUs de consumo y en CPU con cuantización, lo que lo hace viable para prototipos y servicios de bajo coste.
- Filtrado y anotación de datasets de QA: puede usarse para generar respuestas de referencia y chunk_id sobre corpus nuevos, siempre que el dominio y el idioma coincidan con los de entrenamiento.
- Componente de un sistema de atención al cliente basado en base de conocimiento: si la base está en japonés y organizada en chunks, el modelo puede devolver respuestas con trazabilidad de la fuente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 1,8 GB solo para pesos (873 M de parámetros), más overhead de activaciones y KV cache; en la práctica, unos 2,5-3,5 GB según longitud de contexto.
- En cuantización de 8 bits, aproximadamente 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16 (RTX 3050, RTX 4060, T4). Para despliegue en producción con concurrencia, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares, así como en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: transformers con safetensors; vLLM y TGI para servir en producción; llama.cpp y Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.5-0.8b-rag-gsft2b | 873 M | no disponible | RAG japonés, salida JSON con chunk_id | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~800 M | no disponible | Generacion general | Apache 2.0 (segun familia Qwen) | Hugging Face |
| Modelos RAG japoneses de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas. La comparación con el modelo base Qwen3.5-0.8B es cualitativa: este ajuste sacrifica generalidad por una tarea muy concreta (respuesta extractiva con cita de chunk en japonés).

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para una tarea y un formato de salida muy específicos; fuera de ese formato su comportamiento puede degradarse de forma notable.
- El idioma de entrenamiento es el japonés; no se documenta soporte para castellano ni para otros idiomas.
- Los datos de entrenamiento son sintéticos y generados por modelos derivados del propio modelo base, sin revisión humana, lo que puede amplificar sesgos y errores del modelo original.
- Riesgo de alucinación: aunque el formato obliga a indicar un `chunk_id`, el modelo podría devolver un identificador que no corresponda realmente a la evidencia.
- No se documentan sesgos específicos, pero al derivar de Qwen3.5-0.8B y de Wikipedia japonesa, hereda los sesgos de ambas fuentes.
- Longitud de contexto no documentada; no se recomienda asumir ventanas largas sin verificación empírica.
- La licencia Apache 2.0 del modelo no cubre necesariamente los datos de entrenamiento (JEMHopQA, auto-wiki-qa y Wikipedia japonesa están bajo CC BY-SA 4.0), lo que puede imponer obligaciones adicionales en determinados usos.
- El modelo tiene 17 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.
- No se publican resultados de evaluación, por lo que el rendimiento real en tareas distintas de las de entrenamiento es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/chunsu1002/qwen3.5-0.8b-rag-gsft2b
- Modelo de partida: https://huggingface.co/chunsu1002/qwen3.5-0.8b-rag-grpo6-s0028-a050
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
