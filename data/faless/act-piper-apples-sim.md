# Faless/act-piper-apples-sim

## Resumen

ACT apple harvesting es una política de control robótico basada en la arquitectura Action Chunking Transformer (ACT), desarrollada por el usuario Faless en el marco del estudio de recolección de manzanas del AIRLab-POLIMI. El modelo controla un brazo robótico AgileX PiPER de 6 articulaciones con pinza paralela en espacio articular, tomando como entrada dos cámaras (muñeca y frontal) a 360x640 y un vector de estado de 8 dimensiones, y produciendo acciones de 7 dimensiones en bloques de 43 pasos.

Se entrenó sobre 600 episodios de teleoperación en simulación del dataset Faless/piper-apples-sim-teleop, con 165.000 pasos de entrenamiento, batch de 32, tasa de aprendizaje de 1e-5 y un backbone ResNet-18 inicializado con pesos de ImageNet. En la evaluación simulada del estudio (tres pasadas sobre 60 escenas, 609 manzanas) alcanzó 556/609 manzanas recolectadas en el conjunto de test principal y 546/609 en el conjunto reservado.

Es relevante como referencia reproducible de un baseline ACT aplicado a una tarea de manipulación agrícola con un brazo de bajo coste, e incluye el código de simulación y robot en abierto, lo que facilita su reproducción y comparación con otras políticas de imitación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) con backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación por bloques de 43 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice secuencias de acciones en bloques (chunks) de 43 pasos en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza la ejecución. El backbone visual es una ResNet-18 inicializada con pesos de ImageNet que procesa las dos cámaras de entrada: la cámara de muñeca (`observation.images.ego`) y la cámara frontal (`observation.images.front`), ambas a resolución 360x640. El estado de entrada tiene 8 dimensiones (6 articulaciones, posición de la pinza y esfuerzo de la pinza) y la acción de salida tiene 7 dimensiones (6 articulaciones y pinza).

El entrenamiento se realizó sobre 600 episodios teleoperados en simulación del dataset Faless/piper-apples-sim-teleop, durante 165.000 pasos con batch de 32 y tasa de aprendizaje de 1e-5. El checkpoint principal del estudio es `checkpoints/165000`; los checkpoints `099000` y `132000` corresponden a etapas anteriores de la misma ejecución. No se indica en la información disponible si se emplearon técnicas de RLHF, DPO u otras fases de ajuste posteriores a la imitación supervisada.

## Capacidades

- Control robótico en espacio articular de un brazo AgileX PiPER de 6 articulaciones con pinza paralela.
- Política de imitación visual (visuomotor) que combina dos vistas de cámara con el estado propioceptivo del robot.
- Predicción de acciones en bloques de 43 pasos (action chunking).
- Ejecución de la tarea de recolección de manzanas en entornos simulados.
- Integración con la librería LeRobot mediante la clase `ACTPolicy`.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Recolección agrícola simulada: el modelo ejecuta la política de recogida de manzanas sobre el brazo PiPER en el simulador del repositorio LearningToHarvest, sirviendo como baseline para comparar nuevas políticas de imitación.
- Investigación en imitación visuomotora: permite reproducir el entrenamiento ACT con los hiperparámetros documentados (165k pasos, batch 32, lr 1e-5, ResNet-18 con pesos ImageNet) y comparar checkpoints intermedios (`099000`, `132000`, `165000`).
- Transferencia sim-a-real: el checkpoint puede desplegarse sobre el brazo físico AgileX PiPER usando el código de robot del repositorio, evaluando la brecha entre simulación y realidad en tareas de cosecha.
- Benchmark de action chunking: el tamaño de bloque de 43 acciones y la configuración de doble cámara permiten estudiar el efecto del chunking en tareas de manipulación de precisión.
- Desarrollo de pipelines de robótica con LeRobot: la integración directa con `ACTPolicy.from_pretrained` facilita incorporar la política en flujos de evaluación y registro de episodios.
- Generación de datos sintéticos de teleoperación: el dataset asociado y el modelo sirven para validar protocolos de recogida de datos antes de escalar a escenas reales.
- Docencia y prototipado en robótica: al ser un modelo pequeño (repo de 0,6 GB) con licencia Apache 2.0 y código abierto, es adecuado para prácticas de aprendizaje por imitación en laboratorio.

## Benchmarks y rendimiento

Los únicos resultados disponibles provienen de la evaluación simulada descrita en la model card:

| Conjunto | Manzanas recolectadas | Total |
|---|---|---|
| Test principal | 556 | 609 |
| Conjunto reservado (held-out) | 546 | 609 |

La evaluación se realizó con tres pasadas sobre 60 escenas. No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB, por lo que el checkpoint cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del modelo y el backbone ResNet-18, es razonable esperar ejecución en GPUs de gama media, aunque el autor no publica requisitos concretos.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del repo (0,6 GB), si bien no se documenta.
- Opciones de despliegue: librería LeRobot (`ACTPolicy.from_pretrained`) y el código de simulación/robot del repositorio LearningToHarvest. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia contextual, el propio autor describe este modelo como un baseline ACT dentro de su estudio, pero no se incluyen métricas de otras políticas (por ejemplo, Diffusion Policy u otras variantes de ACT) para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente en simulación: el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Especializado en una única tarea (recolección de manzanas) y en un único robot (AgileX PiPER de 6 articulaciones con pinza paralela); no es transferible a otras morfologías sin reentrenamiento.
- Depende de dos cámaras calibradas a 360x640 y de un vector de estado de 8 dimensiones; cambios en la configuración de sensores invalidan la política.
- Riesgo de fallos en escenas fuera de la distribución de entrenamiento (iluminación, oclusiones, posiciones de manzana no vistas).
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se especifican restricciones adicionales.
- No dispone de capacidades lingüísticas ni de razonamiento simbólico; no debe evaluarse con benchmarks de texto.
- Los checkpoints `099000` y `132000` son intermedios y no deben confundirse con el checkpoint principal del estudio (`165000`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/act-piper-apples-sim
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop
- Código de simulación y robot: https://github.com/AIRLab-POLIMI/LearningToHarvest
