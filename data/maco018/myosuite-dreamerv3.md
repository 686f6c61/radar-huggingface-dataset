# maco018/myosuite-dreamerv3

## Resumen

`maco018/myosuite-dreamerv3` es un conjunto de checkpoints del agente de aprendizaje por refuerzo basado en modelos del mundo DreamerV3 (variante `size12m`, en torno a 10 millones de parametros) entrenados sobre entornos biomecanicos de MyoSuite (modelos musculoesqueleticos en MuJoCo). Lo publica el usuario `maco018` como artefacto de la integracion de DreamerV3 en MyoSuite (`MyoHub/myosuite#903`, directorio `training/dreamerv3/`), en su version `v0.2.0`.

El paquete resuelve un problema practico: permitir evaluar y desplegar politicas entrenadas con DreamerV3 sin depender de JAX ni del codigo original de `dreamerv3`. Para ello exporta cada politica como ONNX con estado (junto a un manifiesto de despliegue fisico de MyoSuite) y como TorchScript, ademas de conservar el modelo del mundo nativo para reentrenamiento. El repositorio ocupa 2,4 GB y cubre tres tareas: `myoElbowPose1D6MRandom-v0`, `myoHandPoseRandom-v0` y `myoLegWalk-v0`.

Es relevante ahora porque demuestra que un agente de mundo latente de ~10M de parametros puede igualar o superar a un PPO de RSL-RL en `mjlab` con presupuestos de pasos muy inferiores (por ejemplo, 36.864 pasos frente a los ~2.500 millones que cita la model card para el baseline PPO de MyoSuite en `myoHandPoseRandom-v0`), y porque ofrece artefactos de inferencia deterministas en CPU listos para produccion y control biomecanico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DreamerV3 `size12m` (modelo del mundo latente recurrente + actor-critico) |
| Parametros totales | ~10M (variante `size12m`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica recurrente con estado; `horizon=100` en el entrenamiento de `myoHandPoseRandom-v0`) |
| Tipos de cuantizacion | no disponible (artefactos ONNX y TorchScript en precision nativa) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con estado (`seed*.onnx` + `seed*.onnx.manifest.json`), TorchScript (`seed*.pt`) y checkpoint nativo DreamerV3 (`seed*_ckpt/{agent.pkl, policy_meta.json, config.yaml}`) |

## Arquitectura y entrenamiento

DreamerV3 es un agente de aprendizaje por refuerzo basado en modelos del mundo: aprende una representacion latente del entorno (modelo de transicion, recompensa y reconstruccion) y entrena actor y critico sobre imaginacion generada por ese modelo. La variante `size12m` ronda los 10M de parametros. En este paquete se entrenaron politicas para tres entornos de MyoSuite con `mjlab` (MuJoCo Warp) sobre una NVIDIA GeForce RTX 5090, y se evaluaron de forma determinista en CPU con `myosuite.make_env`.

Los entrenamientos mas largos documentados son `myoHandPoseRandom-v0` (6,2M pasos de entorno, ~1,55M actualizaciones de gradiente, ~8,7 h, `train_ratio=256`, `horizon=100`, `std` acotada a `[0.02, 0.15]`, `actent=0.0`) y `myoLegWalk-v0` (6,0M pasos, ~750k actualizaciones, ~8,6 h, `train_ratio=256`, `imag_length=25`, `std` acotada a `[0.02, 0.12]`). La version `v0.2.0` corrige el mapeo de rangos de accion `[0, 1]` entre `mjlab` y el gemelo de MyoSuite, y la evaluacion en memoria con `silu`. Los entornos `myoElbowPose1D6MRandom-v0` se entrenaron con 36.864 pasos. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, por no tratarse de un modelo generativo de texto.

## Capacidades

- Control motor biomecanico en entornos musculoesqueleticos de MyoSuite: pose de codo (`myoElbowPose1D6MRandom-v0`, 6 musculos, 9 dimensiones de observacion), pose de mano (`myoHandPoseRandom-v0`, 39 musculos, 108 observaciones) y marcha (`myoLegWalk-v0`, 80 musculos, 403 observaciones).
- Inferencia determinista en CPU con `onnxruntime`, sin necesidad de JAX ni de `dreamerv3`.
- Politica recurrente con estado exportada (ONNX con estado y TorchScript independiente).
- Reentrenamiento y ajuste fino a partir del modelo del mundo nativo (`agent.pkl`, `policy_meta.json`, `config.yaml`), excluyendo `replay.pkl`.
- Soporte de la variante con fatiga muscular (`--feature fatigue`) en `myoElbowPose1D6MRandom-v0`.
- No dispone de generacion de texto, codigo, matematicas, vision, tool calling, agentes multi-paso ni capacidades multilingues; no es un modelo de lenguaje.

