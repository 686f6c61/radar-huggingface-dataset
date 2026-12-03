# 2tkmpe/llm2026-ruri-reranker-ft-v1

## Resumen

2tkmpe/llm2026-ruri-reranker-ft-v1 es un modelo de reranking (reordenación de resultados de búsqueda) en japonés, obtenido mediante fine-tuning de cl-nagoya/ruri-v3-reranker-310m. Lo desarrolla el usuario 2tkmpe en el contexto del curso "LLM講座2 2026", concretamente como trabajo final centrado en la construcción de un sistema RAG sobre una base de datos de Wikipedia en japonés. Su función es reordenar los resultados de una primera etapa de recuperación (retrieval) para mejorar la precisión del contexto entregado al generador en un pipeline RAG.

El modelo se apoya en la arquitectura ModernBERT, una familia de encoders transformer con attention lineal y contexto extendido, y cuenta con 315.203.329 parámetros totales (aproximadamente 310M, coherente con el nombre del modelo base). Está especializado exclusivamente en japonés y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales más allá de las obligaciones de atribución de los datasets de entrenamiento.

Su relevancia es acotada pero práctica: se trata de un reranker ligero y de dominio específico (japonés, Wikipedia) que puede desplegarse en hardware modesto y que sirve como ejemplo reproducible de fine-tuning de un cross-encoder para RAG. No es un modelo generativo ni un LLM conversacional, sino un componente de ranking dentro de una arquitectura de recuperación en dos etapas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base_model: cl-nagoya/ruri-v3-reranker-310m) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,3 GB |
| Tipo de tarea | reranking / cross-encoder para RAG |
| Modelo base | cl-nagoya/ruri-v3-reranker-310m |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base cl-nagoya/ruri-v3-reranker-310m. ModernBERT es un encoder transformer que incorpora attention lineal, RoPE y mejoras de eficiencia frente a BERT clásico, orientado a tareas de comprensión y ranking. Al ser un reranker, funciona como cross-encoder: recibe pares consulta-pasaje y produce una puntuación de relevancia, en lugar de generar texto.

El fine-tuning se realizó sobre pares consulta-pasaje construidos mecánicamente a partir de varios datasets en japonés: JSQuAD (parte de JGLUE, Yahoo Japan), JaQuAD (Skelter Labs), NIILC QA, JEMHopQA (RIKEN) y auto-wiki-qa (CL Research Group de Nagoya), todos ellos bajo CC BY-SA 4.0. Además, se generaron negativos duros (hard negatives) recuperados de la colección de chunks de Wikipedia distribuida en el dataset bumbuboon/llm-course-final-2026, derivada de Wikipedia japonesa (CC BY-SA 4.0). Todo el procesamiento y el entrenamiento se ejecutaron en Google Colab mediante procesos mecánicos, sin creación ni edición manual de datos, y el autor no redistribuye los datasets. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un reranker).

## Capacidades

- Reranking de pares consulta-pasaje en japonés: puntúa la relevancia de cada pasaje respecto a una consulta para reordenar los resultados de una primera etapa de recuperación.
- Integración en pipelines RAG en dos etapas: pensado para reordenar los resultados del retrieval inicial antes de pasarlos al generador.
- Manejo de negativos duros: el entrenamiento con hard negatives de Wikipedia mejora la discriminación entre pasajes plausibles pero incorrectos.
- Dominio Wikipedia en japonés: especializado en contenido enciclopédico japonés, con posible degradación fuera de ese dominio.
- No es un modelo generativo: no produce texto, no soporta tool calling ni function calling, ni razonamiento multi-paso ni modo thinking.
- No soporta visión, audio ni otras modalidades.
- Multilingüismo: limitado al japonés; no se documenta soporte para otros idiomas.

## Casos de uso

