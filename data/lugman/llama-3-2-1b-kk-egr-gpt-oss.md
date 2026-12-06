# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS

## Resumen

Llama-3.2-1B-KK-EGR-GPT-OSS es un ajuste fino supervisado de meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles lógicos del tipo "caballeros y escuderos" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se realizó sobre 3.000 puzles de entre 3 y 5 personas cuyas soluciones fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las respuestas propias del estudiante a la misma tarea.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.400 parámetros reales según los pesos en safetensors, y parte de la base instruct ya alineada de Meta. No se trata de un modelo de propósito general: es un artefacto de investigación centrado en mejorar el razonamiento deductivo de un modelo pequeño mediante destilación de estilo desde un profesor mucho mayor (gpt-oss-120b).

Su relevancia actual reside en que demuestra una técnica de destilación barata (reescritura guiada por ejemplos) aplicada a un modelo de 1B parámetros, con resultados medibles en puzles de 3 a 5 personas (63,2% de precisión) y una caída marcada en puzles de 6 a 8 personas (29,2%). Es útil como referencia para quienes investigan razonamiento simbólico en modelos pequeños y destilación de cadenas de pensamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 1B Instruct: 128.000 tokens, segun la base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar a 8 y 4 bits via herramientas externas) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint meta-llama/Llama-3.2-1B-Instruct, que emplea la arquitectura transformer decoder-only de Llama 3.2 con atención por grupos (GQA) y RoPE. No se introducen cambios arquitectónicos: el ajuste afecta únicamente a los pesos. El entrenamiento se realizó durante tres épocas sobre 3.000 puzles Knights and Knaves de 3 a 5 personas, con semilla 3407. Las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y la segunda época.

La innovación principal es el método EGR (Exemplar-Guided Rewriting): las soluciones del profesor gpt-oss-120b no se usan directamente, sino que se reescriben imitando el estilo de las respuestas que el propio estudiante (Llama-3.2-1B-Instruct) produce para la misma tarea. De este modo se reduce la discrepancia de distribución entre el estilo del profesor y el del estudiante, lo que facilita la destilación en un modelo pequeño. El dataset de entrenamiento está publicado como `lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites`, configuración `egr`. No se documenta el uso de RLHF o DPO adicionales sobre este ajuste.

## Capacidades

- Razonamiento deductivo en puzles Knights and Knaves de 3 a 5 personas, tarea principal del ajuste.
- Razonamiento deductivo degradado en puzles de 6 a 8 personas (29,2% de precisión).
- Generación de texto conversacional en inglés, heredada de la base instruct.
- Seguimiento de instrucciones básico (46,5% en IFEval).
- Razonamiento matemático limitado (6,5% en MATH).
- Generación de código básica (31,2% de pass rate en MBPP).
- Conocimiento general moderado para su tamaño (45,1% en ARC-Challenge).
- Soporte de tool calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el ajuste se limita a una tarea de razonamiento de un solo paso lógico.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en destilación de razonamiento: sirve como caso de estudio reproducible de la técnica EGR, comparando las ramas `epoch-1` y `epoch-2` para analizar la evolución del aprendizaje en un modelo de 1B parámetros.
- Evaluación de razonamiento simbólico en modelos pequeños: permite medir hasta qué punto un modelo de 1B parámetros puede resolver puzles lógicos de 3 a 5 personas con un 63,2% de precisión, como línea base frente a modelos mayores.
- Generación de datos sintéticos de razonamiento: el modelo puede producir cadenas de razonamiento estilo "caballeros y escuderos" que sirvan como ejemplos para entrenar o evaluar otros modelos.
- Docencia y divulgación: útil para explicar la diferencia entre ajuste fino supervisado y destilación de estilo en charlas o talleres, con métricas concretas por benchmark.
- Pruebas de regresión de pipelines de evaluación: al ser pequeño y ligero, se puede desplegar en CI para validar harness de evaluación de razonamiento lógico antes de pasar a modelos mayores.
- Experimentos de cuantización: su tamaño (1,2B parámetros) permite probar cuantizaciones a 8 y 4 bits en GPU de consumo y medir la degradación en la tarea de Knights and Knaves.
- Prototipado de asistentes de lógica: para demos interactivas que resuelvan puzles de 3 a 5 personas en inglés, aceptando la limitación en puzles más grandes.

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

No se han publicado en la información disponible resultados comparativos con el modelo base ni con otras alternativas para estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: aproximadamente 1,3-1,5 GB para pesos.
- VRAM estimada en cuantización 4 bits: aproximadamente 0,8-1 GB para pesos.
- GPU recomendadas: cualquier GPU de consumo con al menos 8 GB (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto corto; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en fp16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`); también es viable con llama.cpp, Ollama o vLLM tras convertir los pesos a los formatos correspondientes, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-GPT-OSS | 1,2B | no disponible (base: 128k) | Knights and Knaves 3-5 personas | llama3.2 | Hugging Face (376 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,2B | 128k | Propósito general, instruct | llama3.2 | Hugging Face (oficial) |
| gpt-oss-120b (profesor) | 120B (MoE) | no disponible | Propósito general, razonamiento | no disponible | no disponible |

La comparación relevante es con el modelo base: el ajuste mejora la precisión en Knights and Knaves de 3 a 5 personas, pero no se dispone en la información proporcionada de la puntuación del base en esa misma tarea, por lo que no puede cuantificarse la ganancia. Frente a gpt-oss-120b, el modelo es dos órdenes de magnitud menor y está especializado en una única tarea.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se centra en Knights and Knaves de 3 a 5 personas; el rendimiento cae al 29,2% en puzles de 6 a 8 personas.
- Razonamiento matemático muy limitado (6,5% en MATH) y generación de código moderada (31,2% en MBPP).
- Solo inglés declarado; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinación en tareas fuera de la distribución de entrenamiento, dado el tamaño reducido y el ajuste específico.
- Licencia llama3.2: uso comercial sujeto a los términos de la Llama 3.2 Community License, con restricciones de atribución y de uso aceptable; conviene revisarla antes de producción.
- No se documentan sesgos específicos, pero al derivar de Llama 3.2 1B Instruct hereda los sesgos de la base.
- El modelo tiene 0 likes y 376 descargas, lo que sugiere escasa validación por parte de la comunidad; no hay evidencia de uso en producción.
- Las ramas `epoch-1` y `epoch-2` pueden confundir a quien descargue el repositorio; hay que verificar qué rama se carga.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
