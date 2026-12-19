# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d0-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking Transformer) sobre la librería LeRobot 0.4.4. La desarrolla el usuario `learner1119` y corresponde a la tarea de manipulación "square saggar": llevar un saggar cuadrado (400 g) con el brazo y la mano derechos hasta una bandeja situada a la derecha, dentro del conjunto de datos `posco_r2s_v7_d0_m45_square_joint27` de la escalera de datos POSCO v7.

El modelo consume observaciones multimodales (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y produce objetivos articulares absolutos de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha) en forma de chunks de 30 acciones. Se entrenó durante 80.000 pasos con semilla 43 en una única NVIDIA B200, generando un checkpoint cada 10.000 pasos. No es un modelo de lenguaje ni un modelo fundacional generalista: es un policy checkpoint específico de una tarea, por lo que su relevancia se limita a evaluación de control robótico y a la reproducibilidad del pipeline POSCO v7.

El repositorio ocupa 0,6 GB y no incluye pipeline, licencia ni idiomas declarados en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 30 acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin salida de texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer), un transformer de imitación que predice secuencias de acciones (chunks) en lugar de acciones individuales. En esta configuración el chunk es de 30 pasos, las imágenes de entrada son de 192 x 336 píxeles procedentes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) y la salida son objetivos articulares absolutos de 27 dimensiones: 7 articulaciones del brazo derecho más 20 de la mano derecha.

El entrenamiento usa normalización media/desviación estándar, optimizador AdamW con tasa de aprendizaje 5e-5, batch de 32 y 80.000 pasos totales con checkpoints cada 10.000 pasos, ejecutado en una NVIDIA B200 con semilla 43. Los datos provienen de la escalera POSCO v7, conjunto `posco_r2s_v7_d0_m45_square_joint27`: la variante D0 corresponde a planificación de movimiento simple (planificador v7, con pared en la comprobación de colisiones con margen de 5 cm) y 45 layouts reales que conservaron los siete conjuntos de la escalera. El modelo real2sim de MuJoCo incluye la pantalla derecha como pared de colisión y un saggar de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generación de trayectorias de control articular (27 dimensiones, objetivos absolutos) para el brazo y la mano derechos.
- Política de una sola tarea: manipulación de un saggar cuadrado de 400 g hacia una bandeja a la derecha.
- Entrada multimodal con dos cámaras (cabeza y muñeca derecha) a resolución 192 x 336.
- Predicción por chunks de 30 acciones, lo que reduce el error de acumulación típico de políticas paso a paso.
- Planificación de movimiento integrada en el dataset de entrenamiento (planificador v7 con comprobación de colisiones y margen de 5 cm).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un policy de robótica, no un modelo de lenguaje.

## Casos de uso

- Evaluación de imitación robótica en simulación: cargar el checkpoint en LeRobot 0.4.4 y ejecutar rollouts en MuJoCo con el modelo real2sim para medir tasa de éxito en la tarea "square saggar".
- Reproducción del pipeline POSCO v7: usar el checkpoint como referencia para validar que el script `posco_act_task_train.py` y la configuración de datos `posco_r2s_v7_d0_m45_square_joint27` producen resultados consistentes con semilla 43.
- Estudio de la escalera de datos POSCO: comparar la variante D0 (planificación simple) frente a otras variantes de la escalera para analizar el efecto de la dificultad de planificación en el aprendizaje de la política.
- Análisis de chunks de acción: inspeccionar cómo varía el rendimiento entre checkpoints (cada 10.000 pasos) para estudiar la dinámica de entrenamiento de ACT con 80.000 pasos.
- Transferencia real2sim: servir como punto de partida para evaluar la brecha sim-a-real en tareas de manipulación con saggar de 400 g y pared de colisión en la pantalla derecha.
- Benchmark interno de infraestructura: medir throughput de inferencia de ACT en LeRobot sobre distintas GPU (B200, A100, RTX 4090) usando este checkpoint como carga de referencia de 0,6 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 0,6 GB, por lo que el checkpoint cabe holgadamente en cualquier GPU consumer con 8 GB o más, aunque la VRAM real depende del tamaño del transformer ACT (no declarado).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifican GPU concretas.
- Cabe en GPU consumer: sí, por tamaño de checkpoint (0,6 GB), aunque no hay confirmación explícita del autor.
- Opciones de despliegue: LeRobot 0.4.4 (formato `model.pt` con pesos y estadísticas de normalización). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de policy.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d0-m45-square-joint27-s43-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30 acciones | no disponible | Hugging Face (`learner1119`) |
| Otros checkpoints ACT de LeRobot | ACT | no disponible | variable | según checkpoint | Hugging Face (varios autores) |
| Políticas de difusión (Diffusion Policy) | Diffusion Policy | no disponible | variable | según implementación | Repositorios de investigación |

No se dispone de datos comparativos de rendimiento entre este checkpoint y alternativas de la misma tarea, ya que la model card no publica métricas.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas, objetos ni configuraciones de robot distintas de la entrenada.
- Entrenada sobre datos real2sim de MuJoCo: el rendimiento en el robot real no está validado en la información disponible.
- Dependencia fuerte de la configuración de datos `posco_r2s_v7_d0_m45_square_joint27` (planificador v7, margen de colisión de 5 cm, saggar de 400 g, pantalla derecha como pared): cambios en el entorno pueden degradar el comportamiento.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- No incluye pipeline ni idiomas declarados en los metadatos de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s43-80k
- LeRobot 0.4.4 (framework citado en la model card): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: citado en la model card, sin enlace disponible.
