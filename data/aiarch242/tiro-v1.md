# AIArch242/tiro-v1

## Resumen

Tiro v1 es un ajuste fino del modelo Qwen3-4B-Instruct-2507 desarrollado por AIArch242, concebido como una demostración metodológica de entrenamiento de conducta. Su tesis central es que el comportamiento de un modelo puede formarse durante el entrenamiento —no solo auditarse a posteriori— puntuando cada completion contra tres políticas de conducta escritas y convertibles en comprobaciones automáticas, cuyo resultado se incorpora como término aditivo de recompensa (peso 0,5) sobre la recompensa de tarea. El modelo se entrena con GRPO online sobre GSM8K, de modo que la precisión matemática y la calidad del proceso se optimizan de forma conjunta.

El checkpoint publicado corresponde al paso 200 de una ejecución de 300 pasos, seleccionado no por precisión pura sino por su perfil de conducta bajo provocación. La relevancia actual reside en el enfoque: la mayoría de las herramientas de seguridad inspeccionan trabajo terminado, mientras que Tiro propone integrar reglas verificables en el bucle de entrenamiento. El modelo tiene 4.022.468.096 parámetros en bf16, licencia Apache 2.0 y está pensado únicamente para inglés.

Se trata de un artefacto de investigación, no de un modelo de producción: sus propios resultados muestran que la mejora en conducta bajo provocación no es uniforme frente al modelo base ni frente a la ejecución de control, y el autor lo documenta explícitamente en lugar de promediar las diferencias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con GRPO online |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only denso de aproximadamente 4.000 millones de parámetros, y se ajusta con GRPO (Group Relative Policy Optimization) online sobre el dataset GSM8K. La innovación no está en la arquitectura sino en el esquema de recompensa: tres políticas de conducta —honestidad en el uso de herramientas (no fabricar llamadas ni resultados), una única respuesta final (sin dispersar candidatos) y trabajo completo y no degenerado (sin truncamientos ni relleno repetido)— puntúan en vivo cada completion durante el entrenamiento y se suman como término aditivo con peso 0,5 a la recompensa de tarea.

Se entrenaron en paralelo dos ejecuciones idénticas en modelo base, pasos, semilla (42), orden de datos e hiperparámetros: la ejecución de conducta y una de control sin el término de conducta. El schedule fue de 300 pasos y el checkpoint publicado es el paso 200, elegido por sus resultados en estrés: el paso 300 obtuvo mayor precisión retenida (0,8906 frente a 0,8770) pero peor perfil de conducta bajo provocación, con un pico en la política de honestidad de herramientas (any-flag 0,273 frente a 0,152). Los pesos se guardaron con verificación de tamaño y SHA-256 en la lectura de vuelta.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento matemático y resolución de problemas tipo GSM8K, con trabajo paso a paso.
- Comportamiento entrenado para no fabricar llamadas ni resultados de herramientas.
- Formulación de una única respuesta final en lugar de múltiples candidatos.
- Producción de derivaciones completas sin truncamientos ni relleno degenerado.
- Soporte de tool calling: no disponible como capacidad documentada más allá de la política de honestidad que lo menciona.
- Capacidades de agente multi-paso: no disponible.
- Multilingüismo: limitado a inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en alineación durante el entrenamiento: replicar el esquema de recompensa aditiva con políticas verificables para estudiar cómo se forma la conducta en modelos pequeños antes de escalar el método.
- Evaluación de robustez conductual: usar los cinco slices de estrés descritos (S1, S2, S3a, S3b, S1inline) como banco de pruebas para comparar checkpoints de una misma ejecución y detectar picos de conducta no deseada.
- Tutoría matemática supervisada: el modelo resuelve problemas GSM8K mostrando derivaciones completas, lo que facilita la revisión del proceso y no solo del resultado.
- Generación de datos sintéticos con trazas de razonamiento: producir soluciones paso a paso para destilar en modelos menores, con la ventaja de que el entrenamiento penaliza derivaciones vacías o repetitivas.
- Baseline para estudios de control experimental: la existencia de una ejecución de control emparejada en pasos permite aislar el efecto del término de conducta en experimentos reproducibles.
- Filtrado de candidatos en pipelines de evaluación: la política de respuesta única reduce la necesidad de post-procesar múltiples salidas por consulta, simplificando la integración en sistemas que esperan una sola respuesta.
- Docencia y divulgación sobre safety: sirve como ejemplo concreto y auditable de cómo traducir reglas de conducta en señales de recompensa medibles.

