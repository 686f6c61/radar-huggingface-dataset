# lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT

## Resumen

Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de Caballeros y Escuderos (Knights and Knaves), un tipo de problema de razonamiento lógico deductivo en el que cada personaje miente siempre o dice siempre la verdad y hay que determinar la identidad de cada uno. El entrenamiento se realizó sobre 3.000 puzles de entre 3 y 5 personas, cuyas soluciones del profesor (gpt-oss-120b) fueron reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), guiada por una instrucción generada por DeepSeek v4.1 Flash.

La relevancia de este modelo es acotada y muy específica: sirve como banco de pruebas para estudiar cómo el ajuste fino con datos reescritos (destilación) afecta al razonamiento lógico de un modelo pequeño de 1.500 millones de parámetros. No es un modelo de propósito general ni compite con los modelos frontera; es un artefacto de investigación que muestra el rendimiento de un estudiante pequeño cuando se le entrena con soluciones de un profesor grande reformuladas para acercarlas a su propia distribución de salida.

El modelo conserva la arquitectura y el tokenizador del Qwen2.5-1.5B-Instruct original, con licencia Apache 2.0 y pesos en safetensors. Su ventana de contexto y sus capacidades multilingües heredadas del modelo base no se documentan en la model card, que solo declara inglés como idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada de Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | no disponible en la model card (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1.543.714.304 parámetros, resultado de un ajuste fino supervisado sobre Qwen/Qwen2.5-1.5B-Instruct. No se introduce ninguna modificación arquitectónica: se mantienen las capas, la atención y el tokenizador del modelo base. El entrenamiento consistió en tres épocas sobre 3.000 puzles de Caballeros y Escuderos de 3 a 5 personas; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y la segunda época, respectivamente. La semilla de entrenamiento fue 3407.

La innovación técnica reside en el pipeline de generación de datos, no en la arquitectura. Las soluciones del profesor (gpt-oss-120b) fueron reescritas bajo una instrucción generada por DeepSeek v4.1 Flash aplicando Surprisal-Guided Rewriting (SGR), una técnica que busca acercar las reescrituras a lo que el propio estudiante base escribiría, reduciendo la discrepancia de distribución entre las etiquetas del profesor y las salidas del alumno. El dataset de entrenamiento es `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `sgr-deepseek-agent`. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento lógico deductivo sobre puzles de Caballeros y Escuderos de 3 a 5 personas, tarea para la que fue específicamente ajustado.
- Resolución de problemas aritméticos y matemáticos de nivel escolar (evaluado en MATH).
- Seguimiento de instrucciones (evaluado en IFEval).
- Razonamiento científico de opción múltiple (evaluado en ARC-Challenge).
- Generación de código Python a partir de descripciones (evaluado en MBPP).
- Soporte de tool calling / function calling: no disponible en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado; el nombre del modelo menciona "Agent" por el pipeline de generación de datos, no por capacidades agénticas.
- Capacidades multilingües: solo se declara inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre destilación de razonamiento: el modelo sirve para estudiar cómo el Surprisal-Guided Rewriting afecta a la transferencia de capacidad lógica de un profesor grande (gpt-oss-120b) a un estudiante pequeño de 1.500 millones de parámetros, comparando las ramas `epoch-1` y `epoch-2`.
- Evaluación de robustez en puzles lógicos: permite medir la degradación del rendimiento al aumentar el número de personajes (de 3-5 a 6-8), lo que resulta útil para analizar la generalización fuera de la distribución de entrenamiento.
- Banco de pruebas de ajuste fino con datos sintéticos: al estar entrenado sobre datos reescritos por un LLM, es un caso de estudio para analizar el fenómeno de colapso de distribución y la fidelidad de las etiquetas del profesor.
- Generación de soluciones paso a paso en tareas de lógica: puede emplearse como componente de un sistema mayor que necesite resolver puzles de Caballeros y Escuderos con explicación del razonamiento, siempre que se validen las salidas.
- Evaluación comparativa de modelos pequeños: sirve como referencia en estudios que comparen el rendimiento de modelos de ~1.5B en MATH, IFEval, ARC-Challenge y MBPP frente a alternativas de tamaño similar.
- Docencia y divulgación: útil para demostrar de forma práctica las diferencias entre un modelo base y su versión ajustada en una tarea de razonamiento acotada.

## Benchmarks y rendimiento

Resultados publicados en la model card (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Puntuación |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 71,1 |
| Knights and Knaves, 6-8 personas (accuracy) | 32,2 |
| MATH (accuracy) | 25,6 |
| IFEval (accuracy) | 38,1 |
| ARC-Challenge (accuracy) | 57,8 |
| MBPP (pass rate) | 35,8 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en los mismos benchmarks dentro de la información disponible, por lo que no es posible cuantificar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,1 GB solo para pesos (1.543.714.304 parámetros × 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,6 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,8 GB para pesos.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para despliegue en producción, A100 o H100 si se necesita alto throughput.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 6 GB o más en fp16, y en tarjetas de 4 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp y Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT | 1.543.714.304 | no disponible | Apache 2.0 | Hugging Face (275 descargas) | Ajuste fino especializado en Knights and Knaves |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.500 millones | 32.768 tokens (modelo base) | Apache 2.0 | Hugging Face | Modelo base; propósito general; sin datos de benchmarks en esta ficha |
| Modelos de ~1.5B de otras familias (p. ej. Llama 3.2 1B, Gemma 2 2B) | 1.000-2.000 millones | variable | licencias propias | Hugging Face | Alternativas de tamaño similar para propósito general; no comparables directamente en la tarea específica |

No se dispone de datos de benchmarks del modelo base ni de alternativas en la misma tarea dentro de la información proporcionada, por lo que la comparación de rendimiento no es posible.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino se limita a puzles de Caballeros y Escuderos de 3 a 5 personas; el rendimiento cae drásticamente con 6-8 personas (32,2 % frente a 71,1 %), lo que indica escasa generalización fuera de la distribución de entrenamiento.
- Riesgo de alucinación: al ser un modelo pequeño ajustado sobre datos sintéticos, puede generar cadenas de razonamiento plausibles pero incorrectas, especialmente en problemas lógicos más complejos que los vistos en entrenamiento.
- Idiomas: solo se declara inglés; no hay evidencia de capacidades en castellano u otros idiomas.
- Sesgos: no se documentan análisis de sesgos; al heredar el modelo base y entrenarse sobre un corpus sintético muy específico, los sesgos del modelo base pueden persistir sin evaluar.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas; aun así, conviene verificar los términos del modelo base.
- Caveat para producción: con 275 descargas, 0 likes y sin documentación sobre cuantizaciones, tool calling ni contexto, no es recomendable para despliegues en producción sin una evaluación propia exhaustiva.
- Los resultados de benchmarks son la media de tres ejecuciones; no se reporta desviación típica ni intervalos de confianza.
- El nombre del modelo incluye "Agent" y "DeepSeek", pero esto hace referencia al pipeline de generación de datos, no a capacidades agénticas ni a que el modelo sea de DeepSeek.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-DeepSeek-Agent-GPT-OSS-3K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
