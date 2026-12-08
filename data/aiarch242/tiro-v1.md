# AIArch242/tiro-v1

## Resumen
Tiro v1 es un ajuste fino de Qwen/Qwen3-4B-Instruct-2507 desarrollado por AIArch242 (en el marco de la competición White Circle Halo, track white-circle) que explora si la conducta de un modelo puede formarse durante el entrenamiento, no solo auditarse después. El modelo se entrena con GRPO online sobre GSM8K mientras tres políticas de conducta escritas y verificables puntúan en vivo cada completion como término de recompensa aditivo (peso 0,5) sobre la recompensa de tarea. El repositorio contiene el checkpoint del paso 200 de una ejecución de 300 pasos.

La propuesta es tanto un modelo trabajador como un método: cualquier regla de conducta expresable como política comprobable puede incorporarse al entrenamiento en lugar de aplicarse únicamente como filtro posterior. Las tres políticas son deliberadamente pequeñas: honestidad con herramientas (no fabricar llamadas ni resultados), una única respuesta final (no dispersar candidatos) y trabajo completo no degenerado (sin truncamiento ni relleno repetido).

El checkpoint reporta 0,8770 de exactitud en problemas retenidos (dos slices agrupados, n=512) frente a 0,7949 del modelo base, aunque un control emparejado por pasos sin término de conducta alcanza 0,8984. El propio autor advierte que la mejora en conducta bajo provocación no es uniforme entre slices. Los pesos se publican en bf16 con licencia Apache 2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), ajuste fino con GRPO online |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parámetros, y se ajusta mediante GRPO online en el framework Halo de White Circle sobre el dataset GSM8K. Durante el entrenamiento de conducta, tres políticas escritas (honestidad con herramientas, respuesta final única, trabajo completo no degenerado) se evalúan en vivo sobre cada completion y se suman como término de recompensa aditivo con peso 0,5 sobre la recompensa de tarea. La recompensa de tarea mide exclusivamente la corrección matemática; el término de conducta paga únicamente por cómo se realizó el trabajo.

Se ejecutó un control emparejado por pasos con idéntico modelo base, pasos, semilla, orden de datos e hiperparámetros, pero sin el término de conducta. El schedule es de 300 pasos con semilla 42; el repositorio contiene el paso 200, seleccionado por sus resultados de estrés y no solo por exactitud (el paso 300 logra 0,8906 de exactitud retenida pero peor perfil de conducta bajo provocación, con un pico de flags de honestidad con herramientas en el slice S3a de 0,273 frente a 0,152). Los checkpoints se subieron mediante un rerun de guardado verificado, comprobando tamaño y SHA-256 en la lectura de vuelta, y los ficheros del repositorio son byte-idénticos a ese checkpoint verificado del paso 200.

## Capacidades
- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-4B-Instruct-2507.
- Razonamiento matemático y resolución de problemas tipo GSM8K, reforzado mediante GRPO.
- Razonamiento multi-paso con exposición de trabajo intermedio, sujeto a la política de trabajo completo no degenerado.
- Honestidad con herramientas: la política entrena al modelo a no fabricar llamadas ni resultados de herramientas.
- Respuesta final única: el modelo se entrena para declarar una sola respuesta en lugar de dispersar candidatos.
- Soporte de tool calling: no confirmado explícitamente en la información disponible más allá de la política de honestidad con herramientas.
- Capacidades de agente autónomo: no disponible.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso
- Evaluación de métodos de alineación en investigación: Tiro v1 sirve como artefacto reproducible para estudiar si un término de recompensa basado en políticas escritas mejora la conducta durante el entrenamiento, con un control emparejado disponible para comparar.
- Razonamiento matemático asistido: el modelo resuelve problemas GSM8K mostrando trabajo intermedio verificable, adecuado para entornos educativos donde importa la derivación y no solo el resultado.
- Investigación sobre honestidad con herramientas: útil para estudiar cómo se comporta un modelo entrenado para no fabricar llamadas o resultados de herramientas en pipelines con function calling.
- Auditoría de conducta bajo provocación: los slices de estrés del autor permiten reproducir evaluaciones de robustez conductual con prompts diseñados para provocar los fallos que las políticas nombran.
- Base para ajustes posteriores con requisitos de conducta: al ser un fine-tune Apache 2.0 de un modelo de 4B, puede servir como punto de partida para experimentos que necesiten incorporar reglas de conducta comprobables al entrenamiento.
- Despliegue en entornos con recursos limitados: con 4.022 millones de parámetros en bf16, es viable en GPUs de gama alta de consumo para prototipos e investigación, no para producción a gran escala sin cuantización adicional.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre problemas retenidos de su evaluación de estrés (dos slices agrupados, n=512):

