# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT

## Resumen

Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes dicen siempre la verdad y cuáles siempre mienten a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 acertijos con entre 3 y 5 personajes, cuyas soluciones fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las propias respuestas del estudiante a la misma tarea. Se trata, por tanto, de un modelo de nicho orientado a investigación sobre razonamiento y destilación de estilo, no de un modelo de propósito general.

Por su tamaño (1.235.814.400 parámetros) y su ventana de contexto heredada de Llama 3.2 (128.000 tokens), puede ejecutarse en hardware de consumo, lo que lo hace útil como banco de pruebas para estudiar cómo el ajuste fino con datos reescritos afecta al razonamiento lógico de modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no confirmada explícitamente en la model card) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros, un transformer decoder-only con atención por grupos (GQA) y tokenizador propio de la familia Llama 3. No se introduce ninguna modificación arquitectónica: el trabajo consiste íntegramente en un ajuste fino supervisado sobre el modelo Instruct.

El conjunto de entrenamiento consta de 3.000 acertijos Knights and Knaves con 3 a 5 personajes. Las soluciones docentes fueron generadas por gpt-oss-120b y posteriormente reescritas con Exemplar-Guided Rewriting (EGR), una técnica que adapta el estilo de la solución al de las respuestas del propio estudiante a la misma tarea. El entrenamiento se realizó durante tres épocas con semilla 3407, y el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo Instruct base.
- Razonamiento deductivo sobre acertijos lógicos de tipo Knights and Knaves, especialmente con 3 a 5 personajes.
- Razonamiento matemático básico (evaluado en MATH con resultados bajos).
- Seguimiento de instrucciones (evaluado en IFEval).
- Generación de código a nivel básico (evaluado en MBPP).
- Conocimiento general y respuesta a preguntas de opción múltiple (evaluado en ARC-Challenge).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas más allá del propio razonamiento lógico del acertijo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre razonamiento lógico: el modelo sirve como sujeto de estudio para medir cómo el ajuste fino con datos reescritos por un profesor grande afecta a la precisión en acertijos Knights and Knaves de distinta complejidad (3-5 frente a 6-8 personajes).
- Destilación de estilo con EGR: útil para reproducir y evaluar la técnica Exemplar-Guided Rewriting en otros dominios de razonamiento, comparando ramas `epoch-1` y `epoch-2` frente al modelo final.
- Generación de datos sintéticos de acertijos: puede emplearse para producir variantes de problemas lógicos y ampliar conjuntos de entrenamiento o evaluación.
- Evaluación comparativa de modelos pequeños: como baseline de 1B parámetros en tareas de razonamiento deductivo frente a modelos de mayor tamaño.
- Docencia y divulgación: permite ilustrar en entornos educativos cómo un modelo pequeño afronta problemas de lógica formal y dónde falla.
- Pruebas de robustez y alucinación: su tendencia a fallar en acertijos de 6-8 personajes lo convierte en un caso útil para estudiar degradación del razonamiento con la longitud del problema.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 63,2 |
| Knights and Knaves, 6-8 personas (accuracy) | 29,2 |
| MATH (accuracy) | 6,5 |
| IFEval (accuracy) | 46,5 |
| ARC-Challenge (accuracy) | 45,1 |
| MBPP (pass rate) | 31,2 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 2,5 GB solo para pesos, más memoria para el contexto y el runtime.
- En cuantización de 8 bits: aproximadamente 1,3 GB de pesos; en 4 bits: alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4090) es suficiente para fp16 con contextos moderados; A100 y H100 no son necesarias.
- Cabe holgadamente en GPU de consumo; incluso en CPU puede ejecutarse con llama.cpp si se generan pesos GGUF (no incluidos en el repo).
- Opciones de despliegue: transformers, text-generation-inference (el modelo está etiquetado como endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT | 1,24 B | 128.000 (heredado) | Knights and Knaves (3-5 personas) | llama3.2 |
| meta-llama/Llama-3.2-1B-Instruct | 1,24 B | 128.000 | Propósito general, instrucciones | llama3.2 |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 | Propósito general, multilingüe | Apache 2.0 |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | Propósito general | Apache 2.0 |

No se dispone de resultados de benchmarks comparativos directos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en un único tipo de tarea (Knights and Knaves) y su rendimiento en tareas generales es bajo: MATH 6,5 %, MBPP 31,2 %.
- La precisión cae drásticamente al aumentar el número de personajes: del 63,2 % en 3-5 personas al 29,2 % en 6-8, lo que indica poca generalización a problemas más largos.
- Solo soporta inglés según la model card.
- Riesgo de alucinación en razonamientos lógicos: con precisión por debajo del 65 % en su propia tarea especializada, las respuestas pueden ser plausibles pero incorrectas.
- Sesgos conocidos: no documentados en la información disponible, pero hereda los del modelo base Llama 3.2.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la licencia de Meta antes de cualquier despliegue en producción.
- No se documentan pesos cuantizados ni formatos GGUF en el repositorio, por lo que el despliegue eficiente en CPU requiere conversión manual.
- El modelo tiene 0 likes y 376 descargas, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
