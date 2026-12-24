# learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s43-80k

## Resumen

`act-posco-r2s-v7-d4-m45-square-joint27-s43-80k` es una política robótica de una sola tarea entrenada con ACT (Action Chunking Transformer) sobre LeRobot 0.4.4 por el usuario `learner1119`. El modelo controla un brazo derecho de 7 articulaciones junto con una mano de 20 articulaciones (estado/acción `joint27`, objetivos absolutos de articulación) para realizar una tarea de manipulación concreta: depositar un "saggar" cuadrado con la mano derecha sobre la bandeja derecha.

Se trata de un artefacto muy especializado, no de un modelo de lenguaje: la entrada son imágenes de dos cámaras (cabeza y muñeca derecha, renderizadas en MuJoCo a 192 x 336 píxeles) y la salida son objetivos de articulación en chunks de 30 pasos. El entrenamiento proviene de la escalera de datos POSCO v7, concretamente el conjunto `posco_r2s_v7_d4_m45_square_joint27`, con 45 configuraciones reales de escena re-fiteadas en un modelo real2sim de MuJoCo.

Es relevante como ejemplo de flujo de trabajo de imitación robótica reproducible y ligero: pesos y estadísticas de normalización en un único `model.pt`, entrenamiento de 80.000 pasos en una NVIDIA B200 con semilla fija (43) y checkpoints cada 10.000 pasos. No obstante, el repositorio tiene 0 descargas y 0 likes, sin licencia ni idiomas declarados, por lo que debe tratarse como un experimento de autor individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de chunk 30 pasos de acción) |
| Tipos de cuantizacion | no disponible (se distribuye en `model.pt`, formato de pesos de PyTorch) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (checkpoint-<step>/model.pt con pesos y estadísticas de normalización) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ACT (Action Chunking Transformer) implementada en LeRobot 0.4.4: un transformer que toma observaciones visuales de dos cámaras (cabeza y muñeca derecha, renderizadas por MuJoCo a 192 x 336) y predice chunks de 30 pasos de acción sobre un espacio de articulaciones absoluto de 27 dimensiones (7 del brazo derecho y 20 de la mano derecha). Las entradas se normalizan con media y desviación estándar, y las estadísticas se guardan junto a los pesos en el checkpoint.

El entrenamiento se realizó con AdamW a 5e-5, batch 32, semilla 43 y 80.000 pasos en una NVIDIA B200, con checkpoints cada 10.000 pasos (de ahí el sufijo `80k`). Los datos proceden del conjunto `posco_r2s_v7_d4_m45_square_joint27` de la escalera POSCO v7: D4 corresponde a la demo de teleoperación más cercana (leave-one-out) re-ajustada al nuevo layout y ejecutada; el conjunto incluye 45 layouts reales (los que conservaron las siete escaleras del ladder) sobre un modelo real2sim de MuJoCo con la pantalla derecha como muro de colisión y un saggar de 400 g. El script de entrenamiento citado es `posco_act_task_train.py`.

## Capacidades

- Generación de acciones de manipulación robótica: predice chunks de 30 pasos de objetivos absolutos de articulación para brazo derecho (7) y mano derecha (20).
- Condicionamiento visual multimodal: usa dos cámaras simultáneas (cabeza y muñeca derecha) como entrada.
- Ejecución de una única tarea: recoger y colocar un saggar cuadrado sobre la bandeja derecha.
- Control de mano de 20 articulaciones, lo que permite prensiones y ajustes finos del objeto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- No tiene capacidades multilingües ni de generación de texto o código.
- No dispone de modo "thinking" ni de capacidades de visión más allá de las dos cámaras indicadas.

## Casos de uso

- Automatización de una celda robótica de recogida y colocación: el modelo puede controlar un brazo de 7 articulaciones y una mano de 20 articulaciones para trasladar un saggar de 400 g desde su posición hasta la bandeja derecha, gracias a que las acciones se emiten en chunks de 30 pasos que amortiguan la latencia del bucle de control.
- Simulación real2sim para validación de políticas: el propio modelo se entrenó contra una escena MuJoCo con la pantalla derecha modelada como muro de colisión, de modo que puede usarse para verificar la política antes de desplegarla en el entorno real.
- Investigación en aprendizaje por imitación con datos teleoperados: sirve como referencia reproducible (semilla 43, 80.000 pasos, checkpoints cada 10.000) para comparar estrategias de escalado de datos (ladder POSCO v7 D4).
- Generación de demostraciones para refit de nuevas demos: al ser una política de una sola tarea entrenada con la demo nearest-neighbour re-ajustada, encaja en pipelines de evaluación leave-one-out como el descrito.
- Obtención de una línea base ligera de manipulación en entornos con recursos limitados: el repositorio ocupa 1,7 GB y el checkpoint concentra pesos y estadísticas en un único `model.pt`, lo que simplifica el despliegue.
- Estudio de robustez ante variación de layout: el entrenamiento cubre 45 layouts reales, por lo que puede usarse para analizar la generalización de ACT a distintas posiciones del saggar y la bandeja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se ha publicado el número de parámetros ni el consumo de VRAM en inferencia; el repositorio completo ocupa 1,7 GB, lo que da una cota superior aproximada para el checkpoint.
- GPU de entrenamiento utilizada: una NVIDIA B200, con 80.000 pasos y batch 32.
- No se indica si cabe en GPU de consumo (RTX 4090, RTX 3090, etc.); los datos no están disponibles.
- Opciones de despliegue: el modelo se carga con LeRobot 0.4.4 (checkpoint `model.pt`) y se evaluó en MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de información sobre alternativas evaluadas en la misma tarea. La única referencia interna es la propia escalera POSCO v7 (con H) y el conjunto `posco_r2s_v7_d4_m45_square_joint27` frente a las siete escaleras del ladder, pero sin resultados cuantitativos publicados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-d4-m45-square-joint27-s43-80k | no disponible | no disponible (chunk 30 pasos) | no disponible | no disponible | Hugging Face, 0 descargas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Tarea única: el modelo solo está entrenado para colocar un saggar cuadrado sobre la bandeja derecha; no generaliza a otras tareas ni objetos.
- Sesgos y dominio: los datos provienen de 45 layouts concretos y de un modelo real2sim de MuJoCo; el rendimiento fuera de esa distribución (otros pesos de saggar, otras posiciones, iluminación real) no está documentado.
- Riesgo de fallo en ejecución real: la política se entrenó con imágenes renderizadas de MuJoCo, por lo que la brecha sim-a-real no está cuantificada.
- Sin licencia declarada: no se especifican condiciones de uso comercial ni de redistribución; debe contactarse con el autor antes de cualquier uso en producción.
- Sin idiomas ni pipeline declarados: el repositorio no expone `pipeline_tag`, lo que complica su descubrimiento e integración automática.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados.
- No es un modelo de lenguaje: no puede usarse para generación de texto, código, razonamiento simbólico ni interacción conversacional.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d4-m45-square-joint27-s43-80k
- Repositorio de LeRobot (framework citado en la model card): no disponible como enlace en la información proporcionada
- Script de entrenamiento `posco_act_task_train.py`: no disponible como enlace en la información proporcionada
- Paper de ACT / Action Chunking Transformer: no disponible como enlace en la información proporcionada
