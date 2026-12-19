# learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s46-80k

## Resumen

`act-posco-r2s-v7-d1-m45-square-joint27-s46-80k` es un checkpoint de política robótica de una sola tarea entrenado con el algoritmo ACT (Action Chunking with Transformers) sobre el framework LeRobot 0.4.4, publicado por el usuario `learner1119`. El modelo aprende a manipular una "square saggar" (bandeja cuadrada de 400 g) con el brazo y la mano derechos para depositarla sobre la bandeja derecha, un escenario típico de automatización industrial en el que POSCO aparece como referencia del conjunto de datos.

No es un modelo de lenguaje: es un modelo de imitación (visuomotor) que consume imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo) más el estado articular y produce objetivos absolutos de 27 articulaciones (7 del brazo derecho y 20 de la mano derecha). Su relevancia es la de un artefacto de investigación reproducible: documenta con precisión la receta de entrenamiento (seed 46, 80 000 pasos, batch 32, learning rate 5e-5, chunk de 30 acciones, imágenes 192 x 336) y el linaje de datos (`posco_r2s_v7_d1_m45_square_joint27`), lo que permite auditar el pipeline de sim-a-real y la escalera de datos v7.

El repositorio ocupa 1,4 GB y contiene checkpoints cada 10 000 pasos; no se declara licencia, idioma ni pipeline en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion con chunk de 30 acciones |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`, sin variantes GGUF/ONNX publicadas) |
| Idiomas soportados | no aplica (modelo visuomotor, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadisticas de normalizacion) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT: un transformer que mapea observaciones (imágenes de cabeza y muñeca derecha a 192 x 336 píxeles más el estado articular de 27 articulaciones) a un chunk de 30 acciones objetivo en espacio absoluto de articulaciones (`joint27` = brazo derecho 7 + mano derecha 20). La normalización de entradas y salidas emplea media y desviación estándar calculadas sobre el dataset, almacenadas junto a los pesos en `model.pt`.

El entrenamiento se realizó con AdamW a learning rate 5e-5, batch 32, semilla 46 y 80 000 pasos en una única NVIDIA B200, guardando un checkpoint cada 10 000 pasos (el nombre del repo indica `80k`). Los datos provienen del conjunto `posco_r2s_v7_d1_m45_square_joint27`: la variante D1 re-temporiza la trayectoria D0 según el progreso de la demo de teleoperación más cercana (eliminando paradas cerca del agarre y cerrando la mano mientras se mueve), cubre 45 layouts reales (los 45 que conservaron las siete configuraciones de la escalera v7) y usa un modelo real2sim de MuJoCo con la pantalla derecha como pared de colisión y una saggar de 400 g. No se documenta el número total de demostraciones ni de fotogramas.

## Capacidades

- Política visuomotora de una sola tarea: mover la saggar cuadrada con brazo y mano derechos hasta la bandeja derecha.
- Control de 27 articulaciones en espacio absoluto (7 del brazo + 20 de la mano derecha).
- Predicción por chunks de 30 acciones, lo que reduce el error compuesto típico de la imitación paso a paso.
- Consumo de dos vistas (cámara de cabeza y de muñeca derecha) renderizadas en MuJoCo.
- Entrada de estado articular completo; no se documenta entrada adicional (ni fuerza, ni tacto).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No se documenta modo "thinking", visión semántica ni audio.

## Casos de uso

- Investigación en imitación visuomotora: reproducir el pipeline ACT de LeRobot 0.4.4 con los hiperparámetros exactos (chunk 30, lr 5e-5, batch 32, seed 46) para comparar curvas de aprendizaje entre checkpoints de 10 000 en 10 000 pasos.
- Validación de real2sim en MuJoCo: usar el modelo como política de referencia en el simulador con la pantalla derecha modelada como pared de colisión para estudiar transferencia sim-a-real antes de desplegar en hardware.
- Estudio de escaleras de datos (data ladder): el conjunto `posco_r2s_v7` documenta siete configuraciones y 45 layouts comunes, por lo que este checkpoint sirve para medir el efecto de D1 (re-temporalización) frente a D0.
- Automatización de pick-and-place industrial en banco de pruebas: la tarea de depositar una saggar de 400 g sobre una bandeja es representativa de manipulación de piezas en línea de producción; el modelo puede ejecutarse en bucle cerrado con las dos cámaras.
- Análisis de robustez a variaciones de layout: al haberse entrenado sobre 45 disposiciones reales, permite evaluar la generalización a layouts no vistos manteniendo la misma tarea.
- Referencia para entrenamiento de manos articuladas de 20 grados de libertad: el espacio de acción `joint27` documenta cómo combinar brazo de 7 ejes y mano de 20 en un único vector de objetivos absolutos.
- Benchmark interno de hardware: al conocerse el coste de entrenamiento (80 000 pasos en una B200), sirve para estimar tiempos de entrenamiento de políticas ACT en GPUs comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, errores de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 1,4 GB e incluye varios checkpoints; un único `model.pt` de ACT con imágenes de 192 x 336 es previsiblemente pequeño (del orden de cientos de MB), pero no se publica el desglose por checkpoint.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia no se especifica GPU mínima.
- Cabe en GPU de consumo: no confirmado por el autor; por el tamaño típico de ACT es plausible en RTX 3090/4090, pero es una estimación no verificada.
- Opciones de despliegue: LeRobot 0.4.4 (script de entrenamiento `posco_act_task_train.py`); no se publican exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM/TGI/llama.cpp (no aplicables a un modelo visuomotor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d1-m45-square-joint27-s46-80k | no disponible | chunk de 30 acciones | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| ACT original (Zhao et al., 2023) | no disponible en la informacion | chunk de acciones configurable | no disponible | codigo abierto (repositorio oficial) | Repositorio de investigación |
| Políticas de LeRobot (p. ej. Diffusion Policy, SmolVLA) | no disponible en la informacion | variable | no disponible | Apache-2.0 en el framework LeRobot | Hugging Face / GitHub |

La comparación cuantitativa no está disponible: no hay métricas publicadas de este checkpoint ni datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo objeto: no generaliza a otras piezas, bandejas ni brazos; cualquier cambio de layout fuera de los 45 entrenados puede degradar el comportamiento.
- Sin licencia declarada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Repositorio sin tracción (0 descargas, 0 likes) y sin pipeline declarado: no hay evidencia externa de validación ni de reproducción independiente.
- Entrenado íntegramente en simulación (MuJoCo real2sim): el gap sim-a-real no está cuantificado en la model card.
- Dependencia fuerte de las cámaras de cabeza y muñeca derecha a 192 x 336; cambios de calibración, iluminación o resolución pueden invalidar la política.
- La re-temporalización D1 (cierre de mano en movimiento) puede introducir comportamientos más agresivos que D0; no se documenta análisis de seguridad ni de fuerzas de contacto.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones fuera de distribución ante observaciones anómalas.
- No se documenta el número de demostraciones ni de fotogramas de entrenamiento, lo que dificulta estimar la cobertura del espacio de estados.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d1-m45-square-joint27-s46-80k
- LeRobot (framework): https://github.com/huggingface/lerobot
- ACT (Action Chunking with Transformers), paper original: https://arxiv.org/abs/2304.13705
- MuJoCo: https://mujoco.org
- No se han encontrado en la información proporcionada otros enlaces (blog, demo, repositorio del dataset `posco_r2s_v7_d1_m45_square_joint27` ni del script `posco_act_task_train.py`).
