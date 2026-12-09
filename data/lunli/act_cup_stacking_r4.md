# LunLi/act_cup_stacking_r4

## Resumen

ACT (Action Chunking with Transformers) es una política de imitación para control robótico que predice secuencias de acciones en lugar de acciones individuales. Este checkpoint concreto, `LunLi/act_cup_stacking_r4`, es el resultado de un proyecto de curso de IA física y resuelve una tarea específica de apilado de vasos (cup stacking) con un brazo Franka en el simulador Isaac Sim 5.1 / Isaac Lab, usando el framework LeIsaac y la librería LeRobot 0.4.4.

El modelo emplea una arquitectura ACT con backbone ResNet-18 y un horizonte de predicción (chunk) de 100 acciones. Se entrenó de forma incremental: una base de 50.000 pasos, seguida de dos fases de ajuste fino de 20.000 pasos cada una con aumento de datos de tipo stale-frame. Con 51.673.736 parámetros, es un modelo compacto orientado a inferencia en tiempo real sobre una sola GPU.

Su relevancia es acotada: no es un modelo de propósito general sino un artefacto de investigación educativa que demuestra un pipeline completo de entrenamiento y evaluación de políticas robóticas en simulación, con resultados de éxito reportados altos (400/400 episodios en la configuración con temporal ensembling).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), backbone ResNet-18, chunk de 100 acciones |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imágenes + estado articular de 9 dimensiones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que mapea observaciones (dos cámaras, frontal y de muñeca, más un estado articular de 9 dimensiones del brazo Franka) a un chunk de 100 acciones futuras. El backbone visual es ResNet-18. El entrenamiento se realizó en tres fases encadenadas sobre el simulador Isaac Sim 5.1 con Isaac Lab y LeIsaac: una base `act_r3` de 50.000 pasos sobre el dataset `LunLi/cup_stacking_r3`, un ajuste `act_r3s` de 20.000 pasos con aumento de datos stale-frame, y un ajuste final `act_r4` de 20.000 pasos sobre `LunLi/cup_stacking_r4` con la misma técnica de aumento.

La innovación operativa destacable es el uso de temporal ensembling en la inferencia: el checkpoint raíz se ejecuta con `n_action_steps=1` y `temporal_ensemble_coeff=0.01`, promediando predicciones solapadas para suavizar el control. El repositorio incluye además `h20/config.json`, que reutiliza los mismos pesos con `n_action_steps=20` y sin ensembling, permitiendo comparar ambos modos de replanificación.

## Capacidades

- Control robótico de manipulación: predice chunks de 100 acciones articulares para un brazo Franka de 9 grados de libertad.
- Percepción visual multimodal: procesa simultáneamente cámara frontal y cámara de muñeca mediante ResNet-18.
- Ejecución de tareas de apilado de vasos en simulación (Isaac Sim 5.1 / Isaac Lab).
- Dos modos de inferencia: temporal ensembling (replanificación cada paso) y replanificación cada 20 pasos.
- Aumento de datos stale-frame integrado en el entrenamiento para robustez ante latencias de observación.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües: es una política de imitación, no un modelo generativo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un pipeline ACT completo (entrenamiento incremental, evaluación con `scripts/rollout.py`) para comparar variantes de arquitectura o aumentos de datos.
- Docencia en IA física: el modelo y su código asociado permiten a estudiantes reproducir el ciclo entrenamiento-evaluación en Isaac Lab sin partir de cero.
- Evaluación de temporal ensembling: al incluir dos configuraciones (`n_action_steps=1` con ensembling y `n_action_steps=20` sin él), permite medir empíricamente el impacto del promediado temporal en la tasa de éxito.
- Benchmark de robustez ante latencia: el aumento stale-frame facilita estudiar cómo afectan los retrasos de observación al control, un problema habitual en despliegues reales.
- Base para transferencia sim-to-real: aunque no se reporta validación en hardware, el checkpoint puede servir como inicialización para ajuste fino en un Franka real.
- Prototipado de tareas de manipulación de precisión: el apilado de vasos exige coordinación fina y contacto, útil como banco de pruebas para nuevas políticas de control.

## Benchmarks y rendimiento

Resultados reportados por el autor con el script oficial `scripts/rollout.py` y `eval/cup_stacking_eval.py`, 50 episodios por semilla:

| Configuracion | Episodios exitosos | Semillas |
|---|---|---|
| Temporal ensembling (`n_action_steps=1`, coeff 0.01) | 400/400 | 1-7 y 42 |
| Replanificacion cada 20 pasos (`n_action_steps=20`) | 147/150 | 1, 2 y 42 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (repo de 0,2 GB), la inferencia en precisión nativa cabe holgadamente en GPUs de consumo.
- GPU recomendadas: el autor indica `--device=cuda`; por tamaño, una RTX 4090 o superior es suficiente, y probablemente GPUs de gama media también.
- Cabe en GPU de consumo: sí, dado el reducido número de parámetros y el tamaño del repo.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py`; requiere Isaac Sim 5.1, Isaac Lab y LeIsaac para el entorno de simulación.
- Latencia y throughput: no disponibles; dependen del simulador y del modo de inferencia (ensembling frente a replanificación cada 20 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LunLi/act_cup_stacking_r4 | 51,7 M | 2 cámaras + estado 9-D | Apilado de vasos (Franka, Isaac Sim) | no disponible | Hugging Face |
| ACT original (Zhao et al.) | no disponible | imágenes + estado | Manipulación general | no disponible | paper/código público |
| Diffusion Policy | no disponible | imágenes + estado | Manipulación general | no disponible | código público |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo ejecuta la tarea de apilado de vasos en el entorno de simulación para el que fue entrenado; no generaliza a otras tareas ni entornos.
- Dependencia del simulador: requiere Isaac Sim 5.1, Isaac Lab y LeIsaac, lo que limita su uso fuera de ese stack.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- Sin validación sim-to-real reportada: los resultados son exclusivamente en simulación; el rendimiento en hardware real es desconocido.
- Riesgo de sobreajuste al dataset: al ser un ajuste fino incremental sobre datasets propios, puede degradarse ante variaciones de iluminación, posición de cámara o dinámica no vistas.
- Sin información sobre sesgos: no aplica en el sentido de sesgos sociales, pero el modelo hereda los sesgos de distribución de los datos de demostración.
- Resultados de éxito reportados por el propio autor sin revisión independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LunLi/act_cup_stacking_r4
- Código del proyecto: https://github.com/LiLOUIS0803/physical-ai26-course-project (rama `cup-stacking`)
- Dataset de entrenamiento: https://huggingface.co/datasets/LunLi/cup_stacking_r4
