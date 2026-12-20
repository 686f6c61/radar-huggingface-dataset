# learner1119/act-posco-r2s-v7-d0ng-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0ng-m45-square-joint27-s43-80k` es un checkpoint de política robótica de una sola tarea entrenado con ACT (Action Chunking with Transformers) dentro del ecosistema LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a la tarea "square saggar": colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha, en un entorno simulado de MuJoCo con modelo real2sim.

El modelo forma parte de una escalera de datos denominada "POSCO v7 data ladder" y se entrenó sobre el conjunto `posco_r2s_v7_d0ng_m45_square_joint27`, que combina la condición D0NG (D0N más el grupo GRP de DG, con sigma de 0,15 rad, escala de longitud de 1 s y banda cercana de 2,5 a 0,5 s antes del cierre) con 45 layouts reales. La observación incluye dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha), y la acción es un vector de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha) en objetivos articulares absolutos.

Su relevancia es acotada: no es un modelo de lenguaje, sino un artefacto de investigación con 0 descargas y 0 likes, útil como referencia reproducible de entrenamiento de políticas ACT para manipulación bimanual de precisión con el brazo derecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantización publicada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de la observación actual, con normalización media/desviación estándar de las acciones. El estado y la acción usan el espacio `joint27`: 7 articulaciones del brazo derecho más 20 de la mano derecha, expresadas como objetivos articulares absolutos. Las observaciones son dos imágenes de 192 x 336 píxeles (cabeza y muñeca derecha), renderizadas en MuJoCo con un modelo real2sim donde la pantalla derecha actúa como pared de colisión y el saggar tiene 400 g de masa.

El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32, semilla 43 y 80.000 pasos, guardando un checkpoint cada 10.000 pasos. Se ejecutó en una única NVIDIA B200. El conjunto de datos `posco_r2s_v7_d0ng_m45_square_joint27` integra la condición D0NG (D0N más el grupo GRP de DG, con sigma de 0,15 rad, escala de longitud de 1 s y banda cercana de 2,5 a 0,5 s antes del cierre, con anclas desplazadas a la línea temporal de D0N) y 45 layouts reales, seleccionados por ser los únicos que conservaron las siete variantes de la escalera. No se indica si hubo aumento de datos adicional, RLHF o ajuste por preferencias; en imitación supervisada no aplica.

## Capacidades

- Política de imitación de una sola tarea: colocar un saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Predicción de chunks de acción de 30 pasos en objetivos articulares absolutos (27 dimensiones).
- Entrada multimodal visual: cámara de cabeza y cámara de muñeca derecha, ambas a 192 x 336.
- Control de mano derecha de 20 articulaciones, lo que permite agarres de precisión.
- Operación en simulación MuJoCo con modelo real2sim (pared de colisión en pantalla derecha, saggar de 400 g).
- No dispone de generación de texto, razonamiento simbólico, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Evaluación de políticas ACT en simulación: ejecutar el checkpoint en MuJoCo con el modelo real2sim para medir tasa de éxito en la colocación del saggar y comparar con otros checkpoints de la escalera de datos.
- Estudio de escalado de datos de imitación: los 45 layouts reales y las condiciones D0NG/GRP permiten analizar cómo la composición del dataset afecta a la generalización a nuevas posiciones del saggar.
- Transferencia sim-a-real: el modelo real2sim con masa de saggar de 400 g y pared de colisión sirve como banco de pruebas antes de desplegar la política en un brazo físico con mano de 20 articulaciones.
- Análisis de chunking de acciones: comparar los checkpoints cada 10.000 pasos (hasta 80.000) para estudiar el efecto del horizonte de chunk de 30 pasos en la estabilidad del agarre.
- Investigación en manipulación con una sola mano: el espacio `joint27` acota el problema al brazo y mano derechos, útil para aislar variables en experimentos de control articular.
- Reproducibilidad de pipelines LeRobot: el script `posco_act_task_train.py` y la configuración documentada (AdamW 5e-5, batch 32, semilla 43) permiten replicar el entrenamiento en hardware comparable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,4 GB, lo que sugiere un checkpoint pequeño, pero no se desglosa por componente.
- GPU de entrenamiento documentada: una NVIDIA B200 para 80.000 pasos.
- GPU recomendadas para inferencia: no disponible; por el tamaño del artefacto es probable que quepa en GPU de consumo, pero no se confirma en la información proporcionada.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con pesos y estadísticas) sobre MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / horizonte | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0ng-m45-square-joint27-s43-80k | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | Hugging Face, 0 descargas |
| ACT original (Zhao et al., 2023) | ACT | no disponible | chunk de acciones configurable | no disponible en esta ficha | paper y código públicos |
| Otros checkpoints de la escalera POSCO v7 | ACT (LeRobot 0.4.4) | no disponible | chunk de 30 acciones | no disponible | no disponible en la información proporcionada |

No se dispone de datos de rendimiento de alternativas en la información proporcionada, por lo que la comparativa se limita a arquitectura, horizonte de acción y disponibilidad.

## Limitaciones y advertencias

- Política de una sola tarea y un solo brazo: no generaliza a otras tareas ni a manipulación bimanual.
- Entrenada íntegramente en simulación MuJoCo con render real2sim; el salto a hardware real no está validado en la información disponible.
- Sesgos de datos: depende de los 45 layouts reales conservados y de la condición D0NG con parámetros concretos (sigma 0,15 rad, escala 1 s, banda 2,5-0,5 s); fuera de esa distribución de posiciones y tiempos el comportamiento es incierto.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución en el espacio articular.
- Sin métricas publicadas de tasa de éxito, latencia ni robustez; el artefacto tiene 0 descargas y 0 likes, sin validación comunitaria.
- El repositorio no declara pipeline, idiomas ni licencia en los metadatos de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0ng-m45-square-joint27-s43-80k
- LeRobot (framework de entrenamiento citado): no disponible en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible en la información proporcionada
- Paper de ACT (Action Chunking with Transformers): no disponible en la información proporcionada
