# learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s44-80k

## Resumen

Se trata de `learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s44-80k`, una política robótica de una sola tarea basada en ACT (Action Chunking Transformer) tal como lo implementa LeRobot 0.4.4, entrenada para una tarea concreta de manipulación: depositar una pieza (saggar cuadrado) con el brazo y la mano derechos sobre una bandeja situada a la derecha, en el contexto del conjunto de datos "POSCO v7 data ladder".

El modelo no es un modelo de lenguaje, sino un policy checkpoint que consume observaciones de cámara (cabeza y muñeca derecha, renderizadas en MuJoCo) y emite objetivos articulares absolutos de 27 grados de libertad (7 del brazo derecho y 20 de la mano derecha). El dataset de entrenamiento combina planificación de movimiento simple (D0) con 45 layouts reales y un modelo real2sim en MuJoCo con la pantalla derecha tratada como muro de colisión y un saggar de 400 g.

Es relevante para equipos que trabajan en robótica de manipulación con LeRobot por su carácter reproducible (semilla 44, 80.000 pasos, checkpoints cada 10.000) y por el detalle de la configuración, aunque su ámbito de aplicación es muy acotado: una única tarea y un único entorno de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acción por chunks de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (modelo de robótica, sin texto) |
| Licencia | no disponible |
| Formato de pesos | `checkpoint-<step>/model.pt` (PyTorch) |
| Repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El checkpoint implementa ACT, un transformer de chunking de acciones que predice secuencias de 30 pasos (`chunk 30`). Las entradas son imágenes de dos cámaras estéreo/egocéntricas (cabeza y muñeca derecha) a resolución 192 x 336, y la salida son objetivos articulares absolutos de 27 dimensiones: 7 del brazo derecho y 20 de la mano derecha. La normalización de entradas se hace por media y desviación estándar, guardada junto a los pesos en `model.pt` con los estadísticos de datos, según el script `posco_act_task_train.py`.

El entrenamiento se realizó con AdamW, learning rate 5e-5, batch 32, semilla 44 y un total de 80.000 pasos con checkpoint cada 10.000, sobre una única NVIDIA B200. Los datos provienen del dataset `posco_r2s_v7_d0_m45_square_joint27`, que combina planificación de movimiento simple (D0) con el planificador v7 y un muro de colisión con margen de 5 cm, más 45 layouts reales (los retenidos por los siete conjuntos del ladder). El entorno de simulación es un modelo real2sim en MuJoCo con la pantalla derecha modelada como muro de colisión y un saggar de 400 g. No se indica número de episodios ni de pasos de datos, ni proses de RLHF o DPO (no aplica en un policy de este tipo).

## Capacidades

- Control de manipulación robótica de una sola tarea: llevar un saggar cuadrado con el brazo y la mano derechos sobre una bandeja a la derecha.
- Generación de acciones a nivel articular (27 DoF) como objetivos absolutos, no velocidades ni deltas.
- Predicción de chunks de 30 acciones consecutivas para reducir el error acumulado a corto plazo.
- Consumo de dos cámaras simultáneas (cabeza y muñeca derecha) a 192 x 336 píxeles.
- Ejecución en bucle cerrado según observación de imagen y estado articular.
- No incluye capacidades de lenguaje, tool calling, visión general ni multi-agente.

## Casos de uso

- Validación de pipelines de LeRobot: el checkpoint sirve para verificar la carga de pesos, los estadísticos de normalización y la interfaz de inferencia de ACT en LeRobot 0.4.4 con la configuración exacta del repo.
- Reproducción de experimentos de sim2real en MuJoCo: se puede ejecutar la política dentro del mismo entorno real2sim para comparar el comportamiento frente al planificador v7 con margen de 5 cm.
- Evaluación de la escalera de datos POSCO v7: al pertenecer a una familia de datasets y checkpoints, permite analizar el efecto de añadir layouts reales sobre una base de planificación pura (D0 -> D0+M45).
- Demostración de colocación robótica con objeto de 400 g: caso de manipulación de precisión con agarre de mano de 20 DoF sobre un objeto cuadrado y una bandeja destino.
- Punto de partida para fine-tuning en tareas similares de pick-and-place sobre bandeja con el mismo espacio articular joint27 (brazo derecho y mano).
- Benchmark interno de estabilidad de políticas ACT a 80.000 pasos con checkpoints intermedios: la serie de checkpoints cada 10.000 permite medir convergencia y sobreajuste en el conjunto de 45 layouts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 1,7 GB, lo que da un orden de magnitud de memoria para carga de pesos, pero el tamaño exacto de los tensores no se especifica.
- GPU de entrenamiento reportada: una NVIDIA B200 para los 80.000 pasos.
- GPU recomendadas para inferencia: no disponibles.
- Cabida en GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (vLLM, TGI, llama.cpp no aplican aquí); el modelo se carga con LeRobot / PyTorch en los scripts del repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros checkpoints de ACT ni con alternativas del ladder POSCO v7.

## Limitaciones y advertencias

- Ámbito muy restringido: una sola tarea y un único entorno de simulación real2sim, sin soporte para otras tareas.
- Dependencia de las cámaras: cualquier cambio de cámara, de calibración o de resolución (192 x 336) degrada o invalida la política.
- Dependencia del espacio articular exacto: los 27 DoF (brazo derecho 7 + mano derecha 20) deben coincidir con la config; no es transferible a otras morfologías.
- Datos de entrenamiento limitados: 45 layouts reales y un modelo MuJoCo con wall de colisión; la generalización a objetos de distinto peso o tamaño no está garantizada (el saggar es 400 g).
- Licencia no especificada: no se puede confirmar el uso comercial; hay que contactar al autor antes de producción.
- Cero descargas y cero likes en el momento de la consulta: sin validación de terceros de que el checkpoint funcione en el entorno real.
- Riesgo de sobreajuste al entorno MuJoCo (acciones absolutas, normalización por stats de entrenamiento).
- Sin capacidades de lenguaje, visión general ni tool calling: no es un modelo de propósito general.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-d0-m45-square-joint27-s44-80k
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
