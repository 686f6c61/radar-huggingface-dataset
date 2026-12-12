# jayEngineered/mouse-qwen3vl-8b-boons-distill

## Resumen

Mouse Qwen3-VL-8B Boons Distill es un ajuste fino por destilación LoRA del modelo Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario jayEngineered en el marco de la competición White Circle Halo (pista ft-hf). El modelo está pensado para encarnar a Mouse, un pequeño asistente doméstico rodante con una personalidad "Boons" definida como entrañable y algo torpe, orientado a tareas de planificación, recordatorios, check-ins y pequeñas misiones. El resultado es un modelo multimodal imagen-texto con 8.767 millones de parámetros y licencia Apache 2.0.

La propuesta técnica es una destilación supervisada: se generaron 8.258 filas de datos con el modelo gpt-oss-120b a través de OpenRouter, usando Qwen3-VL-32B como profesor, y posteriormente se fusionó el adaptador LoRA sobre el modelo base de 8B. El objetivo no es superar al modelo base en capacidades generales, sino especializarlo en un perfil conversacional concreto y demostrar una mejora medible en un conjunto de evaluación propio de 17 casos.

Es relevante ahora como ejemplo de ajuste fino de bajo coste sobre un modelo multimodal de tamaño medio, con una evaluación honesta que reporta tanto mejoras como regresiones. No obstante, se trata de un artefacto de competición con solo 12 descargas y sin datos publicados de benchmarks estándar, por lo que su uso en producción debe considerarse experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal de la familia Qwen3-VL que procesa entradas de imagen y texto y genera respuestas conversacionales. Sobre esta base se aplicó un ajuste fino mediante LoRA, entrenado con destilación de un profesor de mayor tamaño (Qwen3-VL-32B). El conjunto de datos de destilación consta de 8.258 filas generadas con gpt-oss-120b a través de OpenRouter. El adaptador LoRA resultante se fusionó en los pesos del modelo base, dando lugar a un checkpoint completo en safetensors de 17,5 GB.

La innovación principal es la metodología de evaluación más que la arquitectura: el autor define un protocolo congelado de 17 casos (12 casos sin chistes promediados sobre semillas 0-2, más chistes con semilla 0), con 9 evaluaciones automáticas mediante un scorer v3 y 3 evaluaciones humanas a ciegas (Bed, Sunday, Refusal). No se documentan detalles sobre RLHF o DPO, ni sobre la composición exacta del dataset más allá del número de filas y su generación sintética.

## Capacidades

- Generación de texto conversacional con personalidad definida (Boons: entrañable, algo torpe, orientada a asistencia doméstica).
- Comprensión de imágenes y texto (pipeline image-text-to-text), heredada del modelo base Qwen3-VL-8B-Instruct.
- Planificación de tareas domésticas: horarios, recordatorios y check-ins.
- Ejecución de "pequeñas misiones" descritas en lenguaje natural.
- Razonamiento multi-turno en conversaciones de asistencia.
- Capacidades multilingües: no disponibles en la información proporcionada (se heredan potencialmente del base, pero no se confirman).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas de forma explícita; el modelo está orientado a misiones simples.

## Casos de uso

- Asistente doméstico conversacional: el modelo puede gestionar recordatorios y check-ins con un tono cercano y consistente, adecuado para integrarse en un dispositivo tipo robot rodante como el que representa Mouse.
- Planificación de rutinas diarias: a partir de instrucciones en lenguaje natural, el modelo propone horarios y tareas, aprovechando su entrenamiento específico en "schedules" y "missions".
- Interacción multimodal con el entorno: al heredar la capacidad image-text-to-text de Qwen3-VL, puede interpretar imágenes capturadas por la cámara del dispositivo para responder preguntas sobre objetos o situaciones.
- Prototipado de personalidad para productos de consumo: sirve como base para experimentar con tonos de voz y estilos conversacionales en asistentes de hogar antes de invertir en un ajuste a mayor escala.
- Evaluación de metodologías de destilación: útil para investigadores que quieran reproducir o comparar el pipeline de destilación LoRA con profesor de 32B y datos sintéticos de gpt-oss-120b.
- Generación de respuestas con rechazo controlado: el modelo mantiene un comportamiento de rechazo (Refusal 3/3 en la evaluación) que puede aprovecharse en escenarios donde se requiere declinar peticiones inapropiadas.
- Base para fine-tuning adicional: al ser Apache 2.0 y estar en safetensors, puede servir como punto de partida para especializaciones posteriores en dominios concretos de asistencia doméstica.

## Benchmarks y rendimiento

El autor publica una evaluación propia con protocolo congelado de 17 casos. Los resultados son los siguientes:

| Arm | Exact /17 |
|---|---:|
| Base 8B | 8.67/17 |
| Distill 8B (este modelo) | 10.33/17 |

Mejora de +1.67/17. El autor reporta regresiones honestas: en Bed (fresh_mission_01) el base obtiene 3/3 y el distill 1/3; en Sunday el base obtiene 2/3 y el distill 3/3; en Refusal ambos 3/3. En chistes (regla all-eight) el base obtiene 0/5 y el distill 1/5. Las semillas son repeticiones greedy, no ejemplos independientes, y el autor advierte que la evaluación es pequeña y no debe sobreinterpretarse. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint completo en safetensors ocupa 17,5 GB, por lo que en precisión FP16 se requieren aproximadamente 18-20 GB de VRAM solo para pesos, más overhead de activaciones y KV cache.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 6000 Ada para FP16 sin cuantizar. Una RTX 4090 (24 GB) podría alojar los pesos en FP16 pero con margen ajustado para contexto largo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización o contexto reducido; en GPUs de 16 GB solo mediante cuantización a 8 bits o inferior, no confirmada en la información disponible.
- Opciones de despliegue: vLLM, TGI y llama.cpp son opciones plausibles para un transformer multimodal Qwen3-VL, aunque no se confirman en la model card. Ollama no está confirmado para esta arquitectura.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mouse Qwen3-VL-8B Boons Distill | 8.767 M | no disponible | Apache 2.0 | Hugging Face (12 descargas) | Ajuste de personalidad sobre Qwen3-VL-8B |
| Qwen/Qwen3-VL-8B-Instruct | ~8.000 M | no disponible | Apache 2.0 | Hugging Face (modelo base) | Modelo generalista multimodal, sin personalidad específica |
| Qwen3-VL-32B (profesor) | ~32.000 M | no disponible | no disponible | no disponible | Profesor usado en la destilación, mayor tamaño |

La comparativa se limita a los modelos mencionados en la información proporcionada; no se dispone de datos de benchmarks estándar para comparar rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Evaluación muy pequeña (17 casos) con semillas greedy repetidas, no ejemplos independientes; el autor advierte explícitamente de no sobreinterpretar los resultados.
- Regresión documentada en la tarea Bed (de 3/3 a 1/3), lo que indica que la especialización puede degradar comportamientos del modelo base.
- Solo 12 descargas y 0 likes: modelo de competición sin validación comunitaria ni uso en producción documentado.
- Idiomas soportados no confirmados; no se garantiza un rendimiento multilingüe aunque el base lo soporte.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-VL-8B-Instruct conviene verificar las condiciones del modelo base.
- Longitud de contexto no disponible; no se puede planificar el despliegue en escenarios de contexto largo sin confirmación.
- Soporte de tool calling y agentes multi-paso no confirmado; el modelo está orientado a misiones simples.

## Enlaces

- Hugging Face: https://huggingface.co/jayEngineered/mouse-qwen3vl-8b-boons-distill
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Competición White Circle Halo: no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
