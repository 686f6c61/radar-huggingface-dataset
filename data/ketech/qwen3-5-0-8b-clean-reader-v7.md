# Ketech/qwen3.5-0.8b-clean-reader-v7

## Resumen

Ketech/qwen3.5-0.8b-clean-reader-v7 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Ketech, orientado especificamente a tareas de lectura comprensiva dentro de pipelines de generacion aumentada por recuperacion (RAG). El modelo esta entrenado para responder preguntas de multiples saltos (multi-hop) y preguntas humanas sobre contextos documentales, con un enfasis explicito en evitar fugas de informacion (leak-free), es decir, que el modelo no aproveche atajos artificiales del conjunto de entrenamiento. Con 852.985.920 parametros totales (aproximadamente 0,85 mil millones), se posiciona como un modelo compacto pensado para despliegues con recursos limitados.

El modelo se distribuye en formato safetensors y su pipeline declarado es image-text-to-text, lo que sugiere capacidad de procesar entradas multimodales (imagen y texto), aunque la model card no detalla las capacidades de vision. El entrenamiento se apoya en un conjunto de datasets japoneses de control de calidad de lectura (JEMHopQA, JaQuAD, JSQuAD/JGLUE, NIILC QA, auto-wiki-qa y fragmentos de Wikipedia en japones), lo que indica una orientacion clara hacia el idioma japones, aunque los idiomas soportados no se declaran explicitamente en la informacion disponible.

La relevancia actual del modelo radica en su enfoque especializado: en lugar de ser un modelo generalista, se ha optimizado para una tarea concreta (lectura RAG multi-hop) con un tamano reducido que permite su ejecucion en hardware modesto. La licencia cc-by-sa-4.0, heredada de los datasets de entrenamiento, impone condiciones de comparticion igual para usos derivados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles no disponibles) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datasets de entrenamiento en japones) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17), por lo que hereda la arquitectura transformer del modelo base. La model card no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO. El pipeline declarado es image-text-to-text, lo que implica que el modelo base incorpora algun componente de procesamiento de imagen, aunque no se especifica como se ha ajustado esa capacidad en este fine-tune.

El entrenamiento se ha realizado sobre una mezcla de datasets japoneses de control de calidad de lectura: JEMHopQA (multi-hop), JaQuAD (comprension de articulos), JSQuAD/JGLUE (comprension lectora), NIILC QA (preguntas y respuestas), auto-wiki-qa (QA encadenado de 2 saltos generado con el propio Qwen3.5-0.8B en modo 0-shot y filtrado) y fragmentos de Wikipedia en japones. Todos los datasets fueron filtrados y reformateados para el entrenamiento. La innovacion principal declarada es el caracter "leak-free" del conjunto de entrenamiento, orientado a que el modelo aprenda a razonar sobre el contexto recuperado en lugar de memorizar patrones de respuesta.

## Capacidades

- Generacion de texto y respuesta a preguntas sobre contextos documentales (lectura comprensiva).
- Razonamiento multi-hop: capacidad de encadenar informacion de multiples pasajes para responder una pregunta.
- Preguntas y respuestas humanas (QA) sobre documentos en japones.
- Procesamiento image-text-to-text segun el pipeline declarado (no se detallan las capacidades de vision).
- Integracion en pipelines RAG como modelo lector (reader).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: orientado a multi-hop, pero sin detalles de agentes.
- Capacidades multilingues: no disponibles (entrenamiento centrado en japones).
- Capacidades especiales (thinking mode, audio, etc.): no disponibles.

## Casos de uso

- Atencion al cliente automatizada sobre base documental: el modelo puede recibir pasajes recuperados de una base de conocimiento y responder preguntas del usuario citando la informacion relevante, gracias a su entrenamiento especifico en lectura comprensiva.
- Sistemas RAG multi-hop para soporte tecnico: cuando una respuesta requiere combinar informacion de dos o mas documentos (por ejemplo, una politica y un procedimiento), el modelo esta entrenado para encadenar esa informacion.
- Busqueda documental en japonés: dado su entrenamiento con datasets japoneses (JEMHopQA, JaQuAD, JSQuAD), es adecuado para responder preguntas sobre corpus en japones.
- Extraccion de respuestas en pipelines de QA sobre Wikipedia: el modelo puede actuar como lector final que sintetiza la respuesta a partir de fragmentos recuperados de articulos.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parametros, puede ejecutarse en GPUs de consumo o incluso en CPU con cuantizacion, lo que lo hace viable para prototipos y entornos edge.
- Evaluacion de calidad de recuperacion: al ser un lector especializado, puede usarse para medir si los pasajes recuperados contienen la informacion necesaria para responder, como componente de evaluacion de un sistema RAG.
- Generacion de conjuntos de datos de QA sinteticos: su entrenamiento en QA multi-hop permite utilizarlo para generar pares pregunta-respuesta sobre documentos, aunque con supervision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 852.985.920 parametros, en precision FP16 requiere aproximadamente 1,7 GB de pesos; en cuantizacion de 8 bits, alrededor de 0,9 GB; en 4 bits, aproximadamente 0,5 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna (GTX 1650 en adelante con cuantizacion).
- Opciones de despliegue: al ser safetensors con arquitectura Qwen, es compatible con vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion) y Transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Ketech/qwen3.5-0.8b-clean-reader-v7 | 852.985.920 | no disponible | cc-by-sa-4.0 | RAG reader multi-hop (japones) |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | Apache-2.0 | Modelo generalista multimodal |
| Otros fine-tunes de Qwen3.5-0.8B | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datasets japoneses, puede presentar sesgos culturales y linguisticos propios de esas fuentes.
- Riesgo de alucinacion: como todo modelo generativo, puede producir respuestas no sustentadas en el contexto, aunque su entrenamiento "leak-free" busca mitigarlo.
- Limitaciones de contexto o idioma: los idiomas soportados no se declaran; el entrenamiento se centra en japones, por lo que el rendimiento en castellano u otros idiomas es incierto.
- Restricciones de licencia: la licencia cc-by-sa-4.0 exige atribucion y compartir igual las obras derivadas, lo que puede limitar su uso en productos propietarios sin liberar el codigo o los derivados.
- Caveat para produccion: el modelo tiene solo 20 descargas y 0 likes, sin validacion externa ni benchmarks publicados; se recomienda evaluacion propia antes de desplegarlo.
- El pipeline image-text-to-text sugiere capacidades multimodales, pero no se detalla como se han ajustado ni si funcionan correctamente tras el fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/Ketech/qwen3.5-0.8b-clean-reader-v7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- NIILC QA: https://github.com/mynlp/niilc-qa
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de fragmentos de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
