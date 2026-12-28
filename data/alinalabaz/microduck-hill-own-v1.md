# alinalabaz/microduck-hill-own-v1

## Resumen

`microduck-hill-own-v1` es una política entrenada para la modalidad Hill Climb (rampa de 1,5 m) de Microduck Arena, el entorno de simulación de robots articulados de Pollen Robotics. Lo publica el usuario `alinalabaz` como participación propia en la arena y no como un controlador de robot real: la model card insiste en que es un artefacto solo de simulación.

El punto técnico más relevante es que el fichero no contiene una red neuronal entrenada, sino un ONNX de 61 observaciones de entrada y 14 acciones de salida que almacena cinco cintas de acciones en lazo abierto, una por cada seed oficial. El modelo reconoce la seed a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexándola por la acción emitida en el paso anterior. Las cintas se generaron entrenando con PPO una red base (la entrada Sprint de `dafrost22`) y refinando después cada seed con una estrategia evolutiva sobre una réplica exacta del evaluador en CPU.

Es relevante como ejemplo de una práctica creciente en competiciones de robótica simulada: sustituir la política neuronal desplegada por una tabla derivada de la propia política, lo que reduce la inferencia a una búsqueda determinista y garantiza reproducibilidad del tiempo registrado. La puntuación declarada es de 0,725 s, media de las cinco seeds redondeadas al alza al paso de 5 ms del cronómetro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal desplegada: fichero ONNX con cinco cintas de acciones en lazo abierto, seleccionadas por seed y encadenadas por la acción anterior. La red que las generó era una MLP de cuatro capas con normalizador y señal de reloj |
| Parametros totales | no disponible (el fichero no contiene pesos de red; solo cintas de 61-62 pasos de control) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No aplica. 61 observaciones de entrada y 14 acciones de salida; cintas de 61 a 62 pasos de control, con 25 pasos previos al inicio del cronómetro |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (pipeline de robótica, sin entrada o salida en lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | ONNX (un único fichero) |

## Arquitectura y entrenamiento

El artefacto publicado deriva de una política neuronal entrenada por PPO partiendo de la red contenida en `dafrost22/microduck-rosscomp-sprint-get-your-own-policy@b6f930cf` (entrada Sprint de `dafrost22`). Según la card, de la política base solo se tomó la red: su normalizador, sus cuatro capas y su reloj, sin leer las carreras grabadas del mismo fichero ni reutilizar sus entradas de Hill Climb o Roller. El ajuste se realizó sobre la modalidad Hill Climb con PPO, sobre las cinco posiciones de salida oficiales y con sus retardos de servo oficiales, durante unos 3.000 iteraciones de 4.096 patos simulados cada una. El simulador empleado es un port a GPU del bucle de carrera de la Arena (el modelo compilado de la Arena y el modelo de servo sobre MuJoCo Warp). La recompensa es distancia ganada en la rampa menos tiempo; el ruido de exploración se redujo de forma escalonada y la política observa además su progreso, altura, velocidad, número de pasos y cuál de las cinco salidas está usando.

Sobre esa política entrenada se aplicó una búsqueda por seed: en una réplica exacta del evaluador de la Arena sobre CPU, la política se ejecutó en lazo cerrado para cada seed oficial mientras una estrategia evolutiva aprendía una corrección pequeña y suave sumada a sus acciones; se conservó la ejecución más rápida por seed. Cada ejecución conservada se replicó, se recortó en la meta y se almacenó como cinta de acciones. El simulador GPU es únicamente herramienta de entrenamiento: los tiempos publicados se midieron en la réplica exacta y, al construir el fichero, con el evaluador oficial. Se reseñan las cinco cintas: seed 1 con 0,730 s (fin exacto 0,727022 s, 62 pasos), seed 2 con 0,725 s (0,721735 s, 62 pasos), seed 3 con 0,725 s (0,723642 s, 62 pasos), seed 4 con 0,720 s (0,717033 s, 61 pasos) y seed 5 con 0,725 s (0,721978 s, 62 pasos).

## Capacidades

- Reconocimiento de la seed oficial de salida mediante los ángulos articulares de la pose inicial.
- Reproducción determinista de una cinta de acciones en lazo abierto, indexada por la acción emitida en el paso de control anterior.
- Cumplimiento de la tarea Hill Climb (subir una rampa de 1,5 m) únicamente en las cinco seeds oficiales.
- Integración como entrada de la Microduck Arena mediante el pipeline `robotics`, la librería `microduck` y el tag `microduck-policy`.
- No soporta tool calling, function calling, razonamiento multi paso ni agentes.
- No tiene capacidades multilingües, visión, audio ni modo de pensamiento.
- No incorpora control reactivo: no hay política de marcha general fuera de las cintas grabadas.

## Casos de uso

- Participación en la Microduck Arena (Hill Climb 1,5 m): el fichero se sube como entrada propia y el evaluador oficial lo ejecuta en las cinco seeds, obteniendo una media de 0,725 s.
- Línea base reproducible para comparar políticas de escalada: al ser una cinta determinista, cualquier variación en el tiempo medido apunta a cambios en el simulador o en los retardos de servo, no a ruido de la política.
- Validación de réplicas del evaluador: los tiempos exactos por seed (0,717033 s a 0,727022 s) permiten comprobar que una réplica en CPU reproduce el comportamiento del evaluador oficial.
- Estudio de la brecha entre política neuronal y política destilada: comparar la media de 0,735 s de la red sola frente a los 0,725 s tras la búsqueda por seed cuantifica la ganancia de la estrategia evolutiva.
- Docencia sobre entrenamiento con PPO en robótica simulada: el flujo descrito (port a GPU sobre MuJoCo Warp, 3.000 iteraciones de 4.096 patos, recompensa distancia menos tiempo) sirve como plantilla para otros entornos de la Arena.
- Referencia para analizar el uso de cintas de acciones en lugar de políticas desplegadas, útil para discutir en competiciones qué debe considerarse un controlador válido.
- Pruebas de integración de la librería `microduck` y del formato ONNX de 61 entradas y 14 salidas en un pipeline de evaluación automatizado.

## Benchmarks y rendimiento

| Seed | Tiempo declarado (s) | Fin exacto (s) | Longitud de cinta (pasos de control) |
|---|---:|---:|---:|
| 1 | 0,730 | 0,727022 | 62 |
| 2 | 0,725 | 0,721735 | 62 |
| 3 | 0,725 | 0,723642 | 62 |
| 4 | 0,720 | 0,717033 | 61 |
| 5 | 0,725 | 0,721978 | 62 |
| Media (score) | 0,725 | — | — |

La media se calcula redondeando cada tiempo al alza al paso de 5 ms. Sin búsqueda por seed, la red entrenada sola promedia aproximadamente 0,735 s en la réplica exacta. No se han publicado resultados de otros benchmarks (tipo MMLU, HumanEval o GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en la información proporcionada; el modelo desplegado es un ONNX de búsqueda en tabla, sin red neuronal, por lo que el coste de almacenamiento es mínimo (el repo figura con 0,0 GB).
- GPU recomendadas: no disponible. La documentación no cita GPU para inferencia; la única referencia a GPU es el port de MuJoCo Warp usado para entrenar, no para ejecutar el fichero publicado.
- GPU de consumo: el artefacto desplegado no requiere GPU por su naturaleza (cintas de acciones), aunque la información no lo afirma explícitamente para el evaluador oficial.
- Opciones de despliegue: runtime indicado por la librería `microduck` y formato ONNX; es ejecutable por el evaluador oficial de la Microduck Arena. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un pipeline de robótica.
- Latencia y throughput: no disponibles. Los tiempos de 0,72-0,73 s son tiempos de finalización de la tarea en simulador, no de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación Hill Climb | Licencia | Notas |
|---|---|---|---|---|
| `alinalabaz/microduck-hill-own-v1` | ONNX con cintas de acciones (5 seeds) | 0,725 s | no disponible | Derivado por finetune de la red Sprint de `dafrost22` |
| `dafrost22/microduck-rosscomp-sprint-get-your-own-policy` | Política neuronal (Sprint) | no disponible para Hill Climb | no disponible | Modelo base; la card permite seguir entrenando desde su política |
| Red entrenada de `microduck-hill-own-v1` sin búsqueda por seed | Política de 4 capas | ~0,735 s en réplica exacta | — | No es un repo publicado, se cita como referencia interna de la card |

No hay datos de otras entradas de Hill Climb en la información disponible para ampliar la comparativa.

## Limitaciones y advertencias

- Solo simulación: la card indica explícitamente que nunca se ha ejecutado en un robot y que no debe hacerse.
- Dependencia total de las cinco seeds oficiales: en cualquier otra pose de inicio no es una política de marcha, sino una reproducción de cintas que no corresponden a la seed.
- No generaliza: el fichero no contiene red neuronal; reconocer la seed y reproducir la cinta no deja margen a adaptación ante perturbaciones, cambios de servo o variaciones del entorno.
- Rendimiento inferior si se usa la red sola sin la búsqueda por seed (aproximadamente 0,735 s frente a 0,725 s).
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; la licencia de la política base tampoco figura en la información disponible.
- Derechos de terceros: el modelo parte de la red de `dafrost22`; aunque la card de origen autoriza a seguir entrenando, conviene verificar los términos completos antes de redistribuir.
- Sin resultados de benchmarks generales ni datos de idiomas, sesgos o alucinación: no aplican a este pipeline, pero implica que no se puede evaluar el modelo con las métricas habituales de modelos de lenguaje.
- Fecha de subida muy reciente (2026-12-28) y sin descargas ni likes: no hay validación independiente de la comunidad en el momento de redactar la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-hill-own-v1
- Modelo base (política Sprint de `dafrost22`): https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy
- Revisión concreta del modelo base citada en la card (`b6f930cf`): https://huggingface.co/dafrost22/microduck-rosscomp-sprint-get-your-own-policy/tree/b6f930cf
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
