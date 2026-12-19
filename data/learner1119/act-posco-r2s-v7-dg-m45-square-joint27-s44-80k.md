# learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-dg-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a la tarea "square saggar": trasladar una bandeja de 400 g con el brazo y la mano derechos hasta la bandeja derecha, dentro de un entorno simulado en MuJoCo con modelo real2sim.

El modelo consume observaciones multimodales (cámara de cabeza y cámara de muñeca derecha, renderizadas en MuJoCo) y emite objetivos absolutos de articulación para 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). No es un modelo de lenguaje: es un policy checkpoint de robótica de manipulación, de aproximadamente 1,2 GB en el repositorio, entrenado durante 80.000 pasos con semilla 44 en una NVIDIA B200.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible de la "data ladder" POSCO v7, útil para quien quiera inspeccionar el pipeline de entrenamiento ACT en LeRobot o reproducir la política en el simulador, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de política robótica) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch, con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

ACT es un transformer de tipo encoder-decoder con *action chunking*: el encoder procesa las observaciones visuales (dos cámaras, imágenes de 192 x 336 píxeles) y el estado de las articulaciones, y el decoder predice un bloque de 30 acciones futuras de forma conjunta. Las acciones son objetivos absolutos de articulación para `joint27` (brazo derecho 7 + mano derecha 20). La normalización de entradas y salidas es media/desviación típica.

El entrenamiento usa AdamW con learning rate 5e-5, batch de 32, semilla 44 y 80.000 pasos, con un checkpoint cada 10.000 pasos. El conjunto de datos `posco_r2s_v7_dg_m45_square_joint27` combina una trayectoria base D0 con una perturbación gaussiana alrededor de ella (sigma 0,15 rad, longitud de escala 1 s, anclada en el cierre y la apertura), una banda cercana de 2,5 a 0,5 s antes del cierre y 45 layouts reales (los 45 que conservaron las siete series de la ladder). El modelo real2sim de MuJoCo incluye la pantalla derecha como muro de colisión y una bandeja de 400 g. No se documenta uso de RLHF, DPO ni datos adicionales.

## Capacidades

- Generación de trayectorias de acción de 30 pasos (action chunking) para manipulación con brazo y mano derechos.
- Control de 27 grados de libertad en espacio de objetivos absolutos de articulación.
- Fusión de dos vistas de cámara (cabeza y muñeca derecha) con el estado de las articulaciones.
- Ejecución de una única tarea: llevar la bandeja cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Robustez limitada a perturbaciones: entrenado con una perturbación gaussiana de sigma 0,15 rad y una banda de aproximación al cierre.
- No dispone de tool calling, ni de razonamiento multi-paso, ni de capacidades multilingües, ni de modo de pensamiento o visión general fuera del dominio de la tarea.

## Casos de uso

- Reproducción de la política en MuJoCo: cargar `checkpoint-<step>/model.pt` en LeRobot 0.4.4 y ejecutar el bucle de evaluación sobre el modelo real2sim con la pantalla como muro de colisión, para verificar la tasa de éxito de la tarea.
- Estudio de la "data ladder" POSCO v7: comparar checkpoints cada 10.000 pasos para analizar cómo evoluciona la política con la cantidad de pasos de entrenamiento.
- Análisis de aumento de datos: evaluar el efecto de la perturbación gaussiana (sigma 0,15 rad, escala 1 s) y de la banda 2,5-0,5 s antes del cierre sobre la precisión del agarre y la colocación.
- Transferencia real2sim: usar el modelo como punto de partida para ajuste fino sobre datos reales del mismo robot y la misma tarea, dado que las observaciones son renders de MuJoCo.
- Benchmarking de arquitecturas de chunking: comparar ACT con chunk 30 frente a otras políticas (por ejemplo, políticas con chunk mayor o menor) sobre el mismo conjunto `posco_r2s_v7_dg_m45_square_joint27`.
- Docencia y formación en robótica de manipulación: ejemplo completo y reproducible de un pipeline LeRobot de principio a fin (dataset, entrenamiento, checkpoint, evaluación) con una tarea acotada de 27 DoF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1,2 GB y el checkpoint incluye pesos y estadísticas, pero no se detalla el número de parámetros ni el consumo en inferencia.
- GPU de entrenamiento documentada: una NVIDIA B200 durante 80.000 pasos.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del artefacto (1,2 GB) es plausible que quepa en GPUs de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: LeRobot 0.4.4 con el script `posco_act_task_train.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-dg-m45-square-joint27-s44-80k | no disponible | chunk 30 | no disponible | no disponible | Hugging Face, 1 like, 0 descargas |
| Otras políticas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Políticas de manipulación comparables (Diffusion Policy, etc.) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo brazo/mano (derecho): no generaliza a otras tareas, objetos ni configuraciones de robot.
- Entrenado sobre renders de MuJoCo (real2sim): existe brecha de dominio respecto a imágenes reales; no se documenta validación en hardware físico.
- Robustez acotada: la variabilidad de entrenamiento se limita a una perturbación gaussiana de sigma 0,15 rad y 45 layouts reales; fuera de ese rango el comportamiento no está caracterizado.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución sin señal de confianza.
- No se documentan sesgos, idiomas ni métricas de seguridad; el número de descargas es 0 y el de likes 1, lo que indica ausencia de validación comunitaria.
- El formato de pesos es `model.pt` (PyTorch) con estadísticas embebidas; no hay versiones GGUF ni safetensors publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-dg-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información disponible.
