# lugman/Qwen2.5-1.5B-KK-SGR-Opus-DeepSeek

## Resumen

Qwen2.5-1.5B-KK-SGR-Opus-DeepSeek es un ajuste fino (fine-tune) del modelo Qwen/Qwen2.5-1.5B-Instruct publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos de tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes dicen la verdad y cuáles mienten a partir de sus afirmaciones. El ajuste se ha realizado sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash siguiendo una instrucción afinada por Claude Opus 5.5 y una técnica denominada Surprisal-Guided Rewriting (SGR).

La relevancia de este modelo es acotada: no pretende ser un modelo de propósito general competitivo, sino un experimento de investigación sobre cómo la reescritura guiada por sorpresa de los datos de entrenamiento puede mejorar el rendimiento de un modelo pequeño en una tarea de razonamiento concreta. Con 1.543.714.304 parámetros y una licencia Apache 2.0, es un modelo ligero y desplegable en hardware de consumo, pero su utilidad práctica fuera del dominio de los puzles lógicos es limitada.

El modelo se distribuye en formato safetensors, con un tamaño de repositorio de 9,3 GB, e incluye ramas con los pesos tras la primera y la segunda época de entrenamiento (epoch-1 y epoch-2). La model card reporta métricas medias de tres ejecuciones de evaluación en varios benchmarks, que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-1.5B-Instruct; el valor concreto no se especifica) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de aproximadamente 1.500 millones de parámetros. El ajuste fino se realizó sobre el conjunto de datos lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites (configuración `sgr`), compuesto por 3.000 puzles de Knights and Knaves de 3 a 5 personas. Las soluciones docentes originales fueron reescritas por DeepSeek v4.1 Flash bajo una instrucción afinada por Claude Opus 5.5, aplicando Surprisal-Guided Rewriting (SGR), una técnica que busca acercar las reescrituras al estilo que el propio modelo estudiante generaría, reduciendo la discrepancia de distribución entre datos docentes y salida del alumno.

El entrenamiento se ejecutó durante tres épocas con semilla 3407; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época. No se especifican en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los puzles, ni si se aplicaron etapas de RLHF o DPO adicionales. La innovación técnica destacable es precisamente el pipeline de reescritura SGR, orientado a mejorar la eficiencia del ajuste fino en modelos pequeños.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en puzles de Knights and Knaves de 3 a 5 personas (rendimiento reportado del 76,7 % de precisión).
- Razonamiento lógico extendido a configuraciones de 6 a 8 personas, con rendimiento notablemente inferior (37,8 %).
- Capacidades matemáticas básicas (MATH: 31,3 % de precisión).
- Seguimiento de instrucciones (IFEval: 34,8 % de precisión).
- Razonamiento científico a nivel de ARC-Challenge (63,6 %).
- Generación de código a nivel de MBPP (40,6 % de pass rate).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Resolución de puzles lógicos de Knights and Knaves en entornos educativos: el modelo está entrenado específicamente para este tipo de problemas de 3 a 5 personas, por lo que puede emplearse como tutor o generador de soluciones en asignaturas de lógica y razonamiento deductivo.
- Investigación sobre reescritura de datos de entrenamiento: sirve como caso de estudio reproducible del pipeline Surprisal-Guided Rewriting, útil para investigadores que quieran replicar o comparar técnicas de destilación y reescritura de datos docentes en modelos pequeños.
- Generación de datos sintéticos de razonamiento: dado su ajuste en puzles lógicos, puede utilizarse para producir variantes de problemas y soluciones que alimenten otros pipelines de entrenamiento, siempre con validación posterior.
- Evaluación comparativa de modelos pequeños en tareas de lógica: al estar basado en Qwen2.5-1.5B-Instruct, permite medir de forma controlada la ganancia de un ajuste fino especializado frente al modelo base en benchmarks de razonamiento.
- Despliegue en entornos con recursos limitados: con 1.543 millones de parámetros y licencia Apache 2.0, puede ejecutarse en GPU de consumo para prototipos de asistentes conversacionales de dominio acotado.
- Pruebas de seguimiento de instrucciones y matemáticas básicas: los resultados en IFEval y MATH permiten usarlo como baseline en experimentos de ajuste fino sobre modelos de 1,5B, aunque su rendimiento en estas áreas es moderado.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 76,7 |
| Knights and Knaves, 6-8 personas (accuracy) | 37,8 |
| MATH (accuracy) | 31,3 |
| IFEval (accuracy) | 34,8 |
| ARC-Challenge (accuracy) | 63,6 |
| MBPP (pass rate) | 40,6 |

No se han publicado en la información disponible resultados comparativos directos con el modelo base ni con otros modelos similares en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp16/bf16), aproximadamente 3,1 GB solo para los pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,6 GB; en 4 bits, alrededor de 0,8 GB (estimaciones teóricas, no verificadas en la información proporcionada).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son opciones válidas según el presupuesto.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no se mencionan explícitamente en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-Opus-DeepSeek | 1.543.714.304 | No disponible | Apache 2.0 | Hugging Face | Ajuste especializado en Knights and Knaves |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.500 millones | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo base; sin métricas comparativas publicadas aquí |
| Alternativas de 1-2B de propósito general | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada, por lo que la comparativa cuantitativa queda limitada al modelo base.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para puzles de Knights and Knaves de 3 a 5 personas; su rendimiento cae al 37,8 % en configuraciones de 6 a 8 personas, lo que indica poca generalización fuera del rango entrenado.
- Riesgo de alucinación: como todo modelo generativo de 1,5B, puede producir cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas lógicos complejos o fuera de distribución.
- Idiomas: la model card declara únicamente inglés; no hay evidencia de soporte multilingüe.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada, aunque al derivar de Qwen2.5-1.5B-Instruct hereda los sesgos del modelo base y de sus datos de preentrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no se identifican restricciones adicionales; conviene verificar los términos del dataset de entrenamiento.
- Caveat para producción: con 276 descargas y 0 likes, es un modelo de investigación con poca validación comunitaria; no se recomienda su uso en producción sin una evaluación propia en el dominio objetivo.
- El tamaño del repositorio (9,3 GB) es considerable para un modelo de 1,5B, probablemente por incluir múltiples ramas de pesos (epoch-1, epoch-2 y pesos finales), lo que conviene tener en cuenta al descargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-Opus-DeepSeek
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
