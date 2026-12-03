# autorobo/act_vials_real_v1_t4

## Resumen

ACT (Action Chunking with Transformers) es un metodo de aprendizaje por imitacion que predice fragmentos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion robotica. Este checkpoint concreto, `autorobo/act_vials_real_v1_t4`, es una politica entrenada con LeRobot por el usuario autorobo para el robot `so101_follower`, especializada en una unica tarea: coger un vial y colocarlo en un soporte.

El modelo consume el estado de las articulaciones (vector de 6 dimensiones) junto con dos flujos de imagen de 480x640 (una camara ego y una camara externa D455) y produce un vector de accion de 6 dimensiones. Con 51.668.614 parametros y un peso de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real a 30 FPS sobre hardware modesto.

Su relevancia es practica y acotada: sirve como ejemplo reproducible de un pipeline completo de imitation learning con LeRobot (grabacion de datos, entrenamiento, rollout) y como politica base para la tarea especifica de manipulacion de viales en un laboratorio, sin capacidades generales de lenguaje ni vision mas alla de la politica entrenada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), politica de aprendizaje por imitacion |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica de control, no modelo de lenguaje; ventana de observacion definida por la configuracion de ACT) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se pasa como cadena de texto fija) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo LeRobot, 0,2 GB) |

## Arquitectura y entrenamiento

ACT es un transformer que, a partir de una secuencia de observaciones (estado de articulaciones e imagenes), predice un chunk de acciones futuras en lugar de una sola accion. Esta formulacion, descrita en el paper arXiv:2304.13705, mitiga el problema de compounding error tipico de las politicas paso a paso y permite ejecutar acciones de forma mas suave. La politica esta implementada en LeRobot 0.6.1 y entrenada sobre el dataset `autorobo/vials_real_v1`, compuesto por 430 episodios y 319.712 frames a 30 FPS de la tarea "Pick up the vial and place it in the rack".

La configuracion de entrenamiento reportada es de 100.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documentan detalles sobre aumento de datos, composicion exacta del dataset mas alla del numero de episodios y frames, ni si se aplico regularizacion adicional. El modelo tiene dos entradas visuales (`ego` y `external_D455`) y una entrada de estado de 6 dimensiones, con salida de accion de 6 dimensiones.

## Capacidades

- Control robotico por imitacion para la tarea especifica "Pick up the vial and place it in the rack".
- Prediccion de chunks de acciones a partir de estado de articulaciones e imagenes.
- Fusion de dos vistas de camara (ego y externa D455) para percepccion del entorno.
- Ejecucion en tiempo real a 30 FPS sobre el robot `so101_follower`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking, vision general, audio ni otras capacidades fuera de la politica entrenada.

## Casos de uso

- Manipulacion de viales en laboratorio: el modelo ejecuta la secuencia de coger un vial y colocarlo en el soporte, adecuado para tareas repetitivas de preparacion de muestras con el robot so101_follower.
- Automatizacion de pick-and-place en entornos controlados: sirve como politica base para tareas de recogida y colocacion de objetos cilindricos similares, aprovechando los chunks de accion para movimientos suaves.
- Banco de pruebas de imitation learning: util para reproducir el pipeline completo de LeRobot (grabacion, entrenamiento, rollout) y comparar hiperparametros en una tarea acotada.
- Prototipado de celulas roboticas de bajo coste: al ser un modelo de 51,7 M de parametros y 0,2 GB, puede desplegarse en estaciones con GPU consumer para validar flujos de trabajo antes de escalar.
- Investigacion en aprendizaje por imitacion: permite estudiar el efecto del chunking de acciones y de la fusion de multiples camaras en la tasa de exito de una tarea concreta.
- Demostraciones y formacion: el modelo y su dataset asociado sirven como ejemplo didactico de entrenamiento de politicas ACT con LeRobot en documentacion y cursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion en robot real para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parametros y pesos safetensors de 0,2 GB, la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no especificadas por el autor; por tamano, una RTX 3060/4060 o superior es suficiente para inferencia.
- Cabe en GPU consumer: si, dado el tamano del modelo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de CUDA mediante `--policy.device`; no se documentan otros runtimes como vLLM, llama.cpp u Ollama (no aplicables a una politica robotica).
- Latencia y throughput estimados: no disponibles; el dataset y el control se ejecutan a 30 FPS, lo que marca el ritmo de inferencia esperado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| autorobo/act_vials_real_v1_t4 | 51,7 M | no aplica | sin evaluacion publicada | apache-2.0 | Hugging Face (37 descargas) |
| Politicas ACT genericas de LeRobot | variable | no aplica | depende de la tarea | apache-2.0 (tipico) | Hugging Face |
| Diffusion Policy (referencia de imitation learning) | variable | no aplica | depende de la tarea | variable | Hugging Face / repos |

No se dispone de datos de rendimiento comparables en la informacion proporcionada; la comparativa se limita a parametros y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente para una tarea ("Pick up the vial and place it in the rack"); no generaliza a otras tareas sin reentrenamiento.
- Sin resultados de evaluacion publicados: se desconoce la tasa de exito real en robot.
- Depende de la configuracion exacta de camaras (`ego` y `external_D455`) y del robot `so101_follower`; cambios en la camara o en el montaje pueden degradar el comportamiento.
- Riesgo de sobreajuste al dataset de 430 episodios y a las condiciones de iluminacion y posiciones de objeto presentes en el.
- No procesa lenguaje natural; la tarea se pasa como cadena fija.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo no incluye mecanismos de seguridad; su uso en produccion requiere supervision y limites fisicos en el robot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/autorobo/act_vials_real_v1_t4
- Dataset de entrenamiento: https://huggingface.co/datasets/autorobo/vials_real_v1
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=autorobo/vials_real_v1
