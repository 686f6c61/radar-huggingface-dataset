# learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d43-m45-square-joint27-s43-80k

## Resumen

El modelo `act-posco-r2s-v7-mixtp45d0ngtn11d43-m45-square-joint27-s43-80k` es una política de robot entrenada mediante imitación con la arquitectura ACT (Action Chunking Transformer) sobre el framework LeRobot 0.4.4. El objetivo es ejecutar una única tarea de manipulación: depositar un "saggar" cuadrado (un tipo de bandeja o molde) en la bandeja derecha, moviendo el brazo y la mano derechos hasta su posición final.

El modelo fue entrenado por el usuario `learner1119` sobre un dataset sintético-realista generado con un gemelo digital en MuJoCo (real2sim) del entorno POSCO v7. El dataset `posco_r2s_v7_mixtp45d0ngtn11d43_m45_square_joint27` combina 45 episodios de teleoperación humana reproducidos en MuJoCo y 11 episodios de trayectorias generadas mediante motion planning (MP) y GRP (D0NGTN), todos sobre los mismos 45 layouts reales.

El checkpoint corresponde a 80.000 pasos de entrenamiento (con checkpoints cada 10.000). Es un modelo de muy nicho, orientado a investigación en imitación robótica y experimentos de data comparison (real vs. sintético), no a uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política basada en observaciones por horizonte de chunk) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | `model.pt` (PyTorch), con pesos y estadísticas de normalización en `checkpoint-<step>/` |

## Arquitectura y entrenamiento

Se trata de una política ACT (Action Chunking Transformer), una arquitectura transformer con encoder visual y decoder de acciones que predice "chunks" de 30 acciones futuras a partir de las observaciones. La entrada visual proviene de dos cámaras renderizadas en MuJoCo (cabeza y muñeca derecha), a resolución 192 × 336 píxeles. El estado y la acción son de dimensión 27 (joint27: 7 joints del brazo derecho + 20 del hand derecho), expresados como posiciones absolutas de joint target.

El entrenamiento se realizó sobre el dataset `posco_r2s_v7_mixtp45d0ngtn11d43_m45_square_joint27` (45 episodios de teleoperación humana + 11 episodios MP+GRP), en el simulador MuJoCo v7 con la pantalla derecha como muro de colisión y un saggar de 400 g. Hiperparámetros: AdamW, learning rate 5e-5, batch size 32, normalización mean/std, seed 43, 80.000 pasos de entrenamiento en una NVIDIA B200. No se menciona uso de RLHF, DPO ni datos de lenguaje.

## Capacidades

- Control robótico de manipulador: genera targets de joint absolutos para brazo y mano derechos (27 dimensiones).
- Imitación de tareas de pick-and-place en un entorno simulado de una sola tarea: mover el saggar cuadrado a la bandeja derecha.
- Predicción de chunks de 30 acciones (action chunking) para suavizar el control.
- Procesamiento visual multimodal (dos vistas: cabeza y muñeca derecha).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingües.
- No es un modelo de lenguaje: no genera texto, código ni matemáticas.

## Casos de uso

- Investigación en imitación robótica: servir como política base para comparar el efecto de mezclar episodios de teleoperación humana con episodios generados por motion planning + GRP en un mismo entorno simulado.
- Benchmark de real2sim: evaluar la brecha entre teleoperación real reproducida y trayectorias sintéticas sobre los mismos 45 layouts.
- Desarrollo de pipelines LeRobot: integrar el checkpoint en una pipeline de control robótico con LeRobot 0.4.4 para reproducir el experimento completo (`posco_act_task_train.py`).
- Reentrenamiento sobre datos propios: usar la arquitectura ACT y los hiperparámetros reportados (chunk 30, AdamW 5e-5, batch 32, seed 43, 80k pasos) como configuración de partida para nuevas tareas de manipulación.
- Estudio de sensibilidad a hiperparámetros y checkpoints intermedios: los checkpoints cada 10.000 pasos permiten analizar la evolución de la política frente a datos mixtos.
- Validación de un escenario industrial tipo POSCO (ensamblaje, manipulación de bandejas) en simulación antes de transferir a hardware real.
- Análisis de colisiones y robustez: el entorno incluye la pantalla derecha como muro de colisión, útil para estudiar cómo la política evita obstáculos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita; el repo ocupa 1,2 GB en disco, lo que da una cota superior aproximada de memoria necesaria para pesos y estadísticas.
- GPU recomendadas: no se especifican; el entrenamiento se hizo en una NVIDIA B200, lo que indica que los recursos de entrenamiento fueron de gama alta.
- Cabe en GPU consumer: no disponible (no se han publicado requisitos de inferencia).
- Opciones de despliegue: LeRobot 0.4.4 (PyTorch) con `posco_act_task_train.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de política robótica).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoria | Params | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-posco-r2s-v7-...-square-joint27 (este) | Política ACT para una tarea robótica | no disponible | no disponible | no disponible | Repo HF (learner1119) |
| Otros checkpoints de la serie `act-posco-r2s-v7-*` | Política ACT en el mismo entorno POSCO | no disponible | no disponible | no disponible | Presuntamente en repos del mismo autor |
| ACT original (Zhao et al., 2023) | Referencia de arquitectura ACT | no disponible | no disponible | MIT (según el autor original, no confirmado en esta búsqueda) | Repos oficiales de ACT / LeRobot |

No hay información de benchmarks ni de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: una sola tarea (saggar cuadrado a bandeja derecha) y un solo entorno (MuJoCo POSCO v7). No generaliza a otras tareas ni a manipulación de otros objetos.
- Sesgo de datos: entrenado sobre 45 layouts reales (45 episodios teleop + 11 MP/GRP), un dataset pequeño y específicamente sintético; puede sobreajustar a estos layouts.
- Riesgo de alucinación/error: como política de imitación, puede producir acciones fuera de distribución ante observaciones inesperadas; no hay evaluación reportada de éxito en tareas reales.
- Licencia no disponible: no se puede asumir uso comercial permisible; comprobar con el autor antes de cualquier despliegue productivo.
- Idiomas no aplicables; no es un modelo de lenguaje.
- Cualquier uso en un robot físico debe contemplar validaciones de seguridad, adversariales y de colisión; el modelo se entrenó solo sobre datos real2sim.
- No hay model card detallada sobre composición de sesgos, métricas de éxito ni análisis de errores.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/act-posco-r2s-v7-mixtp45d0ngtn11d43-m45-square-joint27-s43-80k
- No se han encontrado otros enlaces relevantes (paper, blog, repo, demo) en la información disponible.
