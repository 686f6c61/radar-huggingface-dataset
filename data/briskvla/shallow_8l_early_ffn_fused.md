# briskVLA/shallow_8L_early_ffn_fused

## Resumen

BriskVLA shallow_8L_early_ffn_fused es un checkpoint de investigación del "action expert" de SmolVLA, destilado a partir del modelo base lerobot/smolvla_libero mediante reducción de profundidad. Lo publica el usuario briskVLA (los tags de W&B apuntan a la Universidad Carnegie Mellon) como parte de una línea de trabajo sobre variantes comprimidas de SmolVLA para manipulación robótica en el benchmark LIBERO. No es un modelo de lenguaje general, sino una política visuomotora: recibe observaciones visuales y estado del robot y emite acciones (chunks de comandos de control) para tareas de manipulación.

La arquitectura combina el backbone VLM de SmolVLA con un experto de acción reducido a 8 capas (frente a las capas del profesor), con un ancho de FFN de 4096 y 84,51 millones de parámetros en el experto. El repositorio contiene 436.313.056 parámetros en total en formato safetensors (1,8 GB). El objetivo es medir el compromiso entre coste de inferencia (latencia) y calidad de política, manteniendo el layout canónico "early" y aplicando fusión de FFN.

Es relevante ahora porque la inferencia de políticas VLA en tiempo real es un cuello de botella en robótica: reducir profundidad y parámetros puede habilitar despliegue en hardware más modesto, a costa de un aumento medible del error de chunk respecto al profesor (chunk_mse_teacher de 0,2646 en el mejor punto de validación). Es material claramente orientado a investigación y ablación, no a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM + action expert transformer) con experto de acción reducido a 8 capas |
| Parametros totales | 436.313.056 |
| Parametros activos | no disponible (no es MoE; el experto de acción tiene 84,51 M) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Rol / variante | shallow, 8 capas `[0..7]` |
| Layout canónico | early |
| Ancho FFN del experto | 4096 |
| Modelo base | lerobot/smolvla_libero (commit a24f1f380461) |
| Pasos de entrenamiento | 5000, batch 8 |
| Pesos de pérdida | velocity=0.0, hidden=0.0, output=0.0, gt=1.0 |
| Hidden map | same_depth |
| Mejor val chunk_mse_teacher | 0,2646 (step 5000) |
| Val chunk_mse_gt en el mejor punto | 0,3235 |
| Tamaño del repo | 1,8 GB |

## Arquitectura y entrenamiento

El modelo es una política visuomotora basada en SmolVLA. Conserva el backbone visual-lenguaje del modelo base y sustituye el experto de acción por una versión de menor profundidad: 8 capas seleccionadas del profesor (índices 0 a 7), con layout "early" y FFN fusionada de ancho 4096. El experto resultante tiene 84,51 millones de parámetros. El mapeo de estados ocultos es "same_depth", es decir, las capas del estudiante se alinean con las del profesor en la misma profundidad.

El entrenamiento consistió en 5000 pasos con batch 8, con una configuración de pérdidas que asigna todo el peso a la señal ground-truth (gt=1.0) y anula velocity, hidden y output (0.0). Esto indica un ajuste supervisado directo sobre las acciones de referencia más que una destilación por coincidencia de estados ocultos o de velocidad. El mejor checkpoint en validación se alcanzó en el paso 5000, con un chunk_mse_teacher de 0,2646 y un chunk_mse_gt de 0,3235. La model card documenta además la posibilidad de seguir comprimiendo (por ejemplo, de 8L a 4L) mediante scripts de destilación y construcción de estudiantes.

## Capacidades

- Generación de acciones robóticas en forma de chunks para manipulación, condicionadas a observaciones visuales y estado del robot.
- Evaluación sobre el benchmark LIBERO con horizontes de chunk K=10 y K=1.
- Política de control para tareas de manipulación de objetos en entornos simulados.
- Compatible con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Punto de partida para destilación y compresión adicional (scripts distill_student.py y build_student.py).
- Medición de latencia de inferencia mediante el script latency.py del proyecto.
- No soporta tool calling, agentes de texto, visión general, audio ni capacidades multilingües: es un modelo de acción, no un LLM.

## Casos de uso

