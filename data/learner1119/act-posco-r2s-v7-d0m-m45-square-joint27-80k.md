# learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0m-m45-square-joint27-80k` es un modelo de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking with Transformers), tal como se implementa en LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a un experimento de la "escalera de datos POSCO v7": una tarea concreta de manipulación con brazo y mano derechos sobre una bandeja (square saggar), en un entorno de simulación MuJoCo real2sim con 45 layouts reales que se mantuvieron en los siete conjuntos de la escalera.

El modelo es un checkpoint de 80.000 pasos de entrenamiento (con checkpoints intermedios cada 10.000) que predice objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho + 20 de la mano derecha), condicionado por imágenes de cámara de cabeza y muñeca derecha renderizadas en MuJoCo y por el estado articular. El repositorio ocupa 0,6 GB y el peso se distribuye como `checkpoint-<step>/model.pt`, que incluye pesos y estadísticas de normalización.

Su relevancia es acotada: no es un modelo de lenguaje generalista sino un artefacto de investigación en aprendizaje por imitación para robótica, útil para reproducir o comparar experimentos de la escalera de datos POSCO y para estudiar el efecto de variaciones de datos (D0M frente a D0/D1) en políticas ACT de una tarea. No hay información pública sobre licencia, idiomas ni pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación por chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch `model.pt` (checkpoint-<step>/model.pt, pesos + estadísticas) |

## Arquitectura y entrenamiento

ACT es una política de imitación basada en transformer que predice un chunk de 30 acciones futuras (objetivos articulares absolutos) a partir de observaciones visuales y del estado. En este caso la observación visual son dos cámaras: cabeza y muñeca derecha, renderizadas en MuJoCo con imágenes de 192 x 336 píxeles. El estado y la acción son `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, en objetivos articulares absolutos.

El entrenamiento siguió el script `posco_act_task_train.py` con normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 42 y 80.000 pasos ejecutados en una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El conjunto de datos es `posco_r2s_v7_d0m_m45_square_joint27`: variante D0M (D0 con la velocidad de movimiento de D1, manteniendo las esperas de D0 y eliminando las pausas de D1) sobre 45 layouts reales, con un modelo real2sim de MuJoCo donde la pantalla derecha actúa como muro de colisión y el saggar pesa 400 g. No se documenta número de tokens (no aplica), composición de dataset más allá de lo citado, ni uso de RLHF/DPO.

## Capacidades

- Política de manipulación robótica de una sola tarea: llevar el saggar cuadrado con brazo y mano derechos hasta la bandeja derecha.
- Predicción de chunks de 30 acciones articulares absolutas (joint27) a partir de observaciones visuales y de estado.
- Condicionamiento multimodal limitado: dos cámaras (cabeza y muñeca derecha) más estado articular.
- Control de mano articulada de 20 grados de libertad junto con brazo de 7 grados de libertad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión generalista, audio ni generación de texto.
- Entrenado y evaluado en simulación MuJoCo (real2sim); no hay evidencia de transferencia a hardware real en la información disponible.

## Casos de uso

- Reproducción de experimentos de la escalera de datos POSCO: cargar el checkpoint y comparar curvas de entrenamiento y éxito de la tarea frente a las variantes D0 y D1 para estudiar el efecto de la velocidad de movimiento y de las pausas en el aprendizaje por imitación.
- Investigación en aprendizaje por imitación con ACT: usar este checkpoint como referencia de una política de una tarea con chunk de 30 y dos cámaras, para analizar sensibilidad a la normalización y al número de pasos (checkpoints cada 10.000).
- Evaluación real2sim en MuJoCo: ejecutar la política en el modelo real2sim con el muro de colisión de la pantalla derecha y el saggar de 400 g para medir tasas de éxito y modos de fallo antes de transferir a hardware.
- Estudio de ablaciones de datos: al fijar los 45 layouts comunes a los siete conjuntos, el checkpoint sirve para aislar el efecto de la variante D0M respecto a D0/D1 sin confundirlo con cambios de layout.
- Control de mano articulada de 20 grados de libertad: analizar cómo una política ACT coordina brazo y mano en objetivos articulares absolutos, útil para diseñar esquemas de acción en tareas de agarre.
- Docencia y prototipado en robótica: ejemplo reproducible de pipeline LeRobot 0.4.4 (entrenamiento, checkpoints, inferencia con observaciones de cámara y estado) para cursos o talleres de aprendizaje por imitación.
- Generación de datos sintéticos de política: usar las predicciones de la política como referencia para comparar trayectorias en simulación con las demostraciones originales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,6 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo (orientativamente por debajo de 2 GB en fp32, aunque no se especifica el tamaño exacto de parámetros).
- GPU recomendadas: no hay recomendación del autor; el entrenamiento se realizó en una NVIDIA B200 durante 80.000 pasos, lo que sugiere que el entrenamiento completo requiere una GPU de centro de datos, mientras que la inferencia es ligera.
- Cabe en GPU de consumo: sí, por tamaño de checkpoint; no se documenta el modelo concreto mínimo.
- Opciones de despliegue: inferencia con PyTorch y LeRobot 0.4.4 cargando `checkpoint-<step>/model.pt` (pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0m-m45-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 acciones | no disponible | Hugging Face, repo de 0,6 GB |
| Otras variantes POSCO v7 (D0, D1) | ACT | no disponible | no disponible | no disponible | no verificada en la información |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | típicamente chunk de decenas de acciones | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno simulado: no generaliza a otras tareas, objetos, cámaras ni a hardware real sin validación adicional.
- Entrenado exclusivamente en MuJoCo real2sim con 45 layouts; el sesgo hacia esa distribución (posición de pantalla, peso del saggar de 400 g, iluminación y render) puede degradar el rendimiento fuera de ella.
- Riesgo de alucinación en el sentido de acciones no válidas o incoherentes: como política de imitación, puede producir trayectorias fuera de distribución ante observaciones no vistas; no hay métricas publicadas de tasa de éxito.
- Licencia no disponible: no se puede asumir uso comercial ni redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Sin información sobre idiomas, pipeline ni evaluación; el autor no publica resultados de benchmarks ni comparativas.
- El checkpoint incluye estadísticas de normalización; usar los pesos sin esas estadísticas o con otro esquema de normalización invalida las predicciones.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0m-m45-square-joint27-80k
- Script de entrenamiento citado en la model card: `posco_act_task_train.py` (no se proporciona URL)
- LeRobot 0.4.4: no se proporciona URL en la información disponible
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
