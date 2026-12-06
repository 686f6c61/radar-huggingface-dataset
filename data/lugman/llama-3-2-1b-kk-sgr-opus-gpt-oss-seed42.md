# lugman/Llama-3.2-1B-KK-SGR-Opus-GPT-OSS-Seed42

## Resumen

Llama-3.2-1B-KK-SGR-Opus-GPT-OSS-Seed42 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones docentes fueron reescritas por gpt-oss-120b bajo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR).

La relevancia de este modelo es acotada y experimental: se trata de un artefacto de investigación que demuestra cómo un modelo pequeño (1.235 millones de parámetros) puede mejorar su rendimiento en una tarea de razonamiento concreta mediante datos sintéticos reescritos y destilación desde un modelo mayor. No es un modelo de propósito general ni compite con los Llama 3.2 estándar; su interés reside en la metodología de generación de datos y en el análisis del sobreajuste a una tarea específica.

El modelo conserva la arquitectura original de Llama 3.2 1B, con un contexto de 128.000 tokens según la familia base, aunque la model card no documenta cambios arquitectónicos. La semilla de entrenamiento es 42 y el repositorio ocupa 7,4 GB, incluyendo las ramas `epoch-1` y `epoch-2` con los pesos intermedios de las tres épocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (la familia Llama 3.2 1B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors, aptos para cuantizacion posterior) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,4 GB |
| Semilla de entrenamiento | 42 |
| Dataset de entrenamiento | lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites (config `sgr-no-exemplars`) |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only con normalización RMSNorm, activación SwiGLU y atención con RoPE, sin modificaciones arquitectónicas documentadas. El ajuste fino se realizó sobre 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones docentes originales fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada por Claude Opus 5.5 y aplicando Surprisal-Guided Rewriting (SGR), una técnica que acerca las reescrituras al estilo que el propio modelo estudiante generaría, reduciendo la discrepancia de distribución entre datos docentes y capacidad del alumno.

El entrenamiento se extendió durante tres épocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época. No se documentan en la model card detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset, el uso de RLHF/DPO ni hiperparámetros como la tasa de aprendizaje o el tamaño de lote. La técnica SGR y la destilación desde gpt-oss-120b con instrucción de Claude Opus 5.5 constituyen la innovación metodológica principal del trabajo.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama-3.2-1B-Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas, tarea para la que fue ajustado explícitamente.
- Resolución de puzles de mayor tamaño (6 a 8 personas) con rendimiento limitado (33,0 % de precisión).
- Razonamiento matemático básico (MATH, 5,0 % de precisión), muy por debajo de modelos de mayor tamaño.
- Seguimiento de instrucciones (IFEval, 43,9 % de precisión).
- Razonamiento científico de nivel escolar (ARC-Challenge, 46,2 % de precisión).
- Generación de código Python sencillo (MBPP, 36,9 % de pass rate).
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el modelo está orientado a una tarea de razonamiento acotada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (thinking mode, visión, audio): no documentadas.

## Casos de uso

- Investigación en destilación de datos sintéticos: el modelo sirve como banco de pruebas para evaluar cómo la reescritura Surprisal-Guided Rewriting de soluciones docentes afecta al aprendizaje de un modelo pequeño en tareas de razonamiento deductivo.
- Evaluación de sobreajuste en tareas específicas: comparar el rendimiento en puzles de 3 a 5 personas (69,4 %) frente a 6 a 8 personas (33,0 %) permite estudiar la generalización fuera de la distribución de entrenamiento.
- Generación de datos de entrenamiento para modelos mayores: las salidas del modelo pueden emplearse como datos sintéticos de razonamiento lógico en pipelines de aumento de datos, con revisión humana posterior.
- Prototipado de asistentes educativos de lógica: en entornos controlados y en inglés, el modelo puede generar explicaciones paso a paso de puzles de caballeros y escuderos para materiales didácticos.
- Benchmark de referencia para modelos de 1B en razonamiento: sirve como línea base especializada frente a la que medir otros ajustes finos sobre Llama 3.2 1B en tareas de deducción.
- Experimentación con despliegue ligero: al tener 1.235 millones de parámetros, puede ejecutarse en GPUs de consumo para pruebas de inferencia en investigación, sin cargas de producción críticas.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 69,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 33,0 |
| MATH (accuracy) | 5,0 |
| IFEval (accuracy) | 43,9 |
| ARC-Challenge (accuracy) | 46,2 |
| MBPP (pass rate) | 36,9 |

No se proporcionan resultados del modelo base Llama-3.2-1B-Instruct en los mismos benchmarks dentro de la información disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 0,7-0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4090, A10, L4); para cuantización 4 bits cabe en GPUs de 4-6 GB (GTX 1650, RTX 3050).
- Cabe en GPU de consumo: sí, en la mayoría de GPUs modernas con 8 GB o más en fp16, y en GPUs de gama baja con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints_compatible; también es compatible con llama.cpp y Ollama previa conversión a GGUF, y con vLLM para serving.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-Opus-GPT-OSS-Seed42 | 1,235 B | no disponible en la model card | Knights and Knaves (3-5 personas) | llama3.2 | Hugging Face (155 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,235 B | 128.000 tokens | Proposito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Proposito general, multilingue | Apache 2.0 | Hugging Face (oficial) |
| SmolLM2-1.7B-Instruct | 1,71 B | 8.192 tokens | Proposito general, eficiente | Apache 2.0 | Hugging Face (oficial) |

La comparación directa de rendimiento con estas alternativas no es posible porque la model card no incluye resultados de los modelos de referencia en los mismos benchmarks. El modelo destaca únicamente en su tarea especializada (69,4 % en puzles de 3 a 5 personas) y queda claramente por debajo en tareas generales como MATH (5,0 %) o MBPP (36,9 %).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2 1B-Instruct, puede heredar sesgos del modelo base y del corpus de reescritura generado por gpt-oss-120b.
- Riesgo de alucinación: elevado en tareas fuera de su dominio especializado, dado su tamaño reducido y su ajuste estrecho a puzles de Knights and Knaves.
- Limitación de contexto: la model card no especifica la longitud de contexto efectiva tras el ajuste; el uso más allá de la tarea de entrenamiento no está validado.
- Limitación de idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Restricciones de licencia: licencia llama3.2 (Llama 3.2 Community License), que impone condiciones de uso comercial, atribución y restricciones de redistribución; es necesario revisar los términos antes de cualquier uso en producción.
- Caveat de producción: el modelo está pensado para investigación; su rendimiento en tareas generales (MATH 5,0 %, IFEval 43,9 %) lo desaconseja para aplicaciones de producción no relacionadas con la lógica deductiva.
- Sobreajuste a la distribución de entrenamiento: la caída de 69,4 % a 33,0 % al pasar de puzles de 3-5 personas a 6-8 personas evidencia una generalización limitada.
- Trazabilidad de datos: el dataset de reescritura depende de gpt-oss-120b y de una instrucción afinada por Claude Opus 5.5, lo que introduce dependencias de terceros no auditadas en la model card.
- Fecha de creación futura (2026-12-03) en los metadatos de Hugging Face, lo que puede indicar un artefacto de prueba o una fecha mal configurada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-Opus-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
