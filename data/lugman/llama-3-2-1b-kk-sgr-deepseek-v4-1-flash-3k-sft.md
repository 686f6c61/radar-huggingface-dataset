# lugman/Llama-3.2-1B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT

## Resumen

Llama-3.2-1B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que determinar la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personajes, cuyas soluciones docentes fueron reescritas por DeepSeek v4.1 Flash bajo una instrucción sintonizada por Claude Opus 5.5 aplicando una técnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que el propio modelo estudiante generaría. Se trata, por tanto, de un experimento de destilación de razonamiento sobre una base muy pequeña (1.235.814.400 parámetros) y con una ventana de contexto heredada de Llama 3.2 de 1B.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino una prueba de concepto sobre cómo el ajuste fino con datos reescritos guiados por sorpresa puede mejorar el razonamiento lógico estructurado en modelos pequeños. La model card reporta mejoras notables en puzles de 3 a 5 personas (73,3 % de precisión) frente a un rendimiento mucho más bajo en puzles de 6 a 8 personas (35,2 %), lo que evidencia la generalización limitada fuera de la distribución de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama-3.2-1B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-1B-Instruct, un transformer decoder-only de 1.235.814.400 parámetros con atención causal estándar, y se ajusta mediante SFT sobre un conjunto de 3.000 puzles Knights and Knaves de 3 a 5 personajes. Las soluciones docentes originales fueron reescritas por DeepSeek v4.1 Flash siguiendo una instrucción elaborada por Claude Opus 5.5 y aplicando Surprisal-Guided Rewriting (SGR), una técnica que selecciona o modifica las reescrituras en función de la sorpresa que provocan en el modelo estudiante, de modo que los datos de entrenamiento quedan más próximos a la distribución que el propio modelo base generaría. La semilla de entrenamiento fue 3407.

El dataset de entrenamiento es lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites, configuración `sgr`. El autor indica que el entrenamiento constó de tres épocas y que las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época respectivamente. No se especifica el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los 3.000 puzles, ni si se aplicaron etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo sobre puzles lógicos Knights and Knaves de 3 a 5 personajes, con una precisión reportada del 73,3 %.
- Razonamiento extendido a puzles de 6 a 8 personajes con precisión limitada (35,2 %).
- Resolución de problemas matemáticos de nivel MATH con precisión baja (5,1 %).
- Seguimiento de instrucciones (IFEval) con precisión del 43,6 %.
- Razonamiento científico de opción múltiple (ARC-Challenge) con precisión del 47,0 %.
- Generación de código en formato de resolución de problemas (MBPP) con una tasa de acierto del 35,5 %.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve como banco de pruebas para estudiar cómo el Surprisal-Guided Rewriting afecta al aprendizaje de razonamiento deductivo en modelos de 1B parámetros, comparando las ramas `epoch-1` y `epoch-2` frente al modelo base.
- Evaluación de generalización en puzles lógicos: permite medir la degradación del rendimiento al pasar de 3-5 a 6-8 personajes (73,3 % frente a 35,2 %), útil para estudiar límites de generalización fuera de la distribución de entrenamiento.
- Generación de datos sintéticos de razonamiento: el modelo puede emplearse para producir cadenas de razonamiento estilo Knights and Knaves que alimenten pipelines de destilación posteriores sobre modelos mayores.
- Docencia y divulgación de lógica proposicional: integrado en una interfaz sencilla, puede resolver y explicar puzles de caballeros y escuderos de hasta 5 personajes para entornos educativos.
- Pruebas de despliegue en hardware de consumo: al tener 1,2B parámetros, es adecuado para validar pipelines de inferencia (transformers, TGI) en GPU de gama media antes de escalar a modelos mayores.
- Benchmarking de técnicas de ajuste fino: sirve como referencia controlada para comparar SFT clásico frente a SFT con reescrituras guiadas por sorpresa en tareas de razonamiento estructurado.
- Filtrado y verificación de puzles: puede usarse como clasificador generativo para comprobar la coherencia de soluciones propuestas en conjuntos de datos de lógica.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 73,3 |
| Knights and Knaves, 6-8 personas (accuracy) | 35,2 |
| MATH (accuracy) | 5,1 |
| IFEval (accuracy) | 43,6 |
| ARC-Challenge (accuracy) | 47,0 |
| MBPP (pass rate) | 35,5 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos (1,23B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,7-1 GB para pesos.
- GPU recomendadas: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y en cualquier A100, H100 o L40S; también en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); llama.cpp y Ollama no están declarados en la información proporcionada, aunque al ser un modelo Llama 3.2 podrían requerir conversión previa a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT | 1,23B | no disponible | Puzles Knights and Knaves | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | no disponible en la informacion proporcionada | Instrucciones generales | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | no disponible en la informacion proporcionada | Instrucciones generales y codigo | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | no disponible en la informacion proporcionada | Instrucciones generales | Apache 2.0 | Hugging Face |

La comparación cuantitativa de rendimiento frente a estas alternativas no está disponible en la información proporcionada; los datos de benchmarks del modelo ajustado solo cubren su tarea objetivo y pruebas estándar sin línea base publicada.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se realizó exclusivamente sobre 3.000 puzles Knights and Knaves de 3 a 5 personajes; el rendimiento fuera de esa distribución cae drásticamente (35,2 % en 6-8 personajes).
- Rendimiento bajo en tareas generales: MATH 5,1 %, IFEval 43,6 %, ARC-Challenge 47,0 % y MBPP 35,5 %, lo que desaconseja su uso como modelo de propósito general.
- Riesgo de alucinación: al ser un modelo de 1,2B parámetros ajustado sobre un dominio muy concreto, puede generar razonamientos plausibles pero incorrectos, especialmente al aumentar el número de personajes o la complejidad del puzle.
- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; al heredar el modelo base Llama 3.2, arrastra los sesgos de sus datos de preentrenamiento.
- Limitaciones de idioma: solo se declara inglés; no hay evidencia de buen rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso (política de uso aceptable de Meta, obligaciones de atribución y restricciones para usos prohibidos); es necesario revisar los términos antes de un uso comercial.
- Caveat de producción: el modelo no declara soporte de tool calling ni de agentes; el autor no documenta evaluación de robustez, seguridad ni comportamiento en conversaciones multi-turno largas.
- Repositorio con ramas adicionales (`epoch-1`, `epoch-2`): es necesario verificar qué rama se carga por defecto para reproducir los resultados reportados.
- Fecha de creación del repositorio posterior a la fecha actual de referencia: conviene verificar la vigencia y el mantenimiento del modelo antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-DeepSeek-V4.1-Flash-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
