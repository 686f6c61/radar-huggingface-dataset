# mikezhu/toksel-oprd-random-k512-seed0

## Resumen

TokSel-OPRD random K=512 seed 0 es un modelo de lenguaje derivado de DeepSeek-R1-Distill-Qwen-1.5B, producido por mikezhu como artefacto de investigación del curso CSE 8803 (Deep Learning for Text, Georgia Tech, otoño 2026). Se trata de un estudiante destilado del modelo JustRL-DeepSeek-1.5B mediante destilación de representaciones on-policy (OPRD), un paso de entrenamiento de solo 60 iteraciones sobre 32 prompts con 2 rollouts por prompt, orientado a estudiar qué posiciones de token resultan más útiles para la destilación.

La arquitectura subyacente es la de Qwen2 con 1.777 millones de parámetros (aproximadamente 1,78 mil millones), heredada del checkpoint base de DeepSeek. La innovación del trabajo no reside en el modelo en sí, sino en el método de selección de posiciones: en esta variante concreta se seleccionan 512 posiciones de token de forma aleatoria (regla `random_k`, semilla 0). El modelo es relevante como referencia experimental para quienes investigan destilación de representaciones y selección de tokens, no como modelo de producción generalista.

El checkpoint se distribuye en bf16, convertido desde el estado de entrenamiento en fp32, y se publica bajo licencia MIT. Su evaluación se centra en razonamiento matemático (AIME 2024, AIME 2025 y AMC) con la métrica Avg@16, lo que refleja su orientación a tareas de razonamiento de competición más que a generación conversacional genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only), heredada de DeepSeek-R1-Distill-Qwen-1.5B |
| Parametros totales | 1.777.088.000 (aprox. 1,78 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos publicados en bf16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen2, inicializado desde DeepSeek-R1-Distill-Qwen-1.5B. El entrenamiento consiste en destilación de representaciones on-policy (OPRD) desde el profesor JustRL-DeepSeek-1.5B: se generan rollouts con el propio estudiante (2 rollouts por prompt, 32 prompts por paso) y se alinean las representaciones internas en un subconjunto de posiciones de token. En esta variante, la selección de posiciones sigue la regla `random_k` con K = 512 y semilla 0, dentro del run `toksel-random-k512-b32-g1-s60`.

El proceso total es de 60 pasos, lo que lo convierte en un experimento de destilación breve y controlado, pensado para comparar estrategias de selección de posiciones (aleatoria frente a otras reglas del estudio) más que para maximizar el rendimiento absoluto. No se documentan en la información disponible detalles sobre composición del dataset, número total de tokens de entrenamiento, ni uso de RLHF o DPO adicionales. Los pesos se publican en bf16, convertidos desde el checkpoint de entrenamiento en fp32, y la evaluación se realiza también en bf16.

## Capacidades

- Generación de texto y razonamiento de competición: el modelo está afinado para resolver problemas matemáticos tipo AIME y AMC, con resultados medidos en Avg@16.
- Razonamiento multi-paso: hereda del modelo base DeepSeek-R1-Distill-Qwen-1.5B la capacidad de producir cadenas de razonamiento extensas (etiquetas think), aunque no se documenta explícitamente en la model card.
- Generación de código y matemáticas: capacidad esperable por herencia del base Qwen2 destilado de R1, si bien no se aportan métricas específicas en la información disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se especifican.
- Capacidades especiales (visión, audio, thinking mode explícito): no disponible.

## Casos de uso

- Investigación en destilación de representaciones: sirve como punto de comparación reproducible (semilla 0, K=512) frente a otras reglas de selección de posiciones del estudio TokSel-OPRD, permitiendo aislar el efecto de la selección aleatoria de tokens.
- Reproducción de experimentos académicos: el repositorio de código y los comandos de evaluación publicados permiten replicar los resultados de AIME 2024, AIME 2025 y AMC con la misma configuración de muestreo Avg@16.
- Evaluación de estudiantes destilados de bajo coste: con 1,78 B parámetros y pesos bf16 (repo de 3,6 GB), es adecuado para probar pipelines de evaluación de razonamiento matemático en hardware modesto.
- Generación de soluciones matemáticas paso a paso: el modelo puede emplearse para producir cadenas de razonamiento en problemas de competición, útil en entornos educativos o de generación de datos sintéticos.
- Generación de datos de razonamiento para otros modelos: sus rollouts pueden usarse como material de destilación o fine-tuning en experimentos posteriores.
- Baseline en estudios de eficiencia de destilación: al ser un estudiante de solo 60 pasos, resulta útil como referencia de "esfuerzo mínimo" frente a estudiantes entrenados más tiempo o con selección de posiciones informada.

## Benchmarks y rendimiento

Resultados publicados en la model card con la evaluación del informe (Avg@16, %):

| Benchmark | Avg@16 (%) |
|---|---|
| AIME 2024 | 47,9 |
| AIME 2025 | 31,5 |
| AMC | 77,7 |

No se han publicado en la información disponible resultados comparativos frente al profesor JustRL-DeepSeek-1.5B ni frente al modelo base DeepSeek-R1-Distill-Qwen-1.5B, ni métricas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 5 y 8 GB según longitud de contexto.
- Cuantización a 8 bits: entorno a 2 GB de pesos; a 4 bits, en torno a 1 GB, aunque no se publican ficheros GGUF oficiales en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) puede alojar el modelo en bf16 o fp16; para mayor throughput, A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| toksel-oprd-random-k512-seed0 | 1,78 B | no disponible | AIME 2024 47,9; AIME 2025 31,5; AMC 77,7 (Avg@16) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | no disponible en esta ficha | no disponible en esta ficha | MIT (modelo base declarado) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | 1,5 B (por nombre) | no disponible | no disponible en esta ficha | no disponible | no disponible en esta ficha |

La comparación directa con el profesor y con el base no puede completarse porque la información proporcionada no incluye sus métricas en AIME/AMC bajo la misma evaluación Avg@16.

## Limitaciones y advertencias

- Modelo de investigación: es un artefacto de un curso académico con solo 60 pasos de entrenamiento; no está pensado para uso en producción generalista.
- Sesgos conocidos: no documentados en la información disponible; al heredar de DeepSeek-R1-Distill-Qwen-1.5B, arrastra los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: no cuantificado; los modelos de razonamiento destilados pueden producir cadenas de razonamiento plausibles pero incorrectas, especialmente fuera del dominio matemático.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; conviene verificar las condiciones del modelo base DeepSeek-R1-Distill-Qwen-1.5B, también MIT según los tags.
- Caveat de producción: no se han publicado ficheros cuantizados (GGUF, AWQ, GPTQ) ni métricas de latencia/throughput; el despliegue eficiente requeriría trabajo adicional de conversión y validación.
- Evaluación limitada: solo se reportan tres benchmarks de matemáticas de competición con Avg@16; no hay datos de MMLU, código, seguridad ni robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikezhu/toksel-oprd-random-k512-seed0
- Código y comandos de evaluación: https://github.com/JunhaoZhu0220/toksel-oprd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
