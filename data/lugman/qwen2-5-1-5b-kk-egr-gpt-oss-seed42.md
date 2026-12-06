# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-Seed42

## Resumen

Qwen2.5-1.5B-KK-EGR-GPT-OSS-Seed42 es un ajuste fino supervisado del modelo instructivo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario independiente lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo caballeros y escuderos (Knights and Knaves), donde cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones. El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, con soluciones generadas por gpt-oss-120b y reescritas mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución imitando el estilo de las respuestas del propio estudiante a la misma tarea.

Se trata de un modelo denso de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones), con licencia Apache 2.0 y pesos en formato safetensors compatibles con transformers y text-generation-inference. Su relevancia es acotada: no es un modelo de propósito general, sino un experimento de destilación de razonamiento sobre un dominio muy concreto, útil para estudiar cómo el ajuste fino con datos reescritos afecta al rendimiento en tareas de lógica formal y cómo se degrada al aumentar la dificultad (de 3-5 a 6-8 personas).

El modelo declara únicamente el idioma inglés y hereda la arquitectura transformer decoder-only de la familia Qwen2.5. No se han publicado detalles sobre el número de tokens de entrenamiento ni sobre el proceso de alineación, más allá de que parte de un modelo ya instruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), densa |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2.5 con 1.543.714.304 parámetros. No se introducen cambios arquitectónicos: se conserva la estructura del modelo base y se aplica entrenamiento supervisado sobre un dataset específico de puzles lógicos.

El conjunto de entrenamiento consta de 3.000 puzles Knights and Knaves con entre 3 y 5 personas. Las soluciones docentes fueron generadas por gpt-oss-120b y posteriormente reescritas con Exemplar-Guided Rewriting (EGR), una técnica que reescribe cada solución adoptando el estilo de las respuestas que el propio modelo estudiante daba a la misma tarea. El dataset está publicado como lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites, configuración `egr`. El entrenamiento se ejecutó con semilla 42 y consta de tres épocas; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. No se documentan en la información disponible detalles sobre el número total de tokens, la composición exacta del dataset más allá de los puzles, ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base instructivo.
- Razonamiento lógico formal sobre puzles Knights and Knaves de 3 a 5 personas, con una precisión media del 60,1 % en tres ejecuciones de evaluación.
- Resolución de puzles más grandes (6 a 8 personas) con rendimiento notablemente inferior, del 22,2 %.
- Razonamiento matemático básico, con un 28,0 % de precisión en MATH.
- Seguimiento de instrucciones, con un 29,2 % en IFEval.
- Razonamiento científico de opción múltiple, con un 63,0 % en ARC-Challenge.
- Generación de código en Python, con una tasa de aprobación del 39,0 % en MBPP.
- No se documenta soporte de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve como caso de estudio controlado para medir cómo el ajuste fino con soluciones reescritas por un profesor grande (gpt-oss-120b) afecta a la precisión en lógica formal, comparando las ramas epoch-1 y epoch-2 con el modelo base.
- Evaluación de generalización en dificultad: permite analizar la caída de rendimiento entre puzles de 3-5 personas (60,1 %) y de 6-8 personas (22,2 %), útil para estudiar el sobreajuste a la longitud y estructura del dato de entrenamiento.
- Generación de datos sintéticos de lógica: el modelo puede producir soluciones paso a paso en el formato de los puzles Knights and Knaves, aprovechables como material de aumento de datos para entrenar modelos mayores.
- Docencia y demostraciones: sirve para ilustrar en clases o talleres cómo un modelo de 1,5 mil millones de parámetros aborda razonamiento deductivo y dónde falla, con ejemplos reproducibles de 3 a 5 personas.
- Pruebas de pipelines de inferencia: al ser un modelo pequeño con pesos safetensors y compatibilidad con text-generation-inference y endpoints_compatible, es adecuado para validar despliegues de transformers o TGI antes de escalar a modelos mayores.
- Evaluación comparativa de técnicas de reescritura: al existir el dataset EGR publicado, se puede replicar el entrenamiento con otras estrategias de reescritura y comparar contra este checkpoint con semilla fija (42), lo que facilita la reproducibilidad.

## Benchmarks y rendimiento

Resultados publicados en la model card, media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Métrica | Resultado |
|---|---|---|
| Knights and Knaves, 3-5 personas | Precisión | 60,1 |
| Knights and Knaves, 6-8 personas | Precisión | 22,2 |
| MATH | Precisión | 28,0 |
| IFEval | Precisión | 29,2 |
| ARC-Challenge | Precisión | 63,0 |
| MBPP | Tasa de aprobación | 39,0 |

No se han publicado en la información disponible resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otros modelos de la misma categoría para estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 3,1 GB solo para los pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: alrededor de 1,6 GB para los pesos; en 4 bits, alrededor de 0,8 GB. No se publican versiones GGUF oficiales, por lo que la cuantización requeriría convertir los safetensors con herramientas externas.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM puede ejecutar el modelo en fp16 con contexto moderado; una RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB o RTX 4090 de 24 GB son suficientes. Para despliegue en servidor, A100 o H100 no son necesarias por tamaño, pero permiten mayor throughput por lote.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con 6 GB o más en fp16, y en GPU con 4 GB o menos si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference) y endpoints compatibles (tag endpoints_compatible). No se documenta soporte oficial de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-GPT-OSS-Seed42 | 1.543.714.304 | no disponible | Puzles Knights and Knaves (3-5 personas) | apache-2.0 | Hugging Face, 137 descargas |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1.543.714.304 | no disponible en esta ficha | Propósito general, instrucciones | apache-2.0 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | no disponible en esta ficha | no disponible en esta ficha | Propósito general, instrucciones | apache-2.0 | Hugging Face |

La comparación directa con el modelo base es la más relevante: este checkpoint parte de Qwen2.5-1.5B-Instruct y no se han publicado en la información disponible las puntuaciones del base en los mismos benchmarks (Knights and Knaves, MATH, IFEval, ARC-Challenge, MBPP), por lo que no es posible cuantificar la mejora o el deterioro respecto al original.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste fino se centra en puzles Knights and Knaves de 3 a 5 personas; el rendimiento cae al 22,2 % en puzles de 6 a 8 personas, lo que sugiere poca generalización fuera de la distribución de entrenamiento.
- Riesgo de sobreajuste al formato: las soluciones se reescribieron imitando el estilo del estudiante, lo que puede reforzar patrones superficiales en lugar de estrategias de razonamiento generalizables.
- Riesgo de alucinación: como todo modelo generativo de este tamaño, puede producir deducciones lógicas incorrectas con apariencia de plausibilidad, especialmente en puzles con más personajes o restricciones encadenadas.
- Idioma: solo se declara inglés; no hay evidencia de soporte multilingüe ni de calidad en castellano.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo se distribuye sin garantías y el autor no ofrece soporte ni mantenimiento documentado.
- Resultados moderados en tareas generales: MATH 28,0 %, IFEval 29,2 % y MBPP 39,0 % indican que no es adecuado como modelo de propósito general para producción en matemáticas, seguimiento de instrucciones o código.
- Sin datos de sesgo: no se documentan evaluaciones de sesgo, toxicidad ni seguridad en la información disponible.
- Repositorio de 9,3 GB para un modelo de 1,5 mil millones de parámetros: el tamaño incluye probablemente múltiples ramas (epoch-1, epoch-2 y pesos finales), lo que conviene tener en cuenta al descargar.
- Fecha de creación futura (2026-12-03) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
