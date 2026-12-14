# kseelams/cs593-flowq

## Resumen

FlowQ es un prototipo de investigación desarrollado por el usuario kseelams (aparentemente en el contexto de un curso CS593) que extiende la estimación de valor y el gating de acciones al estilo Q2RL a políticas de imitación basadas en flow matching congeladas. El trabajo se centra en el entrenamiento y evaluación de Flow BC (behavioral cloning con flow matching) sobre las tareas Lift, Can y Square del benchmark Robomimic, usando únicamente las demostraciones públicas de competencia humana (PH).

El repositorio implementa una política híbrida: un flujo gaussiano de seis dimensiones para el brazo robótico y una cabeza categórica de tres clases para el gripper, con una MLP de velocidad de dos capas ocultas y anchura 128. La evaluación se realiza en bucle cerrado sobre el simulador robosuite 1.4.1 con MuJoCo 3.2.6, sin requerir GPU.

Es relevante como material reproducible de investigación en imitación robótica y como base para pipelines de RL latente inspirados en DSRL, aunque el propio autor advierte que no se reclama ninguna mejora de RL y que la etapa de gating con Q entrenado no se ha ejecutado. No es un modelo de lenguaje ni un modelo generativo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política híbrida flow matching (MLP de velocidad) + cabeza categórica para gripper |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico, estado de 19 o 23 dimensiones) |
| Tipos de cuantizacion | no disponible (entrenamiento e inferencia en CPU con torch 2.5.1+cpu) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | flow.pt (PyTorch), checkpoints locales; no se distribuyen pesos preentrenados en el repo |

## Arquitectura y entrenamiento

La política combina un flujo gaussiano de seis dimensiones para las acciones del brazo con una cabeza categórica de tres clases sobre {-1, 0, +1} para el gripper, replicando la operación de signo de PandaGripper. La MLP de velocidad tiene dos capas ocultas de anchura 128 y salida acotada suave `6*tanh(raw_velocity/6)`. El muestreo integra 16 pasos RK4 y aplica tanh al final. Durante el entrenamiento BC, los objetivos del brazo usan `atanh(0.999*action)`; no hay recorte en inferencia.

El estado físico concatena `robot0_eef_pos`, `robot0_eef_quat` (xyzw), `robot0_gripper_qpos` y `object` (nombre vivo `object-state`), con dimensión 19 para Lift y 23 para Can/Square. La normalización se ajusta solo con demostraciones de entrenamiento, con un suelo de desviación estándar de 0.02. No se usan time-to-go, historial de acciones, imágenes ni chunks de acciones. El entrenamiento se realizó con 10.000 actualizaciones BC por tarea sobre las máscaras oficiales de Robomimic (36/4 demostraciones para Lift, 180/20 para Can y Square). Además, el repositorio incluye un pipeline de RL latente inspirado en DSRL (`flowq/dsrl.py` y `flowq/dsrl_runner.py`) con crítico de acción, crítico de ruido y actor gaussiano, pero solo con pruebas algorítmicas y un smoke check acotado, sin experimento completo de mejora en robótica.

## Capacidades

- Control robótico de manipulación en bucle cerrado para las tareas Lift, Can y Square de Robomimic.
- Generación de acciones continuas del brazo mediante integración de flow matching (16 pasos RK4).
- Clasificación discreta del estado del gripper (abrir, mantener, cerrar).
- Evaluación reproducible con semillas de reset 30000–30019 y horizontes de 300 (Lift, Can) y 500 (Square).
- Pipeline de estimación de valor y gating de acciones al estilo Q2RL implementado (no ejecutado con política entrenada).
- Pipeline de RL latente inspirado en DSRL con crítico de acción, crítico de ruido y actor gaussiano (solo pruebas y smoke check).
- No soporta tool calling, agentes multi-paso, multilingüismo ni visión.

## Casos de uso

- Reproducción de experimentos de behavioral cloning con flow matching: el repositorio permite entrenar y evaluar políticas desde las demostraciones originales de Robomimic con comandos concretos y registros JSON de procedencia.
- Investigación en imitación robótica de bajo coste: todo el pipeline se valida en CPU con torch 2.5.1+cpu, sin necesidad de GPU, lo que facilita su uso en entornos docentes o de laboratorio con recursos limitados.
- Base para experimentos de RL latente sobre políticas congeladas: el módulo DSRL implementado permite estudiar cómo un crítico de acción y un crítico de ruido pueden destilar valores a través del flujo congelado.
- Auditoría de datasets y checkpoints de referencia: los scripts `audit_reference_checkpoint.py` y `audit-data` verifican máscaras de entrenamiento/validación y metadatos de versión de robosuite.
- Estudio de políticas híbridas continuo-discretas: la combinación de flujo gaussiano para el brazo y cabeza categórica para el gripper sirve como caso de estudio de densidades mixtas (Lebesgue para el brazo, medida de conteo para el gripper).
- Docencia en robótica y aprendizaje por imitación: el prototipo incluye configuración reproducible, dependencias fijadas y registros de evaluación compactos adecuados para prácticas guiadas.

