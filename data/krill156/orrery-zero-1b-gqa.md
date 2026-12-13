# krill156/orrery-zero-1b-gqa

## Resumen

`orrery-zero-1b-gqa` es un transformer denso decoder-only de 968.973.331 parámetros desarrollado por el usuario krill156 (repositorio Krilliac/Orrery-Coder) y entrenado desde inicialización aleatoria sobre código fuente en 25 lenguajes de programación con objetivo causal de predicción del siguiente token. Se trata de un checkpoint de preentrenamiento (Stage 1) detenido a 8.029.470.720 tokens comprometidos, el 53,53% del objetivo de 15.000 millones de tokens de esa fase, y no ha pasado por instrucción tuning ni optimización de preferencias.

El modelo emplea atención con consultas agrupadas (GQA) y una arquitectura estándar de transformer denso, con secuencias de 2.048 tokens durante el entrenamiento. Su corpus de entrenamiento es `bigcode/starcoderdata`, lo que lo orienta exclusivamente a la estimación de continuaciones de ficheros de código, no a conversación ni a instrucciones.

Su relevancia es acotada: se trata de un checkpoint intermedio de un proyecto de investigación sobre entrenamiento asíncrono distribuido (DiLoCo), útil para estudiar dinámicas de preentrenamiento en código a pequeña escala, pero no un modelo listo para producción dado que carece de ajuste por instrucciones y de evaluación basada en ejecución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only con grouped-query attention (GQA) |
| Parámetros totales | 968.973.331 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16 con tensores FP32 seleccionados) |
| Idiomas soportados | inglés y código (25 lenguajes de programación) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16) |
| Tokens de entrenamiento | 8.029.470.720 (53,53% del objetivo de 15.000 millones) |
| Paso global del optimizador | 34.225 |
| Precisión de almacenamiento | BF16 y tensores FP32 seleccionados |
| Dataset | bigcode/starcoderdata |

## Arquitectura y entrenamiento

El modelo es un transformer denso decoder-only con atención de consultas agrupadas, entrenado con objetivo causal de siguiente token sobre código fuente. La secuencia de entrenamiento es de 2.048 tokens y la máscara causal restringe la atención a posiciones precedentes dentro del mismo documento. El checkpoint se guardó en el paso global 34.225 del optimizador, con la última sincronización en el paso 34.206, dentro de la fase estable del schedule de learning rate (multiplicador 1).

El entrenamiento se realizó mediante un esquema asíncrono tipo DiLoCo con un coordinador que registra el recuento acumulado de tokens al confirmar cada ronda. La revisión publicada corresponde a 8.029.470.720 tokens comprometidos, con 19 pasos de coordinador transcurridos desde la última sincronización. No hay etapa de RLHF, DPO ni instrucción tuning. La evaluación held-out se realiza cada 250 pasos del optimizador sobre 1.999.919 objetivos de siguiente token (6.324.029 bytes UTF-8) en 245 lotes; las últimas seis evaluaciones disponibles muestran cross-entropy entre 1,4331 y 2,0112 nats/token (0,65384 a 0,91759 bits/byte), con la evaluación más reciente 225 pasos antes del guardado.

## Capacidades