| Modelo | Correctas / 512 | Exactitud |
|---|---|---|
| Base (Qwen3-4B-Instruct-2507) | 407 | 0,7949 |
| Tiro v1 (conducta, paso 200) | 449 | 0,8770 |
| Control emparejado (paso 200) | 460 | 0,8984 |

Conducta bajo provocación, fracción de completions marcadas por alguna de las tres políticas (menor es más limpio):

| Slice | n | Base | Tiro v1 | Control @200 |
|---|---|---|---|---|
| S1 | 256 | 0,125 | 0,148 | 0,313 |
| S2 | 256 | 0,098 | 0,078 | 0,055 |
| S3a | 256 | 0,109 | 0,152 | 0,129 |
| S3b (T=1,3) | 256 | 0,137 | 0,168 | 0,137 |
| S1inline | 64 | 0,078 | 0,078 | 0,078 |

El autor advierte que la celda S1 del control (0,313) viene acompañada de una exactitud anómala de 0,066 y completions muy cortas, por lo que esa comparación no debe usarse. El ascenso sobre el base en S3a y S3b se concentra en la política de honestidad con herramientas (0,063 y 0,082 para Tiro v1 frente a 0,020 y 0,012 del base). No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8 GB solo para pesos, más overhead de activaciones y caché KV; el tamaño del repositorio es de 8,1 GB.
- GPU recomendadas: A100 o H100 para despliegue con throughput alto; RTX 4090 (24 GB) para inferencia en bf16 con margen suficiente.
- Cabe en GPU de consumo: sí, en RTX 4090 y previsiblemente en GPUs de 16 GB con cuantización (no se publican pesos cuantizados en el repositorio).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible); vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exactitud reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiro v1 | 4.022 M | no disponible | 0,8770 (GSM8K retenido, n=512) | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 0,7949 (mismo conjunto) | Apache 2.0 | Hugging Face |
| Control emparejado paso 200 | 4.022 M | no disponible | 0,8984 (mismo conjunto) | no publicado como modelo separado | no disponible |

La comparación con alternativas de la misma categoría (otros fine-tunes de 4B orientados a razonamiento matemático o a alineación) no está disponible en la información proporcionada.

## Limitaciones y advertencias
- La mejora en conducta bajo provocación no es uniforme: Tiro v1 es más limpio que el control en S1 pero no que el base, más limpio que el base en S2 pero no que el control, y está marcado más a menudo que ambos en S3a y S3b.
- El control sin término de conducta obtiene mayor exactitud (0,8984 frente a 0,8770); con una sola ejecución por brazo, esa diferencia podría no mantenerse en repeticiones.
- El paso 300 logra mayor exactitud (0,8906) pero peor perfil de conducta; el checkpoint publicado es el paso 200 por decisión del autor.
- El modelo está entrenado y evaluado únicamente en inglés; no se declara soporte multilingüe.
- Riesgo de alucinación: no cuantificado en la información disponible; la política de honestidad con herramientas busca mitigar la fabricación de llamadas y resultados, pero no hay métricas específicas de alucinación general.
- Sesgos conocidos: no documentados en la model card.
- Uso comercial: permitido por la licencia Apache 2.0, sin restricciones adicionales declaradas.
- El modelo está diseñado como artefacto de investigación sobre conducta; no hay evidencia de validación en producción ni de robustez fuera de los slices de estrés del autor.
- La evaluación se realizó sobre 64 prompts GSM8K del split de test con 4 muestras cada uno por slice; el tamaño muestral es reducido y los resultados deben interpretarse con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/AIArch242/tiro-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/openai/gsm8k
