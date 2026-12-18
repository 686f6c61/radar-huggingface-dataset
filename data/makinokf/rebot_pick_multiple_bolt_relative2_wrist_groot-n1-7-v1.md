# MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1

## Resumen

`MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1` es una política robótica de imitación publicada por el usuario MakinoKF en el Hub de Hugging Face, entrenada con la librería LeRobot sobre la arquitectura GR00T N1.7 de NVIDIA. El modelo consume el estado propioceptivo del robot (vector de 7 dimensiones) y una única imagen de cámara de muñeca de resolución 480x640, y produce una acción de 7 dimensiones, lo que corresponde a una tarea concreta de manipulación: recoger múltiples tornillos con una configuración relativa de muñeca.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un checkpoint de política específico para un robot y un dataset determinados (`rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2`). Su interés radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas con modelos fundacionales abiertos: GR00T N1.7 como backbone de razonamiento visión-lenguaje y un transformer de acciones con flow matching, ajustado con 90.000 pasos de entrenamiento supervisado.

El repositorio ocupa 12,6 GB y declara 3.144.016.000 parámetros en los metadatos del Hub, coherente con un backbone Cosmos-Reason2/Qwen3-VL de varios miles de millones de parámetros. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL mas transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria LeRobot) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7 de NVIDIA, descrita en la model card como un modelo fundacional abierto y cross-embodiment para razonamiento y habilidades de robots humanoides. Combina un backbone visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching que predice acciones condicionadas por visión, lenguaje y propiocepción. En esta política concreta, las entradas son `observation.state` (shape `(7,)`) y `observation.images.right` (shape `(3, 480, 640)`), y la salida es `action` (shape `(7,)`).

El ajuste se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2`. La configuración de entrenamiento documentada es: 90.000 pasos, batch size 1, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta el número de tokens ni la composición del dataset, ni si hubo etapas de RLHF o DPO; al tratarse de una política de imitación, el entrenamiento es supervisado sobre demostraciones.

## Capacidades

- Generación de acciones de manipulación robótica de 7 dimensiones a partir de estado propioceptivo e imagen de muñeca.
- Condicionamiento por instrucción en lenguaje natural mediante el parámetro `--task` en el script de rollout.
- Percepción visual de una única cámara (`observation.images.right`, 480x640, 3 canales).
- Ejecución de una tarea específica: recogida de múltiples tornillos con configuración relativa de muñeca.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento mediante CLI (`lerobot-rollout`, `lerobot-train`).
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Recogida automatizada de tornillos en línea de montaje: la política está entrenada específicamente para esta tarea y puede desplegarse con `lerobot-rollout` sobre un robot compatible con la configuración de 7 grados de libertad y una cámara de muñeca.
- Base para ajuste fino en tareas de pick-and-place similares: al estar construida sobre GR00T N1.7, puede reentrenarse con `lerobot-train --policy.type=groot` sobre nuevos datasets de manipulación con la misma interfaz de observación.
- Investigación en imitación robótica: sirve como referencia reproducible de un pipeline completo LeRobot (dataset, entrenamiento, checkpoint y rollout) con hiperparámetros documentados.
- Evaluación de modelos fundacionales cross-embodiment: permite comparar el comportamiento de GR00T N1.7 en una tarea concreta frente a otras políticas entrenadas con el mismo framework.
- Prototipado de estaciones de trabajo colaborativas: la ventana de observación reducida (una cámara y estado de 7 dimensiones) simplifica el hardware necesario para pruebas en laboratorio.
- Generación de datos sintéticos o aumentados: el checkpoint puede ejecutarse en bucle para registrar trayectorias adicionales que alimenten futuros entrenamientos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 3.144.016.000 parámetros en safetensors, la inferencia en precisión completa requeriría del orden de 12-13 GB solo para pesos, más overhead de activaciones y del backbone visual.
- GPU recomendadas: no disponible en la documentación; el comando de entrenamiento de ejemplo usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos, sería necesario al menos una GPU con 16 GB o más en precisión reducida, pero no se documenta soporte de cuantización.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1 | 3.144.016.000 | no disponible | Pick de multiples tornillos (7-DoF) | Apache 2.0 | Hugging Face Hub |
| GR00T N1.7 (NVIDIA, base) | no disponible en esta ficha | no disponible | Modelo fundacional cross-embodiment | no disponible en esta ficha | GitHub NVIDIA/Isaac-GR00T |
| Otras politicas LeRobot | no disponible | no disponible | Imitacion robotica | variable | Hugging Face Hub |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Política específica de tarea: entrenada únicamente para recoger múltiples tornillos con una configuración relativa de muñeca; no generaliza a otras tareas sin reentrenamiento.
- Dependencia de hardware: requiere un robot con estado de 7 dimensiones y una cámara de muñeca a 480x640; cualquier cambio de configuración invalida la política.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que el rendimiento en producción es desconocido.
- Riesgo de sobreajuste al dataset: 90.000 pasos con batch size 1 sobre un único dataset puede favorecer el ajuste a las condiciones de captura (iluminación, posiciones de objeto, robot concreto).
- Sesgos y alucinaciones: no aplican en el sentido habitual de modelos de lenguaje, pero sí existe riesgo de acciones erróneas o inseguras ante entradas fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero el backbone GR00T N1.7 y sus dependencias (Cosmos-Reason2/Qwen3-VL) deben verificarse por separado en sus repositorios originales.
- Idiomas: no disponible; el condicionamiento por lenguaje depende del backbone y no se documenta cobertura multilingüe.
- Contexto: no disponible; no se especifica longitud máxima de instrucción ni de historial.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_bolt_relative2_wrist_groot-n1.7-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_bolt_dataset_20261126_173134_tag_relative_tag_2
- Repositorio GR00T N1.7 (NVIDIA): https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
