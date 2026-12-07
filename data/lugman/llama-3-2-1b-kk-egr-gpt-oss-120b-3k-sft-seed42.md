# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de acertijos lógicos del tipo "caballeros y bribones" (knights and knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que deducir la identidad de cada uno a partir de sus afirmaciones. El ajuste se realizó sobre 3000 de estos acertijos con entre 3 y 5 personajes, cuyas soluciones docentes fueron reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las propias respuestas del modelo alumno a la misma tarea.

Se trata de un modelo pequeño, de 1.235.814.400 parámetros, construido sobre la arquitectura transformer decoder-only de Llama 3.2, con la misma longitud de contexto que el modelo base (128 000 tokens según la familia Llama 3.2, aunque la model card no lo explicita). Su relevancia es acotada: no es un modelo de propósito general, sino un experimento de investigación sobre destilación de razonamiento mediante reescritura de soluciones y ajuste fino con semilla fija (seed 42), orientado a estudiar cómo un modelo de 1B parámetros puede aproximar el comportamiento de un profesor mucho mayor en una tarea lógica concreta.

El modelo se distribuye con licencia llama3.2, solo declara inglés como idioma y acumula 70 descargas y 0 likes en el momento de la consulta. El repositorio ocupa 7,4 GB e incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda de las tres épocas de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Llama-3.2-1B-Instruct, 128 000 tokens según la familia) |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors en precisión de entrenamiento) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Llama-3.2-1B-Instruct, un transformer decoder-only de 1,23 mil millones de parámetros con atención causal estándar y tokenizador de Llama 3. No se introduce ninguna modificación arquitectónica: el cambio respecto al base es exclusivamente de pesos, obtenidos mediante SFT sobre un dataset específico. No se documenta en la información disponible el uso de RLHF, DPO ni otras etapas de alineación posteriores al SFT.

El entrenamiento se realizó sobre 3000 acertijos de caballeros y bribones con 3 a 5 personajes, procedentes del dataset lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites (configuración `egr`). La innovación metodológica es la reescritura guiada por ejemplos (EGR): las soluciones del profesor (gpt-oss-120b) se reescriben imitando el estilo de las respuestas del propio modelo alumno a la misma tarea, de modo que el alumno aprenda de soluciones correctas pero expresadas en su propia distribución lingüística. El entrenamiento se ejecutó durante tres épocas con semilla 42, y el repositorio conserva los checkpoints de las épocas 1 y 2 en ramas separadas. No se especifican en la información disponible el número total de tokens vistos, la composición exacta del dataset ni los hiperparámetros de entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del Llama-3.2-1B-Instruct.
- Razonamiento deductivo especializado en acertijos de caballeros y bribones con 3 a 5 personajes.
- Resolución de problemas matemáticos de nivel escolar y competición (evaluado en MATH, con rendimiento bajo).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento científico de opción múltiple (evaluado en ARC-Challenge).
- Generación de código Python a nivel de función (evaluado en MBPP).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso más allá de la cadena de deducción propia de los acertijos.
- Capacidades multilingües limitadas al inglés declarado.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve como banco de pruebas para estudiar si la reescritura de soluciones docentes en el estilo del alumno (EGR) mejora la transferencia de capacidades desde un profesor de 120B a un alumno de 1B en tareas lógicas acotadas.
- Evaluación de técnicas de SFT con semilla fija: al publicarse con seed 42 y checkpoints por época, permite reproducir y comparar experimentos de ajuste fino sobre el mismo dataset.
- Generación de soluciones de acertijos lógicos como componente educativo: puede integrarse en una aplicación de entrenamiento de razonamiento deductivo que proponga y resuelva puzzles de 3 a 5 personajes, con la advertencia de que su precisión cae fuera de ese rango.
- Baseline para comparativas de modelos pequeños: útil como referencia de un modelo de 1B especializado frente a modelos generalistas del mismo tamaño en tareas de lógica y matemáticas.
- Prototipado de pipelines de evaluación de razonamiento: su tamaño reducido permite ejecutar baterías de tests de lógica en hardware modesto y comparar contra el modelo base sin ajustar.
- Estudio de degradación fuera de dominio: al conocerse sus puntuaciones en MATH, IFEval, ARC-Challenge y MBPP, sirve para medir cuánto olvida o conserva un modelo pequeño tras un SFT muy especializado.
- Docencia e ilustración de técnicas de ajuste fino: el repositorio y el dataset asociado permiten explicar el flujo completo de generación de datos sintéticos con un profesor grande y destilación en un alumno pequeño.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card:

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 61,9 |
| Knights and Knaves, 6-8 personas (accuracy) | 26,6 |
| MATH (accuracy) | 8,1 |
| IFEval (accuracy) | 45,3 |
| ARC-Challenge (accuracy) | 45,4 |
| MBPP (pass rate) | 32,4 |

No se proporcionan en la información disponible los resultados del modelo base Llama-3.2-1B-Instruct en estos mismos benchmarks, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, alrededor de 0,7 GB.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede ejecutar el modelo en fp16 o cuantizado; para despliegue en servidor, A100 o H100 sobran para una sola instancia y permiten batchear muchas peticiones.
- Cabe holgadamente en GPU consumer; también puede ejecutarse en CPU con llama.cpp u Ollama en cuantización GGUF, aunque el repo no publica pesos GGUF.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), vLLM, llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,23B | no disponible (base 128k) | Acertijos caballeros y bribones | llama3.2 | Hugging Face (70 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,23B | 128k | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Propósito general, multilingüe | Apache 2.0 | Hugging Face (oficial) |
| SmolLM2-1.7B-Instruct | 1,71B | 8k | Propósito general, eficiente | Apache 2.0 | Hugging Face (oficial) |

El modelo de lugman es el único de la comparativa entrenado específicamente para una tarea lógica concreta; los otros tres son modelos generalistas con licencias más permisivas (Apache 2.0 en Qwen y SmolLM) y contextos declarados. No se dispone de resultados comparables de los tres modelos generalistas en los benchmarks de la model card, por lo que la comparación numérica de rendimiento no está disponible.

## Limitaciones y advertencias

- Especialización estrecha: el rendimiento cae de 61,9 % a 26,6 % al pasar de acertijos de 3-5 a 6-8 personajes, lo que indica una generalización limitada incluso dentro de la misma familia de tareas.
- Rendimiento bajo en tareas generales: MATH 8,1 %, MBPP 32,4 % e IFEval 45,3 %, lo que desaconseja su uso como modelo de propósito general.
- Riesgo de alucinación: al ser un modelo de 1B parámetros ajustado sobre un dataset sintético, puede generar cadenas de deducción plausibles pero incorrectas, especialmente fuera de la distribución de 3-5 personajes.
- Sesgos conocidos: no se documentan en la model card; al heredar el base Llama-3.2-1B-Instruct, arrastra los sesgos de su corpus de entrenamiento original, no evaluados aquí.
- Idioma: solo se declara inglés; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de desplegar en producción.
- Contexto: la model card no especifica la longitud de contexto efectiva tras el ajuste; el valor de 128k es el del base y no está garantizado que se conserve.
- Datos sintéticos: las soluciones de entrenamiento fueron generadas por gpt-oss-120b, por lo que el modelo puede reproducir errores del profesor no detectados en la reescritura.
- Madurez: 70 descargas y 0 likes indican un modelo de investigación sin validación comunitaria; no hay informes independientes de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-120B-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
