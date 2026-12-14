# LuxKaiwalker/gear-rl-models

## Resumen

Gear RL models es una coleccion de politicas de aprendizaje por refuerzo entrenadas para una tarea de ensamblaje robotico de precision: la insercion del engranaje solar (sun gear) entre los cuatro engranajes planetarios de una caja de cambios planetaria impresa en 3D. El modelo lo publica el usuario LuxKaiwalker como resultado del hackathon Forgis x NVIDIA Physical AI Hackathon (diciembre de 2026, reto C01 de ensamblaje de engranajes), y esta pensado para controlar un brazo Franka Panda real.

No se trata de un modelo de lenguaje, sino de politicas de control (actores PPO) entrenadas en simulacion con Isaac Lab y exportadas a ONNX. Cada politica recibe un vector de observacion de 22 dimensiones y emite 4 acciones a 10 Hz en el marco de referencia de la base del robot. El repositorio incluye varias versiones: desde las ejecuciones base (`model_50`, `model_150`, `model_200`) hasta el ajuste fino sobre la geometria real de la pieza (`model_ft_realgeom_300`), que es el que se uso en la demostracion final con el brazo real.

Su relevancia radica en que documenta el ciclo completo simulacion-a-realidad (sim-to-real) para una tarea de contacto rico y tolerancias estrechas, con especificaciones completas de observacion y accion, y con resultados de evaluacion medidos tanto en simulacion como en el robot fisico. El tamano del repositorio es de 0,6 GB y las politicas se distribuyen en formato ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (actor PPO entrenado con rsl_rl en Isaac Lab), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion de entrada `obs` de forma [1, 22] |
| Tipos de cuantizacion | no disponible (exportacion ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | no aplica (modelo de control robotico) |
| Licencia | other (licencia no estandar; consultar terminos del autor) |
| Formato de pesos | ONNX (`sun_insert_policy.onnx`); una version base incluye tambien PyTorch (`model_50.pt`) |

## Arquitectura y entrenamiento

Las politicas son actores de PPO entrenados con la libreria rsl_rl dentro de Isaac Lab, el entorno de simulacion fisica de NVIDIA para aprendizaje por refuerzo robotico. La tarea consiste en insertar el engranaje solar entre cuatro planetarios ya asentados, partiendo de una posicion de hover sobre el portasatelites. La observacion tiene 22 dimensiones, la accion 4 dimensiones, y el bucle de control opera a 10 Hz en el marco de la base del robot; la normalizacion esta integrada en el grafo ONNX, de modo que la politica se puede ejecutar directamente sobre observaciones sin preprocesado adicional.

El entrenamiento parte de ejecuciones base (`model_50`, `model_150`, `model_200`) y culmina en un ajuste fino sobre la geometria real de la pieza (`model_ft_realgeom_225/250/275/300`), siendo `model_ft_realgeom_300` la version final usada en la demostracion con el robot fisico. Cada carpeta incluye un fichero `sun_insert_policy_spec.yaml` con la definicion completa de observacion y accion, marcos de referencia y unidades, y en algunos casos sumas de verificacion `SHA256SUMS`.

## Capacidades

- Control de insercion de precision: ejecuta una politica de ensamblaje para colocar el engranaje solar entre los planetarios de una caja de cambios planetaria.
- Salida de acciones continuas de 4 dimensiones a 10 Hz en el marco de la base del robot, compatible con un Franka Panda.
- Inferencia via ONNX Runtime, sin dependencia obligatoria de PyTorch en produccion.
- Normalizacion de observaciones integrada en el grafo, lo que simplifica el despliegue.
- Evaluacion en multiples tamanos de kit (130, 140, 150 y 160) en simulacion, lo que sugiere cierta generalizacion entre variantes geometricas.
- No soporta generacion de texto, codigo, vision, tool calling, agentes ni capacidades multilingues: es exclusivamente una politica de control motor.

## Casos de uso

- Demostracion de ensamblaje robotico sim-to-real: usar `model_ft_realgeom_300` para reproducir la insercion del engranaje solar en un Franka Panda real con la geometria del kit 150, escenario para el que fue validada en el hackathon.
- Investigacion en aprendizaje por refuerzo para manipulacion de contacto: servir como linea base reproducible de PPO en Isaac Lab para tareas de insercion con tolerancias estrechas.
- Transferencia de politica entre variantes geometricas: evaluar `model_200` o `model_150` sobre kits de distinto tamano (130-160) para estudiar robustez ante cambios de pieza.
- Integracion en pipelines de robotica industrial: desplegar la politica ONNX en un controlador que consuma observaciones a 10 Hz y emita comandos de accion en el marco de la base del robot.
- Benchmarking de metodos de ajuste fino sim-to-real: comparar los distintos pasos de fine-tuning (`model_ft_realgeom_225` a `300`) para medir el efecto del ajuste sobre la geometria real.
- Docencia y prototipado en robotica: usar la especificacion YAML y el modelo ONNX como ejemplo completo de contrato observacion-accion para una tarea de ensamblaje.

## Benchmarks y rendimiento

Resultados de evaluacion publicados en la model card (simulacion, salvo donde se indica):

| Politica | Evaluacion en simulacion | Exito por tamano de kit (130/140/150/160) | Tiempo mediana |
|---|---|---|---|
| `model_ft_realgeom_300` | 95 % (N=20, kit 150, eval separada) | no disponible | no disponible |
| `model_200` | 66,8 % de 512 | 41 / 77 / 69 / 80 % | 3,1 s |
| `model_150` | 65,2 % de 512 | 40 / 77 / 62 / 82 % | 3,1 s |
| `model_50` | 59,8 % de 256 | 41 / 69 / 58 / 72 % | 3,9 s |

En el robot real, la politica final (`model_ft_realgeom_300`) asento el engranaje solar en la mejor ejecucion completa de 309 s, con 5 s dedicados a la insercion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; al tratarse de una politica ONNX pequena (entrada [1, 22], salida [1, 4]), cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con ONNX Runtime es suficiente. Para el entrenamiento (no la inferencia) se requiere un entorno Isaac Lab con GPU NVIDIA.
- Cabe en GPU consumer: si, practicamente en cualquier modelo (RTX 4090, RTX 3060, etc.), dado el reducido tamano de la red.
- Opciones de despliegue: ONNX Runtime (recomendado, formato nativo); PyTorch para `model_50.pt`; integracion en el bucle de control del robot a 10 Hz.
- Latencia y throughput: no disponibles de forma explicita; el bucle de control esta definido a 10 Hz, lo que fija el periodo de inferencia en 100 ms.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de una politica especifica de una tarea de ensamblaje concreta (insercion de engranaje solar en una caja planetaria), por lo que la comparacion directa con otras politicas requeriria datos de terceros no incluidos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gear RL models (este) | no disponible | observacion 22 dim | 95 % sim (kit 150) | other | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Especificidad de tarea: las politicas solo realizan la insercion del engranaje solar; no son generalistas ni transferibles a otras tareas sin reentrenamiento.
- Dependencia geometrica: el rendimiento varia con el tamano del kit (41-82 % en las ejecuciones base), y el mejor resultado (95 %) se midio solo en el kit 150 con evaluacion separada de N=20.
- Brecha sim-to-real: la validacion en robot real es limitada (una demostracion, mejor ejecucion de 309 s); no hay datos de repetibilidad fisica a gran escala.
- Licencia "other": los terminos no son estandar; es necesario revisar las condiciones del autor antes de cualquier uso comercial.
- Sin datos de sesgos ni alucinacion en el sentido de modelos generativos, pero si riesgo de fallo de ensamblaje ante variaciones de friccion, calibracion o geometria no cubiertas en entrenamiento.
- Requiere respetar el contrato exacto de observacion/accion (22 dimensiones de entrada, 4 de salida, 10 Hz, marco de la base del robot) descrito en el YAML; cualquier desviacion invalida la politica.
- No se documentan idiomas, cuantizaciones ni parametros totales; el repositorio no incluye informacion sobre el numero de parametros de la red.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LuxKaiwalker/gear-rl-models
- Repositorio de codigo del autor: https://github.com/LuxKaiwalker (carpetas `gear-sim/` y `src/policy/sun_policy.py`)
