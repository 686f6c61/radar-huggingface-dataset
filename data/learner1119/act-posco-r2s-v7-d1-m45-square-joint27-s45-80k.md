# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s45-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-s45-80k` es una política robótica de una sola tarea entrenada con la arquitectura ACT (Action Chunking with Transformers) implementada en LeRobot 0.4.4, desarrollada por el usuario `learner1119`. El modelo resuelve una tarea concreta de manipulación: depositar un saggar cuadrado (400 g) con el brazo y la mano derechos sobre la bandeja derecha, dentro de un entorno simulado en MuJoCo con el modelo real2sim de un robot POSCO R2S v7.

El repositorio contiene únicamente los pesos y estadísticas de normalización del checkpoint final (80.000 pasos), con un tamaño total de 1,7 GB. No es un modelo de lenguaje: no tiene tokenizador, ni ventana de contexto, ni licencia declarada, ni idiomas. Su interés reside en ser un ejemplo reproducible de entrenamiento de políticas de imitación con cadena de datos ("data ladder") y real2sim para un robot industrial concreto, con observaciones multimodales (cámara de cabeza y cámara de muñeca derecha) y espacio de acción de 27 articulaciones.

La ficha se redacta con la información disponible en la model card y los metadatos de Hugging Face; cualquier dato ausente se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política robótica; chunk de 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (checkpoint en `model.pt` con pesos y estadísticas) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch, pesos + estadísticas de normalización) |
| Entradas | imágenes 192 x 336 (cámara de cabeza + muñeca derecha, render MuJoCo) + estado `joint27` |
| Salidas | `joint27` = brazo derecho 7 + mano derecha 20, objetivos absolutos de articulación |
| Entrenamiento | 80.000 pasos, semilla 45, AdamW 5e-5, batch 32, normalización mean/std |
| Hardware de entrenamiento | 1 x NVIDIA B200 |
| Checkpoints | cada 10.000 pasos |
| Tamaño del repo | 1,7 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de imitación basada en transformer que predice "chunks" de acciones futuras en lugar de un único paso, lo que reduce el error de composición y suaviza el control. En esta configuración el chunk es de 30 pasos y el modelo consume dos vistas de cámara (cabeza y muñeca derecha) a resolución 192 x 336 junto con el estado articular de 27 grados de libertad, produciendo objetivos absolutos de articulación para el brazo (7) y la mano (20) derechos.

El entrenamiento se realizó sobre el conjunto `posco_r2s_v7_d1_m45_square_joint27`, construido como una "data ladder" con 45 layouts reales (los 45 que conservaron los siete conjuntos de la escalera). La variante D1 re-temporiza la trayectoria D0 al progreso de la demo de teleoperación más cercana, eliminando las paradas cerca del agarre y cerrando la mano mientras se mueve. El entorno es un modelo real2sim en MuJoCo con la pantalla derecha como pared de colisión y un saggar de 400 g. Se entrenó durante 80.000 pasos con AdamW (learning rate 5e-5), batch 32 y semilla 45 en una única NVIDIA B200.

## Capacidades

- Política de imitación de una sola tarea: depositar el saggar cuadrado con el brazo y la mano derechos sobre la bandeja derecha.
- Control continuo de 27 articulaciones (brazo derecho 7 + mano derecha 20) mediante objetivos absolutos de articulación.
- Predicción de chunks de 30 pasos de acción, lo que permite control a frecuencia reducida con interpolación.
- Percepción multimodal basada en dos cámaras (cabeza y muñeca derecha) renderizadas en MuJoCo a 192 x 336.
- No soporta tool calling, function calling, razonamiento multi-paso, generación de texto, visión general ni capacidades multilingües.
- No dispone de modo "thinking" ni de etiquetas think.

## Casos de uso

- Validación de pipelines de imitación en robótica: sirve como referencia reproducible para comprobar que un entrenamiento ACT con LeRobot 0.4.4 converge en 80.000 pasos sobre una tarea de pick-and-place concreta.
- Investigación en real2sim: el checkpoint permite evaluar la brecha entre políticas entrenadas en MuJoCo (con la pantalla derecha como pared de colisión) y su transferencia al robot físico POSCO R2S v7.
- Estudio de data ladders: al haberse entrenado sobre 45 layouts seleccionados por intersección de siete conjuntos, es útil para analizar cómo afecta la re-temporización D1 (cierre de mano en movimiento) a la tasa de éxito.
- Benchmark interno de manipulación con saggar de 400 g: se puede usar como línea base frente a nuevas políticas entrenadas con más layouts o con técnicas de aumento de datos.
- Depuración de control articular: al predecir objetivos absolutos de 27 articulaciones con chunk 30, permite inspeccionar trayectorias y detectar saturaciones o saltos en el cierre de la mano.
- Reproducción de experimentos: con semilla 45, batch 32 y AdamW 5e-5 documentados, es posible replicar el entrenamiento en una B200 o en hardware equivalente para comparar curvas de pérdida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,7 GB, por lo que la inferencia cabe holgadamente en GPUs consumer con 8 GB o más si se carga en fp32/fp16.
- GPU recomendadas: NVIDIA B200 para entrenamiento (según la model card); para inferencia, cualquier GPU con soporte CUDA, incluidas RTX 3060/4060/4090.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 12 GB, RTX 4070 y superiores, dado el tamaño del checkpoint.
- Opciones de despliegue: LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt` con `posco_act_task_train.py`); no se documentan exportaciones a ONNX, TensorRT ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d1-m45-square-joint27-s45-80k | no disponible | chunk 30 | Pick-and-place de saggar cuadrado (POSCO R2S v7) | no disponible | Hugging Face, 0 descargas, 0 likes |
| ACT original (Zhao et al., 2023) | no disponible en la informacion | chunk variable | Manipulación bimanual (ALOHA) | código abierto (repositorio original) | Repositorio público |
| Políticas ACT de LeRobot | no disponible | configurable | Tareas diversas de imitación | Apache 2.0 en LeRobot | Hugging Face / GitHub |

La comparación cuantitativa con alternativas no está disponible porque no se han publicado métricas de éxito ni parámetros del modelo en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto: no generaliza a otros saggars, bandejas ni configuraciones de brazo.
- Entrenado en simulación MuJoCo (real2sim); el rendimiento en el robot físico no está documentado.
- Sin licencia declarada: no se puede asumir uso comercial sin consultar al autor.
- Sin métricas de éxito, benchmarks ni evaluación publicada; no hay evidencia cuantitativa de robustez.
- Depende de las cámaras de cabeza y muñeca derecha a 192 x 336 y de la normalización mean/std guardada en el checkpoint; cambiar resolución o calibración invalida la política.
- Riesgo de sobreajuste a los 45 layouts de entrenamiento; no se documenta validación en layouts no vistos.
- El repositorio no incluye pipeline, idiomas ni configuración de despliegue estándar; la integración requiere LeRobot 0.4.4 y el script `posco_act_task_train.py`.
- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s45-80k
- LeRobot (framework utilizado, versión 0.4.4): https://github.com/huggingface/lerobot
- ACT original (Action Chunking with Transformers): https://github.com/tonyzhaozh/act
- MuJoCo: https://mujoco.org
- No se han encontrado papers, blogs, demos ni repositorios adicionales específicos del modelo en la información disponible.
