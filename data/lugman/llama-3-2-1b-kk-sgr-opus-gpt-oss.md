# lugman/Llama-3.2-1B-KK-SGR-Opus-GPT-OSS

## Resumen

Llama-3.2-1B-KK-SGR-Opus-GPT-OSS es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y escuderos" (knights and knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El entrenamiento se realizó sobre 3.000 de estos acertijos, con soluciones generadas por gpt-oss-120b como profesor y reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por instrucciones de Claude Opus 5.5.

La relevancia de este modelo es acotada: no pretende competir con modelos de propósito general, sino demostrar una metodología de destilación de razonamiento en modelos muy pequeños. Con 1.235.814.400 parámetros y una ventana de contexto heredada de Llama 3.2 (128.000 tokens según la familia base, aunque no confirmada en la model card), el modelo prioriza el razonamiento lógico estructurado sobre capacidades generales.

Es un modelo de investigación que ilustra cómo un fine-tune de 1B de parámetros puede mejorar sustancialmente en una tarea concreta de razonamiento (72,1% de acierto en acertijos de 3 a 5 personas) a costa de degradar otras capacidades, como se observa en los resultados de MATH (4,7%) o IFEval (44,9%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Llama 3.2 Instruct: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only de la familia Llama 3.2 con 1.235.814.400 parámetros. El ajuste fino se realizó sobre 3.000 acertijos de caballeros y escuderos con 3 a 5 personajes, cuyas soluciones fueron generadas por gpt-oss-120b (modelo profesor de 120B) y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR). Esta técnica, guiada por una instrucción diseñada con Claude Opus 5.5, busca acercar las reescrituras al estilo que el propio modelo estudiante (el Llama-3.2-1B) produciría, reduciendo la discrepancia de distribución entre profesor y alumno.

El dataset utilizado es lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `sgr-no-exemplars`. El entrenamiento se ejecutó durante tres épocas con semilla 3407, y los pesos de la primera y segunda época están disponibles en las ramas `epoch-1` y `epoch-2`. No se especifican en la model card detalles sobre el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Razonamiento lógico deductivo en acertijos de caballeros y escuderos de 3 a 5 personajes (72,1% de acierto).
- Razonamiento extendido a acertijos de 6 a 8 personajes con rendimiento notablemente inferior (34,8%).
- Generación de texto conversacional, heredada del modelo base Llama-3.2-1B-Instruct.
- Capacidad limitada de matemáticas (4,7% en MATH) e instrucciones (44,9% en IFEval).
- Capacidad limitada de código (35,7% de pass rate en MBPP).
- Conocimiento general moderado (47,9% en ARC-Challenge).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en destilación de razonamiento: el modelo sirve como caso de estudio para evaluar técnicas como Surprisal-Guided Rewriting en la transferencia de capacidades de razonamiento desde modelos grandes (gpt-oss-120b) a modelos pequeños (1B).
- Generación de problemas de lógica educativos: puede utilizarse para producir y resolver acertijos de caballeros y escuderos en entornos de enseñanza de lógica proposicional, con la ventaja de su bajo coste computacional.
- Benchmark de referencia para fine-tunes en tareas específicas: útil para comparar metodologías de ajuste fino en modelos de 1B parámetros sobre tareas de razonamiento estructurado.
- Prototipado rápido en entornos con recursos limitados: al caber en GPUs de consumo, permite experimentar con pipelines de razonamiento lógico sin infraestructura dedicada.
- Evaluación de degradación de capacidades generales: sirve para estudiar el olvido catastrófico (catastrophic forgetting) tras un fine-tune especializado, comparando sus resultados en MATH, IFEval o MBPP con el modelo base.
- Reproducción de experimentos: la disponibilidad de las ramas `epoch-1` y `epoch-2` y de la semilla 3407 facilita la reproducibilidad de los resultados en estudios de ajuste fino.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 72,1 |
| Knights and Knaves, 6-8 personas (accuracy) | 34,8 |
| MATH (accuracy) | 4,7 |
| IFEval (accuracy) | 44,9 |
| ARC-Challenge (accuracy) | 47,9 |
| MBPP (pass rate) | 35,7 |

No se proporcionan resultados comparativos con el modelo base ni con alternativas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB (1.235.814.400 parámetros × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3 GB; en 4 bits: aproximadamente 0,7 GB (estimaciones teóricas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe holgadamente en GPUs de consumo, incluidas las integradas en portátiles con 6-8 GB de VRAM compartida.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se han publicado versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-Opus-GPT-OSS | 1,24B | no disponible (base: 128k) | Acertijos caballeros y escuderos | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k | Propósito general | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Propósito general | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,71B | 8k | Propósito general | Apache 2.0 | Hugging Face |

La comparación con alternativas de propósito general es orientativa: este modelo está especializado en una tarea concreta y no se han publicado evaluaciones cruzadas con los modelos citados en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el rendimiento cae drásticamente fuera de los acertijos de 3 a 5 personajes (34,8% en 6-8 personajes) y en tareas generales (MATH 4,7%, MBPP 35,7%).
- Posible olvido catastrófico: el fine-tune sobre una tarea específica puede haber degradado capacidades del modelo base; no se ofrecen comparaciones directas con Llama-3.2-1B-Instruct.
- Solo inglés: la model card declara únicamente el idioma inglés, por lo que el uso en castellano no está respaldado.
- Riesgo de alucinación: como todo modelo generativo de pequeño tamaño, puede producir razonamientos plausibles pero incorrectos, especialmente en acertijos con más personajes.
- Licencia Llama 3.2 Community License: impone restricciones de uso comercial (cláusula de 700 millones de usuarios mensuales, requisitos de atribución y prohibiciones de uso), por lo que debe revisarse antes de un despliegue en producción.
- Sin datos sobre sesgos: no se han publicado evaluaciones de sesgo, toxicidad o robustez.
- Sin cuantizaciones publicadas: la ausencia de versiones GGUF o AWQ limita el despliegue en entornos de bajos recursos sin conversión manual.
- Dataset y evaluación de autor único: los resultados provienen del propio autor y no han sido verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-Opus-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