## Benchmarks y rendimiento

| Tarea | Éxito en bucle cerrado | Horizonte de evaluación | Interacciones de evaluación |
|---|---:|---:|---:|
| Lift | 12/20 (60%) | 300 | 3.007 |
| Can | 12/20 (60%) | 300 | 3.758 |
| Square | 3/20 (15%) | 500 | 8.971 |

Resultados de un único seed de entrenamiento (0), 10.000 actualizaciones BC por tarea y semillas de reset 30000–30019. Los modelos se mantuvieron congelados durante la evaluación. El autor advierte que Square sigue siendo débil y que estas evaluaciones pequeñas no constituyen evidencia de mejora estadísticamente significativa. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el prototipo se valida en CPU con torch 2.5.1+cpu.
- GPU recomendadas: ninguna requerida. El autor indica explícitamente que no se necesita GPU.
- Cabe en cualquier equipo consumer: el repositorio pesa 0,1 GB y el entrenamiento/evaluación se ejecuta en CPU.
- Opciones de despliegue: ejecución directa con Python 3.10.22, robosuite 1.4.1 y MuJoCo 3.2.6 mediante los runners `flowq.runner` y `scripts/rollout_bc.py`; no se contemplan vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tareas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlowQ | Flow matching BC + gating Q2RL (prototipo) | Lift, Can, Square | Estado 19/23 dim | no disponible | Repo de código, sin pesos preentrenados |
| Q2RL (referencia) | Value estimation + action gating | Robomimic | no disponible | no disponible | Referencia citada, no comparada bit a bit |
| DSRL (inspiración) | RL latente sobre políticas congeladas | Robótica | no disponible | no disponible | Pipeline implementado parcialmente en FlowQ |

No se dispone de datos comparativos de rendimiento frente a Q2RL ni DSRL en la información proporcionada; el propio autor señala que la diferencia de versión de MuJoCo (3.1.6 en Q2RL frente a 3.2.6 en FlowQ) impide una reproducción bit a bit.

## Limitaciones y advertencias

- Solo se ha completado la etapa 1 (entrenamiento y evaluación de Flow BC); no se ha ejecutado el piloto de gating Q con política entrenada y no se reclama ninguna mejora de RL.
- Los resultados provienen de un único seed de entrenamiento y evaluaciones pequeñas (20 episodios por tarea), sin significación estadística.
- Square obtiene solo un 15% de éxito, lo que indica un rendimiento débil en esa tarea.
- No se distribuyen datasets, pesos preentrenados, vídeos ni trayectorias crudas en el repositorio Git; solo código, configuraciones y registros compactos.
- La diferencia de versión de MuJoCo respecto a Q2RL (3.2.6 frente a 3.1.6) impide una reproducción bit a bit de la referencia.
- No se permite la conversión automática de versión de dataset; los metadatos deben reportar robosuite 1.4.1 y no se deben sustituir por descargas convertidas a v1.5.1.
- Licencia no especificada, lo que impide evaluar restricciones de uso comercial.
- No es un modelo de lenguaje: no soporta tool calling, agentes, multilingüismo ni visión, por lo que no aplican las advertencias típicas de alucinación en texto.
- El pipeline DSRL solo cuenta con pruebas algorítmicas y un smoke check acotado; no hay evidencia de mejora en robótica real.

## Enlaces

- Hugging Face: https://huggingface.co/kseelams/cs593-flowq
- Paper de referencia citado en tags (arXiv:1810.01367): https://arxiv.org/abs/1810.01367
- Dataset oficial de demostraciones: https://huggingface.co/datasets/theaiinstitute/q2rl_robomimic_datasets (revisión ba3b72ac9f372634a1b7293f140bc3bd0f3acf89)
- Informe del proyecto: docs/REPORT.md (dentro del repositorio)
- Métricas de todas las tareas: results/bc_stage1_all_tasks.json (dentro del repositorio)
- Auditoría de referencia: docs/REFERENCE_AUDIT.md (dentro del repositorio)
- Documentación DSRL: docs/DSRL.md (dentro del repositorio)
