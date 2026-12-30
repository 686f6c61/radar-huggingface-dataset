# guswjdddd/pick_n_place_v2_smolvla_c20

## Resumen
`pick_n_place_v2_smolvla_c20` es una política de tipo vision-language-action (VLA) basada en SmolVLA y ajustada mediante imitación con LeRobot para la tarea robótica concreta «Pick up the red cube and place it on the green cube». El autor es el usuario de Hugging Face `guswjdddd` y el modelo parte del checkpoint base `lerobot/smolvla_base`. No es un modelo de lenguaje generalista, sino un controlador robótico que transforma observaciones visuales y de estado en acciones continuas de 6 grados de libertad para un robot `so_follower`.

SmolVLA se presenta como un VLA compacto y eficiente, diseñado para lograr un rendimiento competitivo con menores costes computacionales y poder desplegarse en hardware de consumo. En esta ficha, el checkpoint tiene 450.046.176 parámetros según los metadatos del Hub, un repositorio de 1,2 GB y una licencia Apache 2.0. Su relevancia práctica está en que permite reproducir un flujo completo de robótica de imitación desde un conjunto de datos de 100 episodios y 45.282 fotogramas a 30 FPS, usando tres cámaras (`wrist`, `top` y `belly`).

El modelo está pensado para un escenario muy acotado: manipulación pick-and-place de cubos rojo y verde con el robot indicado. La información disponible no documenta evaluación real, resultados de benchmarks ni idiomas soportados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA, política vision-language-action (VLA) para robótica; detalles internos de arquitectura no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de `lerobot/smolvla_base`, una política VLA compacta orientada a robótica y ejecutable con LeRobot. La model card describe SmolVLA como un modelo vision-language-action eficiente, con rendimiento competitivo y despliegue posible en hardware de consumo. No se detallan en la información disponible el backbone visual, el componente de lenguaje, el mecanismo de fusión multimodal ni el número exacto de capas o cabezas.

El entrenamiento se realizó mediante imitación supervisada sobre el conjunto de datos `guswjdddd/pick_n_place_v2_20261118_135308`, compuesto por 100 episodios, 45.282 fotogramas y una frecuencia de 30 FPS. La configuración documentada indica 30.000 pasos de entrenamiento, tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 0,0001, semilla 1000 y LeRobot 0.6.1. La tarea registrada es «Pick up the red cube and place it on the green cube». No se indica el número de tokens de entrenamiento, la composición del dataset más allá de los episodios y fotogramas, ni si se aplicaron técnicas de RLHF, DPO u otras fases de optimización posteriores.

Las entradas de la política son `observation.state` con forma `(6,)` y tres imágenes RGB de `(3, 480, 640)` procedentes de las cámaras `wrist`, `top` y `belly`. La salida es una acción continua de forma `(6,)`. El robot objetivo es `so_follower`. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal o mecanismos de razonamiento explícito.

## Capacidades
- Control robótico de manipulación pick-and-place para la tarea concreta de coger un cubo rojo y colocarlo sobre un cubo verde.
- Generación de acciones continuas de 6 dimensiones a partir de estado propioceptivo y tres vistas de cámara.
- Política de imitación condicionada por una instrucción textual de tarea.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue en robot `so_follower`.
- Ejecución en bucle mediante `lerobot-rollout` con estrategia base.
- No se documentan capacidades de generación de texto general, razonamiento conversacional, código, matemáticas, tool calling, agentes multi-paso, visión generalista, audio ni modo de pensamiento.
- No se documentan capacidades multilingües.

