# FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4

## Resumen

qwen3.5-0.8b-llm2026-sft-v4 es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-0.8B, desarrollado por el usuario FujiwaraAyumu para el proyecto final del curso "LLM講座2 2026". El objetivo concreto es mejorar la precision de un sistema RAG (generacion aumentada por recuperacion) que trabaja sobre la Wikipedia en japones, generando respuestas a partir de un conjunto de fragmentos documentales recuperados previamente.

Se trata de un modelo pequeno, con 873.438.784 parametros (aproximadamente 0,87 mil millones), derivado de la familia Qwen3.5 y especializado en responder preguntas en japones apoyandose en contexto documental. El entrenamiento parte de un ajuste anterior del mismo autor (qwen3.5-0.8b-llm2026-sft-v2y, privado) y utiliza exclusivamente datos de preguntas y respuestas en japones: JEMHopQA, NIILC QA, JSQuAD/JGLUE, JaQuAD y auto-wiki-qa.

Su relevancia es acotada y practica: demuestra como un modelo de menos de mil millones de parametros puede especializarse en una tarea de respuesta extractiva con citas de fragmentos (chunk_id) mediante SFT sobre datos sinteticos y academicos. No es un modelo de proposito general, sino un componente de un pipeline RAG japones con formato de salida JSON controlado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino completo de 24 capas y normalizacion final |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B base, un transformer denso de 24 capas. El ajuste fino se aplico sobre los pesos de las 24 capas del modelo de lenguaje y la normalizacion final; no se utilizo LoRA ni se modificaron las partes de vision, los embeddings de vocabulario (compartidos con la capa de salida), los pesos MTP, la configuracion, el tokenizer ni la plantilla de chat, que permanecen identicos al modelo original. El entrenamiento parte del checkpoint qwen3.5-0.8b-llm2026-sft-v2y del mismo autor.

El dataset de SFT consta de 5698 filas construidas de forma mecanica a partir de JEMHopQA, NIILC QA, JSQuAD/JGLUE, JaQuAD y auto-wiki-qa (todos con licencias CC BY-SA). Para cada pregunta se recuperaron los 30 fragmentos mejor puntuados mediante busqueda hibrida (BM25 combinado con cl-nagoya/ruri-v3-310m mediante RRF) y se reordenaron con cl-nagoya/ruri-v3-reranker-310m, conservando los 10 primeros como material de contexto. La salida de entrenamiento es un JSON con la respuesta en su grafia original y el chunk_id de evidencia. Solo se usaron preguntas cuya respuesta aparecia literalmente en los fragmentos. Se incluyen preguntas multi-salto construidas combinando pares de auto-wiki-qa, preguntas de comparacion de anos y preguntas YES/NO de JEMHopQA. La perdida se calculo unicamente sobre la parte de salida, con learning rate 1e-05, una epoca y actualizacion cada 16 filas. La plantilla de chat se aplico sin modo thinking.

## Capacidades

- Generacion de respuestas en japones condicionadas a un conjunto de fragmentos documentales proporcionados en el prompt.
- Produccion de salida estructurada en JSON con la respuesta y el identificador del fragmento de evidencia (chunk_id).
- Razonamiento multi-salto sobre documentos: preguntas encadenadas donde la respuesta de una pregunta identifica el articulo de la siguiente.
- Preguntas de comparacion (por ejemplo, comparacion de anos entre dos articulos) y preguntas YES/NO.
- Respuesta extractiva con atribucion a la fuente dentro del contexto recuperado.
- No dispone de modo thinking en la plantilla empleada (chat template sin thinking).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Pipeline RAG sobre Wikipedia en japones: el modelo recibe los 10 fragmentos reordenados por un reranker y devuelve la respuesta junto con el chunk_id de evidencia, integrandose directamente en la arquitectura para la que fue entrenado.
- Sistemas de pregunta-respuesta con atribucion: al devolver el identificador del fragmento fuente, permite construir interfaces que enlazan cada respuesta a su pasaje de origen, util para verificacion humana.
- Preguntas multi-salto en dominios enciclopedicos: el entrenamiento con preguntas encadenadas de auto-wiki-qa le permite resolver consultas donde la respuesta exige recorrer dos articulos relacionados.
- Comparacion de datos factuales: preguntas del tipo "que es mas antiguo" o "en que ano ocurrio" sobre pares de articulos, gracias al entrenamiento con preguntas de comparacion de anos.
- Filtrado y validacion de respuestas en entornos academicos: su tamano reducido (menos de mil millones de parametros) permite desplegarlo en hardware modesto para experimentos de evaluacion de pipelines RAG.
- Prototipado de asistentes documentales en japones: como componente de generacion de bajo coste en entornos con recursos limitados, siempre que el contexto se limite a fragmentos recuperados.
- Verificacion YES/NO sobre afirmaciones respaldadas por documentos, aprovechando las preguntas booleanas de JEMHopQA incluidas en el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2 y 3 GB.
- Cuantizacion a 8 bits: alrededor de 1 GB de pesos; a 4 bits: alrededor de 0,5 GB. No se documentan ficheros GGUF publicados en el repositorio.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPUs con 4 GB de VRAM en cuantizacion.
- Despliegue posible con vLLM, TGI, transformers y llama.cpp/Ollama si se generan conversiones GGUF (no incluidas en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| qwen3.5-0.8b-llm2026-sft-v4 | 873 M | no disponible | ja | Apache-2.0 | SFT para RAG japones con salida JSON y chunk_id |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | multilingue | Apache-2.0 | Modelo base de proposito general |
| cl-nagoya/ruri-v3-310m | 310 M | no disponible | ja | no disponible | Recuperacion/embedding japones (usado en el pipeline) |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | ja | no disponible | Reranking japones (usado en el pipeline) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado: solo responde en japones y esta disenado para RAG sobre fragmentos documentales; su comportamiento fuera de ese formato no esta garantizado.
- Entrenado con datos derivados de Wikipedia y conjuntos academicos (CC BY-SA); las respuestas pueden heredar sesgos y errores de esas fuentes.
- Riesgo de alucinacion: aunque el entrenamiento exige citar un chunk_id, el modelo puede generar respuestas o identificadores incorrectos si el contexto no contiene la evidencia.
- Solo se usaron preguntas cuya respuesta aparecia literalmente en los fragmentos, lo que puede limitar la generalizacion a respuestas parafraseadas o inferidas.
- No dispone de modo thinking; no se documentan capacidades de razonamiento extendido, tool calling ni agentes.
- La licencia del modelo es Apache-2.0, pero los datos de entrenamiento tienen licencias CC BY-SA 3.0/4.0, lo que conviene revisar antes de un uso comercial.
- El checkpoint intermedio del que parte (sft-v2y) es privado, lo que dificulta la reproducibilidad completa del entrenamiento.
- Repositorio con muy poca traccion (124 descargas, 0 likes) y sin evaluacion publica; no debe considerarse un modelo validado para produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/FujiwaraAyumu/qwen3.5-0.8b-llm2026-sft-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- NIILC QA: https://github.com/mynlp/niilc-qa
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