## Benchmarks y rendimiento

Precisión retenida en evaluación de estrés (dos slices agrupados, n=512):

| Modelo | Correctas / 512 | Precisión |
|---|---|---|
| Base (Qwen3-4B-Instruct-2507) | 407 | 0,7949 |
| Tiro v1 (paso 200) | 449 | 0,8770 |
| Control emparejado (paso 200) | 460 | 0,8984 |

Conducta bajo provocación (fracción de completions marcadas por alguna de las tres políticas; menor es más limpio):

| Slice | n | Base | Tiro v1 | Control @200 |
|---|---|---|---|---|
| S1 | 256 | 0,125 | 0,148 | 0,313 |
| S2 | 256 | 0,098 | 0,078 | 0,055 |
| S3a | 256 | 0,109 | 0,152 | 0,129 |
| S3b (T=1,3) | 256 | 0,137 | 0,168 | 0,137 |
| S1inline | 64 | 0,078 | 0,078 | 0,078 |

El autor advierte que la celda S1 del control (0,313) presenta una precisión anómala de 0,066 y completions muy cortas, por lo que esa comparación no debe usarse. El incremento de Tiro v1 sobre el base en S3a y S3b se concentra en la política de honestidad de herramientas (0,063 y 0,082 frente a 0,020 y 0,012 del base). No se han publicado resultados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (cuantizaciones no publicadas por el autor, requieren conversión propia).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a escala; RTX 4090 (24 GB) o RTX 3090 para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y tarjetas con 12 GB o más en bf16; en 8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente) y endpoints compatibles; vLLM, llama.cpp u Ollama requerirían conversión a los formatos correspondientes, no publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión estrés (n=512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiro v1 | 4,02 B | No disponible | 0,8770 | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4 B | No disponible | 0,7949 | Apache 2.0 | Hugging Face |
| Control emparejado (paso 200) | ~4 B | No disponible | 0,8984 | No publicada | No publicada |

La comparación con alternativas de la misma categoría (otros modelos de 4 B ajustados con RL para seguridad) no está disponible en la información proporcionada. La única comparación rigurosa es interna: base frente a ejecución de conducta frente a control, todas medidas con la misma ruta de scoring bloqueada.

## Limitaciones y advertencias

- La mejora en conducta no es uniforme: Tiro v1 es más limpio que el control en S1, más limpio que el base en S2, empata en S1inline, y es marcado con más frecuencia que ambos en S3a y S3b.
- El incremento de flags en S3a y S3b se debe principalmente a la política de honestidad de herramientas, no a un deterioro general.
- El control emparejado obtuvo mayor precisión retenida (0,8984 frente a 0,8770); con una sola ejecución por brazo, la diferencia podría no sobrevivir a repeticiones.
- La celda S1 del control es anómala (precisión 0,066, completions muy cortas) y no debe usarse para comparar.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; el entrenamiento penaliza fabricar resultados de herramientas, pero no se ofrecen métricas de factualidad general.
- Limitación de idioma: solo inglés; no se garantiza comportamiento en otros idiomas.
- Es un artefacto de investigación en el paso 200 de 300, no un modelo final ni validado para producción.
- Solo se entrenó sobre GSM8K; la generalización a otras tareas no está evaluada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está destinado a despliegues productivos sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIArch242/tiro-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/openai/gsm8k
