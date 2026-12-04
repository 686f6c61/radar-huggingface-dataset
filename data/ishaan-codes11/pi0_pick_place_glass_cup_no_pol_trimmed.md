# Ishaan-codes11/pi0_pick_place_glass_cup_no_pol_trimmed

## Resumen

pi0_pick_place_glass_cup_no_pol_trimmed es un ajuste fino (fine-tuning) del modelo fundacional de robotica pi0 (Pi0) desarrollado por Physical Intelligence, adaptado a la libreria LeRobot de Hugging Face. Se trata de una politica Vision-Language-Action (VLA) generalista que interpreta entradas visuales e instrucciones en lenguaje natural para controlar robots, y en este caso concreto ha sido especializada en una unica tarea de manipulacion: recoger un vaso de cristal y colocarlo en una zona roja.

El modelo parte de lerobot/pi0_base y se ha entrenado sobre un dataset propio de 50 episodios y 11.973 frames a 30 FPS, con 30.000 pasos de entrenamiento y un batch size de 1. El resultado es una politica de imitacion altamente especializada para el robot so_follower con dos camaras (front y wrist), que consume un estado de 6 dimensiones y produce acciones de 6 dimensiones.

Es relevante como ejemplo practico del flujo de trabajo de LeRobot para ajustar modelos VLA fundacionales a tareas concretas de robotica, aunque su utilidad fuera de ese escenario especifico es muy limitada. Con 4.028.019.472 parametros y un repositorio de 8,9 GB, es un modelo pesado orientado a inferencia en robot fisico, no a generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) pi0, implementacion LeRobot adaptada de OpenPI |
| Parametros totales | 4.028.019.472 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en pi0, una politica VLA generalista de Physical Intelligence que combina comprension visual, interpretacion de instrucciones en lenguaje natural y generacion de acciones motoras. La implementacion utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La politica consume dos flujos visuales (`observation.images.front` y `observation.images.wrist`, ambos de 3x480x640) junto con el estado del robot (`observation.state`, vector de 6 dimensiones) y produce un vector de accion de 6 dimensiones.

El ajuste fino se realizo sobre el dataset Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed, compuesto por 50 episodios y 11.973 frames a 30 FPS, con una unica tarea: "Pick up the glass cup and place it in the red area". La configuracion de entrenamiento fue de 30.000 pasos, batch size de 1, optimizador AdamW, learning rate de 2,5e-05 y semilla 1000, usando LeRobot 0.6.2. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset mas alla de los episodios indicados, ni sobre tecnicas de RLHF o DPO.

## Capacidades

- Control robotico de manipulacion: genera acciones de 6 dimensiones para el robot so_follower a partir de observaciones visuales y de estado.
- Percepcion visual multimodal: procesa simultaneamente dos camaras (frontal y de muneca) a resolucion 480x640.
- Ejecucion de una tarea especifica de pick-and-place: recoger un vaso de cristal y depositarlo en una zona roja designada.
- Condicionamiento por instruccion en lenguaje natural: acepta la tarea como prompt de texto ("Pick up the glass cup and place it in the red area.").
- Inferencia en tiempo real via `lerobot-rollout` a 30 FPS.
- No se ha documentado soporte de tool calling, function calling, agentes multi-paso, capacidades multilingues ni modos de razonamiento extendido.

## Casos de uso

- Automatizacion de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger un vaso y colocarlo en una zona marcada, adecuado para experimentos de robotica de imitacion con el robot so_follower.
- Prototipado de pipelines de imitacion con LeRobot: sirve como referencia de como ajustar pi0_base a un dataset propio de 50 episodios y desplegar la politica con `lerobot-rollout`.
- Validacion de hardware y calibracion: util para verificar la configuracion de camaras (front y wrist a 640x480 y 30 FPS) y el puerto del robot antes de entrenar politicas mas complejas.
- Demostracion de generalizacion limitada: permite estudiar como se comporta un VLA fundacional ajustado a una unica tarea y medir su robustez ante variaciones de posicion o iluminacion.
- Base para ajustes posteriores: al derivar de pi0_base, puede servir como punto de partida para fine-tunings adicionales sobre tareas relacionadas de manipulacion.
- Docencia y formacion en robotica: ejemplo completo y reproducible del ciclo grabar datos, entrenar y desplegar una politica VLA con LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.028 millones de parametros en safetensors (8,9 GB de repositorio), la inferencia en precision completa requiere del orden de 16 GB o mas, y en cuantizacion de 8 bits podria situarse alrededor de 8-10 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, se espera que requiera GPU de clase profesional (A100, H100) o consumer de gama alta con suficiente VRAM.
- Cabe en GPU consumer: no confirmado; probablemente en RTX 4090 (24 GB) en precision reducida, aunque no hay datos oficiales.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecucion en robot y `lerobot-train` para entrenamiento), con soporte de CUDA (`--policy.device=cuda`).
- Latencia y throughput estimados: no disponibles; el dataset se grabo a 30 FPS, lo que sugiere que la politica se ejecuta en ese orden de frecuencia, pero no se confirma el rendimiento real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi0_pick_place_glass_cup_no_pol_trimmed | 4.028 M | no disponible | Pick-and-place de vaso (so_follower) | apache-2.0 | Hugging Face (LeRobot) |
| lerobot/pi0_base | no disponible | no disponible | Politica VLA generalista | no disponible | Hugging Face (LeRobot) |
| OpenPI (Physical Intelligence) | no disponible | no disponible | Politicas VLA generalistas | no disponible | Repositorio OpenPI |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el modelo solo ha sido entrenado para una tarea concreta ("Pick up the glass cup and place it in the red area") y no se espera que generalice a otras tareas de manipulacion.
- Sin resultados de evaluacion: la model card no reporta tasas de exito ni pruebas en robot real, por lo que se desconoce su fiabilidad.
- Dataset pequeno: 50 episodios y 11.973 frames son un volumen reducido, lo que puede limitar la robustez ante variaciones de posicion, iluminacion o distractores.
- Dependencia de hardware especifico: requiere el robot so_follower y dos camaras con nombres y indices concretos; no funciona con otras configuraciones sin reentrenamiento.
- Sin informacion sobre sesgos, alucinacion o limitaciones de idioma: al ser un modelo de robotica, estos riesgos no aplican de la misma forma que en modelos de lenguaje, pero no se han documentado.
- Licencia apache-2.0: permite uso comercial, pero el modelo base lerobot/pi0_base puede tener condiciones adicionales no detalladas en la informacion disponible.
- Sin datos de cuantizacion ni de despliegue en GPU consumer: no se confirma que pueda ejecutarse fuera de entornos con GPU profesional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ishaan-codes11/pi0_pick_place_glass_cup_no_pol_trimmed
- Modelo base: https://huggingface.co/lerobot/pi0_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
- Visualizacion del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ishaan-codes11/pick_place_glass_cup_no_pol_trimmed
- Blog de pi0 (Physical Intelligence): https://www.physicalintelligence.company/blog/pi0
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guia de pi0 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi0
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
