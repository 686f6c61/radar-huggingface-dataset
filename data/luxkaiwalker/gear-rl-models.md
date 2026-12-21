# LuxKaiwalker/gear-rl-models

## Resumen

`LuxKaiwalker/gear-rl-models` es un repositorio de politicas de aprendizaje por refuerzo (RL) entrenadas con PPO en Isaac Lab para una tarea de ensamblaje robotico: la insercion del engranaje solar (sun gear) entre cuatro engranajes planetarios ya asentados en una caja de cambios planetaria impresa en 3D. El modelo se desarrollo en el hackathon Forgis x NVIDIA Physical AI (diciembre de 2026, reto C01) y se ejecuto en un brazo real Franka Panda.

No es un modelo de lenguaje, sino un conjunto de politicas de control exportadas a ONNX que mapean una observacion de 22 dimensiones a una accion de 4 dimensiones a 10 Hz en el marco de la base del robot. La variante final `model_ft_realgeom_300` alcanzo un 95 % de exito en simulacion (N=20, geometria del kit real 150) y consiguio asentar el engranaje solar en el brazo real en una ejecucion completa de 309 s.

Su relevancia radica en que documenta un flujo completo de sim-a-real para manipulacion de precision: entrenamiento PPO con `rsl_rl`, ajuste fino sobre la geometria real de la pieza, evaluacion sistematica por tamanos de kit y exportacion a ONNX con normalizacion integrada en el grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control neuronal (MLP, segun el formato de observacion/accion; arquitectura exacta no disponible) entrenada con PPO en Isaac Lab |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 22 dimensiones, salida de 4) |
| Tipos de cuantizacion | no disponible (exportacion ONNX en precision nativa) |
| Idiomas soportados | no aplica |
| Licencia | other |
| Formato de pesos | ONNX (`sun_insert_policy.onnx`) y checkpoints PyTorch (`model_*.pt`) |

## Arquitectura y entrenamiento

Las politicas se entrenaron con PPO mediante la libreria `rsl_rl` dentro de Isaac Lab, sobre la tarea de insercion del engranaje solar en una caja de cambios planetaria. La observacion tiene 22 dimensiones y la accion 4 dimensiones, ejecutada a 10 Hz en el marco de la base del robot. Cada carpeta de politica incluye `sun_insert_policy.onnx` y `sun_insert_policy_spec.yaml`, que define observaciones, acciones, marcos de referencia y unidades, con la normalizacion integrada en el grafo ONNX.

El repositorio contiene dos familias de ejecuciones: las de linea base (`model_50`, `model_150`, `model_200`) y el ajuste fino sobre la geometria real de la pieza (`model_ft_realgeom_225/250/275` y el final `model_ft_realgeom_300`). Los registros de entrenamiento (`training_runs/`) incluyen eventos de TensorBoard, configuraciones en `params/` y checkpoints `model_*.pt`, recuperados de dos maquinas con GPU (`classic-blue-gayal` para RL y `relative-sapphire-jackal` para simulacion).

## Capacidades

- Control de manipulacion robotica para insercion de precision (sun gear entre planetarios).
- Politica reactiva a partir de observaciones de 22 dimensiones, con salida de acciones de 4 dimensiones a 10 Hz.
- Ejecucion en tiempo real sobre brazo Franka Panda real (demo final).
- Exportacion a ONNX con normalizacion embebida, lista para inferencia en produccion.
- Evaluacion en simulacion por tamanos de kit (130, 140, 150, 160), con metricas de tasa de exito y tiempo mediano.
- No soporta generacion de texto, codigo, vision ni tool calling: es exclusivamente una politica de control.

## Casos de uso

