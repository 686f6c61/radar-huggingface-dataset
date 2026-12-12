# learner1119/act-posco-r2s-v6-mp-square-joint27-80k

## Resumen

`act-posco-r2s-v6-mp-square-joint27-80k` es una política robótica de una sola tarea entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre LeRobot 0.4.4. La tarea consiste en coger el saggár cuadrado (square saggar) con el brazo y la mano derechos y depositarlo en la bandeja derecha. El autor es el usuario de Hugging Face `learner1119`, y el modelo se publicó en diciembre de 2026 con un tamaño de repositorio de 0,2 GB.

El modelo se entrenó sobre episodios planificados por movimiento (motion planning) dentro del modelo MuJoCo de real2sim (MP_MuJoCo v6), generados a partir de los mismos layouts reales y estados iniciales reales, con cada mano planificada por su propio brazo. Se trata, por tanto, de un checkpoint de imitación para control robótico de manipulación, no de un modelo de lenguaje: no procesa ni genera texto.

Su relevancia es acotada: sirve como referencia de entrenamiento de políticas ACT con representación `joint27` (7 articulaciones del brazo + 20 de la mano) y como artefacto reproducible (semilla 42, 80.000 pasos, checkpoints cada 10.000) para experimentos de transferencia real2sim en manipulación bimanual con cámaras de cabeza y muñeca.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de acción de 30 pasos) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo implementa ACT (Action Chunking with Transformers) en la versión de LeRobot 0.4.4, con un chunk de acción de 30 pasos. La entrada de estado y la salida de acción usan la representación `joint27`: 7 articulaciones del brazo activo más 20 articulaciones de la mano activa, con objetivos articulares absolutos. Las imágenes se redimensionan a 192 x 336 píxeles y provienen de dos cámaras: la de cabeza y la de la muñeca activa, renderizadas en MuJoCo.

El entrenamiento se realizó con AdamW a una tasa de aprendizaje de 5e-5, tamaño de lote 32 y normalización media/desviación estándar, durante 80.000 pasos con semilla 42 y checkpoints cada 10.000 pasos, en una única NVIDIA B200. Los datos son episodios planificados por movimiento en el modelo MuJoCo real2sim v6 (conjunto `posco_square_round_tray_mp_real2sim_mujoco_v6`), derivados de layouts reales v6 (fichero `layout_real_v6.json`, sha256 `961b7a1b...`) y de los estados iniciales reales; se reservaron 10 layouts reales por tarea como conjunto de evaluación. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Ejecución de una única tarea de manipulación: coger el saggár cuadrado con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Control articular absoluto de 27 grados de libertad (7 del brazo + 20 de la mano) mediante predicción de chunks de 30 acciones.
- Política condicionada por visión: consume imágenes de cámara de cabeza y de muñeca activa a 192 x 336.
- Entrenamiento en real2sim: la política se aprendió sobre episodios planificados en MuJoCo, no sobre demostraciones teleoperadas reales.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo ni generación de texto.

## Casos de uso

- Evaluación de transferencia real2sim: usar el checkpoint como referencia para medir la brecha entre políticas entrenadas en MuJoCo y su ejecución en el robot real, partiendo de los 10 layouts reales reservados por tarea.
- Baseline de manipulación bimanual: comparar una política de una sola tarea con representación `joint27` frente a alternativas con representaciones de acción distintas (por ejemplo, deltas articulares o espacios cartesianos).
- Reproducción de experimentos ACT: reentrenar con la misma configuración (semilla 42, 80.000 pasos, AdamW 5e-5, lote 32) para estudiar la variabilidad del entrenamiento y la selección de checkpoints.
- Generación de datos sintéticos de manipulación: reutilizar el pipeline de motion planning en MuJoCo v6 para producir episodios adicionales con los mismos layouts y estados iniciales.
- Estudio de selección de checkpoint: los checkpoints cada 10.000 pasos permiten analizar la evolución de la política a lo largo del entrenamiento y elegir el punto de mejor éxito en la tarea.
- Prototipado de pipelines de evaluación en robótica: integrar el modelo en un bucle de simulación MuJoCo para validar métricas de éxito antes de desplegar en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,2 GB, lo que sugiere un modelo pequeño apto para GPU de consumo, pero no se especifica el tamaño en parámetros.
- GPU de entrenamiento documentada: una NVIDIA B200 (80.000 pasos, lote 32).
- GPU recomendadas para inferencia: no disponible. Por el tamaño del checkpoint es probable que quepa en GPU de consumo (RTX 3060 o superior), pero no hay confirmación en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 con el checkpoint `model.pt`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de política ACT comparables ni datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo ejecuta la tarea descrita (saggár cuadrado a bandeja derecha); no generaliza a otras tareas ni objetos.
- Entrenado en simulación (real2sim): el rendimiento en el robot real puede degradarse por la brecha sim-real; no se documentan resultados de despliegue real.
- Sin licencia declarada: no está claro el uso comercial; conviene contactar con el autor antes de cualquier uso en producción.
- Sin idiomas ni capacidades de texto: no es un modelo de lenguaje, por lo que no debe evaluarse con benchmarks de NLP.
- Sin pipeline declarado en Hugging Face ni descargas ni likes: no hay evidencia de validación por parte de la comunidad.
- Repositorio de 0,2 GB con pesos en `model.pt`: requiere LeRobot 0.4.4 y el script `posco_act_task_train.py` para reproducir el entorno de inferencia.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo 10 layouts reales por tarea quedaron fuera del entrenamiento, lo que limita la estimación de generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v6-mp-square-joint27-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- ACT (paper Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- MuJoCo: https://mujoco.org
