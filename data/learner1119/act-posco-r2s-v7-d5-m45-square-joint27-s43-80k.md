# learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s43-80k

## Resumen

El modelo `act-posco-r2s-v7-d5-m45-square-joint27-s43-80k` es una política robótica de tarea única entrenada con la arquitectura ACT (Action Chunking with Transformers) de LeRobot 0.4.4 por el autor de Hugging Face `learner1119`. Resuelve una tarea concreta de manipulación: colocar una saggart cuadrada (pieza tipo bandeja industrial) desde una posición inicial hasta la bandeja derecha usando el brazo y la mano derechos.

El repositorio contiene los pesos de un checkpoint de 80.000 pasos de entrenamiento (repo de 1,7 GB, creado y actualizado el 19 de diciembre de 2026) generado sobre un conjunto de datos sintético denominado `posco_r2s_v7_d5_m45_square_joint27`, con 45 disposiciones reales y un modelo `real2sim` de MuJoCo. La acción y el estado son vectores `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha), con objetivos absolutos de articulación y chunk de 30 pasos.

Su relevancia es acotada pero clara para quien trabaja en aprendizaje por imitación: documenta una receta reproducible de escalado de datos con excursiones DART-style (desviaciones de hasta 0,075 rad) y etiquetas de retorno a la trayectoria de demostración, junto con los hiperparámetros exactos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch) dentro de `checkpoint-<step>/`, con pesos y estadísticas de normalización |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT de LeRobot, un transformer de imitación por *chunking* que predice bloques de 30 acciones futuras a partir de observaciones visuales y del estado. Las entradas visuales son dos cámaras: cámara de cabeza y cámara de muñeca derecha, ambas renderizadas en MuJoCo, con resolución de 192 x 336 píxeles. La normalización es media/desviación estándar. El entrenamiento usó AdamW con tasa de aprendizaje 5e-5, batch de 32 y semilla 43, durante 80.000 pasos, con checkpoints cada 10.000 pasos, sobre una NVIDIA B200.

Los datos provienen del `posco_r2s_v7_d5_m45_square_joint27`, un conjunto de la escalera v7 de POSCO con 45 disposiciones reales conservadas por las siete variantes de la escalera. El nivel D5 amplía D4 con excursiones de hasta 0,075 rad (ninguna a menos de 0,5 s de las fases de cierre y apertura) etiquetadas con retorno a la trayectoria de demostración, al estilo DART. El entorno simulado replica la realidad con MuJoCo, incluyendo la pantalla derecha como pared de colisión y una saggart de 400 g.

## Capacidades

- Control robótico de tarea única: mover la saggart cuadrada con el brazo y la mano derechos hasta la bandeja derecha.
- Predicción de acciones en bloques de 30 pasos (`chunk 30`) con objetivos absolutos de articulación `joint27`.
- Fusión de dos cámaras (cabeza y muñeca derecha) con estado articular como observación.
- Ejecución en bucle cerrado con realimentación visual a cada paso de control.
- No soporta tool calling, generación de texto, visión semántica ni razonamiento multi-turno.

## Casos de uso

- Investigación en imitación robótica: como referencia reproducible para comparar recetas de aumento de datos DART-style con excursiones de hasta 0,075 rad en una tarea de pick-and-place.
- Evaluación de transferencia sim-to-real: permite estudiar la brecha entre el modelo `real2sim` de MuJoCo y la planta real en un montaje con colisión de pantalla y masa de pieza de 400 g.
- Control de brazo y mano de 27 articulaciones: sirve como línea base para políticas bimanuales o de dedos múltiples (7+20) con objetivos absolutos de articulación.
- Generación de datos sintéticos de demostración: el checkpoint permite validar que las excursiones etiquetadas como retorno a la ruta no degradan la ejecución antes de reentrenar a mayor escala.
- Control industrial de precisión en tareas de bandeja: el modelo puede integrarse en un bucle de control que coloca piezas cuadradas de ~400 g en bandejas fijas con realimentación visual.
- Comparación de checkpoints intermedios: los checkpoints cada 10.000 pasos permiten trazar curvas de aprendizaje y seleccionar el compromiso entre pasos de entrenamiento y robustez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repo de 1,7 GB; el tamaño exacto de los pesos de un checkpoint no se indica, pero el conjunto de checkpoints (cada 10.000 pasos) explica el tamaño total del repositorio.
- Entrenamiento realizado en una NVIDIA B200; no se detalla el tiempo por paso.
- No se especifica VRAM de inferencia; con imágenes de 192 x 336 y ACT, el modelo es lo bastante pequeño para ejecutarse en GPU de consumo (por ejemplo, RTX 4090), aunque no hay datos oficiales.
- Despliegue: los pesos son `model.pt` en formato PyTorch y el flujo de entrenamiento es `posco_act_task_train.py` de LeRobot; no se documentan exportaciones a ONNX, GGUF ni compatibilidad con vLLM, llama.cpp o Ollama.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye otros modelos de la misma tarea o del mismo conjunto de datos para comparar.

## Limitaciones y advertencias

- Modelo de tarea única y específica: no generaliza fuera de la colocación de la saggart cuadrada en la bandeja derecha.
- Entrenado sobre renderizado MuJoCo con 45 disposiciones reales; el salto sim-to-real no está cuantificado.
- No dispone de licencia declarada, lo que impide determinar si el uso comercial o la redistribución están permitidos.
- Las estadísticas de normalización viajan dentro del checkpoint `model.pt`; usar los pesos sin esas estadísticas invalida la política.
- Las etiquetas de retorno DART se construyen con excursiones hasta 0,075 rad, por lo que el comportamiento fuera de ese régimen no está cubierto.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informe de resultados.
- No hay información de sesgos ni de robustez ante cambios de iluminación o de textura en el sensor de cámara.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d5-m45-square-joint27-s43-80k
