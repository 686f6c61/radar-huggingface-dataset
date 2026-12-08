# anatolicvs/digit-v3-velocity-flat-ppo

## Resumen

Digit V3 velocity flat PPO es una política de locomoción para el robot humanoide Digit V3 entrenada íntegramente en simulación mediante aprendizaje por refuerzo. La publica el usuario anatolicvs en Hugging Face bajo licencia Apache-2.0. El modelo resuelve un problema acotado y bien definido: dado un comando de velocidad (velocidad de avance, velocidad lateral y velocidad de giro), generar 20 acciones articulares a 50 Hz para que el robot camine sobre terreno plano.

La política se entrena con PPO de la librería rsl-rl sobre el simulador MuJoCo Warp, usando el fork `mjlab-agility` del proyecto mjlab. La arquitectura es una MLP pequeña (84 entradas, tres capas ocultas de 128 y 20 salidas) que se exporta a ONNX, lo que facilita su integración en bucles de control en C++ o Python sin dependencia de PyTorch. El entrenamiento completo requirió 589,8 millones de pasos de entorno en una única GPU NVIDIA H200 durante 2 h 42 min.

Su relevancia es doble: por un lado, demuestra un flujo de trabajo reproducible de extremo a extremo (entrenamiento, exportación ONNX, verificación numérica contra PyTorch y bucle de control en C++); por otro, expone con transparencia sus métricas y limitaciones, incluyendo un error de seguimiento de velocidad no trivial (0,409 en el plano) y la ausencia total de validación en el robot físico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP (actor-crítico PPO); red actor 84-128-128-128-20 |
| Parametros totales | no disponible (checkpoint de 1,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; memoria recurrente de 20 valores por ciclo) |
| Tipos de cuantizacion | no disponible (exportación ONNX en float32) |
| Idiomas soportados | no aplica (modelo de robótica, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pt` (checkpoint PyTorch con actor, crítico, optimizador y estadísticas) y `.onnx` (actor exportado y actor con pre/postprocesado integrado) |

## Arquitectura y entrenamiento

La política es una red neuronal de tipo MLP con arquitectura actor-crítico. El actor recibe 84 números de observación (comando de velocidad twist de 3 dimensiones, orientación del torso como cuaternión de 4, posiciones y velocidades de 26 articulaciones, dos lecturas de IMU de 3 valores cada una, contador de ciclos y dos entradas de memoria de 20 valores que realimentan las salidas de memoria del ciclo anterior) y produce 20 acciones articulares. El checkpoint `model_11999.pt` contiene el actor con forma 84-128-128-128-20, el crítico, el estado del optimizador y las estadísticas de observación.

El entrenamiento emplea PPO de rsl-rl sobre la tarea `Mjlab-Velocity-Flat-Digit-V3` del fork `nguyenvchuong/mjlab-agility` (commit `c6be1fb`), con MuJoCo Warp como simulador (versiones fijadas de `mujoco` 3.5.0 y `warp-lang` 1.12.0). Se ejecutaron 2.048 mundos paralelos en una sola GPU H200, 12.000 iteraciones de 24 pasos por mundo (589.824.000 pasos de entorno), semilla 42 y sin cambios locales respecto a los valores por defecto de la tarea. No se usó conjunto de datos ni modelo base: el aprendizaje es puramente de simulación a política. El resultado se exporta a ONNX y se valida numéricamente contra la política PyTorch (diferencia máxima de acción de 7,6e-06 en 1.000 pasos registrados; retorno medio idéntico de 34,1335 en 5 episodios de 500 pasos en bucle cerrado).

## Capacidades

- Seguimiento de comandos de velocidad en el plano: velocidad de avance, velocidad lateral y tasa de giro, con salida de 20 acciones articulares a 50 Hz.
- Locomoción bípeda sobre terreno plano en simulación (sin escaleras, pendientes ni empujones en las pruebas).
- Memoria recurrente de un ciclo: dos entradas de 20 valores que reciben las salidas de memoria del ciclo anterior, lo que aporta cierta capacidad de estado interno.
- Exportación ONNX autocontenida (`digit_v3_flat_policy.onnx`) con el código de observación y de acción integrado en un único grafo.
- Inferencia ligera en CPU mediante ONNX Runtime (sin GPU requerida para ejecutar la política).
- Compatibilidad con bucles de control en C++ (verificado: 100 ciclos con diferencia máxima de 5,0e-05 frente a Python).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es una política de control motor, no un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción humanoide: usar la política como línea base reproducible para comparar nuevos algoritmos de RL sobre Digit V3, gracias a la configuración completa (`agent.yaml`, `env.yaml`) y las métricas de entrenamiento publicadas.
- Desarrollo de pipelines de simulación a realidad: integrar el ONNX en un bucle de control en C++ como paso previo a pruebas en el robot físico, aprovechando que la exportación está verificada numéricamente contra PyTorch.
- Docencia y divulgación de RL aplicado a robótica: el repositorio incluye todo el material (checkpoint, ONNX, informes de verificación y CSV de métricas), lo que permite reproducir el flujo completo con un solo comando de entrenamiento.
- Evaluación de infraestructura de simulación: servir como carga de trabajo de referencia para medir rendimiento de MuJoCo Warp en una GPU H200 (2 h 42 min para 589,8 millones de pasos con 2.048 mundos).
- Prototipado de controladores de bajo nivel: la política de 1,1 MB y la inferencia en CPU permiten desplegarla en un ordenador de a bordo o en un banco de pruebas sin acelerador dedicado.
- Benchmarking de exportación ONNX: los tres informes de verificación (`export_report.json`, `verify_report.json`, `cpp_loopback_report.json`) sirven como plantilla para validar otras políticas exportadas antes de producción.
- Análisis de robustez de políticas: al exponer el error de velocidad (0,409 en el plano) y la tasa de terminación por caída (0,042), permite estudiar la relación entre recompensa y calidad de seguimiento.

## Benchmarks y rendimiento

Resultados de la última iteración de entrenamiento (fila 11999 de `training_metrics.csv`):

| Métrica | Valor | Columna |
|---|---|---|
| Recompensa media por episodio | 41,98 | `Train/mean_reward` |
| Longitud media de episodio | 982,8 pasos | `Train/mean_episode_length` |
| Error de velocidad en el plano | 0,409 | `Metrics/twist/error_vel_xy` |
| Error de tasa de giro | 1,026 | `Metrics/twist/error_vel_yaw` |
| Terminaciones por caída | 0,042 | `Episode_Termination/fell_over` |

Verificación de la exportación ONNX:

| Comprobación | Resultado |
|---|---|
| Pesos del grafo frente al checkpoint | 13 tensores, diferencia máxima 0,0 |
| 1.000 pasos registrados, ONNX Runtime frente a PyTorch | diferencia máxima de acción 7,6e-06 (límite 1e-04) |
| 5 episodios de 500 pasos en bucle cerrado | retorno medio 34,1335 frente a 34,1335 |
| 100 ciclos en C++ frente a Python | diferencia máxima 5,0e-05 (límite 1e-04) |

No se han publicado comparaciones con otros modelos de locomoción para Digit V3 en la información disponible.

## Requisitos de hardware

- Inferencia: la política es una MLP de 84-128-128-128-20 (checkpoint de 1,1 MB); cabe holgadamente en CPU y en cualquier GPU consumer, con consumo de memoria despreciable.
- Entrenamiento: se realizó en una única NVIDIA H200; no se documentan requisitos mínimos, pero 2.048 mundos paralelos en MuJoCo Warp sugieren una GPU de datacenter con memoria amplia.
- GPU recomendadas para inferencia: cualquiera, incluida CPU; para entrenamiento, GPU de datacenter (H200 documentada, A100/H100 presumiblemente válidas, aunque no confirmado).
- Despliegue: ONNX Runtime (CPUExecutionProvider verificado) y bucles de control en C++ o Python; el checkpoint `.pt` se carga con `torch.load(..., weights_only=True)`.
- Latencia y throughput: no disponibles; la política opera a 50 Hz (20 ms por ciclo), y la verificación de 100 ciclos en C++ sugiere que el coste por ciclo es muy bajo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de locomoción para el robot Digit V3 en la documentación proporcionada. Como referencia de categoría, existen otras políticas de locomoción humanaide publicadas en Hugging Face y en proyectos como mjlab o Isaac Lab, pero no se han incluido datos numéricos comparables en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Digit V3 velocity flat PPO | MLP 84-128-128-128-20 | no aplica | Apache-2.0 | Hugging Face |
| Alternativas de locomoción | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola semilla (42): no se muestra la dispersión entre ejecuciones, por lo que la robustez estadística de la política es desconocida.
- Solo terreno plano: no se evaluaron escaleras, pendientes ni empujones, lo que limita su uso fuera de condiciones controladas.
- Error de seguimiento de velocidad no trivial (0,409 en el plano y 1,026 en giro): la política no sigue los comandos con precisión alta.
- Sin validación en el robot físico: todas las métricas provienen de simulación; no hay evidencia de transferencia sim-to-real.
- El repositorio no incluye el modelo del robot Digit V3; debe obtenerse del código de entrenamiento, que no declara licencia separada para esos ficheros.
- El fichero ONNX tiene un SHA-256 distinto al de los informes porque se eliminó una ruta local de sus metadatos; conviene tenerlo en cuenta en verificaciones de integridad.
- El checkpoint `.pt` es un archivo pickle: debe cargarse con `weights_only=True` por seguridad.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de licencia explícita del modelo del robot puede condicionar el despliegue en producción.
- No es un modelo de lenguaje: no procesa texto, no tiene capacidades multilingües ni de razonamiento simbólico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anatolicvs/digit-v3-velocity-flat-ppo
- Código de entrenamiento (fork): https://github.com/nguyenvchuong/mjlab-agility (commit `c6be1fb`)
- Proyecto mjlab: https://github.com/mujocolab/mjlab (referencia del fork, Apache-2.0)
- Librería rsl-rl: https://github.com/leggedrobotics/rsl_rl
- Simulador MuJoCo Warp: https://github.com/google-deepmind/mujoco_warp
- ONNX Runtime: https://onnxruntime.ai/
