# learner1119/act-posco-round-dart-mujoco-v4-80k

## Resumen

`act-posco-round-dart-mujoco-v4-80k` es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), implementado mediante `ACTPolicy` de LeRobot 0.4.4 con tamaños por defecto y backbone ResNet-18 para la codificación visual. Lo publica el usuario `learner1119` y está entrenado para una tarea concreta de manipulación bimanual sobre bandejas: la mano derecha coloca un saggar cuadrado en la bandeja derecha y la mano izquierda coloca un saggar redondo (cuenco pequeño) en la bandeja izquierda. No es un modelo de lenguaje ni un modelo generativo de propósito general, sino un artefacto de aprendizaje por imitación para control robótico.

El modelo se entrena sobre el dataset `learner1119/posco_square_round_tray_mp_dart_mujoco` (revisión v2.1, 150 episodios, 75 por tarea, objetos distribuidos en una rejilla de 5 x 5, a 10 fps), con datos aumentados mediante DART A (2-3 empujones fuera de la trayectoria por episodio). La entrada combina tres cámaras (cabeza y dos muñecas) redimensionadas a 192 x 336 y un vector de 57 articulaciones como estado; la tarea se codifica como +1 o -1 en la dimensión 55 del estado normalizado, no mediante lenguaje.

Es relevante como ejemplo de pipeline completo de entrenamiento de políticas ACT con LeRobot para tareas de manipulación bimanual con datos aumentados, y como referencia reproducible (semilla 42, 80 000 pasos, checkpoints cada 10 000 pasos). Su utilidad está acotada al entorno MuJoCo y a la tarea POSCO descrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), `ACTPolicy` de LeRobot 0.4.4, backbone ResNet-18 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no acepta lenguaje; la tarea se codifica con +1/-1) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (dict de `torch.save` con `model` state_dict, `stats`, `chunk`, `policy`, `tag_dim`) |

## Arquitectura y entrenamiento

La política es un ACT con tamaños por defecto y codificador visual ResNet-18, que procesa tres cámaras (`cam_head`, `cam_wrist_left`, `cam_wrist_right`) redimensionadas a 192 x 336, junto con un estado de 57 articulaciones. La tarea se indica mediante un valor +1 (saggar cuadrado, mano derecha) o -1 (saggar redondo, mano izquierda) insertado en la posición 55 del estado normalizado, dimensión que no varía en los datos. La salida son las 57 articulaciones como objetivos absolutos a 10 Hz, con un chunk de 30 pasos.

El entrenamiento usa AdamW con tasa de aprendizaje 5e-5, semilla 42, 80 000 pasos y batch de 32, con checkpoint cada 10 000 pasos. Se ejecutó en una NVIDIA B200 con el script `posco_act_train.py`. Los datos provienen de 150 episodios (75 por tarea) con objetos repartidos en una rejilla de 5 x 5, aumentados con DART A (2-3 empujones fuera de la trayectoria por episodio). Se reservan 4 episodios de saggar cuadrado y 4 de saggar redondo para validación, y `val_mse.json` recoge el error de acción en unidades normalizadas.

## Capacidades

- Control robótico bimanual: genera objetivos absolutos de 57 articulaciones a 10 Hz para colocar saggars en bandejas.
- Percepción visual multimodal: consume tres vistas (cabeza y dos muñecas) a 192 x 336.
- Condicionamiento de tarea binario: distingue entre saggar cuadrado (mano derecha) y redondo (mano izquierda) mediante un valor +1/-1 en el estado.
- Ejecución de chunks de acción de 30 pasos, lo que reduce la frecuencia de replanificación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No soporta lenguaje natural ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para reproducir el pipeline ACT de LeRobot con datos DART y comparar curvas de error de validación.
- Clasificación y colocación de piezas en entornos simulados: el modelo distingue entre dos tipos de objeto y los deposita en la bandeja correspondiente, útil para prototipos de líneas de montaje en MuJoCo.
- Manipulación bimanual coordinada: al usar dos muñecas y una cámara de cabeza, es adecuado para estudiar la coordinación de dos brazos en tareas de pick-and-place.
- Evaluación de robustez frente a perturbaciones: al haberse entrenado con empujones DART, permite analizar la recuperación ante desviaciones de trayectoria.
- Base para fine-tuning en tareas POSCO relacionadas: el checkpoint puede reutilizarse como inicialización para variantes de la misma familia de tareas.
- Docencia y divulgación: ejemplo didáctico de entrenamiento de una política ACT con LeRobot, incluyendo normalización de estados y evaluación por episodios reservados.
- Validación de infraestructura de entrenamiento: útil para comprobar scripts de entrenamiento y evaluación en hardware de altas prestaciones (B200) antes de escalar a tareas mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona `val_mse.json`, que contiene el error de acción en unidades normalizadas sobre 4 episodios de saggar cuadrado y 4 de saggar redondo reservados, pero no se proporcionan los valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,4 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se especifica el consumo real.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200. Para inferencia no se indica hardware concreto.
- Cabe en GPU de consumo: probablemente sí por tamaño del repo, pero no confirmado por el autor.
- Opciones de despliegue: no se documentan. El código de construcción de la política es `posco_act_common.make_act_policy` / `make_dp_policy`, lo que implica un entorno Python con LeRobot 0.4.4 y PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos comparables en la información recibida, y no se dispone de métricas de rendimiento de este checkpoint para establecer una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no procesa texto ni instrucciones en lenguaje natural; la tarea se selecciona con un valor +1/-1 en el estado.
- Altamente específico: entrenado solo para la tarea POSCO de bandejas con saggar cuadrado y redondo; no generaliza a otros objetos o entornos sin reentrenamiento.
- Dependencia del entorno: diseñado para MuJoCo y para el dataset `posco_square_round_tray_mp_dart_mujoco` (v2.1); cambios en la escena, cámaras o morfología del robot invalidan el modelo.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial es incierto y requiere contactar con el autor.
- Riesgo de sobreajuste a la distribución de entrenamiento: la validación se limita a 8 episodios reservados, una muestra pequeña.
- Sin datos de sesgo, alucinación o idioma aplicables, al no ser un modelo generativo de texto.
- Reproducibilidad dependiente de versiones: requiere LeRobot 0.4.4 y el script `posco_act_train.py`; cambios de versión pueden alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-round-dart-mujoco-v4-80k
- Dataset: https://huggingface.co/datasets/learner1119/posco_square_round_tray_mp_dart_mujoco
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- ACT (paper Action Chunking with Transformers): https://arxiv.org/abs/2304.13705
- DART (paper): https://arxiv.org/abs/2106.09679
