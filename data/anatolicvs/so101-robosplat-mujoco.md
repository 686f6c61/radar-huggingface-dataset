# anatolicvs/so101-robosplat-mujoco

## Resumen

`anatolicvs/so101-robosplat-mujoco` es un repositorio de politicas visuomotoras para el brazo robotico SO-101 entrenadas en el simulador MuJoCo, cuyo objetivo es aprender la tarea de levantar un cubo hasta una posicion meta. El autor, anatolicvs, agrupa en un unico repositorio decenas de ejecuciones experimentales que comparan politicas entrenadas con demostraciones reales frente a politicas entrenadas con demostraciones generadas mediante Gaussian Splatting (splat), variando el numero de demostraciones (25, 100, 200 y 400) y la semilla.

El interes del repositorio es metodologico: no es un modelo de lenguaje ni una red generalista, sino un banco de experimentos de imitation learning que permite evaluar hasta que punto las demostraciones sinteticas generadas con Gaussian Splatting pueden sustituir o complementar a las demostraciones reales en el entrenamiento de politicas roboticas. Cada carpeta contiene los pesos (`policy.pt`), el registro de entrenamiento (`train.json`) y los registros de evaluacion (`eval_*.json`) en distintos ejes de generalizacion (pose, camara, iluminacion, forma y mesa).

El modelo se publica bajo licencia Apache 2.0, con un tamano de repositorio de aproximadamente 0,1 GB y pesos en formato PyTorch. El pipeline declarado es `robotics` y no se dispone de informacion sobre idiomas, contexto ni parametros de red neuronal detallados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica visuomotora para control robotico (detalles de red no disponibles) |
| Parametros totales | No disponible (peso por checkpoint: 4,2 MB en `policy.pt`) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robotica, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`policy.pt`), acompanado de `train.json` y `eval_*.json` |

## Arquitectura y entrenamiento

La model card describe politicas visuomotoras para el brazo SO-101 en MuJoCo orientadas a la tarea de levantar un cubo hasta una meta. El nombre de cada ejecucion identifica la fuente de datos (`real`, `gen_pose`, `gen_full`, `mix`, `one_2d`, `real_2d`), el numero de demostraciones y la semilla. No se detalla en la informacion disponible la arquitectura concreta de la red (capas, tipo de encoder visual, dimensiones de las observaciones ni de las acciones), por lo que no es posible especificar si se trata de una MLP, una CNN o una politica con backbone preentrenado.

El entrenamiento es de tipo imitation learning a partir del dataset `anatolicvs/so101-robosplat-demos`. Las variantes `gen_full` y `gen_pose` corresponden a demostraciones generadas con Gaussian Splatting en dos configuraciones distintas; `mix` combina fuentes reales y generadas; `one_2d` y `real_2d` parecen corresponder a configuraciones con una unica demostracion o con datos 2D. Se registran ejecuciones con 25, 100, 200 y 400 demostraciones y tres semillas (s0, s1, s2) en varias de las configuraciones, lo que indica un diseno experimental orientado a medir varianza y escalado con el numero de demos. No se especifican en la model card hiperparametros, numero de pasos de entrenamiento ni funciones de perdida.

## Capacidades

- Control visuomotor del brazo SO-101 en MuJoCo para la tarea de levantar un cubo hacia una posicion meta.
- Aprendizaje por imitacion a partir de demostraciones reales o generadas mediante Gaussian Splatting.
- Evaluacion sistematica en cinco ejes de generalizacion: pose, camara, iluminacion, forma y mesa (`eval_pose`, `eval_camera`, `eval_lighting`, `eval_shape`, `eval_table`).
- Reproducibilidad mediante multiples semillas por configuracion.
- No dispone de capacidades de generacion de texto, codigo, vision general, tool calling ni agentes.
- No dispone de soporte multilingue ni de modo de razonamiento explicito.

## Casos de uso

- Investigacion en imitation learning con datos sinteticos: comparar directamente el rendimiento de politicas entrenadas con demostraciones reales (`real`) frente a generadas con Gaussian Splatting (`gen_full`, `gen_pose`) para cuantificar la brecha de sim-to-real en la tarea de cube-lift.
- Estudio de escalado con el numero de demostraciones: las ejecuciones con 25, 100, 200 y 400 demos permiten trazar curvas de rendimiento frente al volumen de datos y decidir cual es el minimo viable antes de invertir en recogida real.
- Analisis de robustez ante cambios de dominio: los ficheros `eval_camera`, `eval_lighting`, `eval_shape` y `eval_table` permiten medir la degradacion de la politica cuando se perturban camara, iluminacion, geometria del cubo o superficie de apoyo, algo critico antes de desplegar en un robot fisico.
- Reproduccion de experimentos academicos: el repositorio incluye pesos, registros de entrenamiento y de evaluacion por semilla, lo que facilita replicar resultados y auditar la varianza entre semillas en publicaciones o revisiones.
- Linea base para nuevos metodos de aumento de datos roboticos: cualquier propuesta posterior (por ejemplo, difusion de trayectorias o nuevas tecnicas de render sintetico) puede compararse contra estas politicas de referencia en el mismo entorno MuJoCo y con el mismo protocolo de evaluacion.
- Docencia y formacion en robotica: el conjunto de checkpoints y evaluaciones sirve como material practico para explicar conceptos de imitation learning, evaluacion por ejes de generalizacion y el papel de los datos sinteticos.
- Seleccion de configuracion para transferencia a hardware: a partir de los `eval_*.json` se puede escoger la variante (por ejemplo, `mix_n200`) con mejor compromiso entre rendimiento y coste de recogida de datos antes de probar en el SO-101 real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye ficheros `eval_pose.json`, `eval_camera.json`, `eval_lighting.json`, `eval_shape.json` y `eval_table.json` por ejecucion, pero sus valores numericos no aparecen en la model card, por lo que no se pueden reportar tasas de exito ni comparaciones cuantitativas sin inventar datos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; cada checkpoint `policy.pt` ocupa 4,2 MB, lo que sugiere una politica ligera que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamano de los pesos, cualquier GPU moderna (RTX 3060 o superior) es sobrada para la inferencia de la politica. El cuello de botella real sera el renderizado y la simulacion en MuJoCo, no la red.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano de 4,2 MB por checkpoint.
- Opciones de despliegue: inferencia en PyTorch (`policy.pt`) dentro de MuJoCo; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye referencias a otras politicas comparables para SO-101 ni a resultados de otros repositorios de imitation learning con Gaussian Splatting, por lo que no es posible construir una comparativa con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al entrenarse en MuJoCo con un cubo y una mesa concretos, es esperable una dependencia fuerte de la distribucion de entrenamiento, aunque no se cuantifica.
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero existe riesgo de generalizacion deficiente fuera de las condiciones simuladas; los ejes `eval_camera`, `eval_lighting`, `eval_shape` y `eval_table` estan precisamente para medirlo.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje ni tiene ventana de contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion y aviso de cambios; no se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los pesos estan entrenados y evaluados en MuJoCo, no en el robot fisico; no hay evidencia en la model card de transferencia sim-to-real. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad. No se documentan versiones, dependencias ni instrucciones de ejecucion, lo que anade coste de integracion.

## Enlaces

- Hugging Face: https://huggingface.co/anatolicvs/so101-robosplat-mujoco
- Dataset asociado: https://huggingface.co/datasets/anatolicvs/so101-robosplat-demos
