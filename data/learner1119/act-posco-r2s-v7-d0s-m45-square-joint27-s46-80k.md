# learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d0s-m45-square-joint27-s46-80k` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers) publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje: es una política de imitación entrenada para una única tarea de manipulación ("one-task policy") en la que un brazo robótico derecho con mano articulada debe colocar un saggar cuadrado (400 g) sobre una bandeja situada a la derecha, en un entorno simulado con MuJoCo (modelo real2sim con la pantalla derecha como muro de colisión).

El entrenamiento se realizó con LeRobot 0.4.4 sobre 45 layouts reales (los 45 que conservaron los siete conjuntos de la "data ladder" POSCO v7), durante 80.000 pasos en una NVIDIA B200, con semilla 46 y checkpoints cada 10.000 pasos. El repositorio ocupa 1,7 GB y contiene pesos en formato `model.pt` (PyTorch) junto con las estadísticas de normalización.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible para un experimento concreto de real2sim y curriculo de datos, no de un modelo de propósito general. No hay pipeline declarado, ni licencia, ni idiomas, ni métricas publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt` con pesos y estadísticas) |
| Entrada de estado/acción | `joint27`: 7 articulaciones del brazo derecho + 20 de la mano derecha, objetivos articulares absolutos |
| Cámaras | cabeza + muñeca derecha (render MuJoCo) |
| Resolución de imagen | 192 x 336 |
| Normalización | media/desviación estándar |
| Optimizador / LR / batch | AdamW, 5e-5, batch 32 |
| Semilla | 46 |
| Pasos de entrenamiento | 80.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice secuencias de acciones ("chunks") en lugar de una única acción por paso, lo que reduce el error de composición en tareas de manipulación. En este caso el chunk es de 30 pasos y las acciones son objetivos articulares absolutos de 27 grados de libertad (brazo derecho de 7 + mano derecha de 20).

El conjunto de datos, `posco_r2s_v7_d0s_m45_square_joint27`, corresponde a la variante D0S de la "data ladder" POSCO v7: se parte de D0 pero se eliminan sus esperas y se insertan las paradas de D1 en los puntos donde D1 las tiene, manteniendo los tiempos de movimiento de D0. Se usan 45 layouts reales (los 45 que todos los siete conjuntos de la ladder conservaron) y un modelo real2sim de MuJoCo con la pantalla derecha modelada como muro de colisión y un saggar de 400 g. El entrenamiento se ejecutó con el script `posco_act_task_train.py` durante 80.000 pasos con semilla 46. No se documenta en la información disponible el número de tokens, la composición detallada del dataset ni el uso de RLHF/DPO (no aplica a una política de imitación supervisada).

## Capacidades

- Ejecución de una única tarea de manipulación: colocar un saggar cuadrado sobre la bandeja derecha.
- Control articular de 27 grados de libertad (brazo derecho de 7 + mano derecha de 20) mediante objetivos absolutos.
- Política de imitación con predicción por chunks de 30 pasos.
- Consumo de observaciones multimodales: imagen de cámara de cabeza y de muñeca derecha a 192 x 336, más estado articular.
- Funcionamiento en el simulador MuJoCo con el modelo real2sim descrito.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación de políticas de imitación en simulación: cargar el checkpoint en LeRobot y ejecutar rollouts en MuJoCo para medir la tasa de éxito de la tarea del saggar cuadrado; es adecuado porque el checkpoint incluye las estadísticas de normalización y está entrenado exactamente sobre ese entorno.
- Estudio de curriculos de datos ("data ladder"): comparar este checkpoint D0S (45 layouts) frente a otros conjuntos de la ladder para analizar el efecto de eliminar esperas e insertar paradas de D1 sobre el rendimiento.
- Validación de modelos real2sim: usar la política como referencia para comprobar si el modelo de colisión de la pantalla derecha y la masa de 400 g del saggar reproducen el comportamiento observado en real.
- Análisis de checkpoints intermedios: el repositorio guarda un checkpoint cada 10.000 pasos, lo que permite trazar curvas de aprendizaje y detectar sobreajuste o inestabilidad a lo largo de los 80.000 pasos.
- Reproducción de experimentos: con semilla 46, hiperparámetros documentados (AdamW 5e-5, batch 32, 80.000 pasos) y el script `posco_act_task_train.py`, es posible replicar el entrenamiento en hardware comparable.
- Base para ajuste fino en tareas de manipulación similares: al ser una política ACT con entrada de estado articular y dos cámaras, puede servir como inicialización para variantes de la misma tarea con distintos objetos o layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay tasas de éxito, métricas de error de acción ni comparaciones numéricas en la model card ni en los metadatos del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 1,7 GB, pero incluye múltiples checkpoints (uno cada 10.000 pasos); el tamaño de un único `model.pt` no se detalla en la información disponible.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200; no se documenta el hardware de inferencia.
- Cabe en GPU de consumo: no disponible, no se puede confirmar sin conocer el número de parámetros del checkpoint.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) y el simulador MuJoCo para el entorno real2sim. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye referencias a otros checkpoints de la misma "data ladder" POSCO v7 ni a políticas ACT comparables con datos de rendimiento.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos distintos del saggar cuadrado.
- Entrenada en simulación (MuJoCo real2sim): el rendimiento en el robot real no está documentado y depende de la fidelidad del modelo de colisión y de la masa del saggar.
- Dataset reducido: 45 layouts reales, lo que limita la diversidad de configuraciones vistas durante el entrenamiento.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso en producción.
- Sin métricas publicadas: no hay tasas de éxito ni evaluación cuantitativa que permita valorar su calidad.
- Riesgo de sobreajuste a los 45 layouts y al modelo real2sim concreto; no se documenta validación en entornos no vistos.
- Repositorio de 1,7 GB con múltiples checkpoints: es necesario seleccionar el `checkpoint-<step>` adecuado y verificar las estadísticas de normalización asociadas.
- Sin pipeline declarado en Hugging Face: la carga requiere el código de LeRobot y el script de entrenamiento, no una interfaz estándar de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0s-m45-square-joint27-s46-80k
- LeRobot (framework utilizado, versión 0.4.4): no se proporciona enlace en la información disponible
- MuJoCo (simulador del entorno real2sim): no se proporciona enlace en la información disponible
- Script de entrenamiento `posco_act_task_train.py`: mencionado en la model card, sin enlace disponible
- Paper de ACT (Action Chunking with Transformers): no se proporciona enlace en la información disponible
