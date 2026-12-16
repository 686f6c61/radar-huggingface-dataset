# kaiwen2/antant

## Resumen

`kaiwen2/antant` es un repositorio de checkpoints de políticas de control para robótica, no un modelo de lenguaje. Lo publica el usuario `kaiwen2` bajo licencia Apache 2.0 y contiene políticas entrenadas mediante refuerzo (reinforcement learning) para tareas de manipulación diestra con un sistema compuesto por una mano robótica Wuji Hand 2.2 de 20 grados de libertad (DoF) y un brazo Franka FR3 de 7 DoF, lo que suma 27 DoF de actuación. La tarea concreta es el almacenamiento y la manipulación de un borrador de pizarra (whiteboard marker-eraser).

El repositorio se organiza en torno a la versión `policy-1124` e incluye pesos en formato ONNX (`policy.onnx`), un actor en PyTorch (`actor_only.pt`), checkpoints completos (`model_*.pt`), ficheros `config.json` y parámetros YAML. La propuesta técnica central es el entrenamiento sim-to-real con políticas "reference-free" (sin trayectoria de referencia en el despliegue) y robustez frente a perturbaciones de dominio, oclusiones y retrasos de sensores, con énfasis en el uso de corrientes de motor como observación adicional.

Es relevante ahora porque documenta métricas de supervivencia y precisión bajo condiciones de dominio aleatorizado (DR) y fuera de distribución (OOD), incluyendo comparativas entre políticas con y sin observación de corriente y con y sin referencia, lo que permite evaluar de forma cuantitativa la transferencia de simulación a realidad en manipulación diestra de alta dimensionalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control por reinforcement learning (actor; arquitectura interna no disponible) |
| Parametros totales | no disponible (tamaño del repo: 0,6 GB; ONNX ~4-6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`), PyTorch (`actor_only.pt`, `model_*.pt`), configuración JSON y YAML |

## Arquitectura y entrenamiento

El repositorio agrupa políticas entrenadas con aprendizaje por refuerzo para un sistema de 27 DoF (Wuji Hand 2.2 con 20 DoF más Franka FR3 con 7 DoF). La model card distingue tres familias: políticas SimToolReal "reference-free" (`WujiHand2_MarkerEraser_STR_E`), políticas de seguimiento de referencia endurecidas para sim-to-real (`WujiHand2_MarkerEraser_S3_E` sobre `e2.npz`) y baselines heredados de la Sprint 3. Las variantes indican el número de entradas y salidas del actor, por ejemplo 397 → 27, 317 → 27, 889 → 20 y 809 → 20, lo que sugiere observaciones de alta dimensionalidad que incluyen estado del robot, objetivos de hover y, en algunas variantes, corrientes de motor (`motor_obs=s2r`).

El entrenamiento emplea aleatorización de dominio (DR) en tres niveles denominados D0, D1 y D2, junto con escenarios OOD específicos como guante rígido (`S3_glove`), retraso de 40-60 ms (`S7`), deslizamiento a 0,15 m/s, corriente severamente degradada (`C1_severe_OOD`), sensor de corriente muerto (`C2_dead`) y oclusión tras la recogida (`blind_after_pick`). Se mencionan además componentes como `finger_lag=2,10` y un "V3 decoupled hover-goal", aunque no se detalla la arquitectura de red ni el algoritmo de RL (PPO, SAC, etc.) en la información disponible.

## Capacidades

- Control de manipulación diestra de 27 DoF sobre mano Wuji Hand 2.2 y brazo Franka FR3.
- Ejecución de la tarea de almacenamiento y manipulación de borrador de pizarra (`MarkerEraser`).
- Políticas reference-free: ejecución sin trayectoria de referencia en el despliegue (`str_e2_s2rcurrent`, `str_e2_nocurrent`, `str_e2_blind_s2rcurrent`).
- Políticas de seguimiento de referencia endurecidas para sim-to-real (`s4_e2_s2rcurrent`, `s4_e2_nocurrent`, `s4_e2_blind_s2rcurrent`).
- Uso opcional de corrientes de motor como observación (`motor_obs=s2r`) para mejorar robustez y precisión de asentamiento.
- Operación bajo oclusión tras la recogida (`blind_after_pick`) en variantes específicas.
- Asignación autónoma de roles entre dedos (anular, meñique, palma) manteniendo libres pulgar, índice y medio en la política `str_e2_s2rcurrent`.
- Exportación a ONNX para PC de control en tiempo real sin dependencia de PyTorch.

## Casos de uso

- Control en tiempo real en PC sin PyTorch: la exportación ONNX (~4-6 MB) permite desplegar la política en un PC de control con latencia baja y sin el stack de entrenamiento, usando el modo `--mode onnx` del script de descarga.
- Manipulación diestra de objetos con mano de 20 DoF: la política `str_e2_s2rcurrent` gestiona la colocación y el asentamiento del borrador con precisión de asentamiento de cinco dedos por debajo de 15 mm en el 51-66 % de los episodios según el nivel de DR, adecuada para tareas de pick-and-place con manos antropomórficas.
- Recuperación ante oclusiones de cámara: las variantes `blind_after_pick` mantienen una supervivencia del 88,5 % en D2 sin visión tras la recogida, útiles en celdas donde el objeto queda oculto por la propia mano o el brazo.
- Robótica con sensores ruidosos o retrasados: la variante `str_e2_s2rcurrent` mantiene un 94,1 % de supervivencia con retraso de 40-60 ms (`S7`) y un 80,5 % con guante rígido OOD, lo que la hace apta para hardware real con latencias de bus no ideales.
- Evaluación comparativa de técnicas sim-to-real: el repositorio incluye pares con y sin corriente y con y sin referencia, lo que permite medir el efecto de cada componente (por ejemplo, +51 % relativo en asentamiento ciego al añadir corrientes).
- Integración en pipelines de investigación en RL robótico: los checkpoints `model_*.pt`, `actor_only.pt`, `config.json` y `params/*.yaml` permiten reanudar entrenamiento o hacer fine-tuning sobre la tarea `MarkerEraser`.
- Despliegue en configuraciones de brazo más mano: las políticas de 20 salidas (`s4_e2_*`) y de 27 salidas (`str_e2_*`) cubren distintos espacios de acción según se controle solo la mano o mano y brazo conjuntamente.

## Benchmarks y rendimiento

Los datos disponibles son métricas de supervivencia y precisión de la model card, no benchmarks de modelos de lenguaje.

| Política | Entradas → salidas | D0 | D1 | D2 | Otras métricas |
|---|---|---|---|---|---|
| `str_e2_s2rcurrent` | 397 → 27 | 99,4 % | 99,2 % | 92,8 % | Lift 99,0/99,2/92,2 %; hover 55,4-56,5 mm; `S3_glove` 80,5 %; `S7` 94,1 %; slip 92,4 % |
| `str_e2_nocurrent` | 317 → 27 | 98,4 % | 98,2 % | 93,0 % | Asentamiento <15 mm 66,2/65,8/51,4 % (p50 13,6-14,4 mm); `S3_glove` 65,2 % |
| `str_e2_blind_s2rcurrent` | 397 → 27 | — | — | 88,5 % (blind) | Asentamiento <15 mm 30,7 % (p50 18,0 mm); +51 % relativo con corrientes |
| `s4_e2_s2rcurrent` | 889 → 20 | 97,9 % | 97,3 % | 85,5 % | `stage_all` 35,7/33,4/16,4 %; `C1_severe_OOD` 87,7 %; `C2_dead` 85,7 % |
| `s4_e2_nocurrent` | 809 → 20 | 97,5 % | 97,3 % | 88,3 % | — |
| `s4_e2_blind_s2rcurrent` | 889 → 20 | — | — | — | +8,2/+7,7 pp en D0/D1; +5,1 pp y 2,0× stage_all en D2 blind; +12,3 pp heavy; +9,4 pp en S7 |

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. El tamaño del checkpoint ONNX (~4-6 MB) indica que la política cabe holgadamente en cualquier GPU consumer, aunque no se publican mediciones.
- GPU recomendadas: no disponibles. Por el tamaño del modelo, cualquier GPU con soporte ONNX Runtime sería suficiente; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU consumer: sí, por el tamaño del artefacto ONNX, aunque no se documenta latencia medida.
- Opciones de despliegue: ONNX Runtime en PC de control en tiempo real (modo `--mode onnx`) y PyTorch para carga de `actor_only.pt` o `model_*.pt`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otras políticas de manipulación diestra en la información disponible. Dentro del propio repositorio, la comparación relevante es entre variantes:

| Variante | Referencia | Corrientes | Salidas | D0/D1/D2 |
|---|---|---|---|---|
| `str_e2_s2rcurrent` | No | Sí | 27 | 99,4/99,2/92,8 % |
| `str_e2_nocurrent` | No | No | 27 | 98,4/98,2/93,0 % |
| `s4_e2_s2rcurrent` | Sí | Sí | 20 | 97,9/97,3/85,5 % |
| `s4_e2_nocurrent` | Sí | No | 20 | 97,5/97,3/88,3 % |

## Limitaciones y advertencias

- El repositorio no contiene un modelo de lenguaje: no tiene capacidades de generación de texto, código ni multilingües, por lo que las filas de idiomas, contexto y cuantización no aplican.
- Las métricas publicadas provienen del propio autor y no se han verificado de forma independiente; los números de supervivencia corresponden a condiciones de simulación con DR y escenarios OOD definidos, no a despliegues reales documentados.
- La tarea está acotada a `MarkerEraser` con Wuji Hand 2.2 y Franka FR3; no se garantiza generalización a otros objetos, manos o brazos.
- La arquitectura de red, el algoritmo de RL y los detalles del dataset de entrenamiento no están disponibles, lo que dificulta la reproducibilidad.
- El número de descargas y likes es 0 y el repositorio es reciente (creado el 2026-11-28), sin evidencia de uso en producción.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las dependencias del código de descarga y de los parámetros YAML incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/kaiwen2/antant
