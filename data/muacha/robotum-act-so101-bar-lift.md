# muacha/robotum-act-so101-bar-lift

## Resumen

ACT (Action Chunking Transformer) es una política de imitación para robótica manipulativa, y esta variante concreta —robotum-act-so101-bar-lift— es un modelo entrenado por el autor independiente muacha sobre el dataset de simulación muacha/robotum-sim-so101-bar-lift. El modelo parte de la implementación de LeRobot y se entrena con 50 episodios de demostración de la tarea "bar lift" (levantar una barra) sobre un robot SO-101 simulado. Su particularidad es que solo consume entradas "embodiment-free": tres cámaras embomask a 320×240 y un estado TCP canónico de 20 dimensiones, y predice acciones TCP canónicas (posición, rotación 6D y cierre por brazo) que cada robot ejecuta mediante su propia IK.

La relevancia del modelo es metodológica: demuestra que una política entrenada en un embodiment concreto puede transferirse a otro robot (de SO-101 a DK-1) sin reentrenamiento, delegando la adaptación cinemática al solver de IK del robot destino. Con 51,6 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño que puede ejecutarse a más de 10 Hz con tres cámaras en una GPU de portátil (RTX A3000). Está publicado con licencia Apache 2.0 y formato safetensors, integrado en el ecosistema LeRobot.

Se trata de un modelo de investigación con cero descargas y cero likes en el momento de la consulta, creado y actualizado el 5 de diciembre de 2026, por lo que debe considerarse un artefacto experimental más que una política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), implementación LeRobot |
| Parametros totales | 51.646.100 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación visomotora que predice secuencias de acciones (action chunks) en lugar de acciones individuales, lo que suaviza la ejecución y reduce el error acumulado. En esta variante, la entrada se limita a tres flujos de cámara embomask de 320×240 y un vector de estado TCP canónico de 20 dimensiones; la salida son acciones TCP canónicas con posición, rotación representada en 6D y cierre por brazo. El modelo se entrenó sobre los 50 episodios de entrenamiento del dataset muacha/robotum-sim-so101-bar-lift, en simulación, con el robot SO-101 como embodiment de origen.

La innovación principal es el diseño "embodiment-free": al predecir acciones en un espacio canónico de TCP en lugar de articulaciones, la política no depende de la cinemática del robot concreto. Cualquier robot con un solver de IK puede ejecutar las acciones predichas, lo que permite transferencia zero-shot entre plataformas. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset más allá de los 50 episodios, ni sobre el uso de RLHF o DPO (no aplicables a este tipo de política).

## Capacidades

- Manipulación robótica visomotora: ejecuta la tarea "bar lift" a partir de observaciones de cámara y estado del efector final.
- Control de dos brazos: predice posición, rotación 6D y cierre de pinza por brazo.
- Transferencia cross-embodiment: el mismo modelo se ejecuta en SO-101 y DK-1 sin reentrenamiento, mediante IK del robot destino.
- Entrada embodiment-free: solo requiere cámaras embomask y estado TCP canónico de 20 dimensiones.
- Ejecución en tiempo real: pipeline completo (embomask + ACT + IK) a ≥10 Hz con tres cámaras en una RTX A3000.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en transferencia cross-embodiment: usar el modelo como línea base para medir cuánto éxito zero-shot se obtiene al ejecutar una política entrenada en SO-101 sobre DK-1 (40 % reportado) frente a la ejecución en el embodiment original (50 %).
- Prototipado rápido de tareas de pick-and-place en simulación: el modelo sirve para validar pipelines de embomask, ACT e IK antes de invertir en entrenamiento propio con más episodios.
- Evaluación de arquitecturas de acción canónica: comparar el espacio TCP canónico (posición + rotación 6D + cierre) frente a espacios articulares en términos de tasa de éxito y robustez.
- Docencia y reproducción de experimentos: al ser un modelo pequeño (51,6 M de parámetros, 0,2 GB) con código público, es adecuado para replicar el flujo completo de LeRobot en un curso o laboratorio.
- Pruebas de integración de LeRobot en robots reales: el runner de robot real del repositorio permite conectar la política a un SO-101 físico y medir latencia y estabilidad del bucle cerrado.
- Benchmark de infraestructura de inferencia robótica: sirve para medir throughput y latencia de un pipeline de tres cámaras a 10 Hz en GPUs de gama media como la RTX A3000.

## Benchmarks y rendimiento

| Ejecutado en | Configuración | Tasa de éxito |
|---|---|---|
| dk1 | zero-shot cross-embodiment | 40 % |
| so101 | in-embodiment | 50 % |

Resultados de bucle cerrado en simulación, sobre 10 escenas de test reservadas por robot, según la model card. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no son aplicables a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros en safetensors (≈0,2 GB de pesos), el modelo cabe holgadamente en cualquier GPU consumer con al menos 4-6 GB de VRAM, incluyendo las cámaras y el pipeline de visión.
- GPU recomendadas: RTX A3000 (validada por el autor a ≥10 Hz con tres cámaras), RTX 3060/4060 o superiores, A100/H100 para despliegues de mayor paralelismo.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 6 GB o más de VRAM.
- Opciones de despliegue: LeRobot (librería nativa), con pipeline propio de embomask + ACT + IK; el repositorio del autor incluye código de evaluación y runner de robot real.
- Latencia y throughput: ≥10 Hz con tres cámaras en una RTX A3000 según la model card; no se dispone de cifras para otras GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tasa de éxito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robotum-act-so101-bar-lift | 51,6 M | no aplica | 40 % (DK-1 zero-shot), 50 % (SO-101) | Apache 2.0 | Hugging Face, 0 descargas |
| ACT estándar de LeRobot | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face / GitHub |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos comparativos publicados para modelos alternativos de la misma tarea en la información proporcionada; las filas de ACT estándar y Diffusion Policy se incluyen solo como referencia categórica y sus cifras no deben interpretarse como medidas.

## Limitaciones y advertencias

- Tasa de éxito limitada: 50 % en el embodiment de origen y 40 % en transferencia zero-shot, insuficiente para producción sin mejoras.
- Entrenado solo en simulación con 50 episodios de una única tarea ("bar lift"); la generalización a otras tareas u objetos no está demostrada.
- Depende de la calidad del solver de IK del robot destino; errores de IK degradan directamente el rendimiento.
- Requiere las tres cámaras embomask y el estado TCP canónico exactos; desviaciones en la configuración de sensores pueden invalidar las predicciones.
- Sin datos sobre sesgos, alucinación o comportamiento fuera de distribución más allá de las 10 escenas de test.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene cero descargas y cero likes, sin validación externa.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier uso fuera de robótica manipulativa queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/muacha/robotum-act-so101-bar-lift
- Dataset de entrenamiento: https://huggingface.co/datasets/muacha/robotum-sim-so101-bar-lift
- Repositorio de código, evaluación y runner de robot real: https://github.com/muayad-chalabi/robotum-embodiment-free-sim