- RAG sobre Wikipedia en japonés: reordenar los chunks recuperados por un retriever (por ejemplo, búsqueda densa o BM25) antes de enviarlos al LLM generador, mejorando la precisión del contexto y reduciendo alucinaciones. Es el caso para el que fue entrenado.
- Atención al cliente en japonés sobre base documental: en un sistema de soporte con base de conocimiento interna, el reranker filtra los pasajes irrelevantes recuperados en la primera etapa y garantiza que el generador reciba los fragmentos correctos.
- Búsqueda interna empresarial en japonés: reordenar resultados de un motor de búsqueda corporativo para priorizar los documentos más relevantes respecto a la consulta del empleado.
- Sistemas de preguntas y respuestas extractivas: dado un corpus de documentos, el modelo puntúa los pasajes candidatos y permite seleccionar el fragmento que contiene la respuesta.
- Evaluación y experimentación docente: sirve como ejemplo reproducible de fine-tuning de un cross-encoder ModernBERT para RAG, útil en cursos y proyectos de investigación sobre recuperación de información.
- Filtrado de contexto en pipelines de generación aumentada con presupuesto de contexto limitado: al reordenar y descartar pasajes de baja puntuación, se reduce el número de tokens enviados al generador y se abarata la inferencia.
- Prototipado en hardware modesto: con 315M parámetros y pesos en safetensors, puede ejecutarse en GPU de consumo para pruebas y desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para los pesos (315M parámetros × 4 bytes), más overhead de activaciones y del tokenizador; en la práctica, entre 2 y 4 GB según el tamaño de lote y la longitud de las secuencias.
- En fp16/bf16: aproximadamente 0,65 GB para los pesos; el consumo total dependerá del lote y de la longitud de los pares consulta-pasaje.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; por ejemplo, RTX 3060, RTX 4060, RTX 4090, A100 o H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 8 GB o más; incluso en configuraciones con 4 GB con cuantización o lotes pequeños.
- Opciones de despliegue: al ser un encoder/cross-encoder, se puede servir con Hugging Face Transformers, Text Embeddings Inference (TEI) o como componente dentro de un pipeline RAG (por ejemplo, con LangChain o LlamaIndex). No es compatible con llama.cpp u Ollama en su formato original, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, del tamaño de lote y de la longitud de los pares de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Tarea |
|---|---|---|---|---|---|
| 2tkmpe/llm2026-ruri-reranker-ft-v1 | 315M | no disponible | ja | Apache 2.0 | Reranking RAG (Wikipedia ja) |
| cl-nagoya/ruri-v3-reranker-310m | ~310M | no disponible | ja | Apache 2.0 | Reranking general en japonés |
| BAAI/bge-reranker-v2-m3 | ~568M | no disponible | multilingüe | Apache 2.0 | Reranking multilingüe |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | ~22M | 512 tokens | en | Apache 2.0 | Reranking en inglés |

El modelo fine-tuneado parte de ruri-v3-reranker-310m y está especializado en el dominio Wikipedia en japonés, por lo que debería superar al modelo base en ese dominio concreto, aunque no se han publicado métricas que lo confirmen. Frente a alternativas multilingües como bge-reranker-v2-m3, ofrece un tamaño menor y un enfoque específico en japonés, a costa de no cubrir otros idiomas.

## Limitaciones y advertencias

- Especialización de dominio: entrenado sobre Wikipedia en japonés y datasets de QA japoneses; su rendimiento puede degradarse en dominios distintos (legal, médico, técnico) o en textos coloquiales.
- Idioma único: solo japonés; no se ha validado su comportamiento en otros idiomas.
- No es un modelo generativo: no puede usarse para generar texto, responder preguntas directamente ni ejecutar tool calling.
- Riesgo de sesgo: los datos de entrenamiento provienen de Wikipedia y de datasets de QA, con los sesgos propios de esas fuentes; no se documenta ninguna mitigación.
- Riesgo de alucinación: al ser un reranker, no genera contenido, pero una puntuación errónea puede introducir pasajes irrelevantes en el contexto del generador y propiciar respuestas incorrectas.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datasets de entrenamiento son CC BY-SA 4.0; conviene revisar las obligaciones de atribución si se redistribuye el modelo o se usa comercialmente, aunque el autor declara que los datos no se redistribuyen.
- Longitud de contexto no documentada: no se especifica la ventana máxima de tokens, lo que limita la planificación de despliegues con pasajes largos.
- Modelo de curso: desarrollado como trabajo final de un curso, sin validación externa ni benchmarks publicados; no se recomienda para producción sin una evaluación previa en el dominio objetivo.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni ONNX en el repositorio, lo que limita su uso en algunos entornos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/2tkmpe/llm2026-ruri-reranker-ft-v1
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JGLUE (Yahoo Japan): https://github.com/yahoojapan/JGLUE
- JaQuAD (Skelter Labs): https://github.com/SkelterLabsInc/JaQuAD
- NIILC QA: https://github.com/mynlp/niilc-qa
- JEMHopQA (RIKEN): https://github.com/aiishii/JEMHopQA
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset de chunks de Wikipedia del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
