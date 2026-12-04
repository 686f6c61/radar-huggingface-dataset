# Ketech/qwen3.5-0.8b-paired-reader-v8-soup

## Resumen

Ketech/qwen3.5-0.8b-paired-reader-v8-soup es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Ketech. Se trata de un "reader" especializado para tareas de generación aumentada por recuperación (RAG) multi-salto, entrenado sobre salidas de recuperación generadas con un pipeline denominado classifier-free v8_bridge_v2. El modelo está pensado para responder preguntas que requieren combinar información de varios documentos o pasajes, un escenario habitual en sistemas RAG que recuperan evidencias encadenadas.

El modelo conserva la arquitectura multimodal del Qwen3.5-0.8B original (pipeline image-text-to-text) pero ha sido especializado mediante ajuste fino supervisado sobre un conjunto de datasets de QA en japonés, principalmente JEMHopQA, JaQuAD, JSQuAD/JGLUE, NIILC QA y auto-wiki-qa. Con 852.985.920 parámetros (aproximadamente 0,85 mil millones), es un modelo compacto orientado a despliegues con recursos limitados.

Su relevancia radica en ser un ejemplo de especialización de un modelo pequeño y multimodal para una tarea concreta (lectura multi-salto en RAG), con una licencia CC BY-SA 4.0 que hereda las obligaciones de compartir-al-igual de los datasets de entrenamiento. El repositorio tiene un tamaño de 1,7 GB y un número muy reducido de descargas (15), lo que indica que es un experimento de nicho más que un modelo de producción ampliamente validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), basada en Qwen3.5-0.8B |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (los datasets de entrenamiento son mayoritariamente en japones) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), un transformer multimodal de aproximadamente 0,85 mil millones de parámetros con capacidad de procesar imagen y texto. Sobre esta base se realizó un ajuste fino supervisado para convertir el modelo en un "paired multi-hop RAG reader": un componente que, dado un conjunto de pasajes recuperados (pares de evidencias encadenadas), produce la respuesta final.

Los datos de entrenamiento provienen de varios corpus de QA en japonés, todos ellos reformateados y filtrados: JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0), JSQuAD/JGLUE (CC BY-SA 4.0), NIILC QA (CC BY-SA 4.0), auto-wiki-qa (CC BY-SA 4.0, con QA de 2 saltos generado con Qwen/Qwen3.5-0.8B) y fragmentos de Wikipedia en japonés derivados de bumbuboon/llm-course-final-2026 (CC BY-SA 4.0). Las salidas de recuperación sobre las que se entrena proceden de un pipeline "classifier-free v8_bridge_v2". No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y respuesta a preguntas extractivas y generativas.
- Razonamiento multi-salto sobre pasajes recuperados (multi-hop RAG reading).
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text heredado del modelo base).
- Capacidad conversacional (tag conversational en el repositorio).
- Especialización en japonés como idioma principal de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Sistemas RAG multi-salto en japonés: el modelo actúa como lector final que combina dos o más pasajes recuperados para responder preguntas que requieren encadenar evidencias (por ejemplo, preguntas de tipo "¿quién dirigió la película basada en la novela de X?"). Es adecuado por su entrenamiento específico sobre JEMHopQA y auto-wiki-qa.
- Atención al cliente sobre base documental: integrado en un pipeline de recuperación, puede responder consultas que requieren cruzar información de varias secciones de un manual o base de conocimiento, con un coste de inferencia bajo gracias a sus 0,85B parámetros.
- Extracción de respuestas en QA documental japonés: útil para tareas de question answering sobre documentos escaneados o con imágenes, aprovechando la capacidad image-text-to-text heredada del modelo base.
- Prototipado rápido en entornos con recursos limitados: al caber en GPUs de consumo, permite iterar sobre pipelines RAG sin infraestructura dedicada.
- Evaluación de pipelines de recuperación: sirve como lector de referencia para medir la calidad de distintos retrievers (comparar salidas del v8_bridge_v2 con otras configuraciones).
- Investigación académica sobre RAG multi-salto: su licencia CC BY-SA 4.0 y su base de datasets japoneses lo hacen adecuado para experimentos reproducibles en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parámetros en safetensors (fp16/bf16), aproximadamente 1,7 GB solo para los pesos; en cuantización de 8 bits rondaría 0,9 GB y en 4 bits unos 0,5 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4090 y similares con VRAM suficiente.
- Opciones de despliegue: al ser un modelo basado en Qwen3.5 con pesos safetensors, debería poder servirse con frameworks compatibles con la arquitectura Qwen3.5 (vLLM, TGI, transformers). No se confirma soporte de llama.cpp, Ollama o GGUF en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Ketech/qwen3.5-0.8b-paired-reader-v8-soup | 852.985.920 | no disponible | cc-by-sa-4.0 | Fine-tune especializado en RAG multi-salto en japonés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | Modelo generalista multimodal; el fine-tune hereda su arquitectura |
| Otros lectores RAG pequeños (p. ej. fine-tunes de Qwen2.5-0.5B/1.5B) | 0,5-1,5B | no disponible | variable | Alternativas generalistas para lectura RAG; no se dispone de datos comparativos publicados |

No se dispone de datos de rendimiento comparativo publicados en la información proporcionada.

## Limitaciones y advertencias

- Licencia CC BY-SA 4.0: impone obligaciones de atribución y de compartir-al-igual (share-alike) en obras derivadas, lo que puede ser restrictivo para uso comercial propietario.
- Herencia de licencias de los datasets: los datos de entrenamiento incluyen JaQuAD bajo CC BY-SA 3.0 y otros corpus CC BY-SA 4.0, lo que refuerza las obligaciones de atribución.
- Especialización muy estrecha: el modelo está entrenado para lectura multi-salto en japonés; su rendimiento en otros idiomas o tareas generales no está documentado y probablemente sea limitado.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir respuestas no fundamentadas en los pasajes recuperados, especialmente si la evidencia es ambigua o incompleta.
- Idiomas soportados no documentados: aunque el entrenamiento es en japonés, no se especifica el comportamiento en castellano u otros idiomas.
- Contexto máximo no disponible: se desconoce la ventana de contexto efectiva, lo que dificulta planificar pipelines con muchos pasajes.
- Validación limitada: solo 15 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción ni evaluaciones independientes.
- Sin datos de benchmarks: no se puede comparar objetivamente su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Ketech/qwen3.5-0.8b-paired-reader-v8-soup
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de chunks de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
