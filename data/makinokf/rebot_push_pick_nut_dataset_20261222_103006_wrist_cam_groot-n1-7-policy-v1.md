# MakinoKF/rebot_push_pick_nut_dataset_20261222_103006_wrist_cam_groot-n1.7-policy-v1

## Resumen

Se trata de una política robótica entrenada con LeRobot sobre la arquitectura GR00T N1.7, un modelo fundacional de NVIDIA para robótica humanoide y razonamiento generalizado entre encarnaciones. El checkpoint ha sido ajustado por el usuario MakinoKF para una tarea concreta de manipulación ("push and pick the nut") sobre un robot `rebot_b601_follower` con una única cámara (`right`, 480x640) y un estado propioceptivo de 7 dimensiones. El modelo produce acciones de 7 dimensiones a partir de observaciones visuales y de estado.

La arquitectura GR00T N1.7 combina un backbone de visión-lenguaje Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching, que predice acciones condicionadas por visión, lenguaje y propiocepción. El checkpoint tiene aproximadamente 3.144 millones de parámetros (3,14 B según metadatos del Hub) y un tamaño de repositorio de 12,6 GB en formato safetensors.

Es relevante porque ilustra el flujo actual de políticas robóticas de código abierto basadas en modelos fundacionales: un modelo grande preentrenado por NVIDIA, ajustado con 100 episodios (81.461 fotogramas a 30 FPS) para una tarea específica y desplegable mediante la CLI de LeRobot. La licencia Apache 2.0 facilita su reutilización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL (visión-lenguaje) + transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo recibe instrucciones de tarea en texto, pero no se documentan idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

Datos adicionales del checkpoint: tipo de robot `rebot_b601_follower`; cámara `right`; entrada `observation.state` de forma `(7,)`; entrada visual `observation.images.right` de forma `(3, 480, 640)`; salida `action` de forma `(7,)`.

## Arquitectura y entrenamiento

GR00T N1.7 es un modelo fundacional de NVIDIA para robótica que combina un backbone de visión-lenguaje (Cosmos-Reason2/Qwen3-VL) con un transformer de acciones entrenado con flow matching. El modelo predice secuencias de acciones condicionadas por la observación visual, la instrucción en lenguaje natural y el estado propioceptivo del robot. Esta combinación permite transferir representaciones visuales y semánticas de un modelo grande a la generación de acciones de control.

El ajuste de este checkpoint se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_push_pick_nut_dataset_20261222_103006`, que contiene 100 episodios y 81.461 fotogramas a 30 FPS de la tarea "push and pick the nut". La configuración de entrenamiento fue: 400.000 pasos, batch size 1, optimizador AdamW, learning rate 0,0001 y semilla 42. No se documenta en la model card si hubo fases de RLHF, DPO u otras técnicas de alineación, ni el número de tokens o composición del dataset de preentrenamiento del modelo base.

## Capacidades

- Generación de acciones de control robótico de 7 dimensiones a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instrucción en lenguaje natural (`--task="push and pick the nut."`), lo que permite especificar la tarea en texto.
- Política de imitación entrenada para una tarea concreta de manipulación: empujar y recoger una tuerca.
- Entrada visual única (cámara `right`) con resolución 480x640.
- Integración nativa con el ecosistema LeRobot para entrenamiento, rollout y evaluación.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Automatización de una celda de manipulación con el robot `rebot_b601_follower`: la política ejecuta la tarea "push and pick the nut" en bucle mediante `lerobot-rollout` con `--strategy.type=base`, sin necesidad de grabar episodios, lo que permite validar el comportamiento en producción.
- Recogida y clasificación de piezas pequeñas en líneas de montaje: el modelo produce acciones de 7 grados de libertad condicionadas por una cámara cenital o lateral, adecuado para tareas de pick-and-place repetitivas con objetos de geometría similar.
- Prototipado rápido de políticas de imitación: al estar entrenado con LeRobot y publicarse con la configuración de entrenamiento completa, sirve como punto de partida para ajustar con nuevos datasets y comparar hiperparámetros (400.000 pasos, lr 1e-4, batch 1).
- Investigación en aprendizaje por imitación con modelos fundacionales: permite estudiar la transferencia de un backbone visión-lenguaje grande a una tarea de manipulación con solo 100 episodios y 81.461 fotogramas.
- Evaluación de flujos de despliegue en robótica de código abierto: el checkpoint se ejecuta con la CLI de LeRobot y una cámara OpenCV a 30 FPS, lo que facilita reproducir el pipeline completo en laboratorio.
- Generación de datos sintéticos o aumento de datasets: la política puede ejecutarse de forma indefinida (omitiendo `--duration`) para recoger trayectorias adicionales que alimenten un nuevo ciclo de entrenamiento.
- Benchmarking de políticas robóticas: al estar publicada con licencia Apache 2.0 y formato safetensors, puede incluirse en comparativas de políticas de imitación sobre la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un checkpoint de 3,14 B parámetros en safetensors ocupa 12,6 GB en el repositorio; en fp16 requeriría del orden de 6-7 GB de VRAM solo para pesos, más activaciones y el backbone visual.
- GPU recomendadas: no disponible. El ejemplo de entrenamiento de la model card usa `--policy.device=cuda`, sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no disponible. No se documenta si cabe en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento), con soporte de cámaras OpenCV a 640x480 y 30 FPS. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, este checkpoint es una política de imitación ajustada sobre GR00T N1.7 para una tarea concreta, no un modelo fundacional general; la comparación directa requeriría otros checkpoints de LeRobot entrenados sobre la misma tarea o el propio GR00T N1.7 base, cuyos datos no están disponibles aquí.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (GR00T N1.7 ajustado) | 3.144.016.000 | no disponible | apache-2.0 | Hugging Face, formato safetensors |
| GR00T N1.7 base | no disponible | no disponible | no disponible | GitHub NVIDIA/Isaac-GR00T |
| Otras políticas LeRobot | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El checkpoint está entrenado para una única tarea ("push and pick the nut") y un único robot (`rebot_b601_follower`); no se espera generalización a otras tareas, objetos o encarnaciones sin reentrenamiento.
- Solo consume una cámara (`right`) a 480x640; el rendimiento puede degradarse con cambios de iluminación, oclusiones o posiciones de objeto fuera de la distribución del dataset de entrenamiento.
- No hay resultados de evaluación publicados, por lo que la tasa de éxito real es desconocida.
- El dataset de entrenamiento es pequeño (100 episodios, 81.461 fotogramas) y de un único autor, lo que aumenta el riesgo de sobreajuste a condiciones específicas de captura.
- No se documentan sesgos, idiomas soportados ni comportamiento del backbone visión-lenguaje ante instrucciones fuera de la tarea entrenada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base GR00T N1.7 y sus dependencias (Cosmos-Reason2/Qwen3-VL) pueden tener condiciones adicionales que conviene verificar antes de producción.
- El repositorio ocupa 12,6 GB y requiere el stack de LeRobot 0.6.0; la compatibilidad con versiones distintas no está garantizada.
- No se documenta cuantización ni despliegue en hardware de consumo, lo que limita su uso fuera de entornos con GPU CUDA.

## Enlaces

- Hugging Face: https://huggingface.co/MakinoKF/rebot_push_pick_nut_dataset_20261222_103006_wrist_cam_groot-n1.7-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_push_pick_nut_dataset_20261222_103006
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_push_pick_nut_dataset_20261222_103006
- Repositorio Isaac-GR00T (NVIDIA): https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de GR00T en LeRobot: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout/inferencia: https://huggingface.co/docs/lerobot/main/en/inference
