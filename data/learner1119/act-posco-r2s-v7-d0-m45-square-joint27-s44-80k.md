# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s44-80k

## Resumen

`act-posco-r2s-v7-d0-m45-square-joint27-s44-80k` es un checkpoint de política robótica de una sola tarea entrenado con la arquitectura ACT (Action Chunking with Transformers) tal como se implementa en LeRobot 0.4.4. Lo publica el usuario `learner1119` y corresponde a un experimento de la "escalera de datos" POSCO v7: la tarea consiste en manipular un "square saggar" (una bandeja cuadrada) con el brazo y la mano derechos y depositarlo en la bandeja derecha, dentro de un entorno simulado en MuJoCo con un modelo real2sim.

El entrenamiento se realizó sobre 45 disposiciones reales que se mantuvieron en los siete conjuntos de la escalera de datos, con planificación de movimiento simple (D0, planificador v7 con pared en la comprobación de colisiones y margen de 5 cm). El estado y la acción son `joint27` (7 articulaciones del brazo derecho más 20 de la mano derecha, objetivos absolutos), y las observaciones son imágenes de cámara de cabeza y muñeca derecha renderizadas en MuJoCo.

Es relevante como ejemplo reproducible de entrenamiento de políticas de imitación con ACT en un caso muy acotado (una tarea, 45 layouts, 80 000 pasos de entrenamiento en una NVIDIA B200), útil para quien investiga manipulación bimanual o monobrazo con manos articuladas y quiere comparar configuraciones de datos y planificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos en `model.pt`) |
| Idiomas soportados | no disponible (política robótica, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`checkpoint-<step>/model.pt`, incluye pesos y estadísticas de normalización) |

Otros datos técnicos: normalización mean/std, optimizador AdamW con learning rate 5e-5, batch 32, resolución de imagen 192 x 336, semilla 44, 80 000 pasos con checkpoint cada 10 000.

## Arquitectura y entrenamiento

ACT es un transformer de imitación que predice un "chunk" de acciones futuras (aquí 30 pasos) a partir de observaciones visuales y del estado propioceptivo, en lugar de predecir una sola acción por paso. En este caso el espacio de estado y acción es `joint27`: 7 articulaciones del brazo derecho y 20 de la mano derecha, expresadas como objetivos absolutos de articulación. Las entradas visuales son dos cámaras (cabeza y muñeca derecha) renderizadas desde MuJoCo, a 192 x 336 píxeles.

El entrenamiento se hizo sobre el conjunto `posco_r2s_v7_d0_m45_square_joint27`, con 45 disposiciones reales y planificación D0 (planificador v7 que incluye la pared en la comprobación de colisiones con margen de 5 cm). El modelo real2sim de MuJoCo incorpora la pantalla derecha como pared de colisión y un saggar de 400 g. Se entrenó durante 80 000 pasos en una NVIDIA B200, guardando checkpoint cada 10 000 pasos. No se documenta en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de RL o ajuste posterior.

## Capacidades

- Ejecución de una única tarea de manipulación: coger el saggar cuadrado con el brazo y la mano derechos y colocarlo en la bandeja derecha.
- Predicción de chunks de acción de 30 pasos con control a nivel de articulación (`joint27`).
- Política visual: consume imágenes de cámara de cabeza y de muñeca derecha.
- Control de mano articulada de 20 grados de libertad junto con brazo de 7 articulaciones.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural, no hace tool calling ni soporta agentes multi-paso.
- No dispone de capacidades multilingües ni de visión general fuera del dominio de la tarea.

## Casos de uso

- Evaluación de políticas de imitación en simulación: el checkpoint sirve para medir la tasa de éxito de ACT en la tarea del saggar dentro del entorno MuJoCo real2sim, comparando configuraciones de la escalera de datos POSCO v7.
- Estudio de escalado de datos: al estar entrenado con 45 layouts concretos, permite analizar cómo varía el rendimiento al cambiar el número de disposiciones o el tipo de planificador (D0 frente a otros niveles de la escalera).
- Control de mano articulada en manipulación: útil como referencia para políticas que deben coordinar brazo de 7 DoF y mano de 20 DoF con objetivos de articulación absolutos.
- Investigación en real2sim: sirve para validar cómo afecta modelar la pantalla derecha como pared de colisión y asignar 400 g al saggar en el simulador.
- Base para fine-tuning en tareas de pick-and-place con bandejas: el checkpoint puede inicializar entrenamientos en tareas similares del mismo entorno.
- Docencia y reproducibilidad: ejemplo completo de configuración LeRobot (chunk 30, normalización mean/std, AdamW 5e-5, batch 32, 192 x 336) para replicar experimentos de ACT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión. El repositorio ocupa 0,2 GB, lo que sugiere un modelo pequeño que cabe holgadamente en GPUs de consumo; no se detalla el tamaño exacto de parámetros.
- GPU de entrenamiento documentada: una NVIDIA B200 durante 80 000 pasos.
- GPU recomendadas para inferencia: no disponibles en la información. Por tamaño de checkpoint (0,2 GB) es plausible que quepa en RTX 3060, RTX 4090 o superiores, pero no está confirmado.
- Opciones de despliegue: inferencia en PyTorch con LeRobot 0.4.4 (carga de `checkpoint-<step>/model.pt`); no se mencionan exportaciones a ONNX, TensorRT ni formatos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros checkpoints ACT de la misma escalera POSCO ni de modelos comparables con los que contrastar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Política de una sola tarea: no generaliza a otras tareas ni a otros objetos fuera del saggar cuadrado y la bandeja derecha.
- Entrenada en simulación (MuJoCo real2sim): el rendimiento en el robot real no está documentado y puede degradarse por la brecha sim-a-real.
- Dataset pequeño (45 layouts): riesgo de sobreajuste a esas disposiciones y de baja robustez ante variaciones de posición, iluminación o fricción.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Sin información sobre sesgos, idiomas ni alucinación porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes y fue creado en 2026-12-19: es un artefacto de investigación sin validación externa conocida.
- No se documentan métricas de éxito, curvas de entrenamiento ni evaluación en el robot real.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
