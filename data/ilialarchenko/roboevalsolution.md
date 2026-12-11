# IliaLarchenko/RoboEvalSolution

## Resumen

RoboEvalSolution es la política ganadora del primer puesto en el RoboEval Challenge de CoRL 2026, una competición de manipulación bimanual en simulación con dos brazos Franka. Lo desarrolla Ilia Larchenko, investigador independiente, y se publica bajo licencia Apache-2.0. El modelo parte de π0.5, la vision-language-action de Physical Intelligence, y lo modifica para resolver ocho tareas concretas de manipulación robótica.

La innovación principal no está en la arquitectura base, sino en el bucle de entrenamiento: un esquema de aprendizaje por refuerzo off-policy que utiliza como recompensa la puntuación exacta del challenge (el RoboEval Diagnostic Score, RDS), combinado con un ajuste de los parámetros de inferencia durante el propio entrenamiento mediante muestreo de Thompson. El resultado es una política que alcanza un RDS de 0,988 y un 99,3% de éxito en la evaluación final de los organizadores con 1.000 episodios por tarea.

Es relevante porque demuestra que el RL off-policy con recompensa directa del benchmark, aplicado sobre un VLA preentrenado, puede llevar el rendimiento en simulación hasta niveles casi perfectos. Ahora bien, el modelo está especializado exclusivamente en estas ocho tareas y este robot, y nunca se ha probado en un robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5: VLM PaliGemma + experto de acciones con flow matching, con value query, Q head y advantage conditioning |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de openpi) |
| Idiomas soportados | no disponible (no hay prompt de texto; la entrada es task id) |
| Licencia | Apache-2.0 |
| Formato de pesos | checkpoint openpi (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo es un π0.5 modificado: un VLM PaliGemma que actúa como columna vertebral de percepción y un experto de acciones basado en flow matching que genera los chunks de acciones. Sobre esa base se añaden una value query, una Q head y un mecanismo de advantage conditioning, de modo que el propio modelo ejerce también de función de valor. Las acciones son chunks de 30 pasos (1,5 s a 20 Hz) de 14 dimensiones de efector final para ambos brazos: por brazo, posición 3D, vector de rotación 3D y comando de pinza, relativos a la pose comandada al inicio del chunk.

El entrenamiento es un bucle de RL off-policy con ventajas calculadas a partir de la puntuación exacta del challenge (AWR, con advantage conditioning inspirada en RECAP). Cada rollout sirvió además como ensayo de muestreo de Thompson sobre unos 20 parámetros de inferencia, de forma que el ajuste de inferencia se aprende junto con la política. Los datos combinan las demostraciones oficiales de RoboEval, demostraciones propias generadas por script con recompensa completa desde estado privilegiado, más de 240.000 rollouts de la propia política y episodios de recuperación que continúan desde sus fallos. El único preentrenamiento externo es el modelo base π0.5 público. El coste total fue de unas 600 horas de GPU. Los pesos publicados son la media de dos checkpoints de la misma ejecución: 0,65 × paso 48250 + 0,35 × paso 58000.

## Capacidades

- Manipulación bimanual en simulación sobre ocho tareas concretas: LiftPot, LiftTray, StackTwoBlocks, StackSingleBookShelf, CubeHandover, PackBox, PickSingleBookFromTable y RotateValve, todas en la variación PositionAndOrientation.
- Percepción multimodal a partir de cinco cámaras RGB a 256×256 (cabeza, frontal, externa, muñeca izquierda y muñeca derecha).
- Uso de propiocepción: posiciones y velocidades articulares y estados de las pinzas.
- Condicionamiento por task id, sin prompt de texto.
- Generación de acciones de efector final en chunks de 30 pasos a 20 Hz.
- Función de valor integrada (Q head) que permite best-of-N sobre candidatos de acción.
- Ajuste fino de inferencia por tarea: número de pasos de flow, temperatura de ruido, escala CFG, umbral de pinza y entradas ocultas.
- No soporta tool calling, agentes de texto, visión general, audio ni razonamiento multi-paso en lenguaje natural.

## Casos de uso

- Investigación en RL para robótica: sirve como referencia reproducible de un bucle off-policy con recompensa de benchmark sobre un VLA preentrenado, útil para estudiar advantage conditioning y AWR en manipulación.
- Reproducción de resultados del RoboEval Challenge: el repositorio permite lanzar el servidor de política y el rollout con los mismos ajustes por tarea para verificar las puntuaciones publicadas.
- Punto de partida para transferencia a nuevas tareas: al ser Apache-2.0, se puede reentrenar con demostraciones propias para otras tareas de dos brazos en simulación.
- Estudio de ajuste de inferencia: el código y los ajustes por tarea permiten analizar cuánto del rendimiento proviene del best-of-N con la Q head y del resto de parámetros.
- Evaluación comparativa de políticas VLA: sirve como baseline fuerte (RDS 0,988) contra el que medir otras aproximaciones en el mismo simulador.
- Formación y docencia: el vídeo de 10 minutos y el informe detallan la metodología, lo que lo hace útil para explicar RL off-policy aplicado a robótica.

## Benchmarks y rendimiento

Resultados con la puntuación oficial RoboEval Diagnostic Score (RDS):

| Evaluación | Episodios por tarea | RDS | Éxito |
|---|---:|---:|---:|
| Evaluación final de los organizadores (semillas no publicadas), 1er puesto | 1.000 | 0,988 | 99,3% |
| Semillas oficiales (1000–1049) | 50 | 0,987 | 99,25% |
| Semillas aleatorias reservadas por el autor | 500 | 0,990 | 99,60% |

| Tarea | Éxito oficial | RDS oficial | Éxito reservado | RDS reservado |
|---|---:|---:|---:|---:|
| LiftPot | 1,000 | 1,000 | 1,000 | 0,999 |
| LiftTray | 0,980 | 0,984 | 0,998 | 0,998 |
| StackTwoBlocks | 1,000 | 0,977 | 0,996 | 0,979 |
| StackSingleBookShelf | 1,000 | 1,000 | 0,998 | 0,998 |
| CubeHandover | 1,000 | 1,000 | 1,000 | 0,998 |
| PackBox | 1,000 | 0,969 | 1,000 | 0,974 |
| PickSingleBookFromTable | 0,960 | 0,967 | 0,988 | 0,988 |
| RotateValve | 1,000 | 1,000 | 0,988 | 0,989 |

Una ejecución de 50 episodios varía en torno a ±0,005 RDS, por lo que las filas oficial y reservada coinciden dentro del ruido.

## Requisitos de hardware

- GPU NVIDIA obligatoria; driver >= 580 para la compilación por defecto con CUDA 13 (con drivers más antiguos, `bash setup.sh --cuda12`).
- Sistema Linux; no se ejecuta a través de `transformers`.
- VRAM estimada: no disponible en la información proporcionada; el repo de pesos ocupa 4,5 GB.
- GPU recomendadas: no disponible; el autor no especifica modelos concretos.
- Entorno de simulación separado (`.venv-sim`) con MuJoCo y `MUJOCO_GL=egl`.
- Despliegue mediante el repositorio propio: `scripts/serve_policy.py` para el servidor de política y `scripts/rollout.py` para la evaluación, con 20 workers en el ejemplo.
- Latencia y throughput: no disponibles; el ajuste por tarea con best-of-N (6 candidatos en el ejemplo) es lento según el autor.

## Comparativa con modelos similares

| Modelo | Base | Tareas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RoboEvalSolution | π0.5 modificado | 8 tareas bimanuales en simulación | no disponible | Apache-2.0 | Pesos y código públicos |
| π0.5 (Physical Intelligence) | VLA propia | Manipulación generalista | no disponible | no disponible en la información | Modelo base público citado |
| Políticas del resto de participantes de RoboEval 2026 | no disponible | Mismas 8 tareas | no disponible | no disponible | Resultados en la web del challenge |

No se dispone de datos de rendimiento de las alternativas en la información proporcionada, por lo que no es posible una comparación numérica más allá de la clasificación del challenge, donde esta política quedó primera.

## Limitaciones y advertencias

- Entrenada y evaluada únicamente en simulación; nunca se ha ejecutado en un robot real.
- Ajustada a estas ocho tareas, este robot, estas cámaras y esta puntuación exacta; no se espera que funcione en otros entornos sin reentrenamiento.
- Parte de la puntuación proviene de un ajuste de inferencia por tarea que es lento y difícil de justificar en un despliegue real.
- No acepta prompts de texto; el condicionamiento es por task id y algunas tareas ocultan entradas en inferencia.
- Riesgo de sobreajuste al benchmark: el autor tomó todas las decisiones sobre semillas reservadas y nunca ajustó con las oficiales, pero la recompensa de entrenamiento es la propia métrica del challenge.
- No hay información sobre sesgos, alucinación o rendimiento multilingüe, dado que el modelo no procesa lenguaje natural.
- Licencia Apache-2.0 permite uso comercial, pero la aplicabilidad fuera de simulación está por demostrar.

## Enlaces

- Hugging Face: https://huggingface.co/IliaLarchenko/RoboEvalSolution
- Código: https://github.com/IliaLarchenko/RoboEvalSolution
- Informe: https://arxiv.org/abs/2611.11464
- Página del proyecto: https://ilialarchenko.com/projects/roboeval2026/
- Vídeo (charla de 10 minutos): https://youtu.be/LhbqENZuh1o
- Challenge RoboEval CoRL 2026: https://robo-eval.github.io/challenge.html#results
- RoboEval (Wang et al., 2025): https://arxiv.org/abs/2507.00435
- Web de RoboEval: https://robo-eval.github.io
- Dataset de demostraciones: https://huggingface.co/datasets/helen9975/roboeval_ee_delta_20hz_scaled
- Ajustes de inferencia: https://github.com/IliaLarchenko/RoboEvalSolution/blob/main/configs/settings.json
