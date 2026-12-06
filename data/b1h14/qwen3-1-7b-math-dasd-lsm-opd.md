# B1h14/qwen3-1.7b-math-dasd-lsm-opd

## Resumen

Qwen3-1.7B Math Reasoning es un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario B1h14, especializado en razonamiento matemático. El modelo se ha entrenado mediante un proceso de destilación en dos etapas: primero un SFT (DASD) y después dos rondas de destilación on-policy con matching de soporte local sobre las probabilidades de los 32 tokens más probables del profesor Qwen/Qwen3-8B-AWQ (cuantizado a 4 bits).

El modelo resuelve problemas de matemáticas de competición y aritmética, con resultados destacables para su tamaño: 67,0% de pass@1 greedy en MATH-500 y 85,33% en una muestra de GSM8K. Su interés radica en que demuestra que un modelo de 1,7 mil millones de parámetros puede acercarse al rendimiento de un profesor de 8 mil millones en tareas de razonamiento matemático, manteniendo un tamaño de checkpoint de 3,44 GB que cabe en GPUs de consumo moderado.

La arquitectura es la de Qwen3 (transformer denso), con 1.720.574.976 parámetros totales, licencia Apache 2.0 y soporte únicamente del idioma inglés. El modelo está pensado para generación de texto con plantilla de chat y respuestas finales encerradas en `\boxed{}`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), sin mezcla de expertos |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el modelo se distribuye en safetensors (bfloat16 recomendado). El profesor usado en destilacion era AWQ 4-bit |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer denso de 1,7 mil millones de parámetros, y se ha ajustado en dos etapas. La primera, denominada E4b DASD SFT, es un ajuste supervisado sobre el dataset B1h14/qwen3-math-distillation-training-data. La segunda etapa consiste en dos rondas de destilación on-policy white-box con Renormalized Top-32 Reverse-KL Local Support Matching (LSM-OPD), usando las log-probabilidades exactas de los 32 tokens más probables del profesor Qwen/Qwen3-8B-AWQ sobre un split disjunto de 2000 problemas (`onpolicy_rl_pool_2000`).

La innovación técnica principal es el uso de destilación on-policy con matching del soporte local sobre los 32 tokens más probables, en lugar de la destilación clásica sobre el vocabulario completo. Esto permite al estudiante de 1,7B aproximarse al profesor de 8B en tareas de matemáticas, con un pass@4 de 81,2% en MATH-500, superando el 80,2% del profesor en modo greedy. No se detalla en la informacion proporcionada el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, con respuesta final en formato `\boxed{}`.
- Resolucion de problemas de competicion (MATH-500) y aritmetica escolar (GSM8K).
- Razonamiento multi-paso con cadenas de pensamiento explicitas.
- Plantilla de chat compatible con `apply_chat_template` y modo `enable_thinking=False` documentado.
- Soporte de decodificacion greedy y muestreo con temperatura (T=0.6 documentado).
- Capacidad de generar multiples muestras para majority voting y pass@k.
- No se documenta soporte de tool calling, function calling, vision ni audio.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Resolucion automatica de problemas de matematicas de competicion: el modelo genera soluciones paso a paso con respuesta final en `\boxed{}`, adecuado para plataformas de correccion automatica y generacion de soluciones de referencia.
- Tutoria matematica interactiva: con la plantilla de chat y el system prompt documentado, puede gestionar dialogos multi-turno donde el alumno plantea un problema y el modelo razona la solucion.
- Generacion de datasets sinteticos de matematicas: su capacidad de muestreo (T=0.6) y majority@4 permite generar multiples soluciones por problema para entrenar otros modelos o aumentar datasets.
- Verificacion y autoconstruccion de soluciones: el pass@4 de 81,2% en MATH-500 lo hace util para generar candidatos que luego se filtran por consistencia (majority voting).
- Evaluacion comparativa de tecnicas de destilacion: al ser un checkpoint de investigacion con etapas documentadas (E4b, E5, Round 2), sirve como referencia reproducible en estudios de destilacion on-policy.
- Despliegue en entornos con recursos limitados: con 1,7B de parametros y 3,44 GB de checkpoint, puede ejecutarse en GPUs de consumo para prototipos de razonamiento matematico sin infraestructura de gran escala.
- Integracion en pipelines de generation con Hugging Face Transformers y TGI (text-generation-inference), segun los tags del repositorio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | Greedy pass@1 | 67,0% (IC 95%: 62,8–71,0%) |
| HuggingFaceH4/MATH-500 (n=500) | Sampled@1 (T=0.6) | 65,70% |
| HuggingFaceH4/MATH-500 (n=500) | Majority@4 (T=0.6) | 73,4% |
| HuggingFaceH4/MATH-500 (n=500) | Pass@4 (T=0.6) | 81,2% |
| HuggingFaceH4/MATH-500 (n=500) | Truncation / tokens medios | 19,4% / 848,7 tokens |
| openai/gsm8k (slice de 300, OOD) | Greedy pass@1 | 85,33% |
| math-ai/amc23 (n=40, OOD) | Greedy / Maj@4 / Pass@4 | 30,0% / 42,5% / 57,5% |
| Held-out Val-Dev-200 | Greedy pass@1 | 74,5% (checkpoint pico) |

No se han publicado comparaciones directas con otros modelos en la informacion disponible; el único punto de referencia documentado es el profesor Qwen/Qwen3-8B-AWQ, con 80,2% greedy en MATH-500.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 3,5 GB solo para pesos, más overhead de activaciones y cache KV (depende de la longitud de contexto y del batch).
- VRAM estimada en cuantizacion 8 bits: en torno a 1,8–2 GB para pesos; en 4 bits, en torno a 1–1,2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bfloat16 (RTX 3060/4060, RTX 4070, RTX 4090); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares.
- Opciones de despliegue: Hugging Face Transformers (documentado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp/Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion documentada usa `max_new_tokens=1024` y el modelo consume una media de 848,7 tokens por respuesta en MATH-500.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-dasd-lsm-opd | 1,72B | No disponible | 67,0% greedy / 81,2% pass@4 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B-AWQ (profesor) | 8B (4-bit AWQ) | No disponible | 80,2% greedy | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base Qwen3-1.7B-Base ni de otras alternativas matematicas de tamano similar en la informacion proporcionada, por lo que la comparativa se limita al profesor y al modelo base.

## Limitaciones y advertencias

- Entrenado y evaluado unicamente en ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion en problemas fuera de la distribucion de entrenamiento; el resultado en AMC23 (30,0% greedy) es bajo comparado con MATH-500.
- Tasa de truncamiento del 19,4% en MATH-500 con `max_new_tokens=1024`, lo que implica que casi una de cada cinco respuestas se corta antes de terminar.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en produccion ni validacion externa.
- El checkpoint se ha destilado de un profesor cuantizado a 4 bits (AWQ), lo que puede introducir artefactos en las probabilidades objetivo.
- No se documentan sesgos especificos, pero al derivar de Qwen3-Base hereda los sesgos del modelo original.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- No se documenta soporte de tool calling ni de agentes multi-paso; el uso recomendado es generacion de texto con plantilla de chat.
- La longitud de contexto no esta especificada en la model card, por lo que no debe asumirse la ventana nativa de Qwen3 sin verificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-dasd-lsm-opd
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
