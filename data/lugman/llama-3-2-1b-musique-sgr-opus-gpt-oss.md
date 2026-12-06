# lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS

## Resumen

Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct realizado por el usuario lugman. El objetivo del ajuste es mejorar la capacidad de razonamiento multi-salto (multi-hop) en preguntas encadenadas, usando para ello 2.000 preguntas del conjunto MuSiQue (de 2 y 3 saltos) cuyas soluciones docentes fueron reescritas por gpt-oss-120b bajo una instrucción afinada por Claude Opus 5.5 mediante la técnica Surprisal-Guided Rewriting (SGR). Esta técnica busca acercar las reescrituras al estilo que el propio modelo estudiante generaría, reduciendo la brecha de distribución entre datos de entrenamiento y capacidad real del modelo base.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.400 parámetros totales y una ventana de contexto de 128.000 tokens heredada del modelo base. Es un modelo pequeño, orientado a experimentación e investigación sobre destilación de razonamiento multi-salto en modelos de menos de 2.000 millones de parámetros, y no está pensado como modelo de propósito general.

Su relevancia actual reside en que explora cómo técnicas de reescritura guiada por sorpresa pueden mejorar el rendimiento de modelos pequeños en tareas de razonamiento complejo sin aumentar el tamaño del modelo. La licencia es llama3.2 y el modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.2 1B) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only con 1.235.814.400 parámetros. El ajuste fino se realizó sobre 2.000 preguntas de MuSiQue, un conjunto de preguntas multi-salto con cadenas de 2 y 3 saltos. Las soluciones docentes originales fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada por Claude Opus 5.5 con la técnica Surprisal-Guided Rewriting (SGR), que aproxima las reescrituras a la distribución que el propio modelo estudiante produciría. La semilla de entrenamiento fue 3407.

El dataset de entrenamiento está publicado como lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `sgr`. El repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda de las tres épocas de entrenamiento. No se documentan en la información disponible detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Razonamiento multi-salto sobre preguntas encadenadas, especialmente en el dominio de MuSiQue (2 y 3 saltos).
- Resolución de problemas matemáticos básicos, evaluado en MATH.
- Seguimiento de instrucciones, evaluado en IFEval.
- Razonamiento científico y de sentido común, evaluado en ARC-Challenge.
- Generación de código, evaluado en MBPP.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el ajuste se centra en multi-hop de QA.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigación en destilación de razonamiento multi-salto: el modelo sirve como caso de estudio para evaluar si la reescritura guiada por sorpresa (SGR) mejora la transferencia de conocimiento de un modelo docente grande (gpt-oss-120b) a un estudiante pequeño (1B) en tareas de QA encadenado.
- Preguntas multi-salto sobre documentos: adecuado para prototipos de sistemas de question answering que requieren combinar información de varias fuentes, gracias a su ajuste específico sobre MuSiQue con cadenas de 2 y 3 saltos.
- Evaluación comparativa de técnicas de ajuste fino: útil como línea base para comparar contra el Llama-3.2-1B-Instruct original en benchmarks de razonamiento (MuSiQue, ARC-Challenge, IFEval).
- Generación de código en entornos con recursos limitados: con 1.235 millones de parámetros puede ejecutarse en GPU de consumo y emplearse en tareas de autocompletado o generación de fragmentos de código, aunque su pass rate en MBPP es limitado (29,4 %).
- Seguimiento de instrucciones en asistentes ligeros: su puntuación en IFEval (42,4 %) permite usarlo en prototipos de asistentes conversacionales en inglés donde el coste computacional es crítico.
- Experimentación académica con modelos pequeños: sirve para estudiar el equilibrio entre tamaño, datos de destilación y rendimiento en tareas de razonamiento, sin necesidad de infraestructura de gran escala.
- Despliegue en entornos de borde o CPU: al ser un modelo de 1B, puede ejecutarse en hardware modesto para demos y pruebas de concepto de QA multi-salto en inglés.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Puntuación |
|---|---|
| MuSiQue (F1) | 44,0 |
| MuSiQue (exact match) | 36,4 |
| MATH (accuracy) | 5,5 |
| IFEval (accuracy) | 42,4 |
| ARC-Challenge (accuracy) | 43,4 |
| MBPP (pass rate) | 29,4 |

No se han publicado en la información disponible resultados comparativos con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos (1.235.814.400 parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto.
- En cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, alrededor de 0,7 GB, aunque no se documentan versiones GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado (RTX 3060, RTX 4060, RTX 4090); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPU modernas con 6-8 GB o más en fp16, y en GPU con 4 GB en cuantización de 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference), endpoints_compatible. No se documentan integraciones con vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS | 1.235.814.400 | 128.000 | llama3.2 | Hugging Face | Ajuste específico en MuSiQue con SGR |
| meta-llama/Llama-3.2-1B-Instruct | 1.235.814.400 | 128.000 | llama3.2 | Hugging Face | Modelo base, propósito general |
| Modelos de 1B-2B de la familia Qwen o Gemma | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de resultados de benchmarks comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El ajuste fino se realizó exclusivamente sobre 2.000 preguntas de MuSiQue, por lo que puede presentar sobreajuste al dominio y formato de ese conjunto y degradar su rendimiento en tareas generales respecto al modelo base.
- Riesgo de alucinación inherente a modelos de 1B parámetros, especialmente en razonamiento multi-salto y matemáticas (MATH accuracy del 5,5 %).
- El pass rate en MBPP es bajo (29,4 %), por lo que no es adecuado para generación de código en producción sin supervisión.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos completos de la licencia de Meta antes de cualquier despliegue comercial.
- El repositorio incluye ramas `epoch-1` y `epoch-2` con pesos intermedios; es responsabilidad del usuario seleccionar la rama principal o la época adecuada para su caso de uso.
- No se documentan cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en entornos de bajos recursos sin conversión manual.
- El modelo se publicó con 0 likes y 190 descargas en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-Opus-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
