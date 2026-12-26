# brotherkiki/my_policy1

## Resumen

`brotherkiki/my_policy1` es una política de robótica entrenada con LeRobot que implementa el método Action Chunking with Transformers (ACT), presentado en el artículo arXiv 2304.13705. El modelo predice bloques cortos de acciones futuras ("chunks") en lugar de pasos individuales, y se entrena por imitación a partir de datos de teleoperación. Lo publica el usuario `brotherkiki` en el Hub de Hugging Face, con fecha de creación y actualización el 26 de diciembre de 2026, y está pensado para controlar un robot `so_follower` con dos cámaras (`wrist` y `top`).

El caso de uso concreto para el que se ha entrenado es una única tarea: "Grab the red cube". La política consume el estado articular del robot (`observation.state`, vector de 6 componentes) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 componentes a 30 FPS. Los pesos ocupan unos 0,2 GB y suman 51.668.614 parámetros en formato safetensors, por lo que es un modelo ligero en comparación con los LLM habituales, pero relevante dentro de la categoría de políticas de imitación porque muestra el flujo completo de LeRobot 0.7.2 (grabación, entrenamiento y despliegue con `lerobot-rollout`) en un repositorio reproducible.

Su interés ahora es doble: por un lado, sirve como ejemplo mínimo de política ACT entrenada con 50 episodios y 35.354 fotogramas; por otro, la licencia no está definida y no hay resultados de evaluación publicados, lo que condiciona cualquier reutilización en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones, entrenado por imitación |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica como ventana de texto; observa secuencias de imagenes y estado por paso) |
| Tipos de cuantizacion | no disponible (solo safetensors en FP32/BF16 segun LeRobot) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Robot objetivo | `so_follower` |
| Camaras de entrada | `wrist`, `top` (3 x 480 x 640 cada una) |
| Entrada de estado | `observation.state`, vector `(6,)` |
| Salida | `action`, vector `(6,)` a 30 FPS |
| Libreria | lerobot (version 0.7.2 en entrenamiento) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación que combina un backbone visual, un codificador transformer sobre las observaciones y un decodificador autoregresivo que emite bloques de hasta `chunk_size` acciones (típicamente 100 en la configuración de LeRobot). Al predecir varios pasos a la vez, reduce el error compuesto que aparece cuando el modelo se retroalimenta con sus propias predicciones, y permite ejecutar acciones en bucle abierto dentro del chunk. El repositorio indica dos cámaras (`wrist` y `top`), lo que implica que el propio repositorio de LeRobot no codifica en la model card la configuración exacta de fusión de ambas vistas, pero el número de parámetros totales (51,7 M) es consistente con una política ACT con backbone visual tipo ResNet.

El entrenamiento se realizó con LeRobot 0.7.2 durante 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. El dataset asociado, `brotherkiki/record-test_20261225_152822`, contiene 50 episodios, 35.354 fotogramas a 30 FPS y la tarea única "Grab the red cube". No se menciona RLHF, DPO ni ajuste por preferencias, algo esperable en una política de imitación supervisada. La model card no detalla la composición del dataset, aumentos de datos ni si se usaron técnicas de decodificación especulativa o atención lineal; no hay información disponible a ese respecto.

## Capacidades

- Control robótico por imitación: genera acciones articulares de 6 dimensiones para el robot `so_follower` a 30 FPS.
- Percepción visual multitoma: procesa simultáneamente las cámaras `wrist` y `top` (imágenes de 3 x 480 x 640) y el estado del robot.
- Predicción en bloques de acciones (action chunking) para ejecutar varios pasos con menor acumulación de error respecto al control paso a paso.
- Ejecución autónoma limitada a la tarea entrenada: "Grab the red cube". No tiene capacidades fuera de esa tarea.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para ejecución, `lerobot-train` para reentrenar, CLI `lerobot-*`.
- No soporta tool calling, agentes multi-paso ni razonamiento verbal; no es un modelo de lenguaje.
- No tiene capacidades multilingües, de visión-semántica ni de audio.

## Casos de uso

