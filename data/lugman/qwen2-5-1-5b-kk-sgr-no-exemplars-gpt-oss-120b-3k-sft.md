# lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT es un ajuste fino del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario lugman. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y escuderos" (knights and knaves), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes dicen la verdad y cuáles mienten a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 acertijos con entre 3 y 5 personas, cuyas soluciones docentes fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada con Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR). Esta técnica busca acercar las reescrituras al estilo que el propio modelo base produciría, lo que facilita el aprendizaje por imitación.

Con 1.543.714.304 parámetros, se trata de un modelo compacto orientado a la generación de texto y al razonamiento estructurado. Su relevancia radica en explorar cómo el ajuste fino selectivo con datos sintéticos de alta calidad puede mejorar capacidades de razonamiento específicas en modelos pequeños, aunque con un alcance deliberadamente acotado a la tarea de destino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2.5 con 1.543.714.304 parámetros. Se desconoce la longitud de contexto exacta configurada en este ajuste, aunque el modelo base original de Qwen2.5 soporta ventanas de hasta 32.768 tokens; no obstante, este dato no se confirma en la información disponible para esta ficha.

El entrenamiento consistió en un ajuste fino supervisado (SFT) sobre 3.000 acertijos de caballeros y escuderos con 3 a 5 personas. Las soluciones docentes fueron generadas por gpt-oss-120b y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR), una técnica que ajusta las reescrituras para que se aproximen a la distribución de probabilidad del propio modelo estudiante, reduciendo la discrepancia entre el estilo del docente y el del alumno. La instrucción de reescritura fue afinada con Claude Opus 5.5. Se empleó la semilla de entrenamiento 3407 y el dataset está disponible en el repositorio `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-no-exemplars`. Las ramas `epoch-1` y `epoch-2` contienen los pesos tras la primera y segunda de las tres épocas de entrenamiento.

## Capacidades

- Generación de texto y razonamiento deductivo estructurado, con especial énfasis en acertijos de caballeros y escuderos de 3 a 5 personas.
- Resolución de problemas matemáticos de nivel competición (MATH), aunque con rendimiento limitado.
- Generación de código a nivel básico (MBPP), con una tasa de acierto moderada.
- Seguimiento de instrucciones (IFEval) y respuesta a preguntas de conocimiento general (ARC-Challenge).
- Soporte de conversación multi-turno heredado del modelo base Qwen2.5-1.5B-Instruct.
- Capacidad multilingüe limitada al inglés según la model card, aunque el modelo base Qwen2.5 tiene cobertura multilingüe más amplia que no se garantiza tras este ajuste.
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Resolución automatizada de acertijos lógicos: el modelo puede emplearse para resolver problemas de caballeros y escuderos de 3 a 5 personas, tarea para la que fue específicamente entrenado, con una precisión reportada del 75,3 %.
- Generación de material educativo de lógica: útil para crear ejercicios y soluciones explicadas de razonamiento deductivo en entornos de enseñanza de la lógica proposicional.
- Evaluación de pipelines de datos sintéticos: sirve como caso de estudio para medir el impacto de técnicas como SGR en el ajuste fino de modelos pequeños, comparando las ramas epoch-1 y epoch-2.
- Prototipado de asistentes conversacionales ligeros: al derivar de Qwen2.5-1.5B-Instruct, puede desplegarse en entornos con recursos limitados para conversación general en inglés.
- Investigación en destilación de conocimiento: permite estudiar cómo un docente grande (gpt-oss-120b) transfiere capacidades de razonamiento a un alumno de 1.500 millones de parámetros mediante reescritura guiada por sorpresa.
- Filtrado y verificación de razonamientos: puede integrarse en pipelines que requieran comprobar la coherencia de cadenas deductivas en problemas de lógica acotados.
- Generación de código y matemáticas básicas en entornos educativos, con las limitaciones de precisión indicadas en los benchmarks.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuación |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 75,3 |
| Knights and Knaves, 6-8 personas (accuracy) | 34,1 |
| MATH (accuracy) | 31,7 |
| IFEval (accuracy) | 33,2 |
| ARC-Challenge (accuracy) | 63,4 |
| MBPP (pass rate) | 41,1 |

No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 3,1 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB; en 4 bits: aproximadamente 0,9 GB.
- GPU recomendadas: cabe holgadamente en GPUs de consumo como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070, RTX 4080 y RTX 4090. Para despliegue en servidor, A100, H100 o L40S son sobredimensionadas pero válidas para alto throughput.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (TGI) según los tags, y previsiblemente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque no se confirma su disponibilidad en el repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización |
|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT | 1.543.714.304 | no disponible | apache-2.0 | Acertijos caballeros y escuderos |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 tokens (modelo original) | apache-2.0 | Instrucciones generales |
| Qwen2.5-1.5B (base preentrenado) | 1.543.714.304 | 32.768 tokens (modelo original) | apache-2.0 | Generación general |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo está ajustado específicamente para acertijos de caballeros y escuderos de 3 a 5 personas; su rendimiento cae drásticamente en problemas de 6 a 8 personas (34,1 % de precisión).
- Los resultados en tareas generales son modestos: MATH 31,7 %, IFEval 33,2 % y MBPP 41,1 %, lo que sugiere un posible olvido catastrófico parcial de capacidades del modelo base tras el ajuste fino.
- El único idioma declarado es el inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinación inherente a los modelos de 1.500 millones de parámetros, especialmente en tareas fuera de su dominio de especialización.
- No se documentan sesgos específicos, pero el modelo hereda los del base Qwen2.5-1.5B-Instruct y los del proceso de generación sintética con gpt-oss-120b y Claude Opus 5.5.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es apache-2.0, por lo que no hay restricciones adicionales conocidas.
- El repositorio ocupa 9,3 GB, probablemente por incluir múltiples ramas (epoch-1, epoch-2) y pesos en varios formatos; conviene verificar qué rama se descarga.
- No se documenta la longitud de contexto efectiva tras el ajuste, lo que impide garantizar el comportamiento en conversaciones largas.
- El modelo tiene 0 likes y 360 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
