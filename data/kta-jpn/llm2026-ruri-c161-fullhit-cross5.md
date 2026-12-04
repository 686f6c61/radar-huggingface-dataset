# Kta-jpn/llm2026-ruri-c161-fullhit-cross5

## Resumen

llm2026-ruri-c161-fullhit-cross5 es un modelo de reranking (reordenación de candidatos) en japonés, desarrollado por el usuario Kta-jpn, que parte del modelo cl-nagoya/ruri-v3-reranker-310m mediante un ajuste fino supervisado. No se trata de un modelo generativo de propósito general, sino de un cross-encoder especializado en puntuar pares consulta-documento para tareas de recuperación de información. Cuenta con 315.203.329 parámetros totales y se distribuye como pesos fusionados en formato safetensors, con un tamaño de repositorio de 0,6 GB.

El modelo se presenta como una variante orientada a maximizar la tasa de acierto ("100%-hit") en un pipeline de competición, entrenada sobre un conjunto derivado de corpus de control de calidad y comprensión lectora en japonés: NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos de Wikipedia japonesa, además de datos sintéticos generados con Qwen/Qwen3.5-0.8B. La arquitectura declarada es ModernBERT, heredada del modelo base de 310M parámetros.

Su relevancia es acotada y muy específica: resulta útil para equipos que construyan sistemas de búsqueda o RAG en japonés y necesiten una segunda etapa de reordenación ligera y desplegable en hardware modesto. La licencia CC BY-SA 4.0 y la falta de una model card detallada sobre evaluación limitan su adopción en producción sin una validación propia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder de reranking) |
| Parámetros totales | 315.203.329 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización a GGUF/ONNX no publicada) |
| Idiomas soportados | no disponible (los datos de entrenamiento son mayoritariamente en japonés) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (pesos fusionados, sin adapter_config.json) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT, la arquitectura de encoder transformer modernizada que incorpora atención con rotatory positional embeddings, alternancia de atención local y global, y activaciones GeGLU. Al ser un cross-encoder, procesa conjuntamente la consulta y el documento candidato y emite una puntuación de relevancia, en lugar de generar texto. Los pesos se publican fusionados, es decir, el ajuste fino se ha integrado en el modelo base y no se distribuye como adaptador PEFT separado.

El entrenamiento se realizó sobre un pipeline de competición que combina varios corpus japoneses de QA y comprensión lectora (NIILC QA, auto-wiki-qa, JaQuAD, JSQuAD/JGLUE, JEMHopQA, TyDi QA y fragmentos de Wikipedia japonesa), todos ellos filtrados y reformateados, más datos sintéticos autogenerados con Qwen/Qwen3.5-0.8B. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO; para un reranker, lo habitual sería entrenamiento supervisado con pares positivos y negativos, pero este extremo no está confirmado.

## Capacidades

