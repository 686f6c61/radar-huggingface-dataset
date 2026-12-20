# learner1119/act-posco-r2s-v7-f10-m45-square-joint27-80k

## Resumen

`act-posco-r2s-v7-f10-m45-square-joint27-80k` es un modelo de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking Transformer) implementada en LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a un experimento de la "data ladder" POSCO v7: una tarea concreta de manipulación en la que un brazo robótico con mano articulada debe colocar un saggar cuadrado (400 g) en la bandeja derecha.

El modelo consume observaciones de dos cámaras (cabeza y muñeca derecha, renders de MuJoCo) y produce objetivos de articulación absolutos de 27 dimensiones (7 del brazo derecho + 20 de la mano derecha), con chunking de 30 pasos. El checkpoint publicado corresponde al paso 80.000 de un entrenamiento de 80.000 pasos ejecutado en una NVIDIA B200, con semilla 42 y checkpoints cada 10.000 pasos.

Su relevancia es la de un artefacto de investigación reproducible: documenta con detalle la composición del dataset sintético (excursiones de hasta 0,075 rad con etiqueta que retorna a la trayectoria base, 45 layouts reales, modelo real2sim en MuJoCo) y sirve como referencia para evaluar políticas de imitación en entornos simulados con contacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (modelo de política robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un chunk de 30 acciones futuras a partir de observaciones visuales y del estado de las articulaciones, con normalización media/desviación estándar de las acciones. La entrada visual son dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha) a resolución 192 x 336, y el vector de estado/acción es `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha), expresado como objetivos absolutos de articulación.

El dataset `posco_r2s_v7_f10_m45_square_joint27` combina 45 layouts reales (los 45 que conservaron las siete variantes de la ladder) con 6 excursiones sintéticas de hasta 0,075 rad etiquetadas con retorno a la trayectoria del set 9 (estilo DART), excluyendo perturbaciones dentro de los 0,5 s previos al cierre o apertura de la mano. El entorno real2sim de MuJoCo incluye la pantalla derecha como muro de colisión y un saggar de 400 g. El entrenamiento usa AdamW con tasa 5e-5, batch 32, 80.000 pasos en una NVIDIA B200, semilla 42 y checkpoints cada 10.000 pasos.

## Capacidades

- Predicción de chunks de 30 acciones de articulación absolutas para el brazo y la mano derechos (`joint27`).
- Política de una sola tarea: colocar el saggar cuadrado en la bandeja derecha.
- Percepción visual dual (cámara de cabeza y cámara de muñeca derecha) a 192 x 336.
- Manejo de perturbaciones de estado durante la ejecución, gracias a las excursiones sintéticas del dataset.
- Interacción con contacto físico simulado (muro de colisión y objeto de 400 g).
- No soporta tool calling, agentes, razonamiento multilingüe, visión general ni audio: es exclusivamente una política de control motor.

## Casos de uso

- Evaluación de imitación en simulación: ejecutar la política en el entorno MuJoCo real2sim con el saggar de 400 g para medir tasa de éxito y robustez frente a las perturbaciones de 0,075 rad introducidas en el dataset.
- Estudio de robustez a perturbaciones: comparar el checkpoint de 80.000 pasos con los de 10.000 a 70.000 para analizar cómo evoluciona la recuperación tras desplazamientos de articulación.
- Línea base para experimentos DART: usar este modelo como referencia en la ladder POSCO v7 al evaluar estrategias de aumento de datos con etiquetas que retornan a la trayectoria nominal.
- Análisis de chunking: estudiar el efecto del chunk de 30 pasos sobre la suavidad de la trayectoria y la latencia de control en un bucle cerrado de 27 articulaciones.
- Transferencia sim-to-real: emplear el modelo como punto de partida para ajuste fino sobre datos reales del mismo montaje (brazo derecho con mano de 20 articulaciones y bandeja derecha).
- Reproducibilidad de pipelines LeRobot: servir como ejemplo funcional de entrenamiento ACT en LeRobot 0.4.4 con normalización media/desviación y checkpoints periódicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,4 GB, lo que da una cota superior del orden de 2 GB en fp32 para los pesos, más el coste de las dos cámaras a 192 x 336.
- GPU recomendadas: no disponible; el entrenamiento se realizó en una NVIDIA B200, pero no se documenta el requisito mínimo de inferencia.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: carga directa de `model.pt` en PyTorch; el autor referencia LeRobot 0.4.4 y el script `posco_act_task_train.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / chunk | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-f10-m45-square-joint27-80k | ACT (LeRobot 0.4.4) | no disponible | chunk 30, joint27 | no disponible | Hugging Face, 0 descargas |
| Otros checkpoints de la ladder POSCO v7 | ACT | no disponible | no disponible | no disponible | no disponible en la información proporcionada |
| Políticas ACT genéricas de LeRobot | ACT | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento para alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo montaje: no generaliza a otros objetos, bandejas ni configuraciones de brazo.
- Entrenado íntegramente en simulación (renders de MuJoCo); el rendimiento en el robot real no está verificado en la información disponible.
- Licencia no especificada: no se puede asumir uso comercial sin confirmación del autor.
- Sin métricas publicadas de éxito, error de posición ni curvas de entrenamiento; no hay evidencia cuantitativa de calidad.
- Depende de la versión LeRobot 0.4.4 y del script de entrenamiento referenciado; cambios de versión pueden romper la carga de pesos y estadísticas.
- El checkpoint publicado corresponde al paso 80.000 sin comparación frente a checkpoints intermedios, por lo que no se conoce si es el óptimo.
- Riesgo de sobreajuste a los 45 layouts reales y a las 6 excursiones sintéticas del dataset.
- Repositorio con 0 descargas y 0 likes: no hay validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-f10-m45-square-joint27-80k
- LeRobot (framework referenciado, versión 0.4.4): no se proporciona enlace en la información disponible.
- Script de entrenamiento `posco_act_task_train.py`: no se proporciona enlace en la información disponible.
- Paper de ACT (Action Chunking Transformer): no se proporciona enlace en la información disponible.