## Casos de uso
- Reproducción de la tarea pick-and-place en un robot `so_follower`: el modelo recibe el estado del robot y las imágenes de las cámaras `wrist`, `top` y `belly`, y produce acciones de 6 dimensiones para ejecutar la instrucción «Pick up the red cube and place it on the green cube».
- Validación de una canalización completa de imitación con LeRobot: sirve como ejemplo reproducible de entrenamiento con 100 episodios, 45.282 fotogramas y 30.000 pasos para comprobar instalación, grabación de datos, entrenamiento y despliegue.
- Pruebas de integración de hardware y calibración de cámaras: al requerir tres cámaras con resolución 640x480 y 30 FPS, el modelo permite verificar la correspondencia entre nombres de cámara, índices de dispositivo y claves de observación.
- Experimentos académicos o de laboratorio sobre políticas VLA compactas: el checkpoint puede utilizarse como referencia de ajuste fino de `lerobot/smolvla_base` en una tarea acotada y con licencia Apache 2.0.
- Comparación de estrategias de ajuste fino: al documentar hiperparámetros concretos, sirve para reproducir o modificar el entrenamiento y medir el efecto de cambios en pasos, lote o tasa de aprendizaje.
- Automatización de una celda de demostración robótica: el comando `lerobot-rollout` permite ejecutar la política durante una duración fija de 60 segundos sobre el robot y las cámaras configuradas, lo que resulta adecuado para demostraciones y grabaciones de vídeo.
- Recopilación de resultados reales de evaluación: la model card deja preparada una tabla de éxitos por tarea, de modo que el modelo puede emplearse para completar experimentos de tasa de éxito en condiciones controladas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que todavía no se han proporcionado resultados de evaluación para esta política.

| Tarea | Ensayos | Éxitos | Tasa de éxito |
|---|---|---|---|
| Pick up the red cube and place it on the green cube | no disponible | no disponible | no disponible |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de tamaño, el repositorio ocupa 1,2 GB y el modelo tiene 450.046.176 parámetros; el requisito real de memoria depende del runtime y del uso de precisión que no se documenta.
- GPU recomendadas: no disponibles en la información proporcionada. La descripción general de SmolVLA indica que puede desplegarse en hardware de consumo.
- Cabe en GPU de consumo: la información general de SmolVLA afirma que está pensado para hardware de consumo, pero no se enumeran modelos concretos como RTX 4090 ni otros.
- Opciones de despliegue: LeRobot mediante `lerobot-rollout` con `--strategy.type=base`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La inferencia se plantea a 30 FPS en la grabación de datos, pero no se documenta el rendimiento real de la política.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `guswjdddd/pick_n_place_v2_smolvla_c20` | 450.046.176 | no disponible | Sin resultados de evaluación publicados | Apache 2.0 | Repositorio de Hugging Face disponible |
| `lerobot/smolvla_base` | no disponible | no disponible | Modelo base de SmolVLA; no se detallan resultados en la información disponible | no disponible | Disponible como checkpoint base en Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El modelo está ajustado para una única tarea y una configuración de robot concretas (`so_follower` con cámaras `wrist`, `top` y `belly`); no debe asumirse generalización a otros objetos, posiciones o robots.
- No se han publicado resultados de evaluación real, por lo que la tasa de éxito en producción es desconocida.
- La entrada visual esperada es de `(3, 480, 640)` por cámara y la instrucción textual debe coincidir con la tarea de entrenamiento; cambios en iluminación, distractores o posiciones pueden afectar al comportamiento.
- No se documentan sesgos, riesgos de alucinación en sentido textual ni limitaciones idiomáticas porque el modelo no es un generador de texto generalista.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar el cumplimiento de las dependencias de LeRobot y de `lerobot/smolvla_base`.
- No se documentan requisitos de seguridad física para el robot; cualquier despliegue real debe incluir paradas de emergencia, límites de fuerza y supervisión humana.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso o validación independiente.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/guswjdddd/pick_n_place_v2_smolvla_c20)
- [Dataset de entrenamiento](https://huggingface.co/datasets/guswjdddd/pick_n_place_v2_20261118_135308)
- [Visualizador del dataset](https://huggingface.co/spaces/lerobot/visualize_dataset?path=guswjdddd/pick_n_place_v2_20261118_135308)
- [Modelo base lerobot/smolvla_base](https://huggingface.co/lerobot/smolvla_base)
- [Paper de SmolVLA](https://huggingface.co/papers/2506.01844)
- [Repositorio LeRobot](https://github.com/huggingface/lerobot)
- [Guía de SmolVLA en LeRobot](https://huggingface.co/docs/lerobot/main/en/smolvla)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Instalación de LeRobot](https://huggingface.co/docs/lerobot/main/en/installation)
- [Guía de hardware de LeRobot](https://huggingface.co/docs/lerobot/main/en/hardware_guide)
- [Grabación de datos y entrenamiento de políticas](https://huggingface.co/docs/lerobot/en/il_robots)
- [Chuleta de comandos CLI de LeRobot](https://huggingface.co/docs/lerobot/main/en/cheat-sheet)
- [Documentación de inferencia de LeRobot](https://huggingface.co/docs/lerobot/main/en/inference)
