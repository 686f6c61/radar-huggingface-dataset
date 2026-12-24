# learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking with Transformers, LeRobot 0.4.4) por el usuario `learner1119`. El modelo aprende a colocar una pieza denominada saggar cuadrado (400 g) con el brazo y la mano derechos sobre una bandeja derecha en un entorno simulado en MuJoCo de un robot POSCO v7 (real2sim), con la pantalla derecha configurada como pared de colisión.

La entrada combina imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336) y un vector de estado articular `joint27` compuesto por los 7 grados de libertad del brazo derecho más los 20 de la mano derecha; la salida son objetivos articulares absolutos de las mismas 27 dimensiones, generados en bloques de 30 pasos (chunk 30). El entrenamiento utiliza 90 episodios (45 de teleoperación humana reproducida en el modelo v7 y 45 de planificación MP sin esperas) sobre los mismos 45 layouts reales, con 80.000 pasos en una NVIDIA B200.

Su relevancia es acotada: se trata de un checkpoint de investigación experimental, con 0 descargas y sin licencia declarada, útil como referencia reproducible de un estudio comparativo de datos de entrenamiento en manipulación robótica, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4, chunk 30 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política condicionada por observación, sin ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt`, sin variantes GGUF/BnB publicadas) |
| Idiomas soportados | no aplica (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo es una política ACT entrenada con LeRobot 0.4.4 sobre el conjunto `posco_r2s_v7_mixtp45d0n45_m45_square_joint27`. Recibe observaciones de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, más un estado `joint27` (7 articulaciones del brazo derecho y 20 de la mano derecha), y predice chunks de 30 objetivos articulares absolutos. La normalización se aplica con media y desviación típica calculadas sobre el conjunto de datos; las estadísticas se almacenan junto a los pesos en `model.pt`.

El entrenamiento emplea AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos en una única NVIDIA B200. El conjunto de datos comprende 45 episodios de teleoperación humana reproducida en el modelo MuJoCo v7 (`posco_r2s_v7_tp_m45_square_joint27`) y 45 episodios de planificación MP sin esperas (`posco_r2s_v7_d0n_m45_square_joint27`), todos sobre los mismos 45 layouts reales; el listado de episodios está en `meta/subset.json` del dataset. El entorno simulado incluye una saggar de 400 g y la pantalla derecha como pared de colisión.

## Capacidades

- Control de manipulación robótica de una tarea concreta: colocar una saggar cuadrada de 400 g sobre una bandeja con el brazo y la mano derechos.
- Generación de acciones en chunks de 30 pasos como objetivos articulares absolutos de 27 dimensiones.
- Fusión de percepción visual con dos cámaras (cabeza y muñeca derecha) y estado propioceptivo articular.
- Ejecución condicionada por observación en tiempo real en el bucle de control de un robot POSCO v7 modelado en MuJoCo.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Investigación en aprendizaje por imitación: usar el checkpoint como punto de partida para comparar políticas ACT entrenadas con mezclas de datos de teleoperación y de planificación, dado que el dataset documenta explícitamente la composición 45 + 45.
- Reproducción de experimentos: validar resultados de entrenamiento con ACT bajo una configuración fija (AdamW 5e-5, batch 32, semilla 43, 80.000 pasos) y comparar checkpoints intermedios guardados cada 10.000 pasos.
- Simulación de manipulación con MuJoCo: evaluar el comportamiento de la política en el modelo real2sim v7 con la saggar de 400 g y la colisión de la pantalla derecha antes de trasladar estrategias a hardware real.
- Evaluación de políticas en entornos controlados: servir como referencia de línea base para estudiar el efecto de eliminar esperas en las trayectorias de planificación (variante D0N) frente a teleoperación.
- Análisis de sensibilidad a las cámaras: comprobar el impacto de retirar o perturbar las cámaras de cabeza o de muñeca, ya que el modelo depende exclusivamente de esas dos entradas visuales.
- Docencia y formación en robótica: como ejemplo completo y reproducible de un pipeline LeRobot 0.4.4 que almacena pesos y estadísticas de normalización en `model.pt` para una tarea de una sola etapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 0,6 GB, lo que da una cota superior del peso de los checkpoints, pero no de la memoria pico en ejecución).
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200.
- Cabe en GPU de consumo: no confirmado; por el tamaño de los pesos (repositorio de 0,6 GB) es probable que la inferencia quepa en GPUs de 8-16 GB, pero es una estimación no verificada con datos publicados.
- Opciones de despliegue: LeRobot 0.4.4 como entorno de entrenamiento e inferencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política robótica).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Dominio | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s43-80k` | Control robótico (ACT, LeRobot 0.4.4) | 2 cámaras 192 x 336 + `joint27` | Chunks de 30 x `joint27` | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints ACT de LeRobot | Control robótico (ACT) | Depende del dataset | Chunks de acción | Depende del autor | no disponible (sin datos concretos) |

No hay información suficiente para una comparativa cuantitativa con modelos de la misma categoría (parámetros, contexto, rendimiento y licencia) en la documentación disponible.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones del robot distinta al entorno `posco_r2s_v7` con saggar cuadrada de 400 g y pantalla derecha como pared.
- Entrenada principalmente en simulación (MuJoCo real2sim); el rendimiento en hardware real no está documentado y existe brecha sim-a-real.
- Sin licencia declarada: no se puede determinar si el uso comercial está permitido, por lo que debe tratarse como uso experimental no comercial hasta que el autor la especifique.
- Sin métricas de éxito, benchmarks ni información de parámetros totales publicadas; no es posible estimar fiabilidad en producción.
- 0 descargas y 0 likes: no hay evidencia de uso ni de validación externa.
- Depende estrictamente de las dos cámaras y del orden de las 27 articulaciones (`joint27`); cualquier cambio en el orden, la resolución (192 x 336) o la calibración puede degradar la política.
- Repositorio volatil: creado y actualizado el mismo día (2026-12-24), sin garantía de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0n45-m45-square-joint27-s43-80k
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
