# Enrico2030/act_taschentuch

## Resumen

`Enrico2030/act_taschentuch` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705 y empaquetada con la librería LeRobot de Hugging Face. El modelo aprende una tarea de manipulación concreta —coger un paquete de pañuelos azul y depositarlo en un cuenco blanco— a partir de 50 episodios de teleoperación (34.600 fotogramas a 30 FPS) grabados sobre un robot tipo `so_follower` con dos cámaras (frontal y lateral).

No es un modelo de lenguaje: es un policy de robótica que consume el estado de las articulaciones (vector de 6 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un repositorio de 0,2 GB, está pensado para ejecutarse en el bucle de control de un robot de bajo coste (familia SO-100/SO-101 de LeRobot), no para servir texto.

Su relevancia es la de un ejemplo canónico y reproducible de imitation learning end-to-end: una receta completa (dataset, configuración de entrenamiento, comando de rollout) que cualquier desarrollador puede replicar con hardware asequible. La licencia no está declarada y no se han publicado resultados de evaluación, por lo que debe tratarse como una política experimental y no como un componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación fija por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea se especifica en inglés) |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors (repositorio LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de imitation learning que predice *chunks* de acciones (varias acciones futuras de una vez) en lugar de un único paso, lo que reduce el error de compounding y suaviza el control. La arquitectura combina un backbone visual (codificador de imágenes) con un transformer que atiende conjuntamente a las observaciones —estado de 6 dimensiones y dos cámaras de 480x640— y genera el vector de acción de 6 dimensiones. El paper original introduce además una técnica de *temporal ensembling* para promediar predicciones solapadas durante la ejecución.

El entrenamiento se realizó con LeRobot 0.7.1 durante 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000, sobre el dataset `Enrico2030/taschentuch_schale_sauber` (50 episodios, 34.600 fotogramas, 30 FPS). No se documenta el número de tokens ni composición del dataset más allá de la tarea única, ni si hubo etapas de RLHF/DPO (no aplica en imitation learning). Tampoco se especifica el backbone visual concreto ni el tamaño del chunk de acciones.

## Capacidades

- Control robótico de manipulación end-to-end para una tarea única: coger un paquete de pañuelos azul y colocarlo en un cuenco blanco.
- Predicción de chunks de acciones (6 dimensiones) a partir de estado de articulaciones e imágenes.
- Fusión multimodal de dos cámaras RGB (frontal y lateral) con el estado propioceptivo.
- Ejecución en bucle cerrado a 30 FPS sobre el robot `so_follower`.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un LLM.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Replicación de la tarea de pick-and-place: ejecutar la política sobre un SO-100/SO-101 con dos cámaras para recoger el paquete de pañuelos y soltarlo en el cuenco, usando `lerobot-rollout` con `--policy.path=Enrico2030/act_taschentuch`.
- Base para fine-tuning en tareas similares: reentrenar con `lerobot-train --policy.type=act` sobre un dataset propio de manipulación de objetos blandos, aprovechando la receta y los hiperparámetros publicados.
- Benchmark de referencia para comparar métodos de imitation learning (ACT vs. Diffusion Policy vs. VQ-BeT) en un setup de bajo coste con dos cámaras.
- Docencia y formación: ejemplo completo y reproducible del flujo LeRobot (grabación, entrenamiento, rollout) para cursos de robótica e IA.
- Pruebas de robustez visual: evaluar cómo afectan cambios de iluminación, posición del objeto o distracciones a una política entrenada con solo 50 episodios.
- Prototipado de automatización de laboratorio o cocina: demostrar la viabilidad de tareas de recogida y depósito con hardware consumer antes de invertir en políticas más grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tasas de éxito, número de ensayos ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en FP32 el modelo ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia, aunque la latencia a 30 FPS puede requerir GPU.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM para el rollout; para reentrenamiento se recomienda una GPU con 8-16 GB (RTX 3080/4090, A100) según el batch size y la resolución de imagen.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponibles; el control se ejecuta a 30 FPS según la configuración de las cámaras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Enrico2030/act_taschentuch | 51,7 M | no aplica | Pick-and-place de pañuelos en cuenco | no disponible | Hugging Face (LeRobot) |
| ACT original (paper 2304.13705) | no disponible | no aplica | Manipulación genérica (ALOHA) | código abierto (repo del paper) | Paper + repo |
| Diffusion Policy (Chi et al.) | no disponible | no aplica | Manipulación con difusión de acciones | código abierto | Repo + paper |
| VQ-BeT | no disponible | no aplica | Manipulación con tokenización de acciones | código abierto | Repo + paper |

La comparación cuantitativa de rendimiento no está disponible porque esta política no publica evaluaciones. A igualdad de tarea, ACT se caracteriza por ser más ligero y rápido de entrenar que Diffusion Policy, a costa de menor expresividad en distribuciones multimodales.

## Limitaciones y advertencias

- Sin licencia declarada: no se puede asumir uso comercial; la model card marca la licencia como "More Information Needed".
- Sin resultados de evaluación: no hay evidencia publicada de tasa de éxito, robustez ni generalización.
- Entrenada para una única tarea y un único robot (`so_follower`): no generaliza a otras tareas, objetos ni morfologías sin reentrenamiento.
- Dataset pequeño (50 episodios, 34.600 fotogramas): alta probabilidad de sobreajuste a posiciones, iluminación y fondo concretos del entorno de grabación.
- Dependencia de la configuración exacta de cámaras (nombres `front` y `side`, resolución 480x640, 30 FPS): un cambio de montaje o de índice de cámara invalida la política.
- Riesgo de fallos silenciosos en producción: al ser un policy de imitación, puede ejecutar acciones incorrectas sin señal de error; requiere supervisión y parada de seguridad.
- No apta para tareas de lenguaje, razonamiento o generación de texto.
- Sin información sobre sesgos: no aplica en el sentido habitual, pero el comportamiento hereda los sesgos de las demostraciones humanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Enrico2030/act_taschentuch
- Dataset de entrenamiento: https://huggingface.co/datasets/Enrico2030/taschentuch_schale_sauber
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Enrico2030/taschentuch_schale_sauber
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación de rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
