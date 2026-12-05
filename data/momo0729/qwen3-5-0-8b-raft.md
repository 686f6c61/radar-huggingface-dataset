# momo0729/qwen3.5-0.8b-raft

## Resumen

qwen3.5-0.8b-raft es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario momo0729. El modelo está especializado en la generación de respuestas de tipo RAG (Retrieval-Augmented Generation) en japonés: recibe una pregunta y un conjunto de documentos recuperados, y devuelve una respuesta corta junto con el identificador del fragmento (chunk_id) que sirve como evidencia. El objetivo es que el modelo produzca salidas estructuradas en JSON con la respuesta y su justificación documental.

El entrenamiento se realizó mediante Retrieval-Augmented Fine-Tuning (RAFT) con LoRA (LoRA+), partiendo de un modelo previamente ajustado (run028) que ya había sido entrenado con JEMHopQA y JSQuAD. Sobre esa base se aplicó una pasada adicional de LoRA y se fusionó el resultado con un factor de interpolación de 0,5 respecto a los pesos de partida. La arquitectura, configuración, tokenizador y plantilla de chat son idénticos al modelo original; solo se modifican los pesos de las capas lineales correspondientes a la parte textual.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones), es un modelo muy pequeño orientado a una tarea concreta de question answering extractivo con evidencia. Su relevancia radica en ser un ejemplo de especialización de un modelo compacto para pipelines RAG en japonés, con licencia Apache-2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) |
| Revision del modelo | 80b0397a7edc6f72c7af59d5ea200c444d5c1a51 |
| Tamano del repo | 33,2 GB |
| Metodo de ajuste | LoRA (LoRA+) con fusion interpolada (W = 0,5) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura, la configuración, el tokenizador y la plantilla de chat de Qwen/Qwen3.5-0.8B. Según la model card, la única modificación estructural respecto al modelo de partida son los pesos de las capas lineales de la parte textual, lo que sugiere que el ajuste se aplicó sobre componentes lineales del transformer. No se detallan en la información disponible el número de capas, la dimensión oculta ni el mecanismo de atención del modelo base.

El entrenamiento siguió el paradigma RAFT: se entrena al modelo para generar, a partir de una pregunta y documentos recuperados, una respuesta breve y el chunk_id de la evidencia en formato JSON. Los datos provienen de JEMHopQA (RIKEN, CC BY-SA 4.0) y JSQuAD/JGLUE (Yahoo Japan, CC BY-SA 4.0), junto con un conjunto de fragmentos distribuidos derivados de Wikipedia en japonés (CC BY-SA 4.0). Para la recuperación se usaron dos subpreguntas generadas por los modelos momo0729/qwen3.5-0.8b-subq y momo0729/qwen3.5-0.8b-sqa, y se seleccionaron únicamente ejemplos en los que todos los fragmentos de evidencia estaban presentes en el contexto. Tras el entrenamiento LoRA se fusionó el delta de pesos multiplicado por 0,5 respecto al punto de partida (nuevo peso = partida + W × (entrenado − partida), W = 0,5).

## Capacidades

- Generación de respuestas extractivas breves a partir de documentos recuperados, en japonés.
- Producción de salidas estructuradas en JSON con la respuesta y el chunk_id de la evidencia.
- Question answering multi-hop sobre documentos, heredado del entrenamiento con JEMHopQA.
- Manejo de preguntas con respuesta sí/no (mapeadas a はい/いいえ durante el entrenamiento).
- Uso dentro de pipelines RAG con contexto compuesto por varios fragmentos, incluyendo distractores.
- Capacidades multilingües: limitadas al japonés según la etiqueta de idioma declarada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Question answering sobre base documental en japonés: el modelo recibe una pregunta y fragmentos recuperados y devuelve la respuesta junto con el chunk_id de evidencia, lo que permite trazabilidad en sistemas RAG corporativos.
- Verificación de respuestas con cita de fuente: al devolver el identificador del fragmento que sustenta la respuesta, facilita auditorías y control de calidad en asistentes documentales.
- Atención al cliente interna sobre manuales y políticas en japonés: integrado en un pipeline de recuperación, responde consultas concretas citando el documento de origen.
- Extracción de respuestas en bases de conocimiento tipo Wikipedia japonesa: adecuado para construir índices de preguntas y respuestas con evidencia enlazada.
- Evaluación de pipelines de recuperación: al exigir que la evidencia esté en el contexto, sirve para medir la calidad del retriever en sistemas RAG japoneses.
- Procesamiento de preguntas multi-hop: preguntas que requieren combinar información de varios fragmentos, con salida estructurada que indica la evidencia utilizada.
- Prototipado de bajo coste: con menos de mil millones de parámetros, permite experimentar con RAFT y RAG en japonés sin grandes recursos de cómputo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 873 millones de parámetros, la inferencia en fp16 requeriría aproximadamente 1,7 GB solo para pesos, y en cuantizaciones de 8 o 4 bits cantidades menores, aunque estos cálculos no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada por el autor; por el tamaño del modelo es plausible en GPUs de consumo, pero no hay datos oficiales.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| momo0729/qwen3.5-0.8b-raft | 873.438.784 | no disponible | Apache-2.0 | RAG / QA extractivo en japones |
| Qwen/Qwen3.5-0.8B (base) | no disponible | no disponible | Apache-2.0 | Modelo generalista |
| momo0729/qwen3.5-0.8b-subq | no disponible | no disponible | no disponible | Generacion de subpreguntas (japones) |
| momo0729/qwen3.5-0.8b-sqa | no disponible | no disponible | no disponible | Respuestas intermedias para busqueda (japones) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para una tarea concreta (respuestas RAG con evidencia en JSON) y no para conversación general ni generación libre.
- Idioma restringido: la etiqueta de idioma declarada es únicamente japonés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: aunque el entrenamiento filtra ejemplos con evidencia presente, el modelo puede generar chunk_id o respuestas no sustentadas en el contexto en casos fuera de distribución.
- Dependencia del retriever: la calidad de las respuestas depende de que los fragmentos recuperados contengan la evidencia necesaria.
- Datos de entrenamiento con licencias CC BY-SA 4.0 (JEMHopQA, JSQuAD, Wikipedia japonesa): deben respetarse las obligaciones de atribución y compartir igual derivadas de esas licencias, aunque los pesos del modelo se distribuyan bajo Apache-2.0.
- Sin datos publicados de benchmarks, contexto máximo ni cuantizaciones: la evaluación en producción requiere pruebas propias.
- Repositorio de gran tamaño (33,2 GB) para un modelo de menos de mil millones de parámetros, lo que puede complicar su descarga y almacenamiento.
- Autor individual sin métricas de adopción (0 likes, 175 descargas en el momento de la consulta): menor garantía de mantenimiento y soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/momo0729/qwen3.5-0.8b-raft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de subpreguntas: https://huggingface.co/momo0729/qwen3.5-0.8b-subq
- Modelo de respuestas intermedias: https://huggingface.co/momo0729/qwen3.5-0.8b-sqa
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JGLUE / JSQuAD: https://github.com/yahoojapan/JGLUE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Referencia académica: Ishii et al., "JEMHopQA: Dataset for Japanese Explainable Multi-Hop Question Answering", LREC-COLING 2024.
