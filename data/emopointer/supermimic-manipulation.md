# emopointer/supermimic-manipulation

## Resumen

SuperMimic Manipulation es una coleccion de checkpoints de modelos de mundo y politicas de control entrenados para 12 tareas de manipulacion robotica con refuerzo. Lo publica el usuario de Hugging Face emopointer, vinculado al repositorio de GitHub `super mimíc manipulation`, y se distribuye bajo licencia MIT. El modelo no procesa texto ni imagenes: trabaja con observaciones de estado y produce acciones de control a 20 Hz para un brazo robotico de 7 grados de libertad con pinza Robotiq 2F-85.

Cada checkpoint contiene un modelo de mundo compacto de tipo MLP de 5 capas, junto con el actor, el critico, los normalizadores y los estados del optimizador. La evaluacion se realiza en MuJoCo bajo control de impedancia articular nativo en FP64, lo que da una referencia de simulacion precisa para las politicas.

Su interes practico para desarrolladores e investigadores es acotado pero directo: sirve como punto de partida reproducible para aprendizaje por refuerzo en manipulacion, para estudiar modelos de mundo hibridos con actor-critico en tareas de precision, y para comparar configuraciones de control de impedancia. El tamaño total del repositorio es de 1,7 GB repartidos entre los 12 checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de mundo MLP de 5 capas con actor y critico asociados (RL basado en modelo) |
| Parametros totales | No disponible (miden 1,7 GB el repositorio completo, incluidos optimizadores) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (politicas de estado a 20 Hz; no hay ventana de tokens) |
| Tipos de cuantizacion | No disponible; pesos en FP32/FP64 segun el checkpoint |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`model_<iter>.pt`) |

## Arquitectura y entrenamiento

La arquitectura combina un modelo de mundo compacto, un MLP de cinco capas, con un actor y un critico entrenados mediante aprendizaje por refuerzo basado en modelo. Las politicas operan a 20 Hz sobre observaciones de estado de un brazo de 7-DoF con pinza Robotiq 2F-85. El entrenamiento se ha realizado por tarea, con 12 configuraciones independientes cuyos pasos de entrenamiento varian entre 3.051 y 8.000 iteraciones segun el checkpoint (`model_003051.pt` para `shelf_place` hasta `model_008000.pt` para `box_in_bin`, `banana`, `mug_hang` y `gear_mesh`).

La informacion disponible no detalla el conjunto de datos de entrenamiento, el numero de tokens o episodios, ni si hubo etapas de ajuste con RLHF o DPO (no aplica en este dominio). Tampoco se documentan innovaciones tecnicas concretas mas alla del propio flujo de RL con modelo de mundo. La evaluacion se lleva a cabo en MuJoCo con control de impedancia articular en FP64, lo que permite reproducir la dinamica de la simulacion sin errores de redondeo apreciables en la referencia.

## Capacidades

- Control de manipulacion robotica para 12 tareas especificas: `box_in_bin`, `banana`, `knob_turn`, `shelf_place`, `door_open`, `tee_place`, `hook_pull`, `square`, `mug_hang`, `gear_mesh`, `drawer` y `cup_stack`.
- Generacion de politicas a 20 Hz a partir de observaciones de estado (no de imagen ni texto).
- Modelo de mundo interno para prediccion de dinamica dentro del lazo de aprendizaje por refuerzo.
- Actor-critico acoplado al modelo de mundo para optimizacion de recompensa en cada tarea.
- Compatibilidad con el entorno de evaluacion MuJoCo y con control de impedancia articular en FP64.
- Normalizadores de observaciones y acciones incluidos en cada checkpoint.
- No dispone de generacion de texto, razonamiento simbolico, codigo, vision por computador, tool calling ni soporte de agentes conversacionales.

## Casos de uso

