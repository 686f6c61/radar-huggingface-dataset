# lugman/Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42

## Resumen

Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman. El modelo está especializado en la resolución de acertijos lógicos de tipo "caballeros y bribones" (Knights and Knaves), un problema clásico de razonamiento deductivo en el que cada personaje miente siempre o dice la verdad siempre, y hay que deducir la identidad de cada uno a partir de sus afirmaciones.

El entrenamiento se realizó sobre 3.000 acertijos de 3 a 5 personas, cuyas soluciones de un profesor (gpt-oss-120b) fueron reescritas mediante una técnica denominada Surprisal-Guided Rewriting (SGR), que acerca las reescrituras al estilo que el propio modelo base produciría. La instrucción de reescritura fue diseñada con Claude Opus 5.5. La semilla de entrenamiento es 42. El resultado es un modelo de 1.235 millones de parámetros que mejora sustancialmente el rendimiento del modelo base en esta tarea concreta, aunque degrada otras capacidades generales.

Es relevante como ejemplo de ajuste fino altamente especializado en un modelo pequeño, mostrando cómo el currículo sintético y las técnicas de reescritura guiada por sorpresa pueden mejorar tareas de razonamiento específicas, a costa de la generalidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Llama-3.2-1B-Instruct, 128K segun la familia, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 1B parámetros, un transformer decoder-only con atención por grupos (GQA) y normalización RMSNorm, en su variante Instruct. Sobre esta base se aplicó un ajuste fino supervisado (SFT) con 3.000 ejemplos de acertijos Knights and Knaves de 3 a 5 personas. Las soluciones del profesor (gpt-oss-120b) fueron reescritas mediante Surprisal-Guided Rewriting (SGR), una técnica que selecciona reescrituras con menor perplejidad respecto al modelo estudiante, acercando los datos de entrenamiento a la distribución que el propio Llama-3.2-1B produciría. La instrucción de reescritura fue elaborada con Claude Opus 5.5. El entrenamiento se ejecutó durante tres épocas con semilla 42; las ramas `epoch-1` y `epoch-2` del repositorio contienen los pesos tras la primera y segunda época respectivamente. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Instruct.
- Razonamiento deductivo especializado en acertijos Knights and Knaves de 3 a 5 personas (69,4 % de acierto) y capacidad parcial en variantes de 6 a 8 personas (33,0 %).
- Resolución de problemas matemáticos básicos (MATH, 5,0 % de acierto), muy limitada.
- Seguimiento de instrucciones (IFEval, 43,9 %), moderado.
- Razonamiento científico elemental (ARC-Challenge, 46,2 %).
- Generación de código (MBPP, 36,9 % de pass rate), limitada.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de ajuste fino especializado: el modelo sirve como caso de estudio reproducible (semilla 42, ramas por época) para investigar cómo el Surprisal-Guided Rewriting afecta al rendimiento en tareas de razonamiento deductivo en modelos pequeños.
- Investigación en currículo sintético: permite comparar el efecto de datos reescritos por un profesor grande (gpt-oss-120b) frente a datos originales en un estudiante de 1B, gracias a la publicación del dataset y de los pesos intermedios.
- Generación de acertijos lógicos resueltos: útil para crear conjuntos de puzzles Knights and Knaves con solución para benchmarks internos de razonamiento, dado su 69,4 % de acierto en el rango de 3 a 5 personas.
- Docencia y divulgación de lógica proposicional: el modelo puede generar explicaciones de acertijos de caballeros y bribones en inglés para materiales educativos, siempre con verificación humana.
- Pruebas de robustez y alucinación en modelos pequeños: su degradación en MATH, IFEval y MBPP lo convierte en un banco de pruebas para medir el olvido catastrófico tras un SFT estrecho.
- Prototipado de asistentes de puzzles en entornos con recursos limitados: al ser un modelo de 1,2B parámetros, puede desplegarse en hardware modesto para demos de resolución de acertijos lógicos, no para producción general.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card del autor.

| Benchmark | Puntuacion |
|---|---|
| Knights and Knaves, 3-5 personas (accuracy) | 69,4 |
| Knights and Knaves, 6-8 personas (accuracy) | 33,0 |
| MATH (accuracy) | 5,0 |
| IFEval (accuracy) | 43,9 |
| ARC-Challenge (accuracy) | 46,2 |
| MBPP (pass rate) | 36,9 |

No se han publicado en la información disponible resultados comparativos del modelo base Llama-3.2-1B-Instruct en estos mismos benchmarks, por lo que no es posible cuantificar la mejora o degradación relativa con datos del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-6 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 1,3 GB para pesos; en 4 bits, alrededor de 0,7 GB. El autor no publica cuantizaciones, por lo que habría que generarlas.
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente en fp16; para cuantización 4 bits basta con GPUs de 4 GB o incluso CPU.
- Cabe en GPU consumer: sí, en todas las RTX modernas y en muchas GPUs integradas mediante llama.cpp.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF, TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42 | 1,24B | no disponible | Knights and Knaves (SFT) | llama3.2 | Hugging Face (lugman) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128K (familia) | Instrucciones generales | llama3.2 | Hugging Face (Meta) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (familia) | Instrucciones generales | llama3.2 | Hugging Face (Meta) |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Instrucciones generales | Apache 2.0 | Hugging Face (Alibaba) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparativa se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino sobre Knights and Knaves degrada capacidades generales; MATH al 5,0 % y MBPP al 36,9 % indican un rendimiento bajo en matemáticas y código.
- Solo inglés declarado; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo generativo pequeño, puede producir soluciones plausibles pero incorrectas, especialmente en acertijos de 6 a 8 personas (33,0 % de acierto).
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Llama-3.2-1B-Instruct y de los datos sintéticos de reescritura.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y obligaciones de atribución).
- Longitud de contexto efectiva no confirmada en la model card; aunque la familia Llama 3.2 soporta 128K, el SFT con ejemplos cortos puede degradar el uso de contextos largos.
- Dataset de entrenamiento sintético generado por gpt-oss-120b y reescrito con instrucción de Claude Opus 5.5: posibles artefactos o sesgos del profesor transferidos al estudiante.
- No se han publicado cuantizaciones oficiales ni resultados de latencia/throughput; el despliegue en producción requeriría validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-KK-SGR-GPT-OSS-120B-3K-SFT-Seed42
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/KK-Llama-3.2-1B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
