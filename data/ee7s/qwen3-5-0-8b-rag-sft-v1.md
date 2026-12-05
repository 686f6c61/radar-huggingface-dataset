# ee7s/qwen3.5-0.8b-rag-sft-v1

## Resumen

`ee7s/qwen3.5-0.8b-rag-sft-v1` es un ajuste fino (SFT) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ee7s en Hugging Face. El modelo está especializado en tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, según se deduce de los conjuntos de datos de entrenamiento empleados (JEMHopQA, JSQuAD/JGLUE, NIILC QA y chunks de Wikipedia japonesa). Con 873 millones de parámetros en formato safetensors, se posiciona como un modelo compacto orientado a responder preguntas a partir de contexto recuperado.

El modelo hereda la arquitectura del Qwen3.5-0.8B, aunque la información proporcionada no detalla las características técnicas de dicha arquitectura base. Su relevancia radica en que demuestra el uso de un modelo pequeño (sub-1B) para tareas RAG específicas de dominio lingüístico, lo que permite despliegues en hardware modesto. La licencia es CC BY-SA 4.0, condicionada por las licencias de los datasets de entrenamiento, todos ellos bajo la misma licencia.

La información disponible es limitada: no se especifican idiomas soportados, pipeline, ni detalles sobre el proceso de entrenamiento más allá de los datasets. El repositorio tiene 8.0 GB, lo que sugiere la presencia de múltiples formatos de pesos además de safetensors, aunque no se confirma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B; detalles no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE según los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado con datos en japonés según los datasets) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del Qwen/Qwen3.5-0.8B, un transformer de 873 millones de parámetros. No se dispone de información detallada sobre la arquitectura interna del modelo base (número de capas, dimensiones, mecanismos de atención) en la documentación proporcionada. El ajuste se realizó sobre cuatro conjuntos de datos, todos ellos bajo licencia CC BY-SA 4.0:

- **JEMHopQA**: dataset de preguntas y respuestas con razonamiento multi-hop, filtrado y reformateado mecánicamente para entrenamiento RAG.
- **JSQuAD / JGLUE**: benchmark de comprensión lectora en japonés, también filtrado y reformateado.
- **Chunks de Wikipedia japonesa** (`bumbuboon/llm-course-final-2026`): fragmentos derivados de Wikipedia en japonés.
- **NIILC QA**: dataset de preguntas y respuestas del Instituto Nacional de Informática de Japón.

No se especifican el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. La naturaleza de los datos sugiere un entrenamiento orientado a tareas de question answering extractivo y generativo sobre contexto recuperado, con énfasis en el idioma japonés.

## Capacidades

