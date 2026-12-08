# castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_true

## Resumen

Diffusion Policy para control visuomotor en un robot UR3, entrenado y publicado con LeRobot. El modelo trata el control como un proceso generativo de difusion: en lugar de predecir una accion unica, genera trayectorias de accion multi-paso suaves, lo que mejora el rendimiento en manipulacion con contacto rico. Lo desarrolla el usuario castanetnicolas y se distribuye con licencia Apache 2.0.

Es una politica de imitacion (imitation learning) especifica para el robot UR3, con dos camaras de entrada (`front` y `wrist`) a 240x320 y estado articular de 7 dimensiones. La salida es un vector de accion de 7 dimensiones, coherente con un brazo de 6 ejes mas pinza. El checkpoint tiene 277.900.231 parametros y un tamano de repositorio de 1,1 GB en formato safetensors.

La relevancia es practica: sirve como referencia de un pipeline completo de LeRobot (dataset, entrenamiento, rollout) para un brazo UR3, y como base para reproducir o reentrenar una politica de difusion en tareas de manipulacion. No es un modelo de lenguaje ni un modelo fundacional generalista: su alcance esta limitado al hardware y a la tarea con los que fue entrenado ("test" sobre 100 episodios).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusion para control visuomotor), implementado en LeRobot |
| Parametros totales | 277.900.231 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; consume observaciones por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/cuantizadas) |
| Idiomas soportados | no disponible (no procesa lenguaje natural; la tarea se identifica con la etiqueta "test") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de una Diffusion Policy, el metodo descrito en el paper 2303.04137 (Diffusion Policy: Visuomotor Policy Learning via Action Diffusion). El modelo aprende una distribucion sobre secuencias de acciones condicionada a las observaciones (estado articular de 7 dimensiones e imagenes de dos camaras de 3x240x320). La generacion por difusion produce trayectorias de accion suaves y multimodales, lo que es util en tareas de manipulacion con contacto.

El entrenamiento se realizo con LeRobot 0.6.1 sobre el dataset castanetnicolas/ur3_50_test_0_joint: 100 episodios, 47.701 frames a 30 FPS, una unica tarea etiquetada como "test". Configuracion: 300.000 pasos, batch size 64, optimizador Adam, learning rate 0,0001 y semilla 1000. El nombre del checkpoint sugiere parametros de difusion (dd2048, H80, A40, tf_true), aunque la model card no detalla su significado ni la composicion exacta de la red. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de trayectorias de accion multi-paso para control de un brazo UR3 (salida de 7 dimensiones).
- Percepcion visual a partir de dos camaras: vista frontal (`front`) y vista de muneca (`wrist`), a 240x320 y 3 canales.
- Fusion de estado propioceptivo (`observation.state`, 7 dimensiones) con vision para la politica.
- Control visuomotor orientado a manipulacion con contacto, segun el enfoque de Diffusion Policy.
- Ejecucion en robot real mediante `lerobot-rollout` con `--robot.type=ur3`.
- Reentrenamiento y ajuste con `lerobot-train` sobre nuevos datasets.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso textual ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Replicacion de un pipeline de imitation learning: usar el checkpoint y el dataset asociado para reproducir el flujo completo de LeRobot (grabacion, entrenamiento, rollout) en un UR3 y validar la metodologia antes de escalar a tareas propias.
- Manipulacion con contacto en laboratorio: la difusion genera trayectorias suaves y multimodales, adecuadas para tareas donde el robot debe empujar, insertar o ensamblar piezas con tolerancias ajustadas.
- Base para fine-tuning en una tarea concreta: partir de estos pesos y reentrenar con `lerobot-train` sobre un dataset propio del mismo robot y configuracion de camaras para adaptar la politica a una nueva tarea.
- Evaluacion de infraestructura de robotica: servir como politica de referencia para medir latencia, throughput y estabilidad de un stack UR3 + camaras + LeRobot antes de desplegar politicas en produccion.
- Investigacion en Diffusion Policy: comparar variantes de difusion (pasos, horizonte, condicionamiento) contra este checkpoint como linea base reproducible con semilla y configuracion documentadas.
- Demostraciones y docencia: ejecutar el modelo en un UR3 real o simulado para ilustrar el ciclo completo de una politica visuomotora entrenada por imitacion, con dos vistas de camara y estado articular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 277,9 millones de parametros, los pesos en fp32 ocupan aproximadamente 1,1 GB; en fp16 alrededor de 0,55 GB. El consumo real depende del grafo de difusion y de los buffers de imagen, no solo de los pesos.
- GPU recomendadas: el nombre del checkpoint referencia A40 y H80, lo que sugiere entrenamiento en GPU de datacenter. Para inferencia, una GPU consumer moderna (por ejemplo, RTX 4090 o superior) deberia ser suficiente por el tamano del modelo, aunque no hay datos oficiales de latencia.
- Cabida en GPU consumer: probable por numero de parametros, pero no confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=...` y `--robot.type=ur3`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica.
- Latencia y throughput: no disponibles. Dependen del numero de pasos de difusion, de la GPU y de la frecuencia de control del UR3 (dataset a 30 FPS).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entradas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_true | Diffusion Policy (UR3) | 277,9 M | Estado 7D + 2 camaras 3x240x320 | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Otras politicas LeRobot para UR3 | Imitation learning | no disponible | no disponible | variable | no disponible en la informacion proporcionada |
| ACT (Action Chunking Transformer) en LeRobot | Transformer de imitacion | no disponible | no disponible | variable | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de robot y tarea: entrenado para UR3 con camaras `front` y `wrist` y una unica tarea ("test"); no generaliza a otros brazos, configuraciones de camara ni tareas sin reentrenamiento.
- Sin resultados de evaluacion: no hay tasas de exito ni pruebas en robot real reportadas, por lo que el rendimiento real es desconocido.
- Dataset pequeno y de prueba: 100 episodios y 47.701 frames, con nombre que sugiere un test; riesgo alto de sobreajuste y baja robustez ante cambios de iluminacion, posicion de objetos o distractores.
- Sin informacion sobre sesgos: al no procesar lenguaje, no aplican sesgos linguisticos, pero si posibles sesgos de recogida de datos (posiciones, objetos, condiciones de laboratorio).
- Riesgo de fallo en produccion: una politica de imitacion puede producir acciones fuera de distribucion ante observaciones no vistas; requiere supervision y limites de seguridad en el robot.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las dependencias (LeRobot, librerias de difusion) y el dataset asociado.
- Sin soporte de cuantizacion documentado: no hay variantes GGUF ni pesos reducidos publicados, lo que limita el despliegue en hardware muy restringido.
- Idiomas: no aplica; la model card no declara idiomas y el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H80_A40_dd2048_bs64_tf_true
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
