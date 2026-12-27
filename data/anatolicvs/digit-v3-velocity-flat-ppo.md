# anatolicvs/digit-v3-velocity-flat-ppo

## Resumen

`digit-v3-velocity-flat-ppo` es un repositorio de un unico checkpoint de politica de locomocion para el robot humanoide Digit V3 entrenado en simulacion. Lo publica el usuario anatolicvs y contiene un agente PPO (Proximal Policy Optimization) capaz de generar comandos de velocidad en el plano (velocidad hacia delante, velocidad lateral y velocidad de giro) y traducirlos en 20 acciones de control a 50 Hz sobre terreno plano.

El modelo relevante aqui es una red MLP de 84 entradas y 20 salidas con capas ocultas de 128, 128 y 128 neuronas, entrenada con la libreria `rsl_rl` sobre la tarea `Mjlab-Velocity-Flat-Digit-V3` en MuJoCo Warp. El entrenamiento se realizo con 2.048 mundos paralelos, 12.000 iteraciones y 589.824.000 pasos de entorno en una sola GPU NVIDIA H200, con un tiempo total de 2 horas y 42 minutos.

Su interes practico reside en que el actor se exporta a ONNX con los pasos de preprocesado de observaciones y postprocesado de acciones integrados en un unico grafo, lo que permite ejecutar la politica en produccion desde C++ sin dependencia de PyTorch. Los informes incluidos en `onnx_check/` verifican una discrepancia maxima de accion de 7,6e-06 frente a la politica original y una coincidencia exacta de retorno (34,1335 en ambos casos) en bucle cerrado, lo que aporta evidencia de fidelidad de la exportacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (84 -> 128 -> 128 -> 128 -> 20) con actor y critico separados en entrenamiento; solo el actor se exporta a ONNX |
| Parametros totales | No disponible explicitamente; el checkpoint completo pesa 1,1 MB (incluye actor, critico y estado del optimizador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; el modelo opera por ciclo de control con 84 entradas y estados de memoria recurrentes de 20 elementos |
| Tipos de cuantizacion | No disponible; el modelo se distribuye en float32 (tensor(float) en el grafo ONNX) |
| Idiomas soportados | No aplica (modelo de control robotico, no de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch `.pt` (pickle, requiere `weights_only=True`) y ONNX (`digit_v3_flat_policy.onnx` con actor y codificacion integrados) |

## Arquitectura y entrenamiento

La politica es un perceptron multicapa de 84 entradas, tres capas ocultas de 128 neuronas y 20 salidas. Las 84 entradas combinan: contador de ciclo de control (`ctx.step_count`), comando de velocidad (`cmd.se2_velocity.twist`, 3 valores), orientacion del torso en forma de cuaternion (4 valores), posiciones y velocidades articulares (26 + 26 valores), lecturas de IMU lineal y angular (6 valores) y dos estados de memoria de 20 elementos cada uno que realimentan la salida del ciclo anterior. La salida `output.joint_targets.robot.joint_pos.pos` contiene las 20 acciones de control a 50 Hz (el robot Digit V3 tiene 26 articulaciones; el numero de acciones efectivas segun el checkpoint es 20, segun indica la model card).

El entrenamiento se realizo con PPO de `rsl_rl` sobre el codigo `nguyenvchuong/mjlab-agility` (fork de mjlab, commit `c6be1fb`), usando MuJoCo Warp 1.12.0 y MuJoCo 3.5.0 en una sola GPU NVIDIA H200. Se ejecutaron 2.048 mundos paralelos durante 12.000 iteraciones de 24 pasos por mundo (589.824.000 pasos de entorno), con semilla 42 y sin datos externos ni modelo base previo. No se aplico RLHF ni DPO; la recompensa es la recompensa de la tarea de seguimiento de velocidad definida en el entorno.

Los ultimos valores registrados en `training_metrics.csv` (iteracion 11999) fueron: recompensa media de episodio 41,98, longitud media de episodio 982,8 pasos, error de velocidad en el plano 0,409, error de velocidad de giro 1,026 y tasa de terminacion por caida 0,042.

## Capacidades

- Seguimiento de comandos de velocidad en el plano: interpreta velocidad longitudinal, lateral y velocidad de giro y genera acciones coordinadas de las extremidades inferiores a 50 Hz.
- Locomocion bipeda estable sobre terreno plano con politica reactiva a partir de IMU y estado articular.
- Ejecucion autonoma en bucle cerrado desde un grafo ONNX con estados de memoria realimentados entre ciclos.
- Exportacion a ONNX con codificacion de observaciones y postprocesado de acciones integrados, sin dependencia de PyTorch en inferencia.
- Compatibilidad con ejecucion en C++ (verificado con 100 ciclos y diferencia maxima de 5,0e-05).
- Inferencia en CPU mediante ONNX Runtime (`CPUExecutionProvider`), sin necesidad de GPU.
- No soporta vision, audio, lenguaje natural ni tool calling: es exclusivamente un controlador motor.

## Casos de uso

- Simulacion y evaluacion de locomocion en MuJoCo: cargar `digit_v3_flat_policy.onnx` en un entorno de simulacion para comparar trayectorias de referencia con el comportamiento de la politica antes de transferirla a otros entornos, gracias a que solo requiere ONNX Runtime y `numpy`.
- Integracion en un controlador C++ de tiempo real: el informe `cpp_loopback_report.json` valida 100 ciclos con diferencia maxima de 5,0e-05 frente a Python, lo que permite desplegar la politica en un nodo de control escrito en C++ en la vecindad del robot sin usar Python.
- Banchmark interno de terminacion por caida: con una tasa de 0,042 en el ultimo registro, el modelo puede usarse como linea base para medir el efecto de perturbaciones (empujones, cambios de friccion) sobre la estabilidad de la politica.
- Generacion de comandos de marcha en un sistema de planificacion jerarquico: un planificador de alto nivel puede emitir consignas de velocidad `(vx, vy, yaw_rate)` a 50 Hz y la politica se encarga del control articular de bajo nivel, manteniendo la interfaz en un contrato pequeno de 3 valores.
- Estudio de transferencia sim-a-real: el repositorio proporciona metricas de error de seguimiento (0,409 en velocidad lineal, 1,026 en velocidad de giro) que sirven como referencia para cuantificar la degradacion que se produce al llevar la politica a un Digit V3 fisico, dado que no existen aun pruebas en robot real.
- Docencia e investigacion en aprendizaje por refuerzo aplicado a robotica: el paquete incluye `params/agent.yaml`, `params/env.yaml` y `training_metrics.csv`, de modo que se puede reproducir el entrenamiento con PPO y `rsl_rl` sobre el mismo entorno y semilla 42.
- Validacion de pipelines de exportacion ONNX a PyTorch: los informes de `onnx_check/` constituyen un ejemplo practico de verificacion de equivalencia entre grafo exportado y politica de referencia para proyectos de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es de lenguaje. Los datos de rendimiento disponibles son las metricas de entrenamiento y de verificacion de exportacion.

| Metrica | Valor | Fuente |
|---|---|---|
| Recompensa media de episodio (iteracion 11999) | 41,98 | `Train/mean_reward` |
| Longitud media de episodio | 982,8 pasos | `Train/mean_episode_length` |
| Error de velocidad en el plano | 0,409 | `Metrics/twist/error_vel_xy` |
| Error de velocidad de giro | 1,026 | `Metrics/twist/error_vel_yaw` |
| Terminaciones por caida | 0,042 | `Episode_Termination/fell_over` |
| Diferencia maxima de pesos ONNX vs checkpoint | 0,0 (13 tensores) | `export_report.json` |
| Diferencia maxima de accion ONNX Runtime vs PyTorch (1.000 pasos) | 7,6e-06 (limite 1e-04) | `verify_report.json` |
| Retorno en bucle cerrado, 5 episodios de 500 pasos | 34,1335 vs 34,1335 | `verify_report.json` |
| Diferencia maxima en 100 ciclos C++ vs Python | 5,0e-05 (limite 1e-04) | `cpp_loopback_report.json` |

## Requisitos de hardware

- Entrenamiento: una sola GPU NVIDIA H200 durante 2 horas y 42 minutos con 2.048 mundos paralelos en MuJoCo Warp; el modelo en si es pequeno (1,1 MB), por lo que el coste dominante es la simulacion en paralelo, no la red.
- Inferencia: el grafo ONNX puede ejecutarse en CPU con `CPUExecutionProvider`; la red MLP de 84-128-128-128-20 tiene un coste de computo muy bajo (decenas de miles de FLOPs por paso).
- GPU recomendadas: no disponible en la informacion; por el tamano de la red, cualquier CPU moderna o GPU consumer es suficiente para inferencia.
- Cabida en GPU consumer: si, sin requisitos relevantes; el modelo se ejecuta incluso sin GPU.
- Opciones de despliegue: ONNX Runtime (Python y C++), con la politica empaquetada en `digit_v3_flat_policy.onnx`; el checkpoint `.pt` puede cargarse con PyTorch usando `weights_only=True`. No hay indicacion de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible numericamente; la politica ha sido disenada para ejecutarse a 50 Hz (20 ms por ciclo).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / interfaz | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anatolicvs/digit-v3-velocity-flat-ppo` | PPO para Digit V3 en terreno plano | MLP 84-128-128-128-20 | 84 entradas, 20 acciones a 50 Hz | Apache-2.0 | Hugging Face y Kaggle |
| `anatolicvs/g1-dex3-walking-policy` | Politica de locomocion con carga para G1 DEX3 | No disponible | No disponible | No disponible | Hugging Face (mencionado en la model card) |

No se dispone de otros modelos comparables de locomocion para Digit V3 en la informacion suministrada. La comparativa con el modelo G1 DEX3 es meramente referencial: la model card lo cita como "un humanoide que anda y lleva carga" y no aporta parametros, contexto ni metricas.

## Limitaciones y advertencias

- Una unica semilla (42): no hay dispersion entre ejecuciones, por lo que no puede evaluarse la robustez estadistica de la politica.
- Terreno plano exclusivamente: no se ha probado en escaleras, pendientes ni con empujones; no existe evidencia de recuperacion ante perturbaciones.
- Error de seguimiento elevado: el error de velocidad en el plano es 0,409 y el de giro 1,026 al final del entrenamiento, cifras que el autor califica explicitamente como no pequenas.
- Sin pruebas en robot real: todas las metricas provienen de simulacion; no hay validacion fisica en un Digit V3.
- Sin modelo de robot incluido: el repositorio no contiene el modelo de Digit V3; lo proporciona el codigo de entrenamiento y no se indica una licencia separada para esos ficheros.
- El SHA-256 del ONNX difiere del valor de los informes porque se elimino una ruta local de los metadatos del grafo; conviene tenerlo en cuenta si se verifica la integridad del fichero.
- El checkpoint `.pt` es un archivo pickle y debe cargarse con `weights_only=True` por seguridad.
- No hay riesgos de sesgo linguistico, alucinacion generativa ni contenido textual porque el modelo no procesa lenguaje; los riesgos son de control (caidas, seguimiento imperfecto de consignas) y de generalizacion fuera del dominio de simulacion.
- La licencia Apache-2.0 es permisiva para uso comercial de la politica, pero no cubre los ficheros del modelo de robot Digit V3, cuya licencia no esta declarada en el codigo de entrenamiento.

## Enlaces

- Hugging Face: <https://huggingface.co/anatolicvs/digit-v3-velocity-flat-ppo>
- Kaggle (mismos ficheros): <https://www.kaggle.com/models/aytacozkan/digit-v3-velocity-flat-ppo>
- Leccion y codigo: <https://github.com/anatolicvs/intelligentmachinevision/tree/main/integrations/exploy>
- Modelo comparable citado: <https://huggingface.co/anatolicvs/g1-dex3-walking-policy>
- Codigo de entrenamiento (fork de mjlab): `nguyenvchuong/mjlab-agility`, commit `c6be1fb` (sin URL directa en la informacion)
