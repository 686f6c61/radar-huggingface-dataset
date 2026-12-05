# MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_act-policy-v1

## Resumen

El modelo `rebot_pick_multiple_nut_dataset_20261116_155455_act-policy-v1` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT) y publicada por el usuario MakinoKF en Hugging Face. No se trata de un modelo de lenguaje, sino de un controlador visomotor que consume el estado articular de un brazo robótico (7 dimensiones) y dos cámaras RGB de 480x640 para producir comandos de acción de 7 dimensiones. Está pensado para ejecutar la tarea concreta "pick the nut" sobre el robot `rebot_b601_follower`.

La relevancia de este modelo es acotada y práctica: demuestra el flujo completo de LeRobot para grabar un dataset propio (189 episodios, 48.429 frames a 30 FPS), entrenar una política ACT (30.000 pasos, batch 32, AdamW con learning rate 1e-5) y desplegarla en hardware real. Con 51,67 millones de parámetros y un repositorio de 0,2 GB, es un artefacto ligero que cabe en cualquier GPU consumer y sirve como referencia reproducible para laboratorios que quieran replicar un pipeline de imitation learning sin infraestructura pesada.

Arquitectónicamente es un transformer con codificador visual y decodificador de acciones que predice trozos de acción (action chunks) en lugar de pasos individuales, lo que reduce el error de composición acumulado. La licencia Apache 2.0 y el soporte nativo de la librería `lerobot` facilitan su reutilización tanto académica como comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.670.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16 según entrenamiento LeRobot) |
| Idiomas soportados | no disponible (no procesa lenguaje; la tarea se especifica mediante string fijo "pick the nut.") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de imitation learning que combina un backbone visual (codificador de imágenes) con un transformer que predice secuencias cortas de acciones, los llamados action chunks. En lugar de regresar una única acción por paso, el modelo emite un bloque de acciones futuras, lo que mitiga el error de acumulación típico de las políticas paso a paso y mejora la suavidad del movimiento. La entrada son dos flujos visuales (`observation.images.top` y `observation.images.right`, ambos 3x480x640) más el estado del robot (`observation.state`, vector de 7 dimensiones); la salida es un vector de acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset `MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455`, compuesto por 189 episodios y 48.429 frames a 30 FPS, todos correspondientes a la tarea "pick the nut.". La configuración reportada es de 30.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni aumentos de datos; se trata de aprendizaje supervisado puro a partir de demostraciones teleoperadas.

## Capacidades

- Control visomotor de un brazo robótico de 7 grados de libertad para la tarea de recogida de tuercas.
- Fusión de dos vistas de cámara (superior y lateral derecha) con el estado articular en un único paso de inferencia.
- Predicción de action chunks, lo que produce trayectorias más estables que políticas de acción única.
- Ejecución en bucle cerrado a 30 FPS sobre el robot `rebot_b601_follower`.
- Integración nativa con el ecosistema LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües; es una política especializada en una única tarea.

## Casos de uso

- Recogida automatizada de tuercas en línea de montaje: el modelo controla el brazo `rebot_b601_follower` para localizar y agarrar tuercas usando las dos cámaras, adecuado para celdas de picking repetitivo donde la variabilidad de posición es moderada.
- Banco de pruebas para imitation learning: sirve como referencia reproducible para validar un pipeline completo de LeRobot (grabación, entrenamiento, rollout) antes de escalar a tareas más complejas.
- Prototipado rápido de políticas visomotoras: con 51,67 M de parámetros y 0,2 GB, se puede iterar en una sola GPU consumer y comparar variantes de arquitectura o hiperparámetros.
- Docencia y formación en robótica: el par dataset-política permite a estudiantes inspeccionar cómo se mapea observación a acción en un caso real con dos cámaras y estado articular.
- Base para fine-tuning en tareas de picking similares: partiendo de esta política se puede reentrenar con `lerobot-train` sobre un dataset propio de objetos parecidos (tornillos, arandelas) para reducir el tiempo de convergencia.
- Evaluación de robustez frente a cambios de iluminación o posición de cámara: al estar entrenada con dos vistas fijas, sirve para medir la degradación de éxito al alterar condiciones del entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet."), por lo que no existen tasas de éxito, MMLU, HumanEval ni métricas comparables que reportar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en fp32 dado el tamaño de 51,67 M de parámetros y las dos entradas visuales de 480x640; en la práctica, la memoria dominante es la de los buffers de imagen y el runtime de PyTorch.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas RTX 3060, RTX 4090, A100 o H100; el modelo no requiere memoria de gran capacidad.
- Cabe holgadamente en GPU consumer: sí, en cualquier tarjeta con al menos 4 GB de VRAM.
- Opciones de despliegue: `lerobot-rollout` con `--strategy.type=base` (modo sin grabación) o `--strategy.type=record` para capturar episodios; también es posible cargar los pesos safetensors con PyTorch directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el bucle de control opera a 30 FPS según el dataset, pero no se documenta la latencia real de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT (este modelo) | 51,67 M | no aplica | pick the nut sobre rebot_b601_follower | Apache 2.0 | Hugging Face, 141 descargas |
| Diffusion Policy | no disponible | no aplica | políticas visomotoras genéricas | MIT (repo original) | Repositorio oficial y variantes en LeRobot |
| VQ-BeT | no disponible | no disponible | políticas de imitación discretizadas | MIT (repo original) | Repositorio oficial y variantes en LeRobot |
| SmolVLA | no disponible | no disponible | políticas vision-language-action | Apache 2.0 | Hugging Face / LeRobot |

La comparación cuantitativa con alternativas no es posible porque la model card no reporta tasas de éxito ni métricas de robot real. A nivel cualitativo, ACT es más ligero que SmolVLA y está especializado en una única tarea, mientras que Diffusion Policy y VQ-BeT son métodos genéricos que requieren reentrenamiento por tarea.

## Limitaciones y advertencias

- Especialización extrema: la política solo ha sido entrenada para la tarea "pick the nut." sobre el robot `rebot_b601_follower`; no generaliza a otras tareas, objetos ni brazos sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez frente a cambios de iluminación, posición de objetos o distracciones.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir exactamente con `observation.images.top` y `observation.images.right`; un cambio de montaje invalida la política.
- Sesgos de dataset: al provenir de demostraciones teleoperadas de un único operador, puede heredar sesgos de trayectoria y estilo de agarre que no se adapten a otras estrategias.
- Riesgo de sobreajuste al entorno de grabación: con 189 episodios y 48.429 frames, la diversidad es limitada y probablemente no cubra variaciones amplias de fondo o iluminación.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el comportamiento físico del robot recae en el integrador; no hay garantías de seguridad.
- No apto para tareas de lenguaje, razonamiento o generación de texto; cualquier uso fuera del control robótico carece de sentido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455_act-policy-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=MakinoKF/rebot_pick_multiple_nut_dataset_20261116_155455
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
