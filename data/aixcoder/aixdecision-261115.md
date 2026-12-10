# aiXcoder/aiXdecision-261115

## Resumen

aiXdecision-261115 es un modelo de decisión especializado en flujos de trabajo de ingeniería de software, desarrollado por aiXcoder. Se trata de un ajuste fino del modelo base Qwen/Qwen3.5-4B, con 4.539 millones de parámetros totales, diseñado no para generar texto libre sino para responder preguntas estructuradas y devolver probabilidades calibradas. El modelo recibe código, registros de pruebas o salidas de herramientas junto con una pregunta y unos criterios de decisión, y devuelve respuestas tipadas.

La propuesta central es el concepto de "decisiones tipadas": el modelo soporta tres tipos de decisión —`predicate` (comprobar si se cumple una condición), `choice` (seleccionar una opción entre varias) y `score` (puntuar algo en una escala dada)—. Una sola petición puede plantear múltiples preguntas sobre la misma evidencia, lo que permite a un flujo de trabajo decidir qué inspeccionar a continuación, qué queda por verificar y qué debe incorporarse al contexto.

Es relevante ahora porque propone una alternativa a los agentes de código basados en generación causal: en lugar de generar razonamiento libre, el modelo emite decisiones calibradas con métricas de probabilidad (NLL, ECE, Brier) y lidera el SWE Decision Bench 261105 con un 92,50 % de acierto. Su licencia Apache 2.0 y su tamaño de 4B lo hacen desplegable en una única GPU A100 de 40 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B), con atención bidireccional en las capas de atención completa y lectura calibrada de candidato de un solo token |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 65.536 tokens (longitud máxima usada en la evaluación) |
| Tipos de cuantizacion | BF16 (referencia); no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Modelo base | Qwen/Qwen3.5-4B |
| Tamaño del repositorio | 9,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4B parámetros, y lo adapta mediante ajuste fino supervisado para una tarea de clasificación y decisión estructurada. La innovación técnica principal es el uso de atención bidireccional en las capas de atención completa, en lugar de la atención causal estándar de los modelos generativos, combinada con una lectura calibrada de candidato de un solo token. Esto permite que el modelo emita probabilidades bien calibradas sobre opciones discretas en lugar de generar secuencias de texto.

El modelo no debe ejecutarse con generación causal directa mediante `transformers.generate()` ni con un `vllm serve` sin parchear: requiere el backend específico del repositorio de aiXcoder, que implementa la lectura bidireccional y la calibración. La evaluación de referencia se realizó con vLLM 0.31.0 en BF16, con longitud máxima de 65.536 tokens y una secuencia programada por motor, aplicando temperaturas de 1,5 para `predicate`, 1,3 para `choice` y 1,3 para `score` al convertir puntuaciones en probabilidades. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Decisiones tipadas estructuradas: `predicate` (verificación de condiciones), `choice` (selección entre opciones) y `score` (puntuación en escala).
- Respuestas con probabilidades calibradas, adecuadas para umbrales de confianza en producción.
- Múltiples preguntas por petición sobre la misma evidencia, lo que reduce el coste de contexto en flujos de agente.
- Procesamiento de código, registros de pruebas y salidas de herramientas como evidencia de entrada.
- Razonamiento sobre reglas de ingeniería del software, comportamiento del código, completitud de evidencia y progreso de contexto.
- Soporte multilingüe limitado a inglés y chino.
- No soporta generación de texto libre, tool calling generativo ni visión; su función es la clasificación y decisión.

## Casos de uso

- Verificación de cobertura de pruebas: dado un diff y un registro de pruebas, el modelo responde con un `predicate` sobre si las pruebas cubren la rama modificada, permitiendo a un pipeline de CI/CD bloquear fusiones con cobertura insuficiente.
- Triaje de fallos en integración continua: ante la salida de un test fallido, un `choice` selecciona la siguiente acción (inspeccionar logs, localizar el llamador, reproducir localmente), guiando un agente de reparación automática.
- Decisión de aceptación en revisión de código: un `score` sobre la evidencia disponible (comentarios, resultados de pruebas, historial) cuantifica cuánto respalda la aceptación de un cambio, con probabilidad calibrada para umbrales de aprobación.
- Enrutamiento de contexto en agentes de código: el modelo decide qué fragmentos de evidencia merecen incorporarse a la ventana de contexto de un agente mayor, reduciendo el consumo de tokens en flujos multi-paso.
- Validación de reglas de ingeniería: un `predicate` comprueba si un cambio cumple reglas de estilo, seguridad o arquitectura definidas explícitamente, con un 92,32 % de acierto en la categoría de reglas de ingeniería del benchmark.
- Verificación de completitud de evidencia: ante una solicitud de aceptación, el modelo determina si la evidencia recopilada es suficiente o si falta alguna comprobación, con un 90,91 % de acierto en esa categoría.
- Detección de refutaciones y esfuerzo requerido: un `choice` o `score` estima si una hipótesis queda refutada por las herramientas ejecutadas y cuánto esfuerzo adicional requiere la verificación.