## Casos de uso

- Control de protesis y exoesqueletos simulados: la politica ONNX de `myoHandPoseRandom-v0` puede ejecutarse en CPU dentro de un bucle de simulacion para probar estrategias de agarre y pose antes de transferir a hardware, gracias a su inferencia determinista y sin dependencias de JAX.
- Investigacion en biomecanica computacional: evaluar de forma reproducible el efecto de la fatiga muscular (`--feature fatigue`) en el control de codo con `myoElbowPose1D6MRandom-v0`, comparando retornos y tasas de exito entre semillas.
- Benchmark de algoritmos de RL: usar los checkpoints y los registros de benchmark como referencia frente a PPO de RSL-RL en `mjlab` con presupuestos de pasos equivalentes (36.864 pasos en codo, 294.912 en mano, 196.608 en marcha).
- Simulacion de marcha y equilibrio: `myoLegWalk-v0` mantiene la bipedestacion durante 1.000 pasos (10 s) en CPU con retorno 9.961,76, util como politica base para estudios de estabilidad y perturbaciones (`reset_type='random'`).
- Despliegue ligero en entornos sin GPU: al exportarse a ONNX con estado y a TorchScript, las politicas pueden integrarse en servicios o pipelines de evaluacion en CPU sin instalar el stack de entrenamiento.
- Reentrenamiento y ajuste fino: el checkpoint nativo de DreamerV3 permite continuar el entrenamiento o adaptar el modelo del mundo a nuevas condiciones de la tarea sin partir de cero.
- Docencia y reproduccion de resultados: el paquete incluye manifiestos de despliegue fisico y registros de benchmark que facilitan reproducir las cifras publicadas en la model card.

## Benchmarks y rendimiento

Resultados de evaluacion zero-shot en CPU con `myosuite.make_env` (version `v0.2.0`):

| Tarea (`env_id`) | Pasos de entorno | Retorno CPU | Longitud de episodio | Tasa de exito |
|---|---:|---:|---:|---:|
| `myoElbowPose1D6MRandom-v0` | 36.864 | 735,71 ± 24,86 | 100,0 / 100 | 100,0 ± 0,0 % |
| `myoElbowPose1D6MRandom-v0` (`--feature fatigue`) | 36.864 | 732,57 ± 18,91 | 100,0 / 100 | 100,0 ± 0,0 % |
| `myoHandPoseRandom-v0` (`seed0`, ejecucion larga) | 6.200.000 (1,55M actualizaciones) | +100,03 ± 135,92 (+115,11 en validacion) | 100,0 / 100 | 18,8 % any / 15,6 % final (25,0 % en validacion) |
| `myoLegWalk-v0` (`seed0`, ejecucion larga) | 6.000.000 (750k actualizaciones) | 9.961,76 | 1.000,0 / 1.000 | 0,0 % (equilibrio erguido 10 s; por debajo del objetivo de 1,2 ± 0,5 m/s) |

Comparativa con presupuesto equivalente frente a PPO de RSL-RL en `mjlab` (semillas 0, 1 y 2):

| Tarea (`env_id`) | Pasos de entorno | DreamerV3 (size12m) retorno CPU | DreamerV3 resuelto | PPO (mjlab) retorno CPU | PPO resuelto |
|---|---:|---:|---:|---:|---:|
| `myoElbowPose1D6MRandom-v0` | 36.864 | 735,71 ± 24,86 | 100,0 ± 0,0 % | 281,25 ± 121,26 | 75,0 ± 8,2 % |
| `myoElbowPose1D6MRandom-v0` (`--feature fatigue`) | 36.864 | 732,57 ± 18,91 | 100,0 ± 0,0 % | 226,56 ± 11,51 | 66,7 ± 2,4 % |
| `myoHandPoseRandom-v0` | 294.912 | -276,76 ± 15,28 | 0,0 ± 0,0 % | -300,81 ± 2,56 | 0,0 ± 0,0 % |
| `myoLegWalk-v0` | 196.608 | 231,43 ± 41,67 | 0,0 ± 0,0 % | 211,49 ± 15,11 | 0,0 ± 0,0 % |

