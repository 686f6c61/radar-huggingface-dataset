# diasAiMaster/unitree-g1-dance-from-video

## Resumen

`unitree-g1-dance-from-video` es una política de seguimiento de movimiento (motion tracking) para el robot humanoide Unitree G1 de 29 grados de libertad, desarrollada por diasAiMaster. El modelo permite que el G1 ejecute una coreografía completa de 3 minutos y 47 segundos aprendida a partir de un único vídeo de baja resolución (320×240) del conocido clip viral del cantante kazajo Kairat Nurtas. No es un modelo de lenguaje, sino una política de aprendizaje por refuerzo (PPO) entrenada en simulación con mjlab y MuJoCo.

La relevancia técnica reside en el pipeline completo: extracción de pose 3D humana con GVHMR (formato SMPL), retargeting a la cinemática del G1 con GMR, limpieza de la trayectoria y entrenamiento de una política de tracking con PPO en 4096 robots paralelos. El resultado es un fichero ONNX desplegable sobre el controlador `g1_ctrl` de Unitree, con la misma lógica de observaciones y acciones que el estado Mimic oficial.

El modelo se publica bajo licencia MIT y está pensado para investigación en robótica humanoide, no para producción. Solo se ha validado en simulación (sim2sim en MuJoCo sobre CPU), y el propio autor advierte de que algunos movimientos alcanzan los límites de par articular.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con PPO (rsl-rl) para seguimiento de movimiento; no es un transformer ni un modelo de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control por paso de tiempo, no modelo de contexto) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX y checkpoint PyTorch (.pt) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | ONNX (`policy/policy.onnx`) y PyTorch checkpoint (`policy/model_23997.pt`) |

## Arquitectura y entrenamiento

La política se entrena con PPO dentro del framework `unitree_rl_mjlab` (commit `f954f6e`), en la tarea `Unitree-G1-Tracking-No-State-Estimation`, con 4096 robots paralelos en la fase inicial y 2048 en el ajuste fino. El objetivo es replicar una trayectoria de referencia de 227 segundos a 50 fps (fichero `motion/kairat_v2.npz`, también en CSV a 30 fps) sobre el G1 de 29 DoF, sin estimación de estado.

El pipeline de datos parte de un vídeo de 320×240: GVHMR extrae pose 3D humana en formato SMPL, GMR hace el retargeting a la cinemática del G1, se limpia la trayectoria y se usa como referencia de recompensa. La versión publicada es la v3 (iteración 23997), que añade recompensas separadas para brazos/torso y piernas respecto a las versiones v1 y v2, lo que reduce el error articular medio de 0,102 rad a 0,069 rad. No se documenta el tamaño de la red neuronal ni el número de capas.

## Capacidades

- Seguimiento de movimiento (motion tracking) de una coreografía completa de 227 segundos sobre el Unitree G1 de 29 DoF.
- Control de articulaciones con la misma lógica de observaciones y acciones que el estado Mimic de `g1_ctrl` de Unitree.
- Robustez ante empujes aleatorios: 0 caídas registradas en simulación con perturbaciones.
- Despliegue vía ONNX y checkpoint PyTorch para ajuste fino adicional.
- Integración con el FSM de `g1_ctrl` mediante el estado `Mimic_Kairat` y `config.yaml.with_kairat`.
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso; es exclusivamente una política de control motor.

## Casos de uso

- Investigación en aprendizaje por refuerzo para humanoides: sirve como referencia reproducible de un pipeline completo vídeo → pose 3D → retargeting → PPO → ONNX, útil para comparar métodos de tracking.
- Validación sim2sim en MuJoCo: permite probar la política en CPU sin hardware real, verificando errores articulares por grupo (brazos 0,050 rad, piernas 0,095 rad, torso 0,054 rad).
- Base para ajuste fino con nuevos movimientos: el checkpoint `model_23997.pt` y los configs en `policy/params/` permiten reentrenar sobre otras trayectorias con 2048 robots paralelos.
- Demostraciones de robótica humanoide en ferias o vídeos: la coreografía completa de casi 4 minutos es un caso vistoso para mostrar capacidades de imitación desde vídeo.
- Estudio de límites de par articular: el autor señala que algunos movimientos alcanzan los límites de torque en simulación, lo que convierte la política en un banco de pruebas para análisis de esfuerzos y temperaturas de motor.
- Integración en el stack de control de Unitree: el directorio `deploy/` se copia directamente en `unitree_rl_mjlab/deploy/robots/g1/config/policy/mimic/kairat/` y se activa con el mando remoto (Velocity → `RB + X` inicia el baile).
- Referencia para retargeting de vídeo a robot: el pipeline GVHMR + GMR + limpieza es reutilizable para otras fuentes de vídeo y otros humanoides.

