# 2tkmpe/llm2026-ans-v9-soup-a50

## Resumen

`2tkmpe/llm2026-ans-v9-soup-a50` es un modelo de generacion de respuestas para RAG (retrieval-augmented generation) en japones, desarrollado por el usuario 2tkmpe como proyecto final del curso "LLM講座2 2026". Se construye sobre el modelo base `Qwen/Qwen3.5-0.8B` (revision `2fc06364715b967f1860aea9cf38778875588b17`) mediante dos LoRA independientes entrenadas y fusionadas, seguidas de un model soup (promedio de pesos) al 50/50 entre los checkpoints `ans_v5_soup_ac4_best` y `ans_v9_fresh`.

El modelo esta especializado en responder preguntas a partir de contextos recuperados de una base de datos de Wikipedia en japones. Su proposito es servir como componente generador en un pipeline RAG: recibe contexto recuperado y una pregunta, y produce una respuesta. No es un modelo generalista, sino un ajuste fino de tarea especifica sobre una base pequena.

Con 873 millones de parametros y licencia Apache-2.0, su interes practico radica en que demuestra un flujo completo de adaptacion (LoRA + merge + soup) sobre un modelo pequeno de la familia Qwen3.5, reproducible en Google Colab. Es relevante como referencia para quienes quieran montar un generador RAG en japones de bajo coste, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B); no se detalla en la model card |
| Parametros totales | 873.438.784 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan GGUF ni otras) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,8 mil millones de parametros. La model card no describe la arquitectura interna (atencion, capas, etc.) ni la longitud de contexto nativa; solo se indica el modelo base y su revision. El modelo final se obtiene por adaptacion LoRA sobre ese base y posterior fusion de pesos.

El entrenamiento se realizo sobre datos japoneses de QA y contextos de Wikipedia, todos reformateados mecanicamente en prompts de RAG: JSQuAD, JaQuAD, NIILC QA, JEMHopQA (con preguntas sinteticas de comparacion por reglas), auto-wiki-qa (con preguntas multi-hop bridge por reglas) y chunks de Wikipedia distribuida usados como contexto recuperado sin modificar el texto. Todo el procesamiento, entrenamiento e integracion se hizo en Google Colab con procesamiento mecanico, sin creacion ni edicion manual de datos. No se indica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO. La innovacion tecnica destacable es el uso de model soup (promedio de pesos) entre dos LoRA fusionadas para combinar sus capacidades.

## Capacidades

- Generacion de respuestas a partir de contexto recuperado (RAG) en japones.
- Respuesta a preguntas de tipo extractivo y de comparacion (derivadas de JSQuAD, JaQuAD, NIILC QA, JEMHopQA).
- Razonamiento multi-hop de tipo bridge sobre contextos de Wikipedia (auto-wiki-qa).
- Manejo de contextos de chunks de Wikipedia como entrada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning general: no disponible (solo multi-hop dentro de RAG).
- Capacidades multilingues: limitadas al japones segun la model card.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Generador de respuestas en un pipeline RAG sobre Wikipedia en japones: el modelo recibe chunks recuperados y la pregunta, y produce la respuesta; es su proposito declarado y el escenario para el que fue entrenado.
- Asistente de consulta documental interna en japones: usando el modelo como capa de generacion tras un retriever, responde preguntas sobre manuales o bases de conocimiento con contexto acotado.
- Preguntas multi-hop sobre entidades japonesas: aprovecha el entrenamiento con preguntas bridge para responder cuestiones que requieren combinar dos hechos del contexto.
- Preguntas de comparacion: el ajuste con preguntas sinteticas de comparacion (JEMHopQA) lo hace adecuado para consultas del tipo "que diferencia hay entre X e Y" dentro del contexto recuperado.
- Prototipado de bajo coste en Colab: al ser un modelo de 0,8B con licencia Apache-2.0, permite iterar rapidamente en entornos con recursos limitados.
- Base para nuevos ajustes LoRA: sirve como punto de partida o como referencia de flujo (LoRA + merge + soup) para experimentos academicos de adaptacion.
- Evaluacion de pipelines RAG: util como generador controlado para medir la calidad de la recuperacion, ya que su comportamiento esta acotado a la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parametros, en fp16 requiere aproximadamente 1,8 GB de pesos; en cuantizacion de 8 bits alrededor de 0,9 GB, y en 4 bits alrededor de 0,5 GB (estimaciones a partir del numero de parametros; no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante, e incluso inferiores con cuantizacion).
- Opciones de despliegue: al publicarse solo en safetensors, requiere frameworks que carguen pesos Hugging Face (transformers, vLLM, TGI). Para llama.cpp u Ollama habria que convertir a GGUF, conversion no publicada por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ans-v9-soup-a50 | 873 M | no disponible | RAG QA en japones (LoRA + soup) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Alternativas de QA japones pequeñas | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otros modelos de la misma tarea no esta disponible en la informacion proporcionada; el unico punto de referencia claro es su modelo base.

## Limitaciones y advertencias

- Modelo especializado en RAG sobre Wikipedia en japones; su rendimiento fuera de ese dominio no esta documentado.
- Idioma limitado al japones segun la model card.
- Longitud de contexto no documentada; no se debe asumir una ventana amplia.
- Riesgo de alucinacion: al ser un modelo pequeno (0,8B) ajustado para responder a partir de contexto, puede generar respuestas no sustentadas si el contexto es insuficiente; no se han publicado evaluaciones de fidelidad.
- Sesgos: no documentados por el autor; los datos de entrenamiento (Wikipedia y datasets de QA) pueden introducir sesgos propios.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datasets de entrenamiento son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas; conviene revisar la compatibilidad antes de un uso comercial.
- Los datos no se redistribuyen; el modelo se distribuye solo como pesos.
- Solo se publican pesos en safetensors; no hay versiones GGUF ni cuantizadas oficiales.
- Proyecto academico con 29 descargas y 0 likes; no hay evidencia de validacion en produccion ni de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/2tkmpe/llm2026-ans-v9-soup-a50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Chunks de Wikipedia distribuida: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