- Investigación en compresión de políticas VLA: sirve como estudiante de referencia para medir cuánta calidad se pierde al reducir el experto de acción a 8 capas, usando chunk_mse_teacher y chunk_mse_gt como métricas de control.
- Ablación de profundidad y layout: comparar esta variante "early" con otras configuraciones del mismo proyecto (distintos números de capas, layouts o anchos de FFN) para aislar el efecto de cada decisión de diseño.
- Evaluación en LIBERO: ejecutar run_eval.sh con K=10 y K=1 para obtener tasas de éxito en tareas de manipulación simuladas y compararlas con el profesor.
- Benchmarking de latencia: usar latency.py para cuantificar el coste de inferencia de un experto de 8 capas frente al modelo completo, útil para decidir si un despliegue en hardware limitado es viable.
- Base para destilación adicional: emplear distill_student.py para continuar el ajuste o build_student.py para generar un estudiante de 4 capas a partir de este checkpoint.
- Prototipado de pipelines de robótica con LeRobot: integrar el checkpoint en flujos de entrenamiento y evaluación existentes para validar infraestructura antes de escalar a modelos mayores.
- Estudio de la relación entre error de chunk y éxito de tarea: analizar si un chunk_mse_teacher de 0,2646 se traduce en degradación aceptable en tareas concretas de LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tasa de éxito en la información disponible. Los únicos datos numéricos son métricas de validación del entrenamiento:

| Metrica | Valor |
|---|---|
| chunk_mse_teacher (mejor, step 5000) | 0,2646 |
| chunk_mse_gt (mejor, step 5000) | 0,3235 |
| Pasos de entrenamiento | 5000 |
| Batch | 8 |

No hay comparación publicada con el profesor ni con otras variantes en términos de tasa de éxito en LIBERO.

## Requisitos de hardware

- El repositorio pesa 1,8 GB en safetensors, con 436 M de parámetros totales; la inferencia en precisión completa requiere del orden de 1-2 GB de VRAM para los pesos, más el coste del backbone visual y del procesamiento de observaciones.
- VRAM estimada para inferencia: no disponible de forma oficial; por tamaño, cabe con holgura en GPUs de consumo como RTX 3060, RTX 4060 o superiores, asumiendo que el backbone visual no exija más memoria.
- GPU recomendadas: no especificadas por el autor; por tamaño, cualquier GPU con al menos 8 GB de VRAM debería ser suficiente para los pesos, aunque el rendimiento real depende del pipeline de LeRobot.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del checkpoint; no confirmado por el autor.
- Opciones de despliegue: LeRobot (librería declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el autor proporciona un script latency.py para medirlos, pero no publica cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| briskVLA/shallow_8L_early_ffn_fused | 436,3 M (experto 84,51 M) | no disponible | Política VLA para LIBERO | no disponible | Hugging Face, 45 descargas |
| lerobot/smolvla_libero (profesor) | no disponible en la información | no disponible | Política VLA para LIBERO | no disponible | Hugging Face |
| Otras variantes briskVLA (p. ej. 4L) | no disponible | no disponible | Política VLA para LIBERO | no disponible | Hugging Face (referenciadas en scripts) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: sin licencia declarada, lo que impide confirmar si el uso comercial está permitido; debe tratarse como no apto para producción hasta aclarar la licencia.
- Especializado en LIBERO: no es un modelo de lenguaje general ni un asistente; su uso fuera de manipulación robótica simulada no está soportado.
- Sin datos de idiomas: no aplica soporte multilingüe.
- Error de chunk respecto al profesor de 0,2646 y respecto a ground-truth de 0,3235; la degradación en tasa de éxito real no está cuantificada en la información disponible.
- Entrenamiento corto (5000 pasos, batch 8) y con pérdidas parciales anuladas: puede no haber convergido a su máximo potencial.
- Sin benchmarks de éxito publicados: no se puede afirmar que supere o iguale al profesor en tareas reales.
- Riesgo de sobreajuste al benchmark LIBERO y a la distribución de tareas del profesor.
- Sin datos de sesgos: no aplica en el sentido habitual de LLM, pero la política puede heredar sesgos del dataset de demostraciones del modelo base.
- Sin garantías de robustez ante cambios de cámara, iluminación o morfología del robot distintos a los de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/briskVLA/shallow_8L_early_ffn_fused
- Modelo base: https://huggingface.co/lerobot/smolvla_libero
- Run de entrenamiento en W&B: https://wandb.ai/djonnala-carnegie-mellon-university/briskVLA/runs/7f9febb7
- LeRobot (librería): https://github.com/huggingface/lerobot
- Benchmark LIBERO: no disponible en la información proporcionada.
