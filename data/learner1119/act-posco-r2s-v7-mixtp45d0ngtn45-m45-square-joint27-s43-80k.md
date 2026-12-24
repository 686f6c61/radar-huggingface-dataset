# learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking with Transformers) del ecosistema LeRobot 0.4.4. Lo publica el usuario `learner1119` en Hugging Face y resuelve una tarea concreta de manipulación: colocar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha, dentro de un modelo MuJoCo de real2sim de POSCO v7 que incluye la pantalla derecha como pared de colisión.

El entrenamiento combina 90 episodios sobre los mismos 45 layouts reales: 45 de teleoperación humana reproducidos en el simulador (TP replay) y 45 generados con MP + GRP (D0NGTN, trayectoria gaussiana con etiqueta de retorno). La observación son dos cámaras renderizadas (cabeza y muñeca derecha) a 192 x 336 píxeles, y la acción es un vector de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha) en objetivos articulares absolutos.

Es relevante porque muestra un flujo de trabajo reproducible de entrenamiento de políticas de imitación con datos sintéticos y teleoperados mezclados, con checkpoints cada 10.000 pasos hasta 80.000, y porque el repositorio incluye pesos y estadísticas de normalización en un único `model.pt`. No obstante, no hay información publicada sobre métricas de éxito, licencia ni idiomas, y el modelo está orientado exclusivamente a una tarea y un entorno de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `model.pt` (pesos + estadísticas de normalización) dentro de `checkpoint-<step>/` |

Otros datos técnicos relevantes:

| Parametro | Valor |
|---|---|
| Entrada visual | 2 cámaras (cabeza + muñeca derecha), 192 x 336 px |
| Espacio de acción | joint27 (brazo derecho 7 + mano derecha 20), objetivos absolutos |
| Chunk de acción | 30 |
| Normalización | media/desviación estándar |
| Optimizador | AdamW, lr 5e-5 |
| Batch size | 32 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Semilla | 43 |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repo | 0,6 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformers que predice un bloque de acciones futuras (chunk de 30) a partir de observaciones visuales y del estado articular, en lugar de una sola acción por paso. El modelo consume las imágenes de las cámaras de cabeza y muñeca derecha renderizadas en MuJoCo y emite objetivos articulares absolutos para el brazo y la mano derechos (27 dimensiones), con normalización media/desviación estándar calculada sobre el conjunto de datos.

El dataset `posco_r2s_v7_mixtp45d0ngtn45_m45_square_joint27` contiene 90 episodios sobre los mismos 45 layouts reales: 45 de teleoperación humana reproducidos en el modelo MuJoCo v7 y 45 de MP + GRP (D0NGTN, con trayectoria gaussiana aleatoria, tiempos de fase escalados por layout y etiqueta de retorno en las excursiones). El entorno simulado incluye la pantalla derecha como pared de colisión y un saggar de 400 g. El entrenamiento se realizó con el script `posco_act_task_train.py` durante 80.000 pasos con AdamW a 5e-5 y batch 32 en una NVIDIA B200, guardando checkpoint cada 10.000 pasos.

## Capacidades

- Política de imitación de una sola tarea: colocar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control de 27 articulaciones (7 del brazo derecho + 20 de la mano derecha) mediante objetivos articulares absolutos.
- Predicción de chunks de acción de 30 pasos, lo que reduce el error de acumulación típico de políticas paso a paso.
- Percepción visual desde dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Operación en simulación MuJoCo real2sim con colisiones (pantalla derecha como pared, saggar de 400 g).
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo de robótica, no de lenguaje.

## Casos de uso

- Evaluación de políticas de imitación en simulación: cargar `checkpoint-<step>/model.pt` en LeRobot 0.4.4 y ejecutar rollouts en el modelo MuJoCo v7 para medir la tasa de éxito en la tarea del saggar cuadrado antes de pasar a hardware real.
- Generación de datos sintéticos para aumentar teleoperación: usar el pipeline MP + GRP (D0NGTN) para producir episodios adicionales sobre los 45 layouts y reentrenar la política con más diversidad de trayectorias.
- Estudio de mezcla teleop/sintético: comparar checkpoints entrenados con distintas proporciones de TP replay y D0NGTN para determinar cuánto dato sintético es necesario antes de que aparezca la brecha sim2real.
- Selección de checkpoint: los checkpoints cada 10.000 pasos permiten analizar la curva de aprendizaje y elegir el punto de mejor generalización en lugar de usar siempre el último.
- Integración en un pipeline de real2sim: validar en MuJoCo la política antes de desplegarla en el robot físico, reduciendo el coste de pruebas en hardware.
- Referencia para entrenamiento de ACT en LeRobot: el script `posco_act_task_train.py` y la configuración (AdamW 5e-5, batch 32, chunk 30, imágenes 192 x 336) sirven como plantilla reproducible para tareas de manipulación de un solo brazo con mano articulada.
- Análisis de robustez ante colisiones: el entorno incluye la pantalla derecha como pared, lo que permite estudiar el comportamiento de la política cuando el saggar roza obstáculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,6 GB, lo que sugiere que la inferencia cabe en GPU de consumo, pero no se especifica el consumo real.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se indica hardware mínimo para inferencia.
- Cabe en GPU de consumo: probablemente sí dado el tamaño del repo, pero no confirmado en la información disponible.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento de este modelo ni de alternativas, por lo que la comparación cuantitativa no está disponible. A nivel cualitativo, se puede situar frente a otras políticas de imitación del ecosistema LeRobot:

| Modelo | Arquitectura | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| act-posco-r2s-v7-...-80k | ACT (LeRobot 0.4.4) | Una tarea, simulación MuJoCo | no disponible | Hugging Face (`learner1119`) |
| ACT estándar (LeRobot) | ACT | Manipulación general | Apache 2.0 (según LeRobot) | Hugging Face / LeRobot |
| Diffusion Policy | Política de difusión | Manipulación general | según implementación | Hugging Face / LeRobot |
| OpenVLA | VLA (7B) | Manipulación multi-tarea | según versión | Hugging Face |

La comparación de parámetros, contexto y rendimiento no está disponible para este checkpoint concreto.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo coloca el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Entrenado íntegramente en simulación (MuJoCo real2sim); no hay evidencia publicada de transferencia a hardware real (sim2real).
- Sin métricas de éxito ni benchmarks: no se puede evaluar su rendimiento real a partir de la información disponible.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Dependencia de la versión de LeRobot (0.4.4) y del formato `model.pt` con estadísticas de normalización; cambios de versión pueden romper la carga.
- Dependencia del entorno MuJoCo v7 concreto (colisiones, masa del saggar de 400 g, cámaras renderizadas); cambios en el simulador invalidan la política.
- Riesgo de sobreajuste a los 45 layouts reales: todos los episodios comparten los mismos layouts, por lo que la variabilidad de escenas es limitada.
- Idiomas no aplicables; no es un modelo de lenguaje y no debe usarse para tareas de texto.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución más allá de lo implícito en un modelo de imitación.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn45-m45-square-joint27-s43-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos.
