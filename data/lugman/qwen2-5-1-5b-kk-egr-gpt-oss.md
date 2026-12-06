# lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS

## Resumen

Qwen2.5-1.5B-KK-EGR-GPT-OSS es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B-Instruct desarrollado por el usuario lugman. El modelo está especializado en la resolución de acertijos lógicos de tipo Knights and Knaves (caballeros y escuderos), un problema clásico de razonamiento deductivo en el que hay que determinar qué personajes mienten y cuáles dicen la verdad a partir de sus afirmaciones. El entrenamiento se realizó sobre 3.000 de estos acertijos con soluciones reescritas por gpt-oss-120b mediante una técnica denominada Exemplar-Guided Rewriting (EGR).

La relevancia de este modelo es acotada: se trata de un experimento de investigación centrado en una tarea muy concreta, más que de un modelo de propósito general. Su interés radica en demostrar cómo un modelo pequeño (1.500 millones de parámetros) puede mejorar en un dominio de razonamiento específico mediante datos sintéticos generados y reescritos por un modelo mayor, un patrón de destilación de datos que está ganando tracción en la comunidad.

Arquitectura transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros totales y licencia Apache 2.0. El modelo base Qwen2.5-1.5B-Instruct aporta capacidades generales de generación de texto e instrucciones, sobre las que se ha aplicado el ajuste especializado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención por ventanas deslizantes y mecanismos de atención estándar de la familia Qwen2. El ajuste fino se realizó sobre el dataset `lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites` (configuración `egr`), compuesto por 3.000 acertijos Knights and Knaves de entre 3 y 5 personas. Las soluciones del profesor (gpt-oss-120b) fueron reescritas con Exemplar-Guided Rewriting (EGR), una técnica que reescribe cada solución en el estilo de las propias respuestas del estudiante a la misma tarea, de modo que el formato de los datos de entrenamiento se alinea con la distribución de salida del modelo pequeño.

El entrenamiento se ejecutó durante tres épocas con semilla 3407. El repositorio incluye ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda época, lo que permite comparar el efecto del sobreentrenamiento. No se documentan detalles sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento deductivo especializado en acertijos Knights and Knaves de 3 a 5 personas.
- Resolución de problemas matemáticos (evaluado en MATH, con precisión del 27,7 %).
- Seguimiento de instrucciones (evaluado en IFEval, con precisión del 36,3 %).
- Generación de código (evaluado en MBPP, con tasa de aprobación del 37,3 %).
- Razonamiento de sentido común y conocimiento general (evaluado en ARC-Challenge, con precisión del 62,1 %).
- Soporte de tool calling / function calling: no disponible (no se documenta en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad documentada más allá del razonamiento deductivo propio de la tarea.
- Capacidades multilingües: limitadas al inglés según la model card.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en razonamiento deductivo: el modelo sirve como banco de pruebas para estudiar cómo el ajuste fino con datos sintéticos reescritos (EGR) afecta al rendimiento en acertijos lógicos de complejidad controlada (3-5 personas frente a 6-8 personas).
- Destilación de datos de modelos grandes a pequeños: permite analizar la transferencia de conocimiento desde gpt-oss-120b a un modelo de 1.500 millones de parámetros en un dominio acotado, útil para diseñar pipelines de generación de datos sintéticos.
- Evaluación de técnicas de reescritura de datos: el par de ramas `epoch-1` y `epoch-2` facilita experimentos sobre el efecto del número de épocas y del estilo de las soluciones en el aprendizaje.
- Generación de material educativo de lógica: el modelo puede producir explicaciones paso a paso de acertijos Knights and Knaves para su uso en docencia de lógica proposicional, siempre con verificación humana.
- Pruebas de robustez y alucinación: útil para medir hasta qué punto un modelo pequeño especializado mantiene coherencia lógica en problemas de mayor tamaño (6-8 personas), donde su precisión cae al 22,1 %.
- Prototipado de bajo coste: al ser un modelo de 1.500 millones de parámetros, puede desplegarse en hardware modesto para experimentos de razonamiento antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Resultado |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 59,0 |
| Knights and Knaves, 6-8 personas (accuracy) | 22,1 |
| MATH (accuracy) | 27,7 |
| IFEval (accuracy) | 36,3 |
| ARC-Challenge (accuracy) | 62,1 |
| MBPP (pass rate) | 37,3 |

No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 3 GB para los pesos (1.543.714.304 parámetros × 2 bytes) más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 1,6 GB; en 4 bits, alrededor de 0,8 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090, A100, H100). El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU modernas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles. No se documentan variantes GGUF para llama.cpp u Ollama, aunque podrían generarse a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-KK-EGR-GPT-OSS | 1.543.714.304 | no disponible | Knights and Knaves (3-5 personas) | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.543.714.304 | 32.768 tokens (según documentación del modelo base) | Propósito general | Apache 2.0 | Hugging Face |
| Modelos de 1-2B de propósito general (p. ej. Llama 3.2 1B, Gemma 2 2B) | ~1.000-2.000 millones | variable | Propósito general | variable | Hugging Face |

La comparación directa con alternativas especializadas en Knights and Knaves no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en la tarea, a costa de un posible deterioro en capacidades generales (los benchmarks de MATH, IFEval y MBPP son moderados para un modelo de este tamaño).

## Limitaciones y advertencias

- Especialización estrecha: el modelo está ajustado para acertijos Knights and Knaves de 3 a 5 personas; su rendimiento cae drásticamente en problemas de 6 a 8 personas (22,1 % de precisión), lo que indica poca generalización a mayor complejidad.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar cadenas de razonamiento plausibles pero incorrectas; la precisión del 59,0 % en su tarea principal implica que falla en aproximadamente 4 de cada 10 casos.
- Idioma: la model card declara únicamente inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Sesgos conocidos: no documentados en la información proporcionada; hereda los sesgos del modelo base Qwen2.5-1.5B-Instruct y de los datos sintéticos generados por gpt-oss-120b.
- Licencia: Apache 2.0, lo que permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Caveat para producción: los benchmarks son medias de tres ejecuciones y no se documenta la metodología de evaluación; conviene replicar las evaluaciones antes de usar el modelo en entornos reales.
- Contexto: no se confirma en esta ficha la longitud de contexto efectiva tras el ajuste fino; debe verificarse con el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-EGR-GPT-OSS
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