- Automatización de picking en laboratorio: la política ejecuta la tarea "Grab the red cube" directamente sobre un `so_follower` con dos cámaras, a 30 FPS, usando `lerobot-rollout`. Es adecuada porque el modelo está entrenado quirúrgicamente sobre esa tarea con 50 episodios y 35.354 fotogramas.
- Reproducción de una demostración de imitación en bucle: grabar nuevos episodios en el mismo robot y evaluar la tasa de éxito de la política con la CLI de rollout, comparando frente a la versión original.
- Base de partida para ajuste fino en una tarea similar: reentrenar con `lerobot-train --policy.type=act` usando el dataset propio del usuario, aprovechando que la política ACT tiene 51,7 M parámetros y cabe en una GPU de consumo.
- Prototipado de pipelines de datos robóticos: usar el repo como ejemplo del formato de observaciones (`observation.state`, `observation.images.wrist`, `observation.images.top`) para validar el flujo de grabación y despliegue de LeRobot 0.7.2.
- Docencia y validación de hardware de bajo coste: comprobar que el montaje `so_follower` + dos cámaras OpenCV a 640x480 y 30 FPS funciona de extremo a extremo antes de escalar a tareas más complejas.
- Evaluación comparativa de métodos de imitación: servir como referencia ACT frente a otras políticas (difusión, VLA, etc.) en el mismo robot y dataset, siempre que se documenten los resultados de éxito, que en este repositorio no se han publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación de la política ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito por tarea ni comparaciones numéricas frente a otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra exacta; con 51,7 M parámetros en safetensors (0,2 GB de repo) la inferencia de la política ocupa previsiblemente menos de 1 GB de memoria, aunque la carga del codificador visual y las dos imágenes de 480x640 añaden overhead. No hay datos oficiales.
- GPU recomendadas: no especificadas por el autor. Por tamaño, la política cabe en cualquier GPU con al menos 2-4 GB de VRAM, incluidas RTX 3050, RTX 3060 y superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna de escritorio, aunque no hay mediciones publicadas.
- Opciones de despliegue: LeRobot en Python/PyTorch con la CLI `lerobot-rollout` (estrategia `base`), como se documenta en la model card. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM.
- Latencia y throughput: no disponibles. El bucle de control de la política se ejecuta a 30 FPS según la configuración de las cámaras y la frecuencia del dataset; no hay mediciones de latencia extremo a extremo publicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `brotherkiki/my_policy1` | ACT (LeRobot) | 51,7 M | estado (6,) + 2 camaras 480x640 | no disponible | Hub de Hugging Face, 0 descargas, 0 likes |
| Políticas ACT oficiales de LeRobot (p. ej. `lerobot/act_*`) | ACT (LeRobot) | no disponible en esta fuente | segun dataset (varia) | no disponible en esta fuente | Hub de Hugging Face, mantenidas por el proyecto LeRobot |
| Políticas de difusión de LeRobot (`diffusion`) | Diffusion policy | no disponible en esta fuente | segun dataset (varia) | no disponible en esta fuente | Hub de Hugging Face, mantenidas por el proyecto LeRobot |
| VLA generalistas (p. ej. OpenVLA) | Vision-Language-Action | orden de miles de millones (no verificado aqui) | imagenes + instruccion de lenguaje | no disponible en esta fuente | investigacion abierta |

No se dispone de datos suficientes en la información proporcionada para comparar tasas de éxito, número de parámetros ni contexto con otras políticas. La comparación estructural más directa es con la propia familia ACT implementada en LeRobot, que comparte arquitectura y flujo de entrenamiento; las políticas VLA son de otra categoría y requieren instrucciones de lenguaje, cosa que esta política no contempla.

## Limitaciones y advertencias

- Licencia sin definir: la model card marca "License: [More Information Needed]" y el Hub no informa de licencia. No debe usarse en producción hasta que el autor aclare la licencia.
- Tarea extremadamente acotada: el modelo solo está entrenado para "Grab the red cube". No generaliza a otras tareas, objetos ni escenas.
- Sin resultados de evaluación: no hay tasas de éxito ni condiciones de prueba documentadas; no se puede confiar en su rendimiento real sin evaluarlo en el robot.
- Riesgo de sobreajuste y de dominio: 50 episodios y una única tarea implican una variabilidad mínima en condiciones (posiciones, iluminación, distractor). No se documentan datos de aumentación ni diversidad de la escena.
- Dependencia del robot y de las cámaras: las observaciones están fijadas al `so_follower` y a las cámaras `wrist` y `top` en 480x640 y 30 FPS. Cambiar robot, resolución o nombre/posición de cámara invalida la política.
- Dependencia de la versión de LeRobot: entrenado con LeRobot 0.7.2; versiones distintas pueden cambiar la interfaz de la política o el formato de observaciones.
- Acumulación de errores en ejecución en bucle abierto: el action chunking reduce pero no elimina el error compuesto; el modelo no reacciona a fallos intermedios más allá de lo aprendido en la imitación.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no acepta instrucciones en lenguaje natural, por lo que no puede usarse como una VLA.
- Sesgos conocidos: no hay análisis de sesgo publicado por el autor. En políticas de imitación el sesgo proviene del dataset de teleoperación y de la escena concreta, y no es cuantificable con la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/brotherkiki/my_policy1
- Dataset de entrenamiento: https://huggingface.co/datasets/brotherkiki/record-test_20261225_152822
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Visualizador del dataset en LeRobot: https://huggingface.co/spaces/lerobot/visualize_dataset?path=brotherkiki/record-test_20261225_152822
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de la CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
