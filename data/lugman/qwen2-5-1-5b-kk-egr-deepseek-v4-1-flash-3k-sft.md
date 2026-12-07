# lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El autor entrenó sobre 3.000 puzles de entre 3 y 5 personas cuyas soluciones fueron reescritas por DeepSeek v4.1 Flash mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las respuestas del propio estudiante.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros y una ventana de contexto de 32.768 tokens (heredada del modelo base). La relevancia de esta ficha es acotada: se trata de un experimento de investigación sobre destilación de razonamiento y reescritura guiada por ejemplos, no de un modelo de propósito general. Su rendimiento en tareas generales (MATH 29,9 %, IFEval 33,6 %) es bajo en términos absolutos, pero el interés reside en el efecto del entrenamiento EGR sobre el razonamiento lógico acotado.

El modelo se distribuye bajo licencia Apache 2.0, en formato safetensors, y está pensado para experimentación con transformers y text-generation-inference. No se han publicado detalles sobre la composición exacta del dataset más allá de su nombre y configuración, ni sobre hiperparámetros de entrenamiento más allá de la semilla (3407) y las tres épocas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino supervisado (SFT) |
| Parámetros totales | 1.543.714.304 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | inglés (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención de causalidad estándar, 1.500 millones de parámetros y contexto de 32.768 tokens. Sobre esa base se aplicó un ajuste fino supervisado (SFT) con 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones objetivo no son las originales del dataset, sino reescrituras generadas por DeepSeek v4.1 Flash mediante Exemplar-Guided Rewriting (EGR): cada solución se reformula imitando el estilo de las respuestas del propio estudiante al mismo tipo de tarea. El entrenamiento se realizó durante tres épocas con semilla 3407, y el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época respectivamente.

No se especifica en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset (proporción de puzles por número de personas, longitud media de las soluciones) ni si se aplicaron técnicas de RLHF o DPO posteriores al SFT. Tampoco se detalla si se usó decodificación especulativa, atención lineal u otra innovación arquitectónica; se asume que la arquitectura es idéntica a la del modelo base. La innovación metodológica destacable es el propio EGR, una variante de destilación de estilo que busca alinear la distribución de las respuestas del estudiante con la del profesor.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento deductivo específico sobre puzles de Knights and Knaves de 3 a 5 personas (69,4 % de acierto reportado).
- Razonamiento lógico extendido a 6-8 personas con rendimiento limitado (33,2 % de acierto).
- Resolución de problemas matemáticos básicos (MATH, 29,9 % de acierto).
- Seguimiento de instrucciones (IFEval, 33,6 % de acierto).
- Razonamiento científico de nivel escolar (ARC-Challenge, 63,9 % de acierto).
- Generación de código Python sencillo (MBPP, 36,7 % de pass rate).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve como caso de estudio para medir el efecto de EGR frente a SFT convencional en una tarea lógica acotada, comparando las ramas `epoch-1` y `epoch-2` para analizar la evolución del aprendizaje.
- Evaluación de generalización lógica: permite medir cuánto del razonamiento adquirido en puzles de 3-5 personas se transfiere a puzles de 6-8 personas (33,2 % de acierto), un experimento útil para estudiar sesgos de longitud en entrenamiento.
- Generación de datos sintéticos de razonamiento: el modelo puede emplearse para producir cadenas de razonamiento estilo "caballeros y bribones" que sirvan como material de entrenamiento para modelos mayores.
- Docencia y divulgación: sirve para demostrar en talleres cómo un modelo pequeño especializado resuelve problemas de lógica proposicional, con la ventaja de que cabe en hardware modesto.
- Pruebas de robustez y alucinación: al ser un modelo pequeño y muy especializado, es útil para estudiar cómo falla en dominios fuera de distribución (MATH, IFEval) y calibrar detectores de alucinación.
- Prototipado rápido en entornos con recursos limitados: con 1.500 millones de parámetros y licencia Apache 2.0, puede desplegarse en una sola GPU consumer para validar pipelines de inferencia antes de escalar a modelos mayores.
- Benchmarking de técnicas de reescritura: permite comparar EGR con otras variantes de destilación de estilo sobre la misma base Qwen2.5-1.5B-Instruct.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Puntuación |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 69,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 33,2 |
| MATH (accuracy) | 29,9 |
| IFEval (accuracy) | 33,6 |
| ARC-Challenge (accuracy) | 63,9 |
| MBPP (pass rate) | 36,7 |

No se han publicado en la información disponible resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otras variantes, por lo que no es posible cuantificar la mejora atribuible al ajuste EGR.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4). Para cuantización 4/8 bits basta con 4-6 GB (GTX 1660 Super, RTX 3050).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en cuantización, y con 8 GB o más en precisión completa.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible, aunque al ser un modelo Qwen2 es probable que las herramientas compatibles con esa familia funcionen.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT | 1.543.714.304 | 32.768 | Knights and Knaves 3-5 personas | Apache 2.0 | Hugging Face (297 descargas) |
| Qwen2.5-1.5B-Instruct (base) | 1.543.714.304 | 32.768 | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B (base preentrenado) | 1.543.714.304 | 32.768 | Generación de texto general | Apache 2.0 | Hugging Face |
| DeepSeek v4.1 Flash (profesor) | no disponible | no disponible | Profesor de reescritura | no disponible | no disponible |

La comparación directa con el modelo base es la más relevante, pero no se han publicado en la información disponible las puntuaciones del base en los mismos benchmarks, por lo que no puede cuantificarse la ganancia neta del ajuste.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está entrenado exclusivamente en puzles de Knights and Knaves de 3 a 5 personas; su rendimiento fuera de ese dominio es bajo (MATH 29,9 %, IFEval 33,6 %, MBPP 36,7 %).
- Degradación con la longitud: el acierto cae del 69,4 % en puzles de 3-5 personas al 33,2 % en puzles de 6-8, lo que sugiere sobreajuste al rango de entrenamiento.
- Riesgo de alucinación: al ser un modelo pequeño y ajustado con SFT sobre una tarea acotada, es probable que genere razonamientos plausibles pero incorrectos fuera de distribución; no se han publicado evaluaciones de calibración.
- Idiomas: solo se declara inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- Sesgos conocidos: no disponible en la información proporcionada; no se documentan evaluaciones de sesgo.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del base Qwen2.5-1.5B-Instruct y no se ofrece garantía alguna.
- Datos de entrenamiento limitados: solo 3.000 ejemplos, tres épocas y semilla única (3407); no se reportan intervalos de confianza ni evaluaciones con múltiples semillas, lo que limita la reproducibilidad estadística.
- Contexto: aunque hereda 32.768 tokens, el entrenamiento se realizó sobre puzles cortos; no hay evidencia de que el modelo use bien contextos largos.
- Formato: el repo pesa 9,3 GB, lo que sugiere que incluye múltiples ramas (`epoch-1`, `epoch-2`) además de los pesos finales; conviene verificar qué rama se descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-DeepSeek-V4.1-Flash-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
