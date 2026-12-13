# 3pickev/cube-record_policy_100K

## Resumen

`3pickev/cube-record_policy_100K` es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo ha sido desarrollado por el usuario 3pickev y distribuido a través de Hugging Face mediante la librería LeRobot de Hugging Face. No se trata de un modelo de lenguaje, sino de un controlador robótico que aprende a partir de demostraciones teleoperadas para ejecutar una tarea concreta de manipulación: colocar un cubo rojo dentro de una caja.

El modelo consume observaciones compuestas por el estado del robot (vector de 6 dimensiones) y una imagen de una cámara web a resolución 640x480, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para inferencia en tiempo real sobre hardware modesto, no para despliegue en clústeres de GPU.

Su relevancia es acotada: se trata de una política específica para un robot `so_follower` y una única tarea, entrenada con 50 episodios y 28.735 fotogramas a 30 FPS. No cuenta con descargas ni likes en el momento de la consulta, y el autor no ha publicado resultados de evaluación en robot real. Es útil como ejemplo reproducible del flujo de entrenamiento de LeRobot con ACT, más que como componente listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunk de acciones) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y permite un control más suave. La arquitectura combina un codificador de imágenes (para la observación visual de la webcam) con un transformer que integra el estado del robot y genera la secuencia de acciones. El modelo está implementado y entrenado con LeRobot versión 0.7.2.

El entrenamiento se realizó durante 100.000 pasos con un tamaño de lote de 8, optimizador AdamW, tasa de aprendizaje 1e-05 y semilla 1000. El conjunto de datos es `3pickev/cube-record`, con 50 episodios, 28.735 fotogramas a 30 FPS y una única tarea: "Place the red cube into the box". No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en una política de imitación. Tampoco se especifica el número de tokens de entrenamiento (no aplica) ni la composición detallada del dataset más allá de los episodios y la tarea.

## Capacidades

- Control robótico de manipulación: genera acciones de 6 dimensiones para un robot `so_follower` a partir de estado e imagen.
- Percepción visual básica: procesa imágenes de una cámara web a 640x480 para localizar el cubo rojo y la caja.
- Ejecución de una tarea concreta: "Place the red cube into the box".
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones para movimientos más estables.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio robótico.

## Casos de uso

- Reproducción de experimentos de imitación: sirve como referencia para validar el pipeline de entrenamiento de ACT en LeRobot con un dataset pequeño y una tarea sencilla.
- Pick-and-place en laboratorio: el modelo puede ejecutar la tarea de colocar el cubo rojo en la caja sobre un robot `so_follower` equipado con webcam, útil para pruebas de concepto en investigación.
- Docencia y formación: permite ilustrar el ciclo completo de grabación de datos, entrenamiento y despliegue de una política robótica sin requerir grandes recursos.
- Benchmark interno de hardware: al ser ligero (0,2 GB), sirve para medir latencia y throughput de inferencia en distintas GPUs o incluso en CPU.
- Base para fine-tuning: puede adaptarse a tareas similares (otros objetos o posiciones) reentrenando con nuevos datasets en LeRobot.
- Pruebas de integración con LeRobot: valida comandos como `lerobot-rollout` y la compatibilidad de políticas ACT con la versión 0.7.2 de la librería.
- Demostraciones de robot learning: útil para vídeos o tutoriales que muestren cómo una política ACT ejecuta una tarea de manipulación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos en safetensors, la huella en memoria es del orden de cientos de MB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; se ha entrenado con `--policy.device=cuda`, por lo que se espera una GPU NVIDIA para inferencia óptima.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4090 o superiores; también podría ejecutarse en CPU con mayor latencia.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para robots `so_follower` y cámaras OpenCV. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles; dependen del hardware, de la cámara y de la frecuencia de control del robot (el dataset se grabó a 30 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 3pickev/cube-record_policy_100K | 51,7 M | no aplica | Pick-and-place de cubo rojo | no disponible | Hugging Face |
| Políticas ACT de referencia en LeRobot | variable | no aplica | Tareas de manipulación diversas | según repositorio | Hugging Face / LeRobot |
| Políticas Diffusion Policy | variable | no aplica | Manipulación por difusión | según repositorio | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada. La comparación se limita a parámetros, tarea y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse con 50 episodios de una única tarea, el modelo probablemente está sobreajustado a posiciones, iluminación y configuración concretas del entorno de grabación.
- Riesgo de alucinación: no aplica en el sentido de lenguaje, pero sí existe riesgo de generalización deficiente ante objetos, colores o disposiciones no vistas durante el entrenamiento.
- Limitaciones de contexto o idioma: no aplica contexto textual; el modelo solo procesa estado de 6 dimensiones e imagen de webcam.
- Restricciones de licencia para uso comercial: la licencia no está disponible, por lo que no se puede asumir permiso para uso comercial sin consultar al autor.
- Caveats para producción: no hay resultados de evaluación en robot real, no hay métricas de éxito publicadas, el repositorio tiene 0 descargas y 0 likes, y el autor no ha documentado robustez ante cambios de iluminación, distracciones o variaciones del robot.
- Dependencia de hardware específico: está entrenado para el robot `so_follower` y una cámara web concreta; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Fecha de creación futura (2026-12-13) en los metadatos de Hugging Face, lo que puede indicar un problema de integridad o de reloj en la publicación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3pickev/cube-record_policy_100K
- Dataset de entrenamiento: https://huggingface.co/datasets/3pickev/cube-record
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=3pickev/cube-record
