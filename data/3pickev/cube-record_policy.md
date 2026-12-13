# 3pickev/cube-record_policy

## Resumen

`3pickev/cube-record_policy` es una política de aprendizaje por imitación entrenada con LeRobot para controlar un robot manipulador de tipo `so_follower` (brazo SO-100/SO-101 de bajo coste). Implementa el método ACT (Action Chunking with Transformers), presentado en el artículo arXiv 2304.13705, que predice trozos de acción (action chunks) en lugar de pasos individuales para reducir el error de composición típico de las políticas de imitación paso a paso.

El modelo resuelve una tarea concreta: introducir un cubo rojo en una caja. Consume el estado articular del robot (vector de 6 dimensiones) y una imagen de una webcam a 480x640 píxeles, y produce un vector de acción de 6 dimensiones. Se entrenó sobre el conjunto de datos `3pickev/cube-record`, compuesto por 50 episodios teleoperados y 28.735 fotogramas a 30 FPS.

Es relevante como ejemplo práctico y reproducible del flujo completo de LeRobot: grabación de datos, entrenamiento de una política ACT y despliegue en hardware real de bajo coste. No es un modelo de lenguaje ni un modelo fundacional: es una política robótica específica de tarea, con 51,7 millones de parámetros y un repositorio de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones con chunking |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de estado 6D e imagen 3x480x640) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (modelo robótico, no lingüístico; la tarea se especifica con la cadena "Place the red cube into the box") |
| Licencia | no disponible (la model card indica "More Information Needed") |
| Formato de pesos | safetensors |
| Biblioteca | lerobot |
| Tipo de robot | so_follower |
| Camaras | webcam (observacion visual 3x480x640) |
| Entrada de estado | observation.state, forma (6,) |
| Salida de accion | action, forma (6,) |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (procesa la imagen de la webcam) con un transformer que genera secuencias de acciones en forma de chunks. En lugar de predecir una sola acción por paso, el modelo emite un bloque de acciones futuras, lo que mitiga el problema de la acumulación de errores y permite un control más suave. El modelo incorpora además una predicción auxiliar de estilo CVAE (variable latente) para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.7.2 durante 20.000 pasos, con tamaño de lote 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. Los datos provienen de 50 episodios teleoperados (28.735 fotogramas a 30 FPS) del dataset `3pickev/cube-record`, con la tarea "Place the red cube into the box". No se documenta el uso de RLHF, DPO ni otras fases de ajuste posteriores; es aprendizaje supervisado por imitación puro.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un brazo `so_follower`.
- Percepción visual mono-cámara: procesa imágenes de webcam a 480x640 para localizar el cubo rojo y la caja.
- Ejecución de una tarea específica de pick-and-place: "Place the red cube into the box".
- Predicción de chunks de acción, lo que permite movimientos más estables que una política paso a paso.
- Integración con el ecosistema LeRobot: ejecutable mediante `lerobot-rollout` y reentrenable con `lerobot-train`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Reproducción de un pipeline de imitación de referencia: sirve como plantilla para grabar datos propios, entrenar una política ACT y desplegarla en un SO-100, útil para docencia y prototipado rápido.
- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea de colocar el cubo rojo en la caja sobre un brazo de bajo coste, adecuado para experimentos de robótica de escritorio.
- Base para fine-tuning con nuevos objetos: al ser una política pequeña (51,7 M de parámetros) y entrenada con pocos datos (50 episodios), es un punto de partida económico para adaptar la tarea a otros objetos o posiciones.
- Evaluación de hardware de bajo coste: permite validar la cadena cinemática, la calibración y la cámara de un `so_follower` antes de invertir en políticas más complejas.
- Benchmark interno de métodos de imitación: comparar ACT frente a otras políticas de LeRobot (diffusion policy, VQ-BeT) sobre la misma tarea y dataset.
- Demostraciones educativas de aprendizaje por imitación: ilustra de forma tangible cómo los datos teleoperados se convierten en comportamiento autónomo, con comandos reproducibles en la documentación de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet", y no incluye tabla de éxito por tarea ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros en fp32 el modelo ocupa aproximadamente 0,2 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna pueden ejecutar la inferencia.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU dedicadas de los últimos años.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=3pickev/cube-record_policy`), con backend PyTorch sobre CUDA o CPU; no se documentan exportaciones a GGUF, ONNX ni TensorRT.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la resolución de la webcam y de la frecuencia de control (los datos se grabaron a 30 FPS, lo que sugiere un bucle de control en torno a esa frecuencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3pickev/cube-record_policy (ACT) | 51,7 M | estado 6D + imagen 3x480x640 | pick-and-place de un cubo | no disponible | Hugging Face |
| Diffusion Policy (LeRobot) | no disponible | estado + imagen | imitación robótica general | MIT (LeRobot) | Hugging Face / LeRobot |
| VQ-BeT (LeRobot) | no disponible | estado + imagen | imitación robótica general | MIT (LeRobot) | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada; la comparación se limita a categoría, entradas y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: la política solo se ha entrenado para la tarea "Place the red cube into the box"; no generaliza a otros objetos, posiciones o instrucciones.
- Sin evaluación publicada: no hay tasas de éxito medidas, por lo que se desconoce su fiabilidad real en el robot.
- Dependencia de la configuración de hardware: requiere un robot `so_follower` y una cámara webcam con nombres e índices que coincidan con las claves de observación del entrenamiento; pequeñas variaciones de calibración o iluminación pueden degradar el comportamiento.
- Dataset pequeño: 50 episodios y 28.735 fotogramas son insuficientes para una robustez alta frente a distracciones, cambios de iluminación o posiciones nuevas.
- Licencia no especificada: la model card indica "More Information Needed", por lo que el uso comercial queda sin autorización clara y debe consultarse con el autor.
- Riesgo de sobreajuste al entorno de grabación: la política puede fallar si cambia la disposición de la cámara, el fondo o el tipo de cubo.
- Sin capacidades lingüísticas ni de razonamiento: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse como modelo conversacional.
- Fecha de creación futura en el Hub (2026-12-13): conviene verificar la integridad y vigencia del repositorio antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3pickev/cube-record_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/3pickev/cube-record
- Artículo ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=3pickev/cube-record