Datos adicionales de la model card: en `myoLegWalk-v0`, la version `v0.2.0` obtiene 9.961,8 de retorno frente a 231,4 en `v0.1.0`; con 16 arranques perturbados (`reset_type='random'`) el retorno medio es 4.130,9 y la supervivencia a 1.000 pasos es del 38 %. En `myoHandPoseRandom-v0`, la version `v0.1.0` daba -276,8 con 0 % resuelto. Como referencia, el baseline PPO de MyoSuite alcanza un 35,9 % tras ~2.500 millones de pasos.

## Requisitos de hardware

- Inferencia en CPU: las politicas ONNX con estado y TorchScript estan pensadas para ejecutarse en `onnxruntime` sobre CPU sin JAX; el coste por paso es bajo dado el tamano de ~10M de parametros, aunque no se publican cifras de latencia ni throughput.
- Entrenamiento: los entrenamientos documentados se realizaron en una NVIDIA GeForce RTX 5090 con `mjlab` (MuJoCo Warp), en torno a 8,6-8,7 h para las ejecuciones largas de 6M de pasos.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible; el entrenamiento de referencia uso una RTX 5090.
- Compatibilidad con GPU de consumo: el entrenamiento cabe en una GPU de consumo de gama alta (RTX 5090); la inferencia esta orientada a CPU.
- Opciones de despliegue: `onnxruntime` (ONNX con estado), `torch.jit.load` (TorchScript) y el stack nativo de DreamerV3 para reentrenamiento. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento en MyoSuite | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DreamerV3 `size12m` (este paquete) | ~10M | `horizon=100` en `myoHandPoseRandom-v0`; politica recurrente con estado | Codo: 735,71 (100 % resuelto) en 36.864 pasos; mano: +100,03 (18,8 % any) en 6,2M pasos; marcha: 9.961,76 en 6M pasos | Apache 2.0 | ONNX, TorchScript y checkpoint nativo en Hugging Face |
| PPO de RSL-RL en `mjlab` | no disponible | no disponible | Codo: 281,25 (75,0 %) en 36.864 pasos; mano: -300,81 (0 %) en 294.912 pasos; marcha: 211,49 (0 %) en 196.608 pasos | no disponible | integrado en `mjlab` |
| PPO baseline de MyoSuite | no disponible | no disponible | 35,9 % resuelto en `myoHandPoseRandom-v0` tras ~2.500 millones de pasos | no disponible | incluido en MyoSuite |

No se dispone de datos de otros agentes de mundo latente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales, y no tiene capacidades multilingues.
- Las politicas estan especializadas por tarea y entorno (`env_id`); no se documenta generalizacion zero-shot a entornos distintos de los entrenados.
- En `myoHandPoseRandom-v0` la tasa de exito es del 18,8 % any / 15,6 % final (25,0 % en validacion) con 64 semillas retenidas; el retorno tiene una desviacion alta (+100,03 ± 135,92).
- En `myoLegWalk-v0` la tasa de exito es del 0,0 % porque la velocidad queda por debajo del objetivo de 1,2 ± 0,5 m/s, aunque mantiene el equilibrio erguido 10 s; con arranques aleatorios la supervivencia a 1.000 pasos baja al 38 %.
- Los checkpoints `seed1` y `seed2` de marcha de la version `v0.1.0` fueron retirados tras corregir el mapeo de rangos de accion; hay que usar los artefactos de `v0.2.0`.
- El checkpoint nativo excluye `replay.pkl`, por lo que no se puede reanudar el entrenamiento exactamente desde el buffer de experiencia original.
- La licencia Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia; no se documentan restricciones adicionales en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.
- No se publican datos de sesgos, alucinacion ni latencia; al tratarse de un agente de control, los riesgos se centran en fallos de politica y en la similitud entre simulacion y realidad fisica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/maco018/myosuite-dreamerv3
- Pull request de MyoSuite con la integracion de DreamerV3: https://github.com/MyoHub/myosuite/pull/903
- Repositorio MyoSuite: https://github.com/MyoHub/myosuite
- `mjlab` (MuJoCo Warp): no disponible en la informacion proporcionada como enlace directo
- Paper de DreamerV3: no disponible en la informacion proporcionada como enlace directo
