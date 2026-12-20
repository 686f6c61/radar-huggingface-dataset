# learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4, publicado por el usuario `learner1119`. El modelo no es un modelo de lenguaje: es un policy de imitación que controla un brazo robótico de 7 grados de libertad junto con una mano de 20 articulaciones (representación `joint27`) para ejecutar una tarea concreta de manipulación: colocar una pieza cuadrada (saggar, 400 g) sobre la bandeja derecha con el brazo y la mano derechos.

El entrenamiento se realizó sobre el conjunto de datos `posco_r2s_v7_d0ngt_n90_m45_square_joint27`, compuesto por 90 demostraciones (dos trayectorias por cada uno de los 45 layouts reales) en un entorno MuJoCo de real2sim con una pantalla derecha modelada como muro de colisión. El checkpoint corresponde al paso 80.000 de 80.000, con semilla 42, imágenes de 192 x 336 píxeles provenientes de dos cámaras (cabeza y muñeca derecha) y predicción de chunks de 30 acciones.

Su relevancia es acotada pero clara: sirve como referencia reproducible para pipelines de imitación robótica en LeRobot, como baseline de una tarea concreta y como ejemplo de entrenamiento real2sim con datos sintéticos y checkpoints intermedios cada 10.000 pasos. No hay información pública sobre benchmarks, licencia ni idiomas, y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 acciones por paso de inferencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint PyTorch con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT implementada en LeRobot 0.4.4: un transformer que predice un chunk de 30 acciones absolutas a partir de observaciones visuales y del estado articular. La entrada de estado/acción es `joint27`, formada por 7 articulaciones del brazo derecho más 20 de la mano derecha, con objetivos articulares absolutos. Las observaciones visuales provienen de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336 píxeles. La normalización se aplica con media y desviación estándar calculadas sobre el dataset.

El entrenamiento empleó AdamW con tasa de aprendizaje 5e-5, tamaño de batch 32, semilla 42 y 80.000 pasos sobre una única NVIDIA B200, guardando un checkpoint cada 10.000 pasos. El dataset `posco_r2s_v7_d0ngt_n90_m45_square_joint27` contiene 90 demostraciones: dos trayectorias por layout (D0NGT y una trayectoria adicional con los mismos tiempos de fase) sobre 45 layouts reales, los 45 que conservaron los siete conjuntos de la escalera de datos. El entorno de simulación es un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. El script de entrenamiento citado en la model card es `posco_act_task_train.py`.

## Capacidades

- Control robótico de una sola tarea: colocar un saggar cuadrado de 400 g sobre la bandeja derecha con el brazo y la mano derechos.
- Predicción de chunks de 30 acciones articulares absolutas (`joint27`), lo que reduce el número de pasos de inferencia necesarios para completar la tarea.
- Procesamiento de observaciones visuales de dos cámaras (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Normalización de entradas con estadísticas almacenadas en el propio checkpoint.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un policy de imitación, no un modelo de lenguaje.
- No dispone de modo de razonamiento explícito, visión generalista, audio ni otras modalidades fuera de las dos cámaras indicadas.

## Casos de uso

- Reproducción de la tarea de manipulación en simulación: cargar el checkpoint en LeRobot 0.4.4 y ejecutar el policy sobre el entorno MuJoCo de real2sim con las mismas cámaras y el mismo saggar de 400 g, para validar que la política reproduce la trayectoria de colocación en la bandeja derecha.
- Baseline para comparativas de algoritmos de imitación: usar este checkpoint como referencia de ACT en una tarea concreta y compararlo con otros métodos (por ejemplo, políticas basadas en difusión o en transformers de mayor tamaño) sobre el mismo dataset de 90 demostraciones y 45 layouts.
- Estudio de escalado de datos: el dataset forma parte de una "escalera" de siete conjuntos; este checkpoint permite analizar el efecto de 90 demostraciones frente a conjuntos mayores o menores en la tasa de éxito de la tarea.
- Validación de real2sim: al haberse entrenado con un modelo MuJoCo que incluye la pantalla derecha como muro de colisión, el checkpoint sirve para medir la brecha entre simulación y realidad antes de transferir la política a un brazo físico.
- Análisis de checkpoints intermedios: al guardarse un checkpoint cada 10.000 pasos, se puede estudiar la evolución de la política y detectar a partir de qué paso converge la tarea de colocación.
- Integración en pipelines de LeRobot: el formato `checkpoint-<step>/model.pt` con pesos y estadísticas permite cargarlo directamente en los scripts de evaluación y despliegue de LeRobot 0.4.4 sin conversión adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- Tamaño del repositorio: 0,8 GB, lo que da una cota superior del espacio en disco necesario para el checkpoint y sus artefactos.
- VRAM estimada para inferencia: no disponible. Al tratarse de un transformer ACT con dos cámaras a 192 x 336 y chunks de 30 acciones, la huella es pequeña en comparación con modelos de lenguaje, pero no se publica una cifra concreta.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU recomendadas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 (carga directa de `checkpoint-<step>/model.pt`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de ACT ni políticas comparables de la misma tarea o del mismo dataset, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el saggar cuadrado en la bandeja derecha; no generaliza a otras tareas ni a otros objetos.
- Entrenado en simulación (MuJoCo real2sim): el rendimiento en un robot físico no está documentado y puede degradarse por la brecha sim-a-real.
- Dependencia del entorno: requiere las dos cámaras (cabeza y muñeca derecha), la resolución 192 x 336, la representación `joint27` y el saggar de 400 g con la pantalla derecha como muro de colisión para reproducir las condiciones de entrenamiento.
- Dataset pequeño: 90 demostraciones sobre 45 layouts; la cobertura de variaciones de posición y apariencia es limitada.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas publicadas: no hay tasas de éxito ni errores articulares que permitan evaluar la fiabilidad en producción.
- Riesgo de sobreajuste a los 45 layouts del conjunto de entrenamiento.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ngt-n90-m45-square-joint27-80k
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
