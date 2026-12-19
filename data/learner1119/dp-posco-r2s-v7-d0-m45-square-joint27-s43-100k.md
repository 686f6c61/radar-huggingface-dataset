# learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-s43-100k

## Resumen

`dp-posco-r2s-v7-d0-m45-square-joint27-s43-100k` es un checkpoint de política robótica basada en Diffusion Policy, entrenado con la librería LeRobot 0.4.4 por el usuario `learner1119`. No es un modelo de lenguaje: es una política de imitación para una única tarea de manipulación, concretamente colocar una bandeja cuadrada (saggar) con el brazo y la mano derechos sobre la bandeja derecha. El repositorio ocupa 2,1 GB y contiene pesos y estadísticas de normalización en formato `model.pt`.

El entrenamiento se realizó durante 100.000 pasos sobre una NVIDIA B200, con semilla 43 y checkpoints cada 50.000 pasos. Los datos provienen de la escalera de datos POSCO v7 (`posco_r2s_v7_d0_m45_square_joint27`): 45 layouts reales combinados con planificación de movimiento (planificador v7 con pared de colisión y margen de 5 cm) y un modelo real2sim en MuJoCo que incluye la pantalla derecha como pared de colisión y una bandeja de 400 g.

Su relevancia es acotada: sirve como referencia reproducible de un pipeline de Diffusion Policy con observaciones de cámara (cabeza y muñeca derecha) y espacio de acción articular de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha, objetivos absolutos). No hay información pública sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (LeRobot 0.4.4) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de predicción: 32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-&lt;step&gt;/model.pt con pesos y estadísticas) |

Otras especificaciones relevantes de la model card:

| Parametro | Valor |
|---|---|
| Observaciones | 2 (cámara de cabeza + cámara de muñeca derecha, render MuJoCo) |
| Resolución de imagen | 192 x 336 |
| Horizonte de predicción | 32 |
| Espacio de estado/acción | joint27 (brazo derecho 7 + mano derecha 20), objetivos articulares absolutos |
| Escalado | estado y acción normalizados a [-1, 1] |
| Optimizador | AdamW, lr 1e-4, scheduler coseno |
| Batch size | 32 |
| Pasos de entrenamiento | 100.000 (checkpoint cada 50.000) |
| Semilla | 43 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Script de entrenamiento | `posco_act_task_train.py` |

## Arquitectura y entrenamiento

La política sigue el esquema Diffusion Policy: un modelo generativo que produce trayectorias de acción (horizonte 32) condicionadas por dos observaciones visuales de 192 x 336 píxeles y por el estado articular actual. Las acciones son objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha), normalizados a [-1, 1] junto con el estado. El entrenamiento se ejecutó con LeRobot 0.4.4, AdamW con learning rate 1e-4 y decaimiento coseno, batch de 32 y 100.000 pasos sobre una única B200.

Los datos de entrenamiento corresponden a la escalera POSCO v7 (`posco_r2s_v7_d0_m45_square_joint27`): el nivel D0 usa planificación de movimiento del planificador v7 con una pared en la comprobación de colisión y un margen de 5 cm, y se combina con 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). La simulación real2sim se hizo en MuJoCo, modelando la pantalla derecha como pared de colisión y una bandeja (saggar) de 400 g. No se documenta en la información disponible si hubo aumentación adicional, número total de episodios ni composición exacta del dataset.

## Capacidades

- Política de imitación para una única tarea: coger la bandeja cuadrada con el brazo y la mano derechos y colocarla sobre la bandeja derecha.
- Predicción de trayectorias de acción multi-paso con horizonte 32 en espacio articular absoluto de 27 dimensiones.
- Condicionamiento multimodal: imagen de cámara de cabeza e imagen de cámara de muñeca derecha, más estado articular.
- Control de brazo de 7 grados de libertad y mano de 20 grados de libertad.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documentan modos especiales (thinking, visión semántica, audio) más allá del condicionamiento visual propio de la política.

## Casos de uso

- Manipulación robótica en laboratorio: reproducción de la tarea de colocación de bandeja en un entorno MuJoCo o en un robot real con la misma configuración de cámaras y espacio articular, usando el checkpoint como política de referencia.
- Investigación en imitación con Diffusion Policy: punto de partida reproducible (semilla 43, hiperparámetros y datos documentados) para comparar variantes de arquitectura o de datos.
- Simulación real2sim: validación de políticas entrenadas con datos sintéticos y 45 layouts reales antes de transferir a hardware, gracias al modelo MuJoCo con pared de colisión y bandeja de 400 g.
- Estudio de escaleras de datos (data ladders): el identificador `d0_m45` permite analizar el efecto de combinar planificación de movimiento con un subconjunto fijo de layouts reales.
- Benchmark interno de control articular: evaluación de precisión en objetivos articulares absolutos de 27 dimensiones con horizonte 32.
- Generación de trayectorias para análisis offline: uso de las predicciones del modelo para inspeccionar o depurar trayectorias antes de ejecutarlas en un controlador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 2,1 GB, lo que da una cota superior del orden de los pesos almacenados, pero no se detalla el desglose por checkpoint ni el coste de activaciones.
- GPU de entrenamiento documentada: 1 x NVIDIA B200 para 100.000 pasos.
- GPU recomendadas para inferencia: no disponible; por el tamaño del repositorio, una GPU consumer con al menos 4-8 GB de VRAM debería poder cargar los pesos, aunque no hay confirmación del autor.
- Opciones de despliegue: LeRobot 0.4.4 (formato nativo `model.pt`); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de imitación de la misma familia (Diffusion Policy, ACT o VQ-BeT en LeRobot) comparten el enfoque de condicionamiento visual y acción articular, pero no hay datos públicos de este checkpoint que permitan una comparación cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dp-posco-r2s-v7-d0-m45-square-joint27-s43-100k | no disponible | no disponible (horizonte 32) | no disponible | no disponible | Hugging Face |
| Alternativas Diffusion Policy en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo entorno: no generaliza a otras tareas, objetos ni configuraciones de cámara distintas de las de entrenamiento.
- Dependencia fuerte del modelo real2sim en MuJoCo: la transferencia a hardware real no está verificada en la información disponible.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue.
- Sin pipeline declarado en Hugging Face ni idiomas: no es un modelo de texto y no debe tratarse como tal.
- Riesgo de sobreajuste a los 45 layouts reales y a la planificación del planificador v7; el rendimiento fuera de esa distribución es desconocido.
- No hay benchmarks, métricas de éxito ni evaluación publicada, por lo que no se puede cuantificar su fiabilidad.
- El checkpoint se actualizó a los pocos minutos de su creación; conviene verificar qué paso (`checkpoint-50000` o `checkpoint-100000`) se está usando.
- El nombre del script de entrenamiento (`posco_act_task_train.py`) sugiere posible reutilización de código de ACT, pero la model card indica Diffusion Policy; conviene revisar el código antes de reproducir.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/dp-posco-r2s-v7-d0-m45-square-joint27-s43-100k
- LeRobot (librería de entrenamiento): no disponible en la información proporcionada
- MuJoCo (simulador real2sim): no disponible en la información proporcionada
- Paper de Diffusion Policy: no disponible en la información proporcionada
