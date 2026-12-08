# JanPnr/act_pick_small_box_arms_only

## Resumen

`JanPnr/act_pick_small_box_arms_only` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705. No es un modelo de lenguaje: es un controlador visomotor que recibe el estado de las articulaciones (26 dimensiones) y dos imágenes de cámaras de alta posición (480x640 píxeles cada una) y emite un vector de acción de 26 dimensiones para un robot Unitree G1D con brazos Brainco. La política predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y produce movimientos más suaves.

El modelo fue entrenado y publicado con LeRobot 0.7.0 sobre un dataset propio de 50 episodios y 137.654 fotogramas a 30 FPS, para una única tarea: coger una caja pequeña y colocarla dentro de una caja grande. Con 51,7 millones de parámetros y un repositorio de 0,2 GB, es un modelo pequeño y especializado, pensado para ejecutarse en el propio robot o en un equipo con GPU de consumo.

Su relevancia es la de un ejemplo típico de política de imitación de código abierto: demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento, despliegue) y sirve como referencia para quien quiera entrenar políticas ACT para tareas de manipulación con brazos. No obstante, al ser un modelo de un solo autor, sin licencia declarada y sin evaluación publicada, debe tratarse como material de experimentación, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.709.594 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes y estado, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (modelo visomotor, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | `observation.state` (26,), `observation.images.cam_left_high` (3, 480, 640), `observation.images.cam_right_high` (3, 480, 640) |
| Salida | `action` (26,) |
| Tipo de robot | Unitree_G1D_Brainco_ArmsOnly |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un transformer de imitación que combina un backbone visual (codificador de imágenes de las dos cámaras) con un decoder que genera un chunk de acciones futuras en cada paso de inferencia. La predicción por chunks, en lugar de acción a acción, es la innovación central del método: reduce la varianza entre pasos, mitiga el error compounding típico de las políticas de imitación y permite movimientos más fluidos. El modelo consume el estado articular de 26 dimensiones y dos vistas de cámara a 480x640 y 30 FPS, y produce un vector de acción de 26 dimensiones.

El entrenamiento se realizó con LeRobot 0.7.0 durante 30.000 pasos, con batch de 16, optimizador AdamW, learning rate de 1e-5 y semilla 1000. El dataset consta de 50 episodios teleoperados y 137.654 fotogramas a 30 FPS para una sola tarea ("Pick up the small box and place it into the large box"). No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; se trata de aprendizaje por imitación supervisado puro sobre demostraciones humanas.

## Capacidades

- Control visomotor de brazos robóticos: genera comandos articulares de 26 dimensiones a partir de estado y dos imágenes.
- Predicción de chunks de acción, que suaviza la trayectoria y reduce la acumulación de error.
- Ejecución de una tarea concreta de manipulación: coger una caja pequeña y depositarla en una caja grande.
- Fusión de dos vistas de cámara de alta posición (`cam_left_high`, `cam_right_high`) para estimación de pose relativa de objetos.
- Integración nativa con LeRobot: despliegue mediante `lerobot-rollout` y reentrenamiento mediante `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües; es una política puramente motora.

## Casos de uso

- Automatización de picking y placing en líneas de montaje: la política ejecuta la secuencia coger caja pequeña y depositarla en caja grande a partir de las dos cámaras, adecuada para tareas repetitivas de clasificación de piezas.
- Base para fine-tuning en tareas de manipulación similares: al ser un checkpoint ACT pequeño (51,7 M de parámetros), sirve como inicialización para reentrenar con nuevos datasets de LeRobot y reducir el número de demostraciones necesarias.
- Prototipado rápido de pipelines de imitación: permite validar el flujo completo grabación-entrenamiento-despliegue de LeRobot en un robot Unitree G1D con brazos Brainco antes de invertir en datasets mayores.
- Investigación en aprendizaje por imitación: útil para reproducir experimentos de ACT, comparar variantes de chunking y estudiar robustez ante cambios de posición de objetos o iluminación.
- Docencia y demostraciones: su tamaño reducido y su dependencia de dos cámaras estándar lo hacen manejable para prácticas de robótica con hardware asequible.
- Evaluación de infraestructura de inferencia en el borde: al ser un modelo de 0,2 GB y 51,7 M de parámetros, permite medir latencia y throughput de políticas visomotoras en GPUs de consumo o en el propio robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (51,7 M de parámetros equivalen a unos 207 MB de pesos, más activaciones de dos imágenes de 480x640); en la práctica, menos de 2 GB contando buffers de LeRobot y cámaras.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna de consumo e incluso en iGPU con suficiente memoria compartida; también es viable en CPU para inferencia a baja frecuencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=JanPnr/act_pick_small_box_arms_only`), integración directa en el bucle de control del robot Unitree G1D; no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependerán del hardware, de la frecuencia de las cámaras (30 FPS en entrenamiento) y del bucle de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JanPnr/act_pick_small_box_arms_only | 51,7 M | 2 imagenes 480x640 + estado 26D | Pick and place de caja pequena | no disponible | Hugging Face (0 descargas) |
| ACT original (paper 2304.13705) | no disponible | imagenes + estado | Multiples tareas de manipulacion | codigo abierto (repo del paper) | Repo de investigacion |
| Politicas LeRobot ACT genericas | variable | imagenes + estado | Multiples tareas | variable segun autor | Hugging Face Hub |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo se ha entrenado para "Pick up the small box and place it into the large box"; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido: 50 episodios y 137.654 fotogramas; la robustez ante cambios de posición, iluminación, distractores u objetos distintos es incierta.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad.
- Sin licencia declarada: no se especifican condiciones de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Dependencia de hardware específico: el robot Unitree_G1D_Brainco_ArmsOnly y los nombres de cámara (`cam_left_high`, `cam_right_high`) deben coincidir exactamente con los del entrenamiento.
- Riesgo de sobreajuste al entorno de grabación: al ser imitación pura sin aumentos documentados, cambios en la escena pueden degradar el comportamiento.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no admite instrucciones en lenguaje natural ni tool calling.
- Advertencia de seguridad: es una política motora que controla brazos físicos; debe supervisarse y limitarse con paradas de emergencia y límites de par.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JanPnr/act_pick_small_box_arms_only
- Dataset de entrenamiento: https://huggingface.co/datasets/JanPnr/pick_small_box_arms_only
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalacion de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guia de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabacion y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=JanPnr/pick_small_box_arms_only