- Reordenación de candidatos (reranking) para recuperación de información en japonés: puntúa pares consulta-documento.
- Segunda etapa de pipelines RAG: refina los resultados de un retriever de primera fase (p. ej. BM25 o embeddings densos).
- Puntuación de relevancia para pregunta-respuesta extractiva y de comprensión lectora, dado el origen de sus datos de entrenamiento.
- Manejo de pares consulta-pasaje de longitud moderada, propio de un encoder de 310M.
- No es un modelo generativo: no produce texto, no soporta tool calling, no ejecuta razonamiento multi-paso ni dispone de modo thinking.
- Capacidades multilingües: no disponibles; el entrenamiento es esencialmente monolingüe en japonés.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Reordenación en motores de búsqueda japoneses: tras una primera fase de recuperación con BM25 o embeddings, el modelo puntúa los 50-100 candidatos y reordena por relevancia; su tamaño de 310M permite ejecutarlo en CPU o GPU pequeña con latencia baja.
- Segunda etapa de RAG en japonés: en un pipeline de generación aumentada, se recuperan fragmentos de Wikipedia o documentación interna y este reranker selecciona los más pertinentes antes de pasarlos al modelo generador, reduciendo el contexto irrelevante.
- Sistemas de preguntas y respuestas sobre corpus documentales: dado su entrenamiento con NIILC QA, JEMHopQA y JSQuAD, encaja en la selección del pasaje que contiene la respuesta.
- Filtrado de resultados en atención al cliente: para bases de conocimiento japonesas, reordena artículos candidatos antes de mostrarlos a un agente o a un chatbot.
- Evaluación y anotación de datasets de recuperación: puede usarse como scorer automático para medir la relevancia de pares consulta-documento en conjuntos de validación.
- Prototipado académico y competiciones: su origen es un pipeline de competición, por lo que sirve como baseline reproducible para tareas de QA y recuperación en japonés.
- Despliegue en entornos con recursos limitados: al ocupar 0,6 GB en safetensors, cabe en instancias CPU y en GPUs de consumo para inferencia por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB (315M parámetros × 4 bytes); en fp16/bf16, alrededor de 0,65 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobradamente suficientes y permiten lotes grandes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU dedicada moderna, e incluso en CPU para lotes moderados.
- Opciones de despliegue: al ser un encoder de la familia ModernBERT, puede servirse con Transformers, Text Embeddings Inference (TEI), ONNX Runtime o vLLM (soporte de encoders según versión); no se han publicado pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU y aceptable en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| llm2026-ruri-c161-fullhit-cross5 | 315M | no disponible | Reranking japonés | CC BY-SA 4.0 | Hugging Face (30 descargas) |
| cl-nagoya/ruri-v3-reranker-310m (modelo base) | ~310M | no disponible | Reranking japonés | no disponible en esta ficha | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568M | 8.192 tokens | Reranking multilingüe | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint es un ajuste fino del mismo, por lo que comparte arquitectura y tamaño y difiere únicamente en los pesos y en los datos de ajuste. Frente a bge-reranker-v2-m3, la alternativa de referencia multilingüe, este modelo es más pequeño y monolingüe en japonés, pero su licencia CC BY-SA 4.0 impone obligaciones de compartir igual que la alternativa Apache 2.0 no exige. No se dispone de datos de rendimiento comparativo para respaldar qué modelo es superior en tareas japonesas.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generación de código, matemáticas ni razonamiento; solo puntúa pares consulta-documento.
- Sesgos conocidos: no documentados; al entrenarse sobre corpus japoneses de QA y Wikipedia, puede favorecer estilos de documento enciclopédicos o de examen y penalizar registros coloquiales o técnicos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero puede asignar puntuaciones de relevancia erróneas en dominios alejados de sus datos de entrenamiento.
- Limitaciones de idioma: el entrenamiento es esencialmente en japonés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Longitud de contexto: no documentada; los cross-encoders de esta familia suelen limitarse a unos pocos miles de tokens, lo que restringe el tamaño de los pasajes.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir las obras derivadas bajo la misma licencia y a atribuir correctamente; conviene revisar las obligaciones antes de integrarlo en un producto propietario.
- La model card es mínima y no incluye evaluación, métricas ni instrucciones de uso; la validación en el caso de uso concreto corre a cargo del integrador.
- El modelo tiene 30 descargas y 0 likes, por lo que no cuenta con una comunidad que haya verificado su calidad.
- El identificador incluye referencias a un pipeline de competición ("llm2026", "fullhit"), lo que sugiere un ajuste agresivo orientado a una métrica concreta y posible sobreajuste al conjunto de evaluación de dicha competición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kta-jpn/llm2026-ruri-c161-fullhit-cross5
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- NIILC QA: https://github.com/mynlp/niilc-qa
- cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- TyDi QA: https://huggingface.co/datasets/google-research-datasets/tydiqa
- Dataset del pipeline: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Qwen/Qwen3.5-0.8B (generador de datos sintéticos): https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
