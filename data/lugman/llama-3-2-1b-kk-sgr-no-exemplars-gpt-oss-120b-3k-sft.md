# lugman/Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT

## Resumen

Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario de Hugging Face "lugman". El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y bribones" (knights and knaves), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes dicen la verdad y cuáles mienten a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 acertijos de entre 3 y 5 personas, cuyas soluciones docentes fueron reescritas por gpt-oss-120b bajo una instrucción afinada con Claude Opus 5.5 y una técnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que produciría el propio modelo estudiante. La semilla de entrenamiento es 3407 y el conjunto de datos está disponible en el repositorio lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `sgr-no-exemplars`.

Se trata de un modelo de nicho, con 1.235.814.400 parámetros, orientado a investigación sobre ajuste fino y razonamiento lógico más que a uso general en producción. Su relevancia radica en mostrar hasta qué punto un modelo pequeño puede especializarse en una tarea deductiva concreta mediante datos sintéticos reescritos de forma dirigida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Llama-3.2-1B-Instruct; el autor no la especifica) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros, un transformer decoder-only con atención causal estándar y tokenizador propio de la familia Llama 3. Sobre esa base se aplicó un ajuste fino supervisado (SFT) durante tres épocas, con semilla 3407. Las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época, respectivamente, lo que permite analizar la evolución del ajuste.

Los datos de entrenamiento son 3.000 acertijos de caballeros y bribones con 3 a 5 personas. Las soluciones docentes fueron generadas por gpt-oss-120b y posteriormente reescritas bajo una instrucción afinada con Claude Opus 5.5 aplicando Surprisal-Guided Rewriting (SGR), una técnica que guía la reescritura hacia textos con menor perplejidad respecto al modelo estudiante, es decir, más cercanos a lo que el propio Llama-3.2-1B produciría. La variante `sgr-no-exemplars` indica que la reescritura no utilizó ejemplos demostrativos en el prompt. No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en acertijos de caballeros y bribones de 3 a 5 personas.
- Resolución de problemas de lógica proposicional con restricciones de veracidad.
- Capacidad limitada de razonamiento matemático (MATH) e instrucciones (IFEval), según sus puntuaciones.
- Generación de código básica (MBPP con tasa de aprobación del 35,7 %).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- No se documenta modo thinking, visión ni audio.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación sobre ajuste fino especializado: el modelo sirve como caso de estudio para medir cuánto puede mejorar un modelo de 1B en una tarea deductiva concreta mediante SFT con datos sintéticos reescritos, comparando las ramas epoch-1 y epoch-2.
- Evaluación de técnicas de destilación: permite analizar el efecto de Surprisal-Guided Rewriting frente a reescrituras convencionales, usando el dataset publicado como referencia reproducible.
- Generación de ejercicios de lógica: el modelo puede producir y resolver variantes de acertijos de caballeros y bribones para materiales educativos o bancos de pruebas de razonamiento.
- Benchmark de razonamiento deductivo: puede integrarse en suites de evaluación para contrastar la degradación de capacidades generales (MATH, IFEval, ARC) tras un ajuste fino muy específico.
- Prototipado de asistentes conversacionales en inglés: gracias a su base Instruct, admite conversaciones multi-turno sencillas en entornos de baja exigencia computacional.
- Despliegue en hardware modesto: con 1,2B parámetros, es viable en GPUs de consumo para experimentos de inferencia local y pruebas de concepto.
- Estudio de sobreajuste y generalización: las bajas puntuaciones en 6-8 personas (34,8 %) frente a 3-5 personas (72,1 %) lo convierten en un caso útil para analizar la generalización fuera de la distribución de entrenamiento.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card del autor.

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72,1 |
| Knights and Knaves, 6-8 personas (accuracy) | 34,8 |
| MATH (accuracy) | 4,7 |
| IFEval (accuracy) | 44,9 |
| ARC-Challenge (accuracy) | 47,9 |
| MBPP (pass rate) | 35,7 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más memoria para el contexto y el runtime (en torno a 3-4 GB en total).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, en torno a 0,7 GB.
- GPU recomendadas para fp16: NVIDIA RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, A100 o H100 (cualquiera con al menos 4 GB de VRAM).
- Cabe holgadamente en GPUs de consumo: RTX 3050 8 GB, RTX 3060, RTX 4060, e incluso en iGPU con suficiente memoria compartida en cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque el autor no los publica.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT | 1,24B | no disponible | Caballeros y bribones (SFT) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K (según model card oficial de Meta) | Uso general, instrucciones | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32K (según model card oficial de Qwen) | Uso general, multilingüe | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento con estos modelos no está disponible en la información proporcionada; las cifras de benchmarks del modelo ajustado corresponden únicamente a su propia evaluación.

## Limitaciones y advertencias

- Especialización extrema: el ajuste fino sobre una única tarea puede degradar capacidades generales; MATH al 4,7 % e IFEval al 44,9 % sugieren un rendimiento bajo fuera del dominio de entrenamiento.
- Pobre generalización a tamaños mayores: la precisión cae del 72,1 % en acertijos de 3-5 personas al 34,8 % en los de 6-8 personas.
- Riesgo de alucinación: como todo modelo generativo de 1B parámetros, puede producir soluciones plausibles pero incorrectas, especialmente en razonamientos largos.
- Sesgos conocidos: no documentados por el autor; se heredan los sesgos del modelo base Llama-3.2-1B-Instruct y de los datos sintéticos generados por gpt-oss-120b.
- Idioma: solo se declara inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Contexto: el autor no especifica la longitud de contexto efectiva tras el ajuste; debe asumirse la del modelo base, sin garantías.
- Madurez: 294 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados publicados.
- Formato: solo se publican pesos safetensors; no hay versiones GGUF ni cuantizadas listas para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
