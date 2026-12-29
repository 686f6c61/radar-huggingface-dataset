# learner1119/gr00t-n1.7-square-repaired4-200-end-s101

## Resumen

`learner1119/gr00t-n1.7-square-repaired4-200-end-s101` es un checkpoint de fine-tuning del modelo de robótica GR00T N1.7 (variante de 3B publicada por NVIDIA en `nvidia/GR00T-N1.7-3B`) sobre la tarea Square de robomimic, una tarea simulada de inserción de una pieza cuadrada con un solo brazo robótico. Lo publica el usuario `learner1119` en Hugging Face con fecha de creación 29 de diciembre de 2026 y un tamaño de repositorio de 12,6 GB en formato safetensors.

El entrenamiento utiliza 200 demostraciones generadas por scripts sobre una versión anterior (versión 4) del código de recolección de datos, sin ruido añadido. Cada paso de las demostraciones se emplea como entrada y las acciones más allá del final se rellenan repitiendo la última acción, un ajuste respecto al cargador público que descarta los últimos 15 pasos. La entrada combina dos cámaras (externa y de muñeca), postura de la mano y apertura de los dedos como estado, con una etiqueta de encarnación LIBERO_PANDA y 16 acciones a 20 Hz.

Es relevante para desarrolladores e investigadores en robótica que necesiten un ejemplo reproducible de fine-tuning de un modelo de política visomotora sobre una tarea de manipulación concreta, con hiperparámetros explícitos (batch 64, learning rate 1e-4) y sin necesidad de grandes volúmenes de datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de política visomotora basado en GR00T N1.7 (NVIDIA); la variante base indicada es `nvidia/GR00T-N1.7-3B` |
| Parametros totales | 3B (según la variante base referenciada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Parámetros de entrenamiento reportados en la model card:

| Parametro | Valor |
|---|---|
| Dataset | robomimic Square (single arm, simulación) |
| Demostraciones | 200 (scripts, versión 4 del código de recolección, sin ruido) |
| Entradas | 2 cámaras (outside, wrist), postura de mano y apertura de dedos (state) |
| Etiqueta de encarnación | LIBERO_PANDA |
| Acciones | 16 acciones a 20 Hz |
| Batch size | 64 |
| Learning rate | 1e-4 |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de GR00T N1.7, el modelo fundacional de NVIDIA para robótica generalista, en su variante de 3B de parámetros. Los pesos se han adaptado a una única tarea: la inserción Square de robomimic, con un brazo y en entorno simulado. La model card no detalla la arquitectura interna del modelo base (tipo de backbone, mecanismo de modulación por instrucción o encarnación, ni componente de decodificación de acciones), por lo que se remite a la documentación de `nvidia/GR00T-N1.7-3B`.

El proceso de entrenamiento parte de 200 demostraciones recuperadas sobre la versión 4 del código de recolección, sin añadir ruido. Se recorre cada paso de la demostración como entrada y se rellena las acciones después del final repitiendo la última acción, lo que compensa que el cargador público descartase las últimas 15 transiciones. El entrenamiento utiliza batch de 64 y learning rate de 1e-4, con 16 dimensiones de acción a 20 Hz. No se documenta si el ajuste es por SFT puro, ni si se aplican técnicas de RLHF o DPO (en robótica suelen no emplearse, pero no consta). No se describen innovaciones técnicas adicionales en la model card.

## Capacidades

- Generación de acciones de control motor para un brazo robótico a partir de observaciones (cámara externa y de muñeca) y del estado de la mano (pose y apertura de dedos).
- Ejecución de la tarea Square de robomimic en simulación con encarnación LIBERO_PANDA a 20 Hz y 16 dimensiones de acción.
- Fusión de múltiples entradas sensoriales: dos vistas de cámara más estado propioceptivo.
- Condicionamiento por etiqueta de encarnación (LIBERO_PANDA), lo que permite conversar con la interfaz de GR00T N1.7.
- No se documentan capacidades de lenguaje natural, visión general, tool calling, agentes, razonamiento simbólico ni cuantización; no aplica en el contexto de un modelo de política robotico.

## Casos de uso

- Evaluación de tareas de manipulación simulación: usar el checkpoint como política inicial para la tarea Square de robomimic y medir tasa de éxito frente a un baseline, aprovechando la simulación para iterar sin riesgo.
- Reproducción de pipelines de fine-tuning de GR00T: el repositorio documenta hiperparámetros (batch 64, LR 1e-4), tamaño de dataset (200 demos) y esquema de entradas, lo que facilita replicar el entrenamiento en otras tareas de robomimic o tareas propias.
- Investigación en robótica de inserción (peg-in-hole): la tarea Square ejercita el control fino de orientación y alineación, útil como banco de pruebas para mejoras de política visomotora.
- Generación de datos con scripts y reentrenamiento: el ajuste sobre el último paso repetido sirve a quien necesite entender cómo afecta el tratamiento de las transiciones finales al entrenamiento de políticas con modelo de acción.
- Análisis de arquitecturas políticas con estado propioceptivo: combinar dos cámaras con pose y apertura de dedos permite estudiar la contribución de la información táctil-posicional en tareas de inserción.
- Base para transferencia a robot físico (sim-to-real): aunque el entrenamiento es en simulación, el modelo puede servir como punto de partida para ajustar con un número reducido de demostraciones reales en escenarios de laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. Con 3B parámetros y un tamaño de repositorio de 12,6 GB, la inferencia en fp32 requeriría alrededor de 12 GB, en bf16 alrededor de 6-7 GB y en cuantización de 8 bits alrededor de 3,5-4 GB (estimaciones no confirmadas).
- GPUs recomendadas: no disponibles; por tamaño, una A100 o H100 resulta sobredimensionada para inferencia de 3B y una RTX 4090 con 24 GB debería bastar en bf16.
- ¿Cabe en GPU de consumo? Probablemente sí en RTX 3090/4090 (24 GB) y previsiblemente en GPUs de 12-16 GB en bf16; en 8 bits, en GPUs de 8 GB.
- Opciones de despliegue: no se documentan en el repositorio; se asume compatibilidad con el entorno de inferencia de GR00T N1.7 de NVIDIA (no confirmado).
- Latencia y throughput: no disponibles. El control se define a 20 Hz, lo que fija el requisito de inferencia por paso a 50 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-repaired4-200-end-s101` | 3B | no disponible | Square (robomimic) | no disponible | Hugging Face |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | Robótica generalista | no disponible | Hugging Face |
| Políticas de bc/robomimic (p. ej. Diff Policy, ACT) | no disponible | no disponible | Tareas robomimic | no disponible | Investigación |

Las alternativas comparables son, principalmente, el modelo base `nvidia/GR00T-N1.7-3B` (con capacidad generalista pero sin ajuste a Square) y las políticas de behavioral cloning clásicas evaluadas en robomimic. No se disponen de métricas ni licencias documentadas para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre la tarea Square en simulación; no se espera generalización a otras tareas ni a robots físicos sin ajuste adicional.
- La licencia no está declarada en el repositorio, por lo que el uso comercial no puede asumirse permitido; es necesario consultar la licencia de `nvidia/GR00T-N1.7-3B`.
- Dataset pequeño (200 demostraciones) y sin ruido añadido, lo que puede reducir robustez ante variaciones de cámara, iluminación o inicialización.
- El relleno de acciones al final repitiendo la última acción puede sesgar la política en las trayectorias que terminan cerca del límite temporal; conviene validar en episodios completos.
- No se documentan métricas de éxito, ni configuración de evaluación, ni seeds; la reproducibilidad no está garantizada.
- Riesgo de alucinación: aplica de forma distinta a un modelo de política; el riesgo real es inferir acciones plausibles pero incorrectas cuando la observación cae fuera de la distribución de entrenamiento.
- La etiqueta de encarnación LIBERO_PANDA limita la aplicación directa a otros robots sin reetiquetado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired4-200-end-s101
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Tarea Square de robomimic: https://robomimic.github.io/