- Ensamblaje automatizado de cajas de cambios planetarias: la politica `model_ft_realgeom_300` inserta el engranaje solar entre los cuatro planetarios desde una posicion de hover sobre el portasatelites, con un 95 % de exito en simulacion sobre la geometria real del kit 150.
- Sim-a-real en lineas de produccion de bajo volumen: el flujo de ajuste fino sobre geometria real (`model_ft_realgeom_*`) permite adaptar la politica a piezas impresas en 3D con tolerancias variables sin reentrenar desde cero.
- Benchmarking de algoritmos de RL para manipulacion: el repositorio incluye registros de TensorBoard, configuraciones y checkpoints de PPO, utiles para reproducir y comparar curvas de aprendizaje.
- Integracion en celdas robotizadas con inferencia ONNX: el grafo incluye la normalizacion, de modo que el despliegue en un runtime ONNX (por ejemplo, en el controlador del brazo) no requiere preprocesado adicional.
- Evaluacion de robustez geometrica: las metricas por tamano de kit (41/77/69/80 % en la linea base `model_200`) permiten estudiar la sensibilidad de la politica a variaciones dimensionales.
- Investigacion en ensamblaje de precision con contacto: la tarea de insercion del solar entre planetarios es un caso representativo de manipulacion con restricciones de contacto, util como banco de pruebas para nuevas politicas.

## Benchmarks y rendimiento

| Modelo | Evaluacion en simulacion | Exito por kit (130/140/150/160) | Tiempo mediano |
|---|---|---|---|
| `model_ft_realgeom_300` | 95 % (N=20, kit 150, evaluacion separada) | no disponible | no disponible |
| `model_200` | 66,8 % de 512 | 41 / 77 / 69 / 80 % | 3,1 s |
| `model_150` | 65,2 % de 512 | 40 / 77 / 62 / 82 % | 3,1 s |
| `model_50` | 59,8 % de 256 | 41 / 69 / 58 / 72 % | 3,9 s |

En el brazo real, la politica final asento el engranaje solar en la mejor ejecucion completa de 309 s (5 s en el mejor intento). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de una politica de control y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 0,8 GB e incluye todos los checkpoints y registros, por lo que cada politica ONNX individual es mucho menor.
- GPU recomendadas: no disponible. El entrenamiento se realizo en dos maquinas con GPU (una para RL y otra para simulacion), sin especificar modelo.
- Cabe en GPU de consumo: no disponible; al ser una politica de observacion de 22 dimensiones, la inferencia es ligera y previsiblemente ejecutable en CPU, aunque no se confirma en la informacion.
- Opciones de despliegue: runtime ONNX (el grafo incluye la normalizacion); Isaac Lab para simulacion y evaluacion; `rsl_rl` para reentrenamiento.
- Latencia y throughput: la politica opera a 10 Hz (periodo de 100 ms); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

No se dispone de modelos comparables en la informacion proporcionada. Se trata de una politica de control especifica para una tarea de ensamblaje concreta (insercion de sun gear en caja planetaria sobre Franka Panda), por lo que no existe una categoria estandar de comparacion con parametros, contexto y licencia equiparables.

## Limitaciones y advertencias

- La licencia es `other`: no se detallan los terminos, por lo que el uso comercial requiere consultar al autor antes de desplegar.
- El ambito de aplicacion es muy estrecho: la politica solo cubre la insercion del engranaje solar entre cuatro planetarios asentados; no es una politica general de manipulacion.
- El rendimiento depende de la geometria de la pieza: la linea base cae hasta un 41 % en el kit 130 frente al 80 % en el kit 160, lo que indica sensibilidad a tolerancias dimensionales.
- La evaluacion final de 95 % se realizo con N=20 sobre un unico tamano de kit (150); la muestra es pequena y no cubre el resto de geometrias.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion; al ser una politica de control, el riesgo relevante es el fallo fisico en contacto, no la generacion de contenido.
- No se especifican los datos de entrenamiento (numero de episodios, dominios aleatorizados, composicion del dataset).
- Los registros de entrenamiento se recuperaron de las maquinas antes de su desmontaje, por lo que puede faltar trazabilidad completa de algunas ejecuciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LuxKaiwalker/gear-rl-models
- Codigo del autor: https://github.com/LuxKaiwalker (carpeta `gear-sim/`, archivo `src/policy/sun_policy.py`)