- Generación de texto y respuesta a preguntas basada en contexto recuperado (RAG).
- Razonamiento multi-hop sobre documentos, gracias al entrenamiento con JEMHopQA.
- Comprensión lectora en japonés, derivada de JSQuAD/JGLUE.
- Respuesta a preguntas sobre fragmentos de Wikipedia en japonés.
- Capacidades multilingües: no confirmadas; el entrenamiento se centra en japonés.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente, aunque el entrenamiento con JEMHopQA sugiere cierta capacidad de razonamiento multi-hop.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- **Sistemas de pregunta-respuesta sobre Wikipedia en japonés**: el modelo puede recibir un contexto recuperado (chunks de Wikipedia) y generar una respuesta fundamentada, aprovechando su entrenamiento específico con fragmentos de Wikipedia japonesa y datasets de QA.
- **Asistentes de atención al cliente en japonés con base documental**: integrado en un pipeline RAG, el modelo puede responder consultas de usuarios a partir de una base de conocimiento interna, gracias a su ajuste en comprensión lectora y QA extractivo.
- **Búsqueda semántica con generación de respuestas**: combinado con un retriever (por ejemplo, embeddings de Qwen), el modelo puede sintetizar respuestas a partir de los documentos recuperados, reduciendo la necesidad de un modelo mayor.
- **Extracción de respuestas en documentos largos**: su entrenamiento con JSQuAD/JGLUE lo hace adecuado para tareas de lectura comprensiva donde se debe localizar y extraer información concreta de un texto.
- **Prototipado rápido de pipelines RAG en hardware modesto**: al ser un modelo de 0.8B, puede desplegarse en GPUs de consumo (ver sección de hardware) para experimentación y desarrollo de sistemas RAG antes de escalar a modelos mayores.
- **Evaluación de calidad de recuperación**: el modelo puede usarse como componente de un sistema de evaluación para medir si los documentos recuperados contienen la información necesaria para responder una pregunta, dado su entrenamiento en QA sobre contexto.
- **Generación de datasets sintéticos de QA en japonés**: el modelo puede generar pares pregunta-respuesta a partir de documentos, útiles para aumentar datos de entrenamiento en proyectos de NLP en japonés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 873M parámetros, en FP16 requiere aproximadamente 1.7 GB de VRAM solo para los pesos; en cuantización de 8 bits, ~0.9 GB; en 4 bits, ~0.5 GB. El repositorio de 8.0 GB sugiere que puede contener múltiples formatos, pero no se confirma.
- **GPU recomendadas**: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en cuantización 4-bit u 8-bit. Para FP16, se recomienda al menos 4 GB (por ejemplo, GTX 1650, RTX 3050). Para mayor throughput, RTX 4090, A100 o H100.
- **¿Cabe en GPU de consumo?**: sí, en GPUs como RTX 3060, RTX 4060, RTX 4090, e incluso en iGPUs con suficiente memoria compartida en cuantización agresiva.
- **Opciones de despliegue**: llama.cpp, Ollama, vLLM, TGI, transformers con accelerate. No se confirma qué formatos están disponibles en el repositorio, pero el tamaño de 8.0 GB sugiere que podría incluir GGUF además de safetensors.
- **Latencia y throughput estimados**: no disponibles. Para un modelo de 0.8B, se espera un throughput alto (cientos de tokens por segundo en GPUs modernas), pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| ee7s/qwen3.5-0.8b-rag-sft-v1 | 873M | no disponible | CC BY-SA 4.0 | RAG en japonés | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0.8B | no disponible | Apache-2.0 | Propósito general | Hugging Face |
| Modelos RAG japoneses de tamaño similar | no disponible | no disponible | no disponible | RAG | no disponible |

No se dispone de información sobre benchmarks comparativos ni sobre otros modelos RAG específicos para japonés de tamaño similar en la documentación proporcionada. La comparación principal es con su modelo base, que tiene una licencia más permisiva (Apache-2.0) y no está especializado en RAG.

## Limitaciones y advertencias

- **Sesgos conocidos**: no documentados explícitamente, pero al entrenarse con Wikipedia en japonés y datasets de QA, puede heredar sesgos presentes en esas fuentes.
- **Riesgo de alucinación**: como todo modelo generativo, puede producir respuestas no fundamentadas en el contexto, especialmente si el contexto recuperado es irrelevante o insuficiente.
- **Limitaciones de contexto o idioma**: el entrenamiento se centra en japonés; su rendimiento en otros idiomas no está confirmado y probablemente sea inferior. La longitud de contexto no está especificada.
- **Restricciones de licencia para uso comercial**: la licencia CC BY-SA 4.0 permite uso comercial, pero exige atribución y compartir bajo la misma licencia las obras derivadas. Esto puede ser problemático para productos propietarios que no quieran liberar sus adaptaciones. Además, los datasets de entrenamiento imponen la misma licencia, lo que refuerza esta restricción.
- **Caveats para producción**: el modelo es un ajuste fino de un modelo base con licencia Apache-2.0, pero el resultado se distribuye bajo CC BY-SA 4.0. No se especifican los términos exactos de la licencia del modelo base en la model card, aunque se menciona Apache-2.0. Se recomienda verificar la compatibilidad de licencias antes de un despliegue comercial.
- **Falta de documentación**: no se detallan los hiperparámetros de entrenamiento, la composición exacta del dataset, ni evaluaciones de calidad, lo que dificulta estimar su rendimiento real.

## Enlaces

- [Hugging Face: ee7s/qwen3.5-0.8b-rag-sft-v1](https://huggingface.co/ee7s/qwen3.5-0.8b-rag-sft-v1)
- [Modelo base: Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [JEMHopQA](https://github.com/aiishii/JEMHopQA)
- [JSQuAD / JGLUE](https://github.com/yahoojapan/JGLUE)
- [NIILC QA](https://github.com/mynlp/niilc-qa)
- [Dataset de chunks: bumbuboon/llm-course-final-2026](https://huggingface.co/datasets/bumbuboon/llm-course-final-2026) (enlace inferido del nombre, no confirmado en la model card)
- [Licencia CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
