# lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42

## Resumen

Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 es un ajuste fino (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en razonamiento multi-salto (multi-hop question answering) sobre el conjunto de datos MuSiQue, con preguntas de 2 y 3 saltos. El problema que aborda es el de mejorar la capacidad de un modelo pequeño (1.230 millones de parámetros) para encadenar razonamientos sobre múltiples documentos y responder preguntas que requieren combinar información dispersa.

La particularidad del entrenamiento es el uso de soluciones generadas por un modelo profesor grande (gpt-oss-120b) y reescritas mediante Surprisal-Guided Rewriting (SGR), una técnica que acerca las reescrituras al estilo que el propio modelo estudiante produciría, bajo una instrucción afinada por Claude Opus 5.5. Se entrenó sobre 2.000 preguntas de MuSiQue con semilla 42, en tres épocas (las ramas epoch-1 y epoch-2 contienen los pesos intermedios). Es relevante para investigadores interesados en destilación de razonamiento multi-hop hacia modelos de 1B y en técnicas de reescritura guiada por sorpresa.

El modelo mantiene la arquitectura y el contexto del Llama-3.2-1B-Instruct original, está orientado a generación de texto conversacional en inglés y se distribuye bajo licencia llama3.2. Su tamaño reducido lo hace desplegable en hardware de consumo, aunque sus resultados en tareas generales (MATH, IFEval) son limitados en comparación con modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, basado en meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | 1.235.814.400 (1,23 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros, un transformer decoder-only con atención causal estándar. No se introducen cambios arquitectónicos: el ajuste es puramente de pesos mediante SFT (supervised fine-tuning). El entrenamiento se realizó sobre 2.000 preguntas multi-hop de MuSiQue (2 y 3 saltos), cuyas soluciones del profesor (gpt-oss-120b) fueron reescritas con Surprisal-Guided Rewriting (SGR) bajo una instrucción afinada por Claude Opus 5.5. El objetivo de SGR es reducir la discrepancia de distribución entre las respuestas del profesor y las que el estudiante produciría, lo que facilita la destilación.

El dataset de entrenamiento es lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `sgr`. Se entrenaron tres épocas con semilla 42; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y segunda época respectivamente. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-hop: responde preguntas que requieren combinar información de 2 o 3 pasos (especialidad del ajuste).
- Respuesta a preguntas sobre documentos (question answering) con formato de solución paso a paso derivado del profesor.
- Capacidades básicas de instrucción heredadas de Llama-3.2-1B-Instruct (seguimiento de instrucciones simple, formato conversacional).
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso autónomo: no disponible (el multi-hop es de QA, no de agentes).
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Evaluación de destilación de razonamiento multi-hop: sirve como referencia para medir cuánto razonamiento multi-salto puede absorber un modelo de 1B mediante SGR; útil en experimentos de investigación comparando configuraciones de reescritura.
- Preguntas encadenadas sobre bases documentales pequeñas: el modelo puede responder preguntas que exigen combinar dos o tres fragmentos, adecuado para prototipos de QA sobre corpus controlados donde el contexto se inyecta en el prompt.
- Baseline ligero en pipelines de QA: por su tamaño (1,23 B), puede ejecutarse en CPU o GPU de consumo como primer filtro antes de invocar un modelo mayor, reduciendo coste en producción.
- Investigación en técnicas de reescritura guiada por sorpresa: el repositorio y el dataset asociado permiten reproducir y extender el método SGR con otros profesores o estudiantes.
- Generación de explicaciones paso a paso: el ajuste sobre soluciones del profesor produce respuestas con estructura de razonamiento explícito, útil para datasets de entrenamiento o para análisis de cadenas de razonamiento.
- Despliegue en entornos con recursos limitados: al caber en GPUs de consumo, puede integrarse en aplicaciones de escritorio o edge para tareas de QA en inglés con contexto moderado.
- Fine-tuning adicional como punto de partida: al ser un SFT sobre Llama-3.2-1B-Instruct, sirve como base para especializaciones posteriores en dominios concretos con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card:

| Benchmark | Puntuacion |
|---|---|
| MuSiQue (F1) | 43,8 |
| MuSiQue (exact match) | 35,9 |
| MATH (accuracy) | 2,5 |
| IFEval (accuracy) | 41,5 |
| ARC-Challenge (accuracy) | 40,2 |
| MBPP (pass rate) | 33,6 |

No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 2,5 GB solo para pesos; en cuantización de 8 bits, en torno a 1,3 GB; en 4 bits, alrededor de 0,7 GB (estimaciones a partir del número de parámetros, no confirmadas en la model card).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 (RTX 3050, RTX 4060, T4); para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 4 GB o más; también es viable en CPU para inferencia de baja concurrencia.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama si se generan pesos GGUF, aunque no se confirma en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42 | 1,23 B | No disponible | QA multi-hop (MuSiQue) | llama3.2 | Hugging Face (200 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,23 B | 128 K (según model card oficial de Llama 3.2) | Instrucción general | llama3.2 | Hugging Face (oficial) |
| Modelos de 1B especializados en razonamiento | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación con el modelo base es cualitativa: el ajuste mejora presumiblemente el rendimiento en MuSiQue a costa de degradar tareas generales como MATH (2,5 % de accuracy), lo que sugiere una especialización estrecha.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a MuSiQue; el rendimiento en MATH (2,5 %) y MBPP (33,6 %) es bajo, por lo que no es adecuado como modelo generalista.
- Riesgo de alucinación: como todo modelo de 1B, tiende a inventar hechos cuando el contexto es insuficiente o ambiguo; el ajuste sobre soluciones del profesor no elimina este comportamiento.
- Idiomas: solo inglés documentado; el uso en castellano u otros idiomas no está soportado ni evaluado.
- Contexto: no se especifica en la model card la longitud de contexto efectiva tras el ajuste; conviene verificarla antes de usarlo con prompts largos.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la licencia de Meta antes de un despliegue en producción.
- Datos de entrenamiento sintéticos: las soluciones provienen de un profesor (gpt-oss-120b) reescrito por SGR, lo que puede introducir sesgos del profesor y errores propagados.
- Trazabilidad limitada: autor individual, 0 likes y 200 descargas; no hay paper ni evaluación independiente que respalde los resultados.
- Sin soporte documentado de tool calling ni de agentes: no debe asumirse capacidad de function calling en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
