# minodori/so101_tomato_v7b_act

## Resumen
so101_tomato_v7b_act es una política de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.1 para controlar un brazo robótico SO-101. La tarea concreta es coger un tomate de PLA de 50 mm y depositarlo en una caja. El modelo lo publica el usuario minodori y se distribuye con licencia Apache 2.0 en formato safetensors para el pipeline `robotics` de Hugging Face.

El entrenamiento parte del dataset minodori/so101_tomato_v7b (ronda 7), con 60 episodios teleoperados: 30 posiciones repetidas dos veces. El checkpoint publicado corresponde al paso 100.000. Los pesos suman 51.668.614 parámetros y el repositorio ocupa 0,2 GB, por lo que es un modelo compacto orientado a despliegue en un robot físico, no a generación de texto.

Su relevancia radica en que documenta resultados de éxito en robot real separando posiciones demostradas, interpoladas y fuera del área entrenada, lo que permite evaluar de forma honesta la generalización espacial de una política ACT en una tarea de manipulación muy acotada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política robótica basada en observaciones, no en contexto textual) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantización documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo implementa una política ACT entrenada con la librería LeRobot 0.6.1. ACT es una arquitectura de imitación que predice "trozos" (chunks) de acciones a partir de las observaciones del robot y de imágenes de cámara, combinando un codificador visual con un transformer que genera secuencias de comandos de acción. No se dispone de datos sobre el detalle de capas, dimensiones internas, uso de RLHF/DPO ni composición ampliada del dataset más allá de lo indicado en la model card.

Las entradas declaradas son `observation.state` con 6 dimensiones, `observation.images.top` a 1280x720 y `observation.images.wrist` a 640x480. El entrenamiento se realizó sobre el dataset minodori/so101_tomato_v7b (60 episodios teleoperados en 30 posiciones, dos repeticiones por posición) y el checkpoint publicado corresponde al paso 100.000. Para el despliegue se documenta el uso de un coeficiente de ensemble temporal de 0,01, un límite de paso del brazo de 10 grados, un valor de pinza de 40 y un máximo de 40 segundos por intento.

## Capacidades
- Manipulación robótica de una sola tarea: recoger un tomate de PLA de 50 mm y colocarlo en una caja.
- Control de un brazo SO-101 a partir del estado articular (6 dimensiones) e imágenes de dos cámaras (vista superior y muñeca).
- Generalización espacial limitada a posiciones cercanas a las demostradas: según la model card, obtiene 17/18 en las 6 posiciones demostradas, 6/12 en 4 posiciones intermedias nunca demostradas y 0/12 en 4 posiciones fuera del área demostrada.
- Integración con el ecosistema LeRobot para carga de políticas y ejecución en robot real.
- No soporta generación de texto, código, tool calling, agentes, multilingüismo, visión semántica general ni audio; la visión se usa únicamente como observación para predecir acciones.

## Casos de uso
- Automatización de una celda de picking en laboratorio: el modelo ejecuta la recogida y depósito de tomates de PLA dentro del área de posiciones entrenadas, donde los datos muestran 17/18 éxitos en 6 posiciones demostradas.
- Validación de políticas ACT en investigación en robótica: sirve como referencia reproducible para estudiar generalización espacial comparando posiciones demostradas, interpoladas y fuera de área con los resultados publicados.
- Despliegue sobre brazo SO-101 con LeRobot: permite cargar los safetensors mediante la librería y ejecutar la política con el ensemble temporal de 0,01 y el límite de paso de 10 grados documentados.
- Pruebas de integración con cámaras duales: el modelo consume una vista superior a 1280x720 y una vista de muñeca a 640x480, útil como base para validar pipelines de adquisición de imagen en sistemas embebidos.
- Benchmark de éxito en robot real: la protocolización de 3 intentos por posición y un máximo de 40 segundos por intento sirve como plantilla de evaluación para otras políticas de manipulación.
- Base para fine-tuning en tareas de pick-and-place similares: al partir de 60 episodios teleoperados y un tamaño de 0,2 GB, puede reentrenarse con nuevos objetos o posiciones en un robot SO-101.
- Docencia en robótica de imitación: el repositorio asociado con scripts y análisis permite reproducir el entrenamiento y la evaluación con LeRobot 0.6.1.

## Benchmarks y rendimiento
Los únicos datos publicados son las tasas de éxito en robot real, con 3 intentos por posición:

| Condición | Éxitos |
|---|---|
| 6 posiciones demostradas | 17/18 |
| 4 posiciones intermedias nunca demostradas | 6/12 |
| 4 posiciones fuera del área demostrada | 0/12 |

No se han publicado resultados de benchmarks en la información disponible para MMLU, HumanEval, GSM8K ni métricas estándar de modelos de lenguaje, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra exacta; con 51,7 millones de parámetros y pesos en safetensors el modelo es muy pequeño y el repositorio ocupa 0,2 GB, por lo que cabría en GPU consumer de gama media o incluso en CPU, aunque no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada. El despliegue documentado es en el robot físico SO-101 con LeRobot 0.6.1.
- Cabe en GPU consumer: previsiblemente sí por tamaño de parámetros, pero no hay datos publicados de latencia ni de consumo.
- Opciones de despliegue: LeRobot 0.6.1; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica ACT.
- Latencia y throughput: no disponibles; la model card solo indica un máximo de 40 segundos por intento y un límite de paso de 10 grados en el brazo.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona ACT y el repositorio so101-tomato-act-dp incluye scripts de análisis que podrían referenciar políticas alternativas como Diffusion Policy (DP, por las siglas del repositorio), pero no se aportan datos de comparación.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_tomato_v7b_act | 51.668.614 | no disponible | 17/18 en demostradas; 6/12 interpoladas; 0/12 fuera de área | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Generalización espacial muy limitada: 0/12 éxitos en posiciones fuera del área demostrada y 6/12 en posiciones intermedias.
- El autor indica explícitamente que el resultado solo es válido para este robot, tablero, cámara y tomate concretos; no hay garantía de transferencia a otros montajes.
- Evaluación reducida: un único entrenamiento y 3 intentos por posición, por lo que las cifras tienen alta incertidumbre estadística.
- No es un modelo de lenguaje: no soporta texto, código, razonamiento, tool calling, agentes ni capacidades multilingües.
- No se documentan sesgos, riesgos de alucinación en el sentido habitual, puesto que la salida son acciones robóticas; el riesgo relevante es ejecutar movimientos incorrectos en el robot físico.
- Requiere supervisión en producción: se recomienda aplicar los límites de seguridad documentados (paso máximo de 10 grados, 40 segundos por intento) para evitar colisiones.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución y aviso de cambios, sin restricciones adicionales documentadas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere ausencia de validación externa por parte de la comunidad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/minodori/so101_tomato_v7b_act
- Dataset de entrenamiento: https://huggingface.co/datasets/minodori/so101_tomato_v7b
- Repositorio con scripts y análisis: https://github.com/minodori/so101-tomato-act-dp
- Librería LeRobot: no se proporciona enlace en la información disponible.