## Benchmarks y rendimiento

Resultados en SWE Decision Bench 261105 (4.000 preguntas, 20 tareas de ingeniería del software, evaluación del 19 de noviembre de 2026):

| Metrica | Valor |
|---|---|
| Precision | 92,50 % (3.700 / 4.000) |
| NLL | 0,2181 |
| ECE (15 bins) | 2,03 % |
| Brier | 0,1173 |

Desglose por área de ingeniería del software:

| Area | Aciertos / items | Precision |
|---|---|---|
| Comportamiento del código y evidencia | 1.559 / 1.636 | 95,29 % |
| Reglas de ingeniería | 902 / 977 | 92,32 % |
| Evidencia y completitud | 90 / 99 | 90,91 % |
| Contexto y progreso | 575 / 621 | 92,59 % |
| Refutación, herramientas y esfuerzo | 574 / 667 | 86,06 % |

Benchmarks generales de decisión:

| Benchmark | Ambito | Resultado |
|---|---|---|
| DecisionBench | Etiquetas públicas, 23.900 items | 81,32 % de precisión (19.435 / 23.900) |
| Decision Index 0.4.1 Public | Suite pública, 140.178 peticiones | Índice público de 67,53 |
| JevBench | Núcleo público, 231 items | 88,74 % de precisión (205 / 231) |

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,1 GB en BF16 para los pesos; la referencia oficial usa una NVIDIA A100 de 40 GB para inferencia en BF16.
- GPU recomendadas: NVIDIA A100 40 GB (configuración de referencia). No se documentan otras GPU en la información disponible.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; el despliegue oficial se basa en Docker con soporte NVIDIA y una A100.
- Opciones de despliegue: imágenes Docker del repositorio de aiXcoder con backend PyTorch (`aixdecision:pytorch`) o vLLM (`aixdecision:vllm`). No es compatible con `transformers.generate()` estándar ni con `vllm serve` sin parchear.
- Configuración de referencia: Linux x86_64, Docker, `--shm-size 2g`, montaje del snapshot completo del modelo con `--local-dir` para volúmenes Docker.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | SWE Decision Bench 261105 | DecisionBench (etiquetas públicas) | Decision Index 0.4.1 Public | JevBench (231) |
|---|---|---|---|---|
| aiXdecision-261115 | 92,50 % | 81,32 % | 67,53 | 88,74 % |
| Karpo Decision 4B | 82,15 % | 80,44 % | 67,58 | 80,52 % |
| StartLux v1.1 4B Instant | 82,60 % | 81,09 % | 67,83 | 88,74 % |

Los tres modelos comparten el tamaño de 4B. aiXdecision-261115 lidera claramente en el benchmark específico de ingeniería del software (más de 9 puntos porcentuales sobre el segundo), mientras que en Decision Index 0.4.1 Public los tres resultados son muy próximos (67,53 frente a 67,58 y 67,83). En JevBench empata con StartLux v1.1 4B Instant. La licencia y disponibilidad de los modelos comparables no están detalladas en la información disponible.

## Limitaciones y advertencias

- El modelo no es generativo: no debe usarse con `transformers.generate()` ni con `vllm serve` sin parchear; requiere el backend específico del repositorio de aiXcoder.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- El área de refutación, herramientas y esfuerzo obtiene el rendimiento más bajo del benchmark (86,06 %), por lo que las decisiones en ese ámbito son menos fiables.
- No se documentan sesgos conocidos ni tasas de alucinación específicas; al tratarse de un modelo de clasificación, el riesgo se traslada a decisiones incorrectas con confianza alta, mitigable con los umbrales calibrados (ECE del 2,03 %).
- Las temperaturas de calibración (1,5 y 1,3) son específicas de la configuración de evaluación; desviarse de ellas puede degradar la calibración de probabilidades.
- El despliegue oficial asume una A100 de 40 GB; no se confirma funcionamiento en GPU de consumo ni en CPU.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B para uso comercial en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiXcoder/aiXdecision-261115
- Repositorio de inferencia y SWE Skills: https://github.com/aixcoder-plugin/aiXdecision-4b
- Dataset SWE Decision Bench 261105: https://huggingface.co/datasets/aiXcoder/SWE-DecisionBench-261105
- Dataset DecisionBench: https://huggingface.co/datasets/Hanno-Labs/decision-bench
- Scoring de Decision Index Public: https://github.com/apolinario/decision-index/blob/25c6ec7b6b5f44a216c63c3a700de3a9c6d6699d/README.md#scoring-and-the-index
- Repositorio JevBench: https://github.com/fstandhartinger/jevbench
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