- Investigacion en aprendizaje por refuerzo basado en modelo: los checkpoints sirven como linea base reproducible para comparar nuevas variantes de modelo de mundo o de actor-critico sobre las mismas 12 tareas.
- Validacion de controladores de impedancia articular: al evaluarse en MuJoCo en FP64, permiten medir desviaciones de un controlador real frente a la referencia de simulacion antes de desplegarlo en hardware.
- Desarrollo de bancos de reinicio: las policy se emparejan con los bancos de reset publicados en `emopointer/supermimic-manipulation-reset-banks`, lo que facilita configuraciones experimentales repetibles para pruebas de robustez.
- Estudio de tareas de precision fina: `gear_mesh`, `knob_turn`, `square` o `hook_pull` son tareas con tolerancias ajustadas adecuadas para medir sensibilidad al ruido de estado en entornos de simulacion.
- Prototipado de manipulacion con pinza Robotiq 2F-85: los checkpoints fijan una cinematica y una pinza concretas, lo que acelera la integracion en pipelines simulados que usan ese efector.
- Docencia y cursos de robotica: un conjunto de 12 tareas con checkpoints y bancos de reset permite montar practicas de RL con resultados verificables sin entrenar desde cero.
- Analisis de transferencia de politicas: comparar el rendimiento de politicas por tarea permite estudiar cuantas iteraciones de entrenamiento hacen falta segun la dificultad de cada manipulacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo ocupa 1,7 GB, lo que da una cota superior bruta para los 12 checkpoints con normalizadores y estados de optimizador; un unico checkpoint individual pesa menos.
- GPU recomendadas: no disponibles en la informacion proporcionada. Dado el tamano de un MLP de 5 capas, el cuello de botella no es la inferencia de la red sino la simulacion MuJoCo en FP64 y el numero de entornos en paralelo.
- Cabe en GPU de consumo: previsiblemente si para la inferencia de la red, pero no se especifican modelos concretos de GPU (no disponible).
- Opciones de despliegue: carga directa de tensores con PyTorch (`torch.load` sobre los `.pt`), integracion en el entorno `super mimíc manipulación` y su simulador MuJoCo. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. Las politicas estan disenadas para ejecutarse a 20 Hz, es decir, 50 ms de presupuesto por paso de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMimic Manipulation | No disponible (MLP de 5 capas por modulo) | No aplica (control a 20 Hz) | No disponible | MIT | Hugging Face, repo de 1,7 GB |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables en el mismo dominio (politicas de manipulacion robotica por refuerzo con modelo de mundo) dentro de los datos proporcionados.

## Limitaciones y advertencias

- Los checkpoints estan entrenados para una cinematica concreta (brazo de 7-DoF con pinza Robotiq 2F-85) y para las 12 tareas listadas; no se garantiza transferencia a otra morfologia o a otras tareas.
- No hay datos publicados de sesgos, distribucion de estados de entrenamiento ni cobertura fuera de la distribucion de la simulacion.
- La evaluacion se realiza exclusivamente en MuJoCo con control de impedancia en FP64; el rendimiento en hardware real puede ser inferior y no esta documentado.
- No se proporcionan metricas de exito por tarea, curvas de aprendizaje ni comparaciones con otros metodos, lo que dificulta evaluar su calidad frente a alternativas.
- La ausencia de informacion sobre el dataset de entrenamiento impide auditar la cobertura de escenarios y el riesgo de sobreajuste a las condiciones de simulacion.
- La licencia MIT permite uso comercial, pero los checkpoints se distribuyen sin garantia; el autor no ofrece soporte formal.
- El modelo no admite entradas en texto o imagen, por lo que no es util en aplicaciones fuera de control de robots o simulacion.
- Las politicas asumen observaciones de estado completas y normalizadas; entradas ruidosas o mal normalizadas pueden degradar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/emopointer/supermimic-manipulation
- Repositorio de codigo: https://github.com/emoPointer/supermimic_manipulation
- Bancos de reinicio (dataset): https://huggingface.co/datasets/emopointer/supermimic-manipulation-reset-banks
