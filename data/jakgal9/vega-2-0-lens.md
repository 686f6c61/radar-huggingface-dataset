# Jakgal9/Vega-2.0-Lens

## Resumen

Vega 2.0 Lens es una política de control robótico de tipo ACT (Action Chunking Transformer) publicada por el usuario Jakgal9 en Hugging Face, entrenada con la librería LeRobot para una tarea de clasificación de formas con el brazo izquierdo de un robot ALOHA 2 simulado en MuJoCo. El modelo no es un modelo de lenguaje: es un checkpoint de imitación que predice secuencias de acciones motoras a partir de observaciones visuales y de estado del robot.

La variante "Lens" no modifica los pesos de Vega 2.0, sino solo la configuración de inferencia: aplica temporal ensembling con coeficiente 0,01 y un paso de acción por inferencia, promediando de forma ponderada los 100 pasos de acción que predice cada fotograma. Según la model card, esta configuración eleva la tasa de éxito de la tarea del 60 % al 70 % sobre 60 episodios de evaluación.

Su relevancia es acotada: es un experimento de investigación en robótica de imitación con 51,7 millones de parámetros y un repositorio de 0,2 GB, sin datos de licencia, idiomas ni benchmarks estándar de IA. Resulta útil como referencia reproducible de cómo el temporal ensembling mejora la estabilidad de políticas ACT en tareas de precisión (inserción con 3,5 mm de holgura).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con temporal ensembling en inferencia |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (política de robótica; ventana de observación no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), una política de imitación que combina un codificador visual con un transformer que predice un bloque ("chunk") de 100 acciones por fotograma. La variante Lens mantiene los pesos idénticos a Vega 2.0 y solo cambia la configuración de despliegue: `temporal_ensemble_coeff = 0.01` y `n_action_steps = 1`. En cada paso, el robot ejecuta una media ponderada de todas las predicciones disponibles para el fotograma actual, con pesos w_i = exp(-0,01·i), donde i = 0 corresponde a la predicción más antigua.

La tarea entrenada es un clasificador de formas sobre el brazo izquierdo de ALOHA 2 en MuJoCo: un bloque aleatorio (círculo, cuadrado o rectángulo) debe insertarse en el orificio correspondiente con una holgura de 3,5 mm. La model card remite a Vega 2.0 para la descripción completa del entrenamiento (número de tokens o episodios, composición del dataset y si hubo RLHF/DPO no se detallan en la información disponible; al ser imitación supervisada, no aplica RLHF). No se documentan innovaciones adicionales más allá del temporal ensembling.

## Capacidades

- Control robótico por imitación: predice bloques de 100 acciones motoras a partir de observaciones visuales y de estado.
- Inserción de precisión: resuelve una tarea de encaje de formas con 3,5 mm de holgura en simulación MuJoCo.
- Temporal ensembling: promedia predicciones solapadas para reducir varianza y mejorar la tasa de éxito.
- Integración con LeRobot: se carga mediante `ACTPolicy.from_pretrained`.
- No soporta generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en imitación robótica: punto de partida reproducible para estudiar el efecto del temporal ensembling en políticas ACT, comparando directamente con Vega 2.0 sin ensembling (60 % frente a 70 % de éxito).
- Benchmark de inserción de precisión: tarea de referencia con holgura de 3,5 mm para evaluar políticas de manipulación en MuJoCo antes de transferir a hardware.
- Desarrollo de pipelines LeRobot: ejemplo funcional de carga de políticas ACT con configuración de ensamblado temporal para validar integraciones de la librería.
- Evaluación de estabilidad de políticas: el ensamblado temporal reduce la varianza entre predicciones, útil para analizar robustez ante ruido de observación en simulación.
- Educación y divulgación: caso compacto (0,2 GB, 51,7 M de parámetros) para explicar action chunking y ensamblado temporal con código mínimo.
- Línea base para ablaciones: referencia para medir el impacto de cambiar el coeficiente de ensamblado o el número de pasos de acción en tareas de ensamblaje.

## Benchmarks y rendimiento

Resultados de la model card sobre 30 episodios por semilla en la tarea de clasificación de formas (ALOHA 2, MuJoCo):

| Semilla | Vega 2.0 Lens | Vega 2.0 (sin ensembling) |
|---|---|---|
| 1000 | 25/30 | 20/30 |
| 2000 | 17/30 | 16/30 |
| Total | 42/60 (70 %) | 36/60 (60 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 51,7 M de parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor; cualquier GPU con soporte para PyTorch y LeRobot debería ser suficiente.
- Cabe en GPU de consumo: sí, por tamaño del checkpoint (0,2 GB), aunque no se documentan pruebas concretas.
- Opciones de despliegue: LeRobot (`ACTPolicy.from_pretrained`), con entorno MuJoCo para la simulación ALOHA 2. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Resultado en la tarea | Licencia |
|---|---|---|---|---|
| Vega 2.0 Lens | 51,7 M | ACT + temporal ensembling | 42/60 (70 %) | No disponible |
| Vega 2.0 | No disponible | ACT sin ensembling | 36/60 (60 %) | No disponible |
| Luna 1.0 Lens | No disponible | ACT + temporal ensembling | No disponible | No disponible |
| Vega 2.5 Lens | No disponible | ACT + temporal ensembling (checkpoint extendido) | No disponible | No disponible |

La comparativa directa disponible es con Vega 2.0, del mismo autor y con pesos idénticos; el resto de la familia (Luna, Vega 2.5, Ikar 2.6, Polaris 3.0) se menciona en la model card sin datos de rendimiento en la información proporcionada. No se dispone de comparación con políticas ACT externas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución de los pesos.
- Modelo de robótica, no de lenguaje: no sirve para tareas de texto, código o visión general.
- Entrenado para una única tarea y un único brazo (izquierdo de ALOHA 2 en MuJoCo); no se documenta generalización a otras tareas, objetos o hardware real.
- Evaluación limitada: 60 episodios en dos semillas; la variabilidad entre semillas (25/30 frente a 17/30) indica sensibilidad al entorno de evaluación.
- Riesgo de sobreajuste en la familia: la model card de Ikar 2.6 se describe explícitamente como ejemplo de sobreentrenamiento, lo que sugiere que el autor documenta este riesgo en sus experimentos.
- Sin datos de sesgos, alucinación ni limitaciones de contexto aplicables a modelos de lenguaje; no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte documentado.
- La model card está redactada en polaco; la documentación en inglés o castellano no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Jakgal9/Vega-2.0-Lens
- Vega 2.0 (modelo base): https://huggingface.co/Jakgal9/Vega-2.0
- Luna 1.0: https://huggingface.co/Jakgal9/Luna-1.0
- Luna 1.0 Lens: https://huggingface.co/Jakgal9/Luna-1.0-Lens
- Vega 2.5: https://huggingface.co/Jakgal9/Vega-2.5
- Vega 2.5 Lens: https://huggingface.co/Jakgal9/Vega-2.5-Lens
- Ikar 2.6: https://huggingface.co/Jakgal9/Ikar-2.6
- Polaris 3.0: https://huggingface.co/Jakgal9/Polaris-3.0
