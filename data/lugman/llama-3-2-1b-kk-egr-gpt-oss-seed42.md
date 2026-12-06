# lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-Seed42

## Resumen

Llama-3.2-1B-KK-EGR-GPT-OSS-Seed42 es un ajuste fino (fine-tuning) supervisado de meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario lugman en Hugging Face. El modelo está especializado en la resolución de puzles de "caballeros y escuderos" (knights and knaves), un tipo de problema de razonamiento lógico en el que cada personaje miente siempre o dice siempre la verdad. El ajuste se realizó sobre 3.000 puzles con soluciones reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR).

La relevancia del modelo es acotada y experimental: se trata de un ejercicio de destilación de estilo de razonamiento desde un modelo profesor grande hacia un modelo pequeño, no de un modelo de propósito general. Con 1.235.814.400 parámetros y una ventana de contexto heredada de Llama 3.2 (128.000 tokens en el modelo base, aunque no se especifica en la model card del ajuste), el modelo conserva la arquitectura transformer decoder-only del original.

Los resultados publicados muestran una mejora en la tarea objetivo (61,9 % de acierto en puzles de 3 a 5 personas) pero un rendimiento muy bajo en tareas generales (8,1 % en MATH, 32,4 % en MBPP), lo que sugiere un sobreajuste al dominio de entrenamiento y una degradación de capacidades generales. Es un modelo de interés para investigación en razonamiento lógico y en técnicas de reescritura guiada por ejemplos, no para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card del ajuste (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only de 1.235.814.400 parámetros con atención causal estándar, normalización RMSNorm y activación SwiGLU, tal como corresponde a la familia Llama 3.2. El ajuste fino se realizó sobre el dataset lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites, configuración `egr`, compuesto por 3.000 puzles de knights and knaves con 3 a 5 personas.

La innovación metodológica es la Exemplar-Guided Rewriting (EGR): las soluciones del modelo profesor (gpt-oss-120b) se reescriben en el estilo de las propias respuestas del modelo estudiante a la misma tarea, de modo que el estudiante aprende de soluciones que imitan su propia distribución lingüística. El entrenamiento se ejecutó durante tres épocas con semilla 42; el repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda época. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento lógico restringido a puzles de knights and knaves de 3 a 5 personas (tarea objetivo del ajuste).
- Resolución parcial de puzles de 6 a 8 personas, con rendimiento notablemente inferior (26,6 % de acierto).
- Capacidad limitada de matemáticas (8,1 % en MATH) e instrucciones (45,3 % en IFEval).
- Generación de código básica (32,4 % de pass rate en MBPP).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en razonamiento lógico: el modelo sirve como banco de pruebas para estudiar cómo un ajuste fino pequeño afecta a la resolución de puzles de knights and knaves, comparando las ramas `epoch-1` y `epoch-2` para analizar la evolución del aprendizaje.
- Estudio de técnicas de destilación de estilo: permite evaluar el impacto de Exemplar-Guided Rewriting frente a ajustes finos convencionales, replicando el pipeline con otros modelos profesores.
- Generación de datos sintéticos de razonamiento: el modelo puede producir cadenas de razonamiento lógicas en el dominio de knights and knaves que sirvan como material de entrenamiento o evaluación para modelos mayores.
- Docencia y divulgación: útil para demostrar en un entorno controlado cómo un modelo pequeño aprende una tarea de lógica formal y dónde falla al escalar el número de personajes.
- Evaluación comparativa de robustez: al ser un modelo de 1B parámetros, permite medir la degradación de capacidades generales (MATH, IFEval, ARC) tras un ajuste fino especializado, con bajo coste computacional.
- Prototipado rápido en local: con 1,2B parámetros y pesos safetensors, puede desplegarse en una GPU de consumo para experimentos de razonamiento lógico sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor, media de tres ejecuciones de evaluación, en porcentaje:

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 61,9 |
| Knights and Knaves, 6-8 personas (accuracy) | 26,6 |
| MATH (accuracy) | 8,1 |
| IFEval (accuracy) | 45,3 |
| ARC-Challenge (accuracy) | 45,4 |
| MBPP (pass rate) | 32,4 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 4-6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, unos 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para cuantizaciones de 4-8 bits, GPUs con 4-6 GB como GTX 1650 o RTX 3050.
- Cabe en GPU de consumo: sí, en todas las RTX y en muchas GTX modernas con cuantización.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se generan cuantizaciones GGUF, aunque el autor no las publica.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-EGR-GPT-OSS-Seed42 | 1,24B | no disponible (base: 128k) | 61,9 % en KK 3-5 personas; 8,1 % en MATH | llama3.2 | Hugging Face (70 descargas) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128k | Modelo generalista; sin especialización en KK | llama3.2 | Hugging Face (oficial) |
| Modelos de razonamiento lógico especializados de 1-2B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especializadas en knights and knaves no está disponible en la información proporcionada. El modelo base Llama-3.2-1B-Instruct es la referencia natural, pero no se han publicado sus resultados en los benchmarks KK en esta información.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Llama 3.2 Instruct, hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: elevado en tareas fuera del dominio de knights and knaves, como evidencian los bajos resultados en MATH (8,1 %) e IFEval (45,3 %).
- Limitación de contexto: la model card del ajuste no especifica la ventana de contexto efectiva tras el fine-tuning; el modelo base soporta 128k tokens, pero el ajuste puede haberla reducido o no haberla preservado.
- Limitación de idioma: solo inglés según la model card; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: licencia llama3.2 (Llama 3.2 Community License), que impone condiciones de uso comercial, atribución y restricciones de redistribución; es necesario revisar los términos antes de un uso en producción.
- Caveat para producción: el modelo está sobreajustado a puzles de 3-5 personas y degrada capacidades generales; no es adecuado como modelo de propósito general ni para tareas de razonamiento fuera del dominio entrenado.
- El repositorio tiene 70 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad; los resultados publicados no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-EGR-GPT-OSS-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
