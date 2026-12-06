# ak-zhaw2026/so101_pick_place_act_20261206_final

## Resumen

so101_pick_place_act_20261206_final es una política de control robótico entrenada mediante imitación con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. El modelo lo desarrolla el usuario ak-zhaw2026 y se distribuye a través de Hugging Face Hub empaquetado con la librería LeRobot. No es un modelo de lenguaje: es una política visomotora que consume el estado de las articulaciones y una imagen de cámara frontal para producir comandos de acción de 6 dimensiones en un robot tipo SO-101 (so_follower).

El modelo resuelve una tarea concreta de manipulación: recoger un objeto y depositarlo en una caja objetivo. Se entrenó sobre un dataset propio de 49 episodios teleoperados, con 22.636 fotogramas a 30 FPS. La arquitectura ACT predice fragmentos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y suaviza la ejecución en robots de bajo coste.

Es relevante como ejemplo reproducible de aprendizaje por imitación de extremo a extremo en hardware asequible: el repositorio pesa 0,2 GB, los pesos suman 51.668.614 parámetros y todo el flujo (grabación, entrenamiento, despliegue) se realiza con comandos de la CLI de LeRobot. No hay resultados de evaluación publicados ni licencia declarada, lo que limita su uso en producción sin verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control; ventana de observación definida por el chunk de acciones, sin dato publicado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo robótico, sin entrada de texto libre) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para aprendizaje por imitación que predice un chunk de acciones futuras a partir de la observación actual, en lugar de una única acción. El modelo recibe `observation.state` con forma `(6,)` y una imagen RGB frontal de `(3, 480, 640)` píxeles, y emite un vector `action` de `(6,)`. La model card no detalla el número de capas, dimensión oculta ni configuración del codificador visual, por lo que esos datos no están disponibles.

El entrenamiento se realizó con LeRobot 0.7.0 durante 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset de origen contiene 49 episodios y 22.636 fotogramas a 30 FPS de la tarea "Pick up the object and place it in the target box", grabados con teleoperación sobre un robot `so_follower` con una única cámara `front`. No se documenta composición del dataset, aumentos de datos, RLHF ni DPO (no aplicables en este paradigma).

## Capacidades

- Control visomotor de extremo a extremo para tareas de pick-and-place sobre robot SO-101.
- Predicción de chunks de acción que suavizan la trayectoria y reducen el error acumulado.
- Fusión de estado proprioceptivo de 6 dimensiones con imagen RGB frontal de 480x640.
- Ejecución autónoma de una única tarea aprendida ("Pick up the object and place it in the target box").
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, capacidades multilingües ni modos de pensamiento.
- No dispone de visión general más allá de la cámara frontal configurada en el entrenamiento.

## Casos de uso

- Recogida y colocación de objetos en línea de montaje: la política ejecuta la tarea entrenada sobre el robot SO-101 con la cámara frontal, adecuada para ciclos repetitivos de pick-and-place en un banco de pruebas.
- Base para fine-tuning en laboratorio: al estar empaquetada con LeRobot, sirve como punto de partida para reentrenar con `lerobot-train` sobre nuevos datasets y adaptar la política a otras posiciones de objeto.
- Docencia en aprendizaje por imitación: el flujo completo (49 episodios, 20.000 pasos, 0,2 GB) es lo bastante pequeño para reproducirse en un aula con una GPU de consumo.
- Prototipado de automatización de bajo coste: el robot SO-101 y la política de 51,7 M de parámetros permiten validar una celda de manipulación sin inversión en hardware industrial.
- Investigación en chunking de acciones: útil para comparar la predicción por chunks frente a políticas paso a paso en tareas de manipulación simples.
- Demostración de teleoperación a autonomía: el dataset y los pesos permiten trazar la cadena completa desde la grabación teleoperada hasta la ejecución autónoma con `lerobot-rollout`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni métricas de latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 51,7 M de parámetros y pesos en safetensors de 0,2 GB, la huella es muy reducida y cabe holgadamente en cualquier GPU de consumo moderna.
- GPU recomendadas: no especificadas por el autor; por tamaño, una RTX 3060 o superior es suficiente para inferencia, y el entrenamiento se realizó con `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, por el tamaño del modelo, aunque el requisito real lo marca el robot y las cámaras conectadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), y `lerobot-train` para reentrenamiento. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. La ejecución está sincronizada con la captura de cámara a 30 FPS y el bucle de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| so101_pick_place_act_20261206_final | 51,7 M | no disponible | sin evaluación publicada | no disponible | Hugging Face (LeRobot) |
| Políticas ACT genéricas de LeRobot | variable | no disponible | dependiente del dataset | según repositorio | Hugging Face |
| Diffusion Policy (alternativa de imitación) | variable | no disponible | no disponible | según implementación | repositorios de investigación |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sin licencia declarada: la model card marca la licencia como "More Information Needed", por lo que no se puede asumir uso comercial sin contactar con el autor.
- Sin evaluación: no hay tasas de éxito ni protocolo de validación, así que el rendimiento real es desconocido.
- Tarea única y cerrada: solo ejecuta "Pick up the object and place it in the target box"; no generaliza a otras instrucciones.
- Dataset pequeño: 49 episodios y 22.636 fotogramas implican riesgo de sobreajuste a posiciones, iluminación y objetos concretos del entorno de grabación.
- Dependencia de hardware: la política espera un robot `so_follower` con una cámara `front` a 640x480 y 30 FPS; cambios de cámara o calibración degradan la ejecución.
- Sin capacidades de lenguaje ni razonamiento simbólico: no admite tool calling, agentes ni instrucciones en lenguaje natural más allá de la etiqueta de tarea.
- Riesgo de fallo silencioso: al no haber métricas publicadas, cualquier despliegue en producción requiere una batería de ensayos propia antes de confiar en la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ak-zhaw2026/so101_pick_place_act_20261206_final
- Dataset de entrenamiento: https://huggingface.co/datasets/ak-zhaw2026/so101_pick_place_20261206_final
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ak-zhaw2026/so101_pick_place_20261206_final
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
