# bshang17/meta-unlearn-mistral7b-qa-theta0

## Resumen

meta-unlearn-mistral7b-qa-theta0 es un ajuste fino derivado de mistralai/Mistral-7B-Instruct-v0.1 orientado a la desaprendizaje (unlearning) de alucinaciones en tareas de generacion aumentada por recuperacion (RAG). Lo publica el usuario bshang17 en Hugging Face y parte del checkpoint original (denominado theta_0 en la model card) tras aplicar 30 pasos de unlearning en tiempo de test sobre respuestas del conjunto RAGTruth.

El objetivo del modelo es reducir la tasa de alucinacion de tipo "conflicto" en respuestas de control de calidad (QA): es decir, respuestas que contradicen el pasaje de contexto. El entrenamiento de desaprendizaje se realiza sobre respuestas "baseless" (no respaldadas por el pasaje) y la evaluacion se hace sobre un conjunto reservado de respuestas "conflict". Segun la model card, este checkpoint corresponde al paso de unlearning con la menor tasa de alucinacion en QA Conflict dentro de una ventana de 50 pasos.

Se trata de un modelo de investigacion con 7.241.732.096 parametros en formato safetensors bf16, que conserva el tokenizador y la plantilla de chat de Mistral-7B-Instruct-v0.1. No es un modelo de proposito general nuevo, sino una variante experimental para estudiar tecnicas de mitigacion de alucinaciones en pipelines RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Mistral-7B-Instruct-v0.1) |
| Parametros totales | 7.241.732.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Mistral-7B-Instruct-v0.1) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Mistral-7B-Instruct-v0.1, un transformer decoder-only de 7.000 millones de parametros con atencion de ventana deslizante y GQA, ajustado con instrucciones. Sobre ese checkpoint (theta_0) se aplica un procedimiento de unlearning en tiempo de test durante 30 pasos, segun indica la model card.

El proceso de desaprendizaje se centra en respuestas del conjunto RAGTruth: el entrenamiento de unlearning se ejecuta sobre respuestas QA de tipo "baseless" (afirmaciones no sustentadas por el pasaje) y la evaluacion se realiza sobre respuestas QA de tipo "conflict" (afirmaciones que contradicen el pasaje). El checkpoint publicado corresponde al paso con la menor tasa de alucinacion en QA Conflict dentro de los 50 pasos explorados. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO adicionales mas alla del ajuste original de Mistral-7B-Instruct-v0.1.

## Capacidades

- Generacion de texto y respuesta a instrucciones, heredadas del modelo base Mistral-7B-Instruct-v0.1.
- Control de calidad sobre pasajes recuperados en pipelines RAG, con especial foco en reducir respuestas que contradicen el contexto (alucinacion de tipo conflicto).
- Reduccion de respuestas no respaldadas por el pasaje (baseless) como efecto del entrenamiento de unlearning.
- Uso de la plantilla de chat y el tokenizador originales de Mistral-7B-Instruct-v0.1.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de unlearning en investigacion: el modelo sirve como checkpoint intermedio para comparar tasas de alucinacion antes y despues del desaprendizaje sobre RAGTruth, permitiendo reproducir experimentos sobre mitigacion de alucinaciones.
- Control de calidad en sistemas RAG de documentacion tecnica: se puede desplegar como verificador que detecte si una respuesta contradice el pasaje recuperado, aprovechando su entrenamiento especifico sobre respuestas conflict.
- Filtrado de respuestas en asistentes sobre bases documentales: el modelo puede emplearse para marcar o descartar respuestas que no esten sustentadas por el contexto recuperado antes de mostrarlas al usuario final.
- Investigacion sobre calibracion de modelos instruct: al conservar la plantilla y tokenizador originales, permite comparaciones controladas frente a Mistral-7B-Instruct-v0.1 en tareas de QA con contexto.
- Generacion de datos de contraste para entrenamiento: las respuestas del modelo pueden usarse como ejemplos negativos o positivos en pipelines de preferencia sobre fidelidad al contexto.
- Analisis de robustez en RAG: util para estudiar como varia la tasa de alucinacion con el numero de pasos de unlearning y con distintos tipos de pasajes recuperados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que este checkpoint presenta la menor tasa de alucinacion en QA Conflict dentro de los 50 pasos de unlearning evaluados, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 14-15 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para comodidad.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 8-9 GB; en 4 bits, en torno a 4-5 GB (las cuantizaciones no se distribuyen en el repo, habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100 para despliegues de produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para bf16 en inferencia.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| meta-unlearn-mistral7b-qa-theta0 | 7.241.732.096 | no disponible | Unlearning de alucinaciones en RAG | no disponible | Hugging Face (bshang17) |
| mistralai/Mistral-7B-Instruct-v0.1 | 7.000 millones aprox. | 8.000 tokens (modelo base) | Instruct generalista | Apache 2.0 (modelo base) | Hugging Face (Mistral AI) |
| Mistral-7B-Instruct-v0.2 | 7.000 millones aprox. | 32.000 tokens (modelo base) | Instruct generalista | Apache 2.0 (modelo base) | Hugging Face (Mistral AI) |

La comparativa se limita al modelo base del que deriva, ya que no se dispone de datos de rendimiento publicados para este checkpoint que permitan contrastarlo con alternativas especializadas en mitigacion de alucinaciones.

## Limitaciones y advertencias

- Modelo de investigacion: no hay evidencia publicada de validacion fuera de RAGTruth ni de su comportamiento en dominios distintos.
- Riesgo de alucinacion persistente: el unlearning reduce la tasa de respuestas conflict en el conjunto evaluado, pero no elimina la posibilidad de alucinaciones en otros contextos.
- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene contactar con el autor antes de cualquier despliegue en produccion.
- Idiomas soportados no documentados: se desconoce el comportamiento multilingue mas alla del modelo base.
- Longitud de contexto no confirmada en la model card: se asume la del modelo base, pero no esta verificada para este checkpoint.
- Sesgos: no documentados; al derivar de Mistral-7B-Instruct-v0.1, puede heredar los sesgos del modelo original.
- Sin datos de benchmarks ni de latencia/throughput: dificil estimar su rendimiento real en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de replicacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bshang17/meta-unlearn-mistral7b-qa-theta0
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.1
- Dataset RAGTruth (referenciado en la model card): no disponible enlace directo en la informacion proporcionada