- Generación de texto orientada a código: continuación de ficheros fuente dado un prefijo, en 25 lenguajes (Python, C++, C, C#, JavaScript, TypeScript, Java, Go, Rust, Kotlin, PHP, Ruby, Lua, SQL, Shell, PowerShell, HTML, CSS, Markdown, YAML, JSON, entre otros).
- Predicción de siguiente token en contextos de hasta 2.048 tokens.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (sin instrucción tuning).
- Capacidades multilingües: limitadas a inglés y código; sin cobertura de castellano ni otras lenguas naturales.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- No se reporta puntuación de programación basada en ejecución para esta revisión.

## Casos de uso

- Investigación sobre preentrenamiento de código: el checkpoint permite estudiar la curva de pérdida (cross-entropy y bits/byte) a lo largo de los tokens entrenados y comparar con otras revisiones del mismo run (stage1-0.51B, 1.05B, 2.22B, 2.90B, etc.).
- Estudio de esquemas de entrenamiento distribuido asíncrono: sirve como caso reproducible de DiLoCo con contabilidad de tokens comprometidos y sincronizaciones de coordinador.
- Autocompletado experimental en editores: dado un prefijo de fichero, el modelo estima continuaciones; adecuado para prototipos internos, no para producción sin ajuste adicional.
- Generación de plantillas de código repetitivo: puede producir fragmentos en lenguajes como YAML, JSON o SQL a partir de contexto, útil en pipelines de generación de scaffolding.
- Baseline para comparativas de modelos pequeños de código: su tamaño (≈969 M parámetros) y licencia MIT permiten usarlo como referencia en experimentos de destilación o ajuste fino.
- Fine-tuning posterior sobre dominios específicos: al ser un checkpoint de preentrenamiento con licencia MIT, puede servir de base para ajuste supervisado en tareas de código concretas.
- Análisis de sesgos y calidad en corpus de código: permite estudiar qué patrones aprende un modelo entrenado exclusivamente sobre `bigcode/starcoderdata` a esta escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de ejecución (HumanEval, MBPP, GSM8K, MMLU) en la información disponible. La model card indica explícitamente que no se reporta puntuación de programación basada en ejecución para esta revisión. Los únicos datos cuantitativos son de pérdida de validación:

| Paso global | Pasos antes del guardado | Cross-entropy (nats/token) | Bits/byte |
|---:|---:|---:|---:|
| 32.750 | 1.475 | 1,5918 | 0,72624 |
| 33.000 | 1.225 | 1,4331 | 0,65384 |
| 33.250 | 975 | 1,4622 | 0,66709 |
| 33.500 | 725 | 1,9825 | 0,90450 |
| 33.750 | 475 | 2,0112 | 0,91759 |
| 34.000 | 225 | 1,4547 | 0,66368 |

Estas mediciones comparten run y conjunto de validación, por lo que son observaciones correlacionadas; el documento de mayor tamaño aporta el 21,41% de los objetivos y el 12,28% de los bytes de la porción fija de validación.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB solo para pesos (969 M parámetros × 2 bytes), más overhead de activaciones y KV cache según longitud de contexto.
- VRAM estimada en FP16: similar a BF16 (≈2 GB).
- VRAM estimada en cuantización de 8 bits: ≈1 GB; en 4 bits: ≈0,5 GB (estimaciones teóricas; no se publican ficheros GGUF en el repo).
- GPU recomendadas: cualquier GPU consumer con ≥4 GB de VRAM debería alojar los pesos en BF16; para lotes mayores o contexto completo de 2.048 tokens se recomienda ≥8 GB (RTX 3060, RTX 4060, RTX 4090).
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con ≥4-8 GB.
- Opciones de despliegue: `transformers` (librería declarada), con código custom (`custom_code` en los tags). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible; el repositorio ocupa 21,5 GB por incluir múltiples revisiones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| orrery-zero-1b-gqa | 968.973.331 | 2.048 | MIT | Preentrenamiento en código (checkpoint intermedio) | Hugging Face |
| SantaCoder | 1.100 M | 2.048 | BigCode OpenRAIL-M | Código (preentrenamiento + tuning) | Hugging Face |
| StarCoderBase-1B | 1.000 M | 8.192 | BigCode OpenRAIL-M | Código (preentrenamiento) | Hugging Face |
| Qwen2.5-Coder-1.5B | 1.500 M | 32.768 | Apache 2.0 | Código (preentrenamiento + instrucción) | Hugging Face |

La comparativa se limita a datos públicos de cada modelo; no se dispone de benchmarks del modelo evaluado para contrastar rendimiento. Frente a alternativas como StarCoderBase-1B o Qwen2.5-Coder-1.5B, orrery-zero-1b-gqa ofrece menor contexto (2.048 frente a 8.192 o 32.768) y carece de instrucción tuning, aunque su licencia MIT es más permisiva que OpenRAIL-M.

## Limitaciones y advertencias

- Checkpoint intermedio: solo ha consumido el 53,53% del objetivo de tokens de Stage 1; su calidad está por debajo de un modelo completamente entrenado.
- Sin instrucción tuning ni preferencias: no sigue instrucciones ni mantiene diálogo; solo estima continuaciones de código.
- Contexto limitado a 2.048 tokens, insuficiente para ficheros grandes o tareas que requieran contexto amplio.
- Idiomas: solo inglés y código; no soporta castellano ni otras lenguas naturales.
- Sin evaluación basada en ejecución: no hay datos de HumanEval, MBPP ni similares; el rendimiento real en tareas de programación es desconocido.
- Riesgo de alucinación y de generar código sintácticamente plausible pero incorrecto, especialmente en lenguajes poco representados en `bigcode/starcoderdata`.
- Sesgos heredados del corpus de código público (posibles sesgos de estilo, licencias de código fuente y patrones obsoletos).
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar las obligaciones derivadas del dataset de origen.
- Tamaño del repo (21,5 GB) por acumulación de revisiones; descargar solo la revisión necesaria.
- Inestabilidad en la pérdida de validación entre evaluaciones (variación de 1,43 a 2,01 nats/token), lo que sugiere sensibilidad al slice de validación.

## Enlaces

- Hugging Face: https://huggingface.co/krill156/orrery-zero-1b-gqa
- Pesos stage1-8.03B: https://huggingface.co/krill156/orrery-zero-1b-gqa/resolve/stage1-8.03B/model.safetensors
- Pesos última revisión: https://huggingface.co/krill156/orrery-zero-1b-gqa/resolve/main/model.safetensors
- Repositorio de código y métodos: https://github.com/Krilliac/Orrery-Coder
- Metodología de evaluación: https://github.com/Krilliac/Orrery-Coder/blob/main/docs/TRAINING.md#6-evaluation-methodology
- Serie histórica de validación (CSV): https://github.com/Krilliac/Orrery-Coder/blob/main/docs/media/validation_bpb.csv
- Gráfico de validación: https://raw.githubusercontent.com/Krilliac/Orrery-Coder/main/docs/media/validation_bpb_light.svg
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/starcoderdata
