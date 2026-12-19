# learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d3-m45-square-joint27-s45-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. El autor, identificado como `learner1119`, la publica como checkpoint de un experimento de escalado de datos denominado "POSCO v7 data ladder", orientado a una tarea concreta de manipulación: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y produce objetivos de articulación absolutos para 27 grados de libertad (7 del brazo derecho más 20 de la mano derecha), con un horizonte de predicción en bloques de 30 pasos. Se entrenó durante 80.000 pasos con semilla 45 sobre una NVIDIA B200, con un checkpoint cada 10.000 pasos, y el repositorio ocupa 1,0 GB.

Su relevancia es acotada: no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de investigación reproducible para estudiar cómo escala el rendimiento de una política de imitación al aumentar la diversidad de datos (desviaciones aleatorias suaves y 45 disposiciones reales). Resulta útil para quien trabaje en aprendizaje por imitación, simulación real2sim y evaluación de políticas robóticas con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; horizonte de chunk de 30 pasos de acción |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, pesos sin cuantizar) |
| Idiomas soportados | no aplica (modelo de control robótico, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, incluye pesos y estadísticas de normalización) |

Otros datos técnicos relevantes: resolución de imagen 192 x 336, normalización mean/std, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32, 80.000 pasos de entrenamiento, semilla 45, checkpoint cada 10.000 pasos.

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice bloques ("chunks") de 30 acciones futuras a partir de observaciones visuales y del estado actual, lo que reduce el error de compuesto y suaviza la ejecución en control robótico. En esta configuración, la entrada son dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y la salida son 27 objetivos de articulación absolutos: 7 del brazo derecho y 20 de la mano derecha.

El entrenamiento usa el conjunto `posco_r2s_v7_d3_m45_square_joint27`, que el autor describe como un escalón de una "data ladder": D3 corresponde a D2 más una desviación aleatoria suave cuya desviación típica sigue la de la teleoperación en función de la distancia al punto de agarre (solo posición), con 45 disposiciones reales (las 45 que conservaron los siete conjuntos de la escalera). El entorno es un modelo real2sim en MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. No se documenta en la información disponible si hubo entrenamiento por refuerzo, RLHF o DPO; el paradigma es imitación supervisada sobre datos de teleoperación y sus aumentos.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado con brazo y mano derechos sobre la bandeja derecha.
- Predicción de bloques de 30 acciones en espacio de articulaciones (27 grados de libertad, objetivos absolutos).
- Política visuomotora: consume imágenes de cabeza y muñeca derecha a 192 x 336 píxeles.
- Entrada de estado articular y salida de objetivos articulares; no procesa texto ni lenguaje natural.
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión generalista, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos de escalado de datos: el checkpoint permite comparar el rendimiento de la política D3 frente a los otros escalones de la "data ladder" bajo las mismas condiciones de semilla (45) y pasos (80.000), para medir el efecto de la desviación aleatoria y del número de disposiciones.
- Evaluación real2sim en MuJoCo: al haberse entrenado sobre un modelo real2sim con la pantalla derecha como pared de colisión y un saggar de 400 g, sirve para validar la transferencia de políticas entrenadas en simulación antes de desplegar en hardware.
- Línea base para investigación en aprendizaje por imitación: ACT con chunk de 30 pasos es una referencia habitual en manipulación; este checkpoint ofrece un punto de comparación reproducible con hiperparámetros documentados (AdamW 5e-5, batch 32, 80.000 pasos).
- Integración en pipelines de LeRobot 0.4.4: el formato `model.pt` con pesos y estadísticas de normalización permite cargarlo directamente en los scripts de entrenamiento y evaluación del ecosistema LeRobot (`posco_act_task_train.py`).
- Estudio de robustez ante variaciones de posición: la desviación aleatoria dependiente de la distancia al agarre permite analizar cómo la política generaliza a disposiciones ligeramente distintas de las 45 disposiciones reales.
- Docencia y formación en robótica de manipulación: como ejemplo completo y autocontenido de una política ACT de una sola tarea, con cámaras, estado y acción documentados, es útil para ilustrar el flujo completo de entrenamiento y evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,0 GB, lo que da una cota superior aproximada del tamaño de los pesos en disco, pero no se documenta el consumo en memoria durante la inferencia.
- GPU de entrenamiento documentada: una NVIDIA B200 durante 80.000 pasos.
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio (1,0 GB) es razonable esperar que quepa en GPU de consumo, pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas en la información disponible. Como referencia de categoría, ACT (Action Chunking Transformer) se usa habitualmente en manipulación robótica junto con políticas de imitación como Diffusion Policy o VQ-BeT, pero no se dispone de datos de rendimiento de este checkpoint que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d3-m45-square-joint27-s45-80k | no disponible | chunk de 30 pasos | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: solo coloca el saggar cuadrado con brazo y mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado sobre datos real2sim en MuJoCo; el rendimiento en hardware real no está documentado y puede degradarse por diferencias de dinámica, fricción o calibración de cámaras.
- Depende de dos cámaras (cabeza y muñeca derecha) y de 27 grados de libertad concretos; no es portable a otras configuraciones de robot sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas de tasa de éxito ni de error; no hay evidencia cuantitativa de robustez ante disposiciones fuera de las 45 usadas en entrenamiento.
- Riesgo de sobreajuste a las 45 disposiciones reales y a la desviación aleatoria sintética del conjunto D3.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- No apto para tareas de lenguaje, visión generalista, razonamiento simbólico ni agentes conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d3-m45-square-joint27-s45-80k
- LeRobot 0.4.4 (framework utilizado): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible
- Paper de ACT (Action Chunking Transformer): no se proporciona enlace en la información disponible
