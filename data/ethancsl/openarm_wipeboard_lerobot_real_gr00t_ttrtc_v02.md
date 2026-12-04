# ethanCSL/openarm_wipeboard_lerobot_real_gr00t_ttrtc_v02

## Resumen

openarm_wipeboard_lerobot_real_gr00t_ttrtc_v02 es una política de robótica entrenada mediante aprendizaje por imitación sobre el modelo fundacional GR00T N1.7 de NVIDIA, adaptada a una tarea concreta de manipulación bimanual con un robot OpenArm. El modelo aprende a pasar un borrador de una mano a otra y a limpiar una pizarra, a partir de 20 episodios reales (18.601 fotogramas a 30 FPS) recogidos con tres cámaras. Lo publica el usuario ethanCSL en el Hub de Hugging Face usando la librería LeRobot.

Se trata de un modelo de 3.144.016.000 parámetros (aproximadamente 3,1 mil millones) que combina un backbone vision-language Cosmos-Reason2/Qwen3-VL con un transformer de acciones basado en flow matching. La política consume el estado propioceptivo del robot (vector de 16 dimensiones) y tres flujos de imagen de 480x640, y produce un vector de acción de 16 dimensiones. Es relevante porque demuestra el flujo completo de LeRobot para adaptar un modelo fundacional cross-embodiment a un robot y una tarea específicos con muy pocos datos.

El sufijo "ttrtc" del nombre sugiere una variante orientada a TensorRT, aunque la model card no detalla ese aspecto. El modelo está pensado para ejecutarse en el robot OpenArm umeow mediante el comando `lerobot-rollout`, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone vision-language Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching |
| Parametros totales | 3.144.016.000 (aprox. 3,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la tarea se define en inglés: "Left arm pass eraser to right arm to wipe off the board") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | LeRobot 0.6.2 |
| Tipo de robot | openarm_umeow |
| Camaras | body_cam, wrist_cam, right_wrist_cam (3, 480, 640) |
| Entrada de estado | observation.state, shape (16,) |
| Salida de accion | action, shape (16,) |
| Tamano del repo | 12,6 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de GR00T N1.7 de NVIDIA, un modelo fundacional cross-embodiment para razonamiento y habilidades de robots humanoides. Combina un backbone vision-language Cosmos-Reason2/Qwen3-VL, que procesa las imágenes de las cámaras y la instrucción en lenguaje natural, con un transformer de acciones entrenado mediante flow matching que predice las acciones condicionadas por visión, lenguaje y propiocepción. La política se ha afinado sobre esta base para el robot OpenArm umeow.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset ethanCSL/openarm_wipeboard_lerobot_real_v02, compuesto por 20 episodios y 18.601 fotogramas a 30 FPS de demostraciones reales de la tarea "Left arm pass eraser to right arm to wipe off the board". La configuración fue de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 0,0001 y semilla 1000. No se documenta el uso de RLHF ni DPO; se trata de aprendizaje por imitación supervisado sobre demostraciones.

## Capacidades

- Generación de acciones de manipulación bimanual condicionadas por visión, lenguaje y propiocepción.
- Ejecución de la tarea específica de pasar un borrador entre brazos y limpiar una pizarra.
- Procesamiento de tres cámaras simultáneas (cuerpo, muñeca izquierda y muñeca derecha) a 480x640.
- Comprensión de instrucciones en lenguaje natural para definir la tarea.
- Control de un robot de 16 dimensiones de estado y 16 dimensiones de acción.
- Integración con el ecosistema LeRobot para entrenamiento y despliegue.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de tareas de limpieza de pizarras en entornos educativos o de oficina: el modelo ejecuta la secuencia de pasar el borrador y limpiar de forma autónoma durante un tiempo configurable con `--duration`.
- Investigación en aprendizaje por imitación: sirve como ejemplo reproducible de cómo afinar GR00T N1.7 con LeRobot sobre un dataset pequeño (20 episodios) para validar pipelines de entrenamiento.
- Prototipado de manipulación bimanual: permite evaluar la coordinación entre dos brazos en una tarea de transferencia de objeto, útil para estudiar estrategias de control cooperativo.
- Benchmark de hardware robótico: al estar entrenado para el robot OpenArm umeow, permite comparar el rendimiento de distintas configuraciones de cámara o calibración sobre la misma política.
- Base para fine-tuning en tareas similares: el checkpoint puede servir de punto de partida para otras tareas de manipulación con el mismo robot y disposición de cámaras.
- Demostraciones y divulgación: la política permite grabar vídeos de una tarea completa de robot bimanual para presentar resultados de investigación o docencia.
- Validación de despliegue con LeRobot: útil para probar el flujo `lerobot-rollout` y la integración de políticas GR00T en un robot real antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3,1 mil millones de parámetros en safetensors, el peso en precisión completa ronda los 12,6 GB, por lo que se requiere al menos una GPU con 16 GB de VRAM en FP16/BF16; las estimaciones exactas no están documentadas.
- GPU recomendadas: no disponible. Por tamaño, una RTX 4090 (24 GB) o una A100/H100 serían suficientes en precisión completa, pero no se confirma en la documentación.
- Compatibilidad con GPU de consumo: probable en GPUs con 16 GB o más, aunque no está confirmado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución y `lerobot-train` para entrenamiento), con soporte de CUDA (`--policy.device=cuda`). El sufijo "ttrtc" sugiere compatibilidad con TensorRT, pero no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openarm_wipeboard_lerobot_real_gr00t_ttrtc_v02 | 3,14 mil millones | no disponible | Manipulacion bimanual (limpiar pizarra) | Apache 2.0 | Hugging Face (LeRobot) |
| GR00T N1.7 (base, NVIDIA) | no disponible | no disponible | Modelo fundacional cross-embodiment | no disponible en la informacion | GitHub NVIDIA/Isaac-GR00T |
| Otras politicas LeRobot (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Manipulacion por imitacion | variable | Hugging Face (LeRobot) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una única tarea y un único robot (openarm_umeow); no generaliza a otras tareas ni a otros robots sin reentrenamiento.
- El dataset de entrenamiento es muy pequeño (20 episodios), lo que limita la robustez ante variaciones de iluminación, posición de objetos o distracciones.
- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real de la política.
- La instrucción de la tarea está en inglés; no se documenta soporte multilingüe.
- No se documentan sesgos conocidos ni riesgos de alucinación en el sentido de modelos de lenguaje, pero al ser una política robótica existe riesgo de acciones erróneas que pueden dañar el robot o el entorno.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base GR00T N1.7 de NVIDIA puede tener sus propias condiciones que conviene verificar.
- El despliegue requiere hardware específico (robot OpenArm umeow, tres cámaras con nombres e índices concretos) y calibración previa.
- No se detallan requisitos de VRAM ni latencia, lo que dificulta planificar el despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/openarm_wipeboard_lerobot_real_gr00t_ttrtc_v02
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/openarm_wipeboard_lerobot_real_v02
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/openarm_wipeboard_lerobot_real_v02
- Repositorio GR00T N1.7 de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
