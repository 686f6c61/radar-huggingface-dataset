# lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de "caballeros y bribones" (Knights and Knaves), un tipo de problema de razonamiento lógico donde cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno. El entrenamiento se realizó sobre 3.000 de estos puzles, con entre 3 y 5 personajes, cuyas soluciones fueron reescritas por gpt-oss-120b bajo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR).

La relevancia de este modelo es acotada y experimental: no pretende competir en capacidades generales, sino servir como banco de pruebas de una metodología concreta de destilación y reescritura de datos guiada por sorpresa. El modelo base aporta una arquitectura transformer densa de 1.540 millones de parámetros, pero el ajuste fino está orientado a una tarea muy específica y declarada únicamente en inglés.

Por su tamaño reducido, el modelo cabe en GPUs de consumo y puede desplegarse con herramientas estándar del ecosistema transformers. La licencia Apache 2.0 facilita su uso y modificación, aunque conviene tener presente que el rendimiento fuera del dominio de los puzles lógicos no está validado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), decoder-only |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en transformers se pueden aplicar cuantizaciones estandar (GPTQ, AWQ, GGUF) por conversión externa |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención por grupos (GQA) y normalización RMSNorm, típico de la familia Qwen2. El ajuste fino se realizó mediante supervisión completa (SFT) sobre 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones de referencia no se usaron tal cual: fueron reescritas por gpt-oss-120b siguiendo una instrucción afinada por Claude Opus 5.5 con Surprisal-Guided Rewriting (SGR), una técnica que busca acercar las reescrituras al estilo que produciría el propio estudiante base, reduciendo la discrepancia entre datos de entrenamiento y distribución del modelo.

El dataset empleado es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, en su configuración `sgr-no-exemplars`. El entrenamiento se ejecutó durante tres épocas y el repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos intermedios. La semilla de entrenamiento fue 42. No se documentan en la información disponible detalles sobre hiperparámetros, composición exacta del dataset más allá de la tarea, ni si hubo etapas adicionales de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento lógico orientado a puzles de Knights and Knaves de 3 a 5 personas, tarea para la que fue específicamente ajustado.
- Capacidad parcial de resolver puzles de mayor tamaño (6 a 8 personas), con rendimiento notablemente inferior.
- Razonamiento matemático básico y resolución de problemas tipo MATH, con rendimiento moderado.
- Seguimiento de instrucciones (IFEval) y respuesta a preguntas de conocimiento general (ARC-Challenge) en grado limitado.
- Generación de código sencillo (MBPP) con tasa de acierto moderada.
- No se documenta soporte explícito de tool calling, function calling ni modos de agente multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre destilación de datos: el modelo sirve para estudiar si la reescritura guiada por sorpresa (SGR) mejora la transferencia de conocimiento de un profesor grande (gpt-oss-120b) a un estudiante pequeño, comparando con variantes sin SGR o con otras semillas.
- Evaluación de metodologías de ajuste fino: al publicar ramas por época, permite analizar la evolución del rendimiento a lo largo del entrenamiento y detectar sobreajuste en tareas lógicas.
- Banco de pruebas de razonamiento lógico: útil para experimentos controlados sobre puzles Knights and Knaves de 3 a 5 personas, donde alcanza un 69,7 % de acierto y permite comparar técnicas de prompting o de decodificación.
- Docencia y divulgación: sirve para ilustrar cómo un modelo de 1.500 millones de parámetros puede especializarse en una tarea concreta con datos sintéticos reescritos, sin necesidad de infraestructura grande.
- Generación de datos sintéticos para tareas lógicas: puede emplearse como generador de soluciones candidatas en pipelines de aumento de datos, filtrando después por verificación automática.
- Despliegue ligero en entornos con recursos limitados: al caber en GPUs de consumo, puede ejecutarse localmente para experimentos de razonamiento lógico sin depender de APIs externas.
- Comparación de semillas y configuraciones: la semilla 42 y las variantes publicadas permiten estudiar la varianza del entrenamiento en tareas de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 69,7 |
| Knights and Knaves, 6-8 personas (accuracy) | 31,9 |
| MATH (accuracy) | 32,9 |
| IFEval (accuracy) | 34,9 |
| ARC-Challenge (accuracy) | 63,3 |
| MBPP (pass rate) | 40,7 |

No se proporcionan resultados comparativos con el modelo base ni con otras variantes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB.
- En cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, alrededor de 0,8-1 GB, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4070); A100 o H100 no son necesarias pero permiten mayor throughput por batched inference.
- Cabe en GPUs de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM, llama.cpp u Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera una latencia baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,54 B | no disponible | Knights and Knaves (SFT con SGR) | Apache 2.0 | Hugging Face (150 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (modelo base) | Instrucciones generales | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B (base) | 1,54 B | 32.768 tokens | Modelo base sin ajuste | Apache 2.0 | Hugging Face |
| Modelos de razonamiento lógico especializados de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos directos entre este ajuste y el modelo base en la información proporcionada.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente para puzles de Knights and Knaves de 3 a 5 personas; su rendimiento cae al 31,9 % en puzles de 6 a 8 personas, lo que indica poca generalización fuera del rango entrenado.
- El idioma declarado es únicamente inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en tareas fuera de dominio: al ser un ajuste fino especializado sobre un modelo pequeño, puede producir respuestas plausibles pero incorrectas en matemáticas, código o conocimiento general.
- Los benchmarks publicados son medias de tres ejecuciones y no incluyen intervalos de confianza ni comparación con el modelo base, lo que limita la interpretación del impacto real del ajuste.
- El repositorio tiene 9,3 GB, lo que sugiere que puede contener pesos en múltiples ramas (epoch-1, epoch-2) además de los finales; conviene revisar qué rama se descarga.
- No se documentan evaluaciones de sesgo, toxicidad ni seguridad; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos potenciales del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está validado para producción en tareas generales; su uso comercial debería limitarse a nichos donde se haya evaluado específicamente.
- No se documenta soporte de tool calling ni de agentes, por lo que no es adecuado para pipelines que dependan de function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