## Benchmarks y rendimiento

Resultados de sim2sim en MuJoCo sobre CPU con la coreografía completa (227 s):

| Version | Iteracion | Cambio | Error articular medio (rad) | Brazos | Piernas | Torso | Caidas (con empujes) |
|---|---|---|---|---|---|---|---|
| v1 | 11999 | tracking base | 0,102 | 0,106 | 0,106 | 0,067 | 0 (0) |
| v2 | 19998 | recompensas mas estrictas, movimiento menos suavizado | 0,084 | 0,079 | 0,095 | 0,059 | 0 (0) |
| v3 (este modelo) | 23997 | recompensas separadas para brazos/torso y piernas | 0,069 | 0,050 | 0,095 | 0,054 | 0 (0) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- Inferencia en simulación: el autor reporta ejecución sim2sim en MuJoCo sobre CPU sin GPU dedicada, con la política en ONNX.
- VRAM estimada: no disponible; el repositorio ocupa 0,0 GB y los pesos son ligeros, pero no se documenta el tamaño exacto de la red.
- GPU recomendadas: no disponible. El entrenamiento con 4096 robots paralelos en mjlab/MuJoCo requiere presumiblemente GPU de datacenter (A100/H100), pero el autor no especifica el hardware usado.
- Cabe en GPU de consumo: no confirmado; la inferencia en CPU ya es viable en simulación.
- Opciones de despliegue: runtime ONNX para la política, MuJoCo para sim2sim, `g1_ctrl` de Unitree para el robot real, y `unitree_rl_mjlab` para reentrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Robot | Contexto / duracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unitree-g1-dance-from-video (este) | Política PPO de motion tracking | Unitree G1 (29 DoF) | Coreografia de 227 s | MIT | Hugging Face + GitHub |
| unitree-go2-walk-flat-isaaclab | Política de locomocion | Unitree Go2 | Marcha plana | no disponible | Hugging Face (mismo autor) |
| unitree-go2-walk-rough-isaaclab | Política de locomocion | Unitree Go2 | Terreno irregular | no disponible | Hugging Face (mismo autor) |

No se dispone de datos de otros modelos comparables de tracking de baile en G1 en la información proporcionada.

## Limitaciones y advertencias

- Solo probado en simulación: el autor indica explícitamente "Tested in simulation only"; no hay validación en hardware real.
- Límites de par: algunos movimientos alcanzan los límites de torque articular en simulación; se recomienda arrancar con el robot colgado de un gantry y vigilar las temperaturas de motor.
- Dependencia de la trayectoria: la política está entrenada para una coreografía concreta; no generaliza a otros movimientos sin reentrenamiento.
- Datos fuente no incluidos: el vídeo original y los resultados SMPL no se distribuyen en el repositorio.
- Procedencia del movimiento: la trayectoria deriva de un vídeo público y se comparte solo para investigación, aunque la licencia declarada sea MIT.
- Sin estimación de estado: la tarea se entrena como `No-State-Estimation`, lo que limita la robustez ante perturbaciones no modeladas en simulación.
- Sin capacidades de lenguaje ni visión: no es aplicable a tareas de NLP; cualquier uso fuera de robótica humanoide queda fuera de su ámbito.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/diasAiMaster/unitree-g1-dance-from-video
- GitHub del proyecto: https://github.com/diaskabdualiev/g1-dance-from-video
- Framework de entrenamiento unitree_rl_mjlab: https://github.com/unitreerobotics/unitree_rl_mjlab
- Modelo relacionado (Go2 flat): https://huggingface.co/diasAiMaster/unitree-go2-walk-flat-isaaclab
- Modelo relacionado (Go2 rough): https://huggingface.co/diasAiMaster/unitree-go2-walk-rough-isaaclab
