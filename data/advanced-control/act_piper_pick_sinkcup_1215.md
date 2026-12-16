# advanced-control/act_piper_pick_sinkcup_1215

## Resumen

`advanced-control/act_piper_pick_sinkcup_1215` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones (action chunks) en lugar de pasos individuales. El modelo ha sido entrenado y publicado en el Hub mediante LeRobot, la librería de robótica de Hugging Face, por el usuario `advanced-control`.

La política está especializada en una tarea concreta de manipulación sobre un robot tipo Piper: recoger un objeto denominado "sinkcup". Consume el estado articular del robot (vector de 7 dimensiones) junto con tres cámaras (mano, pecho y vista superior, cada una a 360x640) y produce un vector de acción de 7 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robótica, no a despliegue en servidores de texto.

Su relevancia radica en que ejemplifica el flujo completo de LeRobot: dataset teleoperado, entrenamiento con configuración reproducible y política lista para ejecutar con `lerobot-rollout`. Es un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, pensado para reproducir una tarea específica en un robot concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de política robótica por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa las tres cámaras de entrada) con un transformer que predice un chunk de acciones futuras en cada paso de inferencia. Esta predicción por chunks reduce el error de acumulación típico de las políticas que predicen una sola acción por paso y mejora la estabilidad en tareas de manipulación. La entrada de estado es un vector de 7 dimensiones y la salida de acción también es de 7 dimensiones, lo que corresponde a un brazo robótico de 6 grados de libertad más una dimensión de pinza o efector final.

El entrenamiento se realizó sobre el dataset `advanced-control/piper_give_sinkcup_1215`, con 60 episodios, 42.517 frames y una tasa de 15 FPS, lo que equivale a aproximadamente 47 minutos de datos teleoperados. La configuración de entrenamiento fue: 100.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot versión 0.6.1. No se documenta el uso de RLHF, DPO ni refuerzo; es aprendizaje por imitación supervisado puro sobre demostraciones.

## Capacidades

- Generación de acciones robóticas: predice chunks de acciones de 7 dimensiones a partir del estado articular y tres vistas de cámara.
- Percepción visual multi-cámara: procesa simultáneamente `camera_hand`, `camera_chest` y `camera_top` a resolución 360x640.
- Ejecución de una tarea específica: recoger el objeto "sinkcup" en el robot Piper.
- Integración con LeRobot: compatible con `lerobot-rollout` para ejecución en robot real y con `lerobot-train` para reentrenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de pensamiento (thinking) ni capacidades de audio.

## Casos de uso

- Replicación de la tarea de recogida en robot Piper: ejecutar la política con `lerobot-rollout` sobre un robot Piper calibrado con las tres cámaras en las posiciones entrenadas para reproducir la tarea "pick sinkcup".
- Punto de partida para fine-tuning en tareas similares: usar la configuración de entrenamiento documentada (100.000 pasos, batch 8, lr 1e-05) como base para entrenar políticas ACT en tareas de manipulación análogas con nuevos datasets teleoperados.
- Validación de pipelines de imitación en robótica: servir como caso de referencia para verificar que la instalación de LeRobot, la calibración de cámaras y el flujo de rollout funcionan correctamente antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: analizar el comportamiento de ACT con 60 episodios y 42.517 frames como ejemplo de régimen de datos reducido en manipulación.
- Benchmark interno de hardware de robótica: medir latencia de inferencia de una política ACT de 51,67 M de parámetros con tres cámaras a 15 FPS en distintas GPUs.
- Docencia y formación en robótica: demostrar el ciclo completo dataset teleoperado, entrenamiento y despliegue con LeRobot usando un modelo pequeño (0,2 GB) y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito en robot real ni comparativas numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 M de parámetros en safetensors (0,2 GB de repo), la inferencia cabe holgadamente en GPUs consumer de gama media, aunque el dato exacto no está publicado.
- GPU recomendadas: no disponible en la documentación; por tamaño del modelo, cualquier GPU con al menos 2-4 GB de VRAM debería ser suficiente, pero no hay confirmación oficial.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño de 0,2 GB, aunque no se documenta una lista de GPUs validadas.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=advanced-control/act_piper_pick_sinkcup_1215`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible. El dataset se grabó a 15 FPS, lo que sugiere que el bucle de control opera a esa frecuencia, pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (políticas ACT para robot Piper en la tarea "pick sinkcup"). Como referencia metodológica, ACT se describe en el paper arXiv:2304.13705, pero no se aportan resultados de otros modelos para comparar.

## Limitaciones y advertencias

- Modelo de nicho: entrenado para una única tarea ("pick sinkcup") en un robot Piper concreto; no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- Dataset muy reducido: 60 episodios y 42.517 frames; la robustez ante variaciones de posición, iluminación o distractores no está evaluada.
- Sin evaluación publicada: no hay tasa de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de la configuración de cámaras: las claves de observación (`camera_hand`, `camera_chest`, `camera_top`) y sus resoluciones (360x640) deben coincidir exactamente con las del entrenamiento; cualquier cambio invalida la política.
- Sin capacidades de lenguaje: no es un modelo de texto, por lo que no aplica a tareas de NLP, agentes o tool calling.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo no incluye garantías ni evaluación de seguridad física; el despliegue en robot real requiere supervisión y medidas de seguridad propias.
- Riesgo de alucinación en el sentido de acciones erróneas: como toda política de imitación, puede producir acciones fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Sin soporte multilingüe ni de contexto largo: no aplica a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pick_sinkcup_1215
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_give_sinkcup_1215
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_give_sinkcup_1215
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
