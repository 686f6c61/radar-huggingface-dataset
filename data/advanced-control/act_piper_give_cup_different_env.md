# advanced-control/act_piper_give_cup_different_env

## Resumen

`act_piper_give_cup_different_env` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv 2304.13705, y distribuida mediante la librería LeRobot de Hugging Face. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación de horizonte corto.

La política está especializada en una única tarea: entregar una taza con un robot Piper, fusionando datos de varios entornos de salón (`piper_give_cup_merged_living_room`). Consume el estado articular de 7 dimensiones y tres cámaras RGB de 360x640 (mano, pecho y vista superior), y produce un vector de acción de 7 dimensiones a 15 FPS.

Con 51.670.663 parámetros y un repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en el robot real, no para uso en servidores de propósito general. Su relevancia es la de un artefacto reproducible de investigación en robótica de imitación, empaquetado según el estándar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un encoder visual (típicamente ResNet) que procesa las tres cámaras de entrada, y un decodificador que genera chunks de acciones. La predicción por chunks permite modelar la multimodalidad de las demostraciones humanas y suaviza la ejecución. El estado de observación es un vector de 7 dimensiones y la salida de acción también es de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-05 y semilla 1000, sobre el dataset `advanced-control/piper_give_cup_merged_living_room` (110 episodios, 57.677 frames a 15 FPS, tarea etiquetada como "task"). No se documenta el uso de RLHF, DPO ni técnicas de refuerzo; es imitación supervisada pura sobre teleoperación. No se especifica el número de tokens ni la composición detallada del dataset más allá de los episodios y frames indicados.

## Capacidades

- Generación de acciones de manipulación robótica de 7 dimensiones (posición y orientación del efector) a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa simultáneamente `camera_hand`, `camera_chest` y `camera_top` a resolución 360x640.
- Ejecución de una tarea concreta de entrega de taza ("give cup") en entornos de salón fusionados.
- Predicción por chunks de acciones, lo que mejora la estabilidad frente a políticas paso a paso.
- Integración con el ecosistema LeRobot: rollout con `lerobot-rollout` y reentrenamiento con `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por imitación: servir como política de referencia reproducible para comparar variantes de ACT sobre el mismo dataset y configuración de entrenamiento.
- Benchmark de manipulación con robot Piper: evaluar la transferencia de una política entrenada en varios entornos de salón a un entorno nuevo, midiendo tasa de éxito por trial.
- Base para fine-tuning: reentrenar con `lerobot-train` sobre datos propios de entrega de objetos y comparar curvas de pérdida con la configuración documentada (100k pasos, lr 1e-05).
- Despliegue en robot real de bajo coste: al tener 51,7 M de parámetros y 0,2 GB de pesos, la inferencia cabe en GPUs de consumo y en sistemas embebidos con acelerador, sin necesidad de clúster.
- Docencia y formación en robótica: ejemplo completo del flujo LeRobot (grabación, entrenamiento, rollout) con tres cámaras y una tarea acotada.
- Pruebas de robustez visual: analizar cómo afectan cambios de iluminación, posiciones de objeto o distracciones a una política ACT entrenada con 110 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet").

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa para 51,7 M de parámetros; el cuello de botella es el procesamiento de tres imágenes de 360x640 por paso, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). Para entrenamiento, se recomienda una GPU con 16 GB o más por el batch de imágenes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer modernas; incluso es viable en CPU para inferencia a baja frecuencia, aunque no se documenta latencia.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), integración con el stack LeRobot en PyTorch; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; el dataset se grabó a 15 FPS, lo que sugiere que la política debe operar en ese orden de frecuencia, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_give_cup_different_env | 51,7 M | no aplica | Entrega de taza con robot Piper | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | Manipulación genérica | variable | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | Manipulación genérica | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre esta política y alternativas, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: entrenada para una única tarea ("task") de entrega de taza; no generaliza a otras tareas sin reentrenamiento.
- Dataset pequeño: 110 episodios y 57.677 frames; riesgo alto de sobreajuste al entorno y a las posiciones de cámara concretas.
- Sin evaluación publicada: no hay tasa de éxito medida, por lo que no se puede afirmar su robustez en producción.
- Dependencia de hardware específico: requiere un robot Piper y tres cámaras con los nombres e índices exactos (`camera_hand`, `camera_chest`, `camera_top`); cualquier cambio de montaje invalida la política.
- Sin capacidades de lenguaje: no procesa texto ni instrucciones; la etiqueta de tarea es fija ("task").
- Riesgo de alucinación en el sentido de acciones no válidas: como toda política de imitación, puede generar trayectorias fuera de distribución ante observaciones novedosas.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del dataset asociado antes de reutilizarlo.
- Sin información sobre sesgos demográficos o de entorno; la fusión de entornos de salón puede no cubrir condiciones de iluminación u oclusión diversas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_give_cup_different_env
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_give_cup_merged_living_room
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_give_cup_merged_living_room
