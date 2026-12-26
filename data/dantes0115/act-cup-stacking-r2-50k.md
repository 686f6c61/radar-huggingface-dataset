# dantes0115/act-cup-stacking-r2-50k

## Resumen

`dantes0115/act-cup-stacking-r2-50k` es una politica de imitacion para robotica basada en ACT (Action Chunking with Transformers), un metodo publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado el usuario dantes0115 a partir del dataset `dantes0115/cup-stacking-r2`, probablemente con 50.000 pasos de entrenamiento (segun el sufijo "50k" del nombre del repositorio), y lo ha publicado en el Hub de Hugging Face usando la libreria LeRobot.

Con 51.673.736 parametros en el fichero de pesos (unos 0,2 GB de tamano total de repositorio), se trata de un modelo ligero de control visuomotor destinado a una tarea concreta de manipulacion: apilar vasos. No es un modelo de lenguaje ni un modelo de proposito general; su relevancia reside en que ejemplifica el flujo actual de LeRobot para entrenar, versionar y desplegar politicas de imitacion directamente desde el Hub, reproducible con un solo comando.

La licencia Apache 2.0 permite uso comercial y modificaciones, lo que facilita su incorporacion en experimentos de laboratorio o en prototipos con brazos roboticos de bajo coste como los de la familia SO-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de trozos de accion |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (politica condicionada a observaciones visuales y estado del robot, no a contexto textual) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar segun los metadatos del Hub) |
| Idiomas soportados | no disponible (modelo de robotica, sin interfaz de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `lerobot`) |

## Arquitectura y entrenamiento

ACT es un metodo de aprendizaje por imitacion que predice trozos de accion (action chunks) de varios pasos en lugar de una sola accion por observacion. La arquitectura combina un codificador visual (traduce las imagenes de la camara del robot a una representacion) con un transformer que genera la secuencia de acciones, y se entrena con datos de teleoperacion. El paper de referencia (arXiv:2304.13705) reporta que este esquema permite alta tasa de exito en tareas de manipulacion de precision incluso con conjuntos de datos modestos.

En este repositorio concreto, el entrenamiento se ha ejecutado con LeRobot sobre el dataset `dantes0115/cup-stacking-r2`, en una tarea de apilado de vasos. El sufijo "50k" sugiere 50.000 pasos de entrenamiento, aunque la model card no detalla hiperparametros, numero de episodios, composicion del dataset ni si hubo aumento de datos. No hay informacion disponible sobre el tipo de senales de entrada (camaras, sensores de posicion) ni sobre el brazo robotico objetivo, mas alla de que el ejemplo de evaluacion de la model card usa `so100_follower`.

## Capacidades

- Generacion de trayectorias de accion para manipulacion robotica mediante prediccion de trozos de accion.
- Aprendizaje por imitacion a partir de demostraciones teleoperadas.
- Control visuomotor: procesa observaciones de camara junto con el estado del robot para producir acciones.
- Ejecucion autonoma en tareas especificas, como apilar vasos, una vez entrenada.
- Integracion con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluacion (`lerobot-record`).
- No soporta tool calling, razonamiento multi-paso simbolico, generacion de texto, vision general ni capacidad multilingue: es una politica de robotica, no un modelo de lenguaje.

## Casos de uso

- Apilado de vasos en laboratorio: la politica puede ejecutar la tarea completa de forma autonoma tras recibir las observaciones de camara, sustituyendo la teleoperacion manual durante pruebas repetitivas.
- Banco de pruebas para estudiantes e investigadores: sirve como referencia para medir tiempos de entrenamiento, tasa de exito y sensibilidad a la calidad del dataset en LeRobot.
- Prototipos con brazos SO-100: el ejemplo de evaluacion de la model card apunta a `so100_follower`, por lo que encaja en plataformas de robotica de bajo coste con camaras.
- Recogida de datos comparativos: como punto de partida para evaluar si ACT supera a otras politicas de LeRobot en la misma tarea de apilado.
- Automatizacion de demostraciones: mantener la politica como baseline y comparar contra versiones entrenadas con mas episodios o con otras arquitecturas.
- Integracion en pipelines de evaluacion automatizada: usar `lerobot-record` con `--episodes=10` para generar conjuntos de evaluacion con prefijo `eval_` y registrar el rendimiento de forma sistematica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este repositorio concreto. El paper de ACT (arXiv:2304.13705) reporta tasas de exito en tareas simuladas y reales, pero no existe en la informacion proporcionada una medicion especifica del checkpoint `act-cup-stacking-r2-50k` sobre este dataset.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 millones de parametros y pesos en safetensors de unos 0,2 GB, cabria esperar un consumo en el orden de 1 a 2 GB en memoria si se cargan pesos en fp32 y se anaden tensores de activacion y buffers de camara, aunque no hay medicion publicada.
- GPU recomendadas: no se especifican; la model card indica `--policy.device=cuda` para entrenamiento, lo que presupone GPU NVIDIA.
- Compatibilidad con GPU de consumo: por el tamano del modelo, es muy probable que funcione en tarjetas tipo RTX 3060 o superiores, pero no hay datos confirmados.
- Opciones de despliegue: libreria `lerobot` (scripts `lerobot-train` y `lerobot-record`); no hay informacion sobre soporte en vLLM, llama.cpp, Ollama o TGI, que no son aplicables a este tipo de politica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dantes0115/act-cup-stacking-r2-50k` | 51,7 M | no aplica | Apilado de vasos (robotica) | apache-2.0 | Hugging Face Hub |
| ACT (referencia, arXiv:2304.13705) | no disponible | no aplica | Manipulacion general de precision | no disponible | Paper |
| Otras politicas de LeRobot (p. ej. diffusion policy) | no disponible | no aplica | Manipulacion | no disponible | Repositorio LeRobot |

No hay en la informacion proporcionada otros checkpoints concretos comparables con el mismo dataset y la misma metrica de rendimiento.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (apilar vasos) y no generaliza a otras tareas de manipulacion sin reentrenamiento.
- No se ha publicado tasa de exito, numero de episodios de evaluacion ni metrica alguna, por lo que su rendimiento real en produccion es desconocido.
- No hay informacion sobre el dataset de entrenamiento (`cup-stacking-r2`): numero de episodios, condiciones de iluminacion, tipo de camara ni variabilidad de escenas.
- Sesgos conocidos: un modelo de imitacion hereda los sesgos y errores de las demostraciones teleoperadas; no se documenta ningun analisis al respecto.
- Riesgo de fallo fisico: no hay advertencias documentadas sobre limites de seguridad para el robot; en despliegues reales debe supervisarse la ejecucion.
- Licencia Apache 2.0: permite uso comercial, pero requiere mantener el aviso de licencia y no existe garantia implicita de seguridad.
- La model card no documenta versiones, fecha de entrenamiento ni hardware utilizado para entrenar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dantes0115/act-cup-stacking-r2-50k
- Dataset de entrenamiento: https://huggingface.co/datasets/dantes0115/cup-stacking-r2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
