# lugman/Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario independiente lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que determinar la identidad de cada uno a partir de sus afirmaciones.

La particularidad del entrenamiento es el mecanismo de "auto-reescritura" (self-rewrite): se parte de 3.000 puzles de entre 3 y 5 personas cuyas soluciones fueron generadas originalmente por un modelo profesor (GPT-OSS-120B, según el nombre del dataset) y posteriormente reescritas por el propio modelo estudiante. Cuando el estudiante no producía una reescritura válida, se conservaba la solución del profesor. El entrenamiento se realizó con semilla 3407 y tres épocas, con ramas publicadas para las épocas 1 y 2.

Se trata de un modelo de nicho, con 1.543.714.304 parámetros y licencia Apache 2.0, pensado para investigación sobre destilación, auto-mejora y razonamiento deductivo en modelos pequeños, más que para uso general en producción. Su relevancia radica en documentar empíricamente cómo un modelo de 1,5B puede mejorar en una tarea de razonamiento estructurado mediante datos reescritos por sí mismo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,54B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct, 32.768 tokens segun la familia base, no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de la familia Qwen2.5: un transformer decoder-only denso con atención de consultas agrupadas (GQA), normalización RMSNorm y activación SwiGLU. El ajuste fino es un SFT completo (no se indica LoRA ni otro método parametrizado) sobre el checkpoint Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales confirmados por los safetensors.

El dataset de entrenamiento es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `self-rewrite`, compuesto por 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones del profesor (GPT-OSS-120B) fueron reescritas por el propio estudiante, y solo se conservaron las reescrituras válidas; en caso contrario se usó la solución original del profesor. El entrenamiento se ejecutó durante tres épocas con semilla 3407, y el repositorio publica ramas `epoch-1` y `epoch-2` con los pesos intermedios. No se documentan fases de RLHF ni DPO, ni datos de entrenamiento más allá de este corpus sintético.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas (y, con menor precisión, de 6 a 8).
- Resolución de problemas matemáticos de nivel competición (MATH), con precisión medida del 37,6 %.
- Seguimiento de instrucciones formateadas (IFEval), con precisión del 37,1 %.
- Generación de código Python a nivel de función (MBPP), con tasa de aprobación del 42,4 %.
- Razonamiento científico de opción múltiple (ARC-Challenge), con precisión del 68,1 %.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles como funcionalidad documentada; el modelo está orientado a un único paso de razonamiento deductivo.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación sobre auto-mejora y destilación: el modelo sirve como caso de estudio reproducible de cómo un estudiante de 1,5B reescribe soluciones de un profesor de mayor tamaño y mejora en la tarea objetivo; útil para comparar curvas de aprendizaje entre épocas usando las ramas `epoch-1` y `epoch-2`.
- Generación de datos sintéticos para puzles lógicos: se puede usar para producir soluciones candidatas de Knights and Knaves que luego se filtran y se incorporan a pipelines de aumento de datos para entrenar modelos mayores.
- Evaluación de razonamiento deductivo en modelos pequeños: actúa como baseline especializado para medir hasta qué punto un modelo de 1,5B puede resolver restricciones lógicas con 3-5 personajes frente a modelos generalistas del mismo tamaño.
- Docencia y divulgación: permite ilustrar en un cuaderno de Jupyter cómo un SFT acotado desplaza el comportamiento de un modelo Instruct hacia una tarea concreta, con métricas antes/después medibles.
- Pruebas de robustez y alucinación: al ser un modelo de nicho, es útil para estudiar cómo generaliza (o falla) fuera de su distribución, por ejemplo en puzles de 6-8 personas donde la precisión cae al 3,8 %.
- Despliegue ligero en entornos con recursos limitados: con 1,54B parámetros y pesos safetensors, cabe en GPUs de consumo para experimentación local con transformers o TGI, aunque no se documentan cuantizaciones oficiales.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card del autor:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 17,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 3,8 |
| MATH (accuracy) | 37,6 |
| IFEval (accuracy) | 37,1 |
| ARC-Challenge (accuracy) | 68,1 |
| MBPP (pass rate) | 42,4 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste fino a partir de la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos (1,54B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,6 GB para pesos; en 4 bits, alrededor de 0,8 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; A100, H100, L40S o RTX 4090 sobran para este tamaño y permiten batches grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090, así como en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM requerirían conversión a GGUF o configuración específica, no documentadas por el autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT | 1,54B | no disponible | Knights and Knaves (SFT) | Apache 2.0 | Hugging Face (135 descargas) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (familia base) | Uso general, instrucciones | Apache 2.0 | Hugging Face (modelo base) |
| Qwen2.5-1.5B (base) | 1,54B | 32.768 tokens (familia base) | Modelo preentrenado | Apache 2.0 | Hugging Face |
| Un modelo de razonamiento mayor tipo GPT-OSS-120B (profesor del dataset) | ~120B (segun el nombre del dataset) | no disponible | Razonamiento general | no disponible | no disponible |

La comparación directa con el modelo base en la tarea de Knights and Knaves no está publicada en la informacion disponible, por lo que no puede afirmarse la magnitud de la mejora. Frente a modelos de razonamiento de mayor tamaño, este ajuste ofrece un coste de inferencia muy inferior a cambio de una especialización estrecha.

## Limitaciones y advertencias

- Especialización muy estrecha: el ajuste se limita a puzles de Knights and Knaves de 3 a 5 personas; la precisión cae al 3,8 % en puzles de 6 a 8 personas, lo que indica escasa generalización más allá de la distribución de entrenamiento.
- Precisión absoluta baja incluso en su tarea objetivo: 17,4 % de accuracy en el rango entrenado sugiere que el modelo no es fiable para uso autónomo en resolución de puzles lógicos.
- Riesgo de alucinación: como todo modelo generativo de 1,5B, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera de la distribución de entrenamiento.
- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado y previsiblemente será deficiente.
- Datos de entrenamiento sintéticos: el corpus se generó con un profesor (GPT-OSS-120B) y reescrituras del propio estudiante, lo que puede propagar sesgos y errores del profesor y del estudiante.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene revisar los términos del dataset de entrenamiento.
- Sin cuantizaciones oficiales ni benchmarks de latencia/throughput publicados, lo que dificulta planificar un despliegue en producción.
- Trazabilidad limitada: autor independiente, 0 likes y 135 descargas en el momento de la consulta; no hay paper ni blog asociado en la informacion disponible.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; no debe asumirse que las hereda del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-Self-Rewrite-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio de la familia Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper tecnico de Qwen2.5: https://arxiv.org/abs/2412.15115
