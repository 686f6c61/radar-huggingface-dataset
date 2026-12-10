# AEA-HF/nome_del_modello

## Resumen

El modelo `AEA-HF/nome_del_modello` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice secuencias cortas de acciones en lugar de pasos individuales. Lo publica el usuario AEA-HF en Hugging Face y se ha entrenado con la librería LeRobot de Hugging Face sobre el conjunto de datos `SOARM1/SOARM101_merged`, que contiene 50 episodios y 19.764 fotogramas a 30 FPS de tareas de manipulación con un brazo robótico SO-101.

El modelo resuelve el control de un robot `so101_follower` equipado con dos cámaras frontales (`front` y `front1`), consumiendo el estado articular de 6 dimensiones y dos imágenes de 480x640 píxeles para producir una acción de 6 dimensiones. No es un modelo de lenguaje: es una política visuomotora compacta de 51,7 millones de parámetros, empaquetada en safetensors y distribuida a través del pipeline `robotics` de Hugging Face.

Su relevancia radica en que ejemplifica el flujo completo de LeRobot para robótica de bajo coste: entrenamiento por imitación, despliegue en hardware real y reutilización de un formato estandarizado. Al ser un modelo de nicho sin métricas de evaluación publicadas y sin licencia declarada, su interés principal es como referencia técnica y punto de partida para replicar experimentos de manipulación con SO-101.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; política de control por pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visuomotor, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | `observation.state` (6,), `observation.images.front` (3, 480, 640), `observation.images.front1` (3, 480, 640) |
| Salida | `action` (6,) |
| Robot objetivo | `so101_follower` |
| Camaras | `front`, `front1` |
| Tareas entrenadas | `cubo_arancione1`, `cubo_arancione2`, `cubo_arancione`, `cubo_arancione4`, `cubo_arancione5` |
| Dataset de entrenamiento | SOARM1/SOARM101_merged (50 episodios, 19.764 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 10.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 1e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.7.0 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es una arquitectura de aprendizaje por imitación propuesta en el paper 2304.13705 que combina un codificador visual (basado en ResNet, según la implementación de referencia de LeRobot) con un transformer que predice *chunks* de acciones, es decir, secuencias cortas de comandos futuros en lugar de un único paso. Esta predicción por bloques reduce el error acumulado y mejora la estabilidad del control frente a políticas paso a paso. El modelo consume el estado articular del robot y dos vistas de cámara, y produce directamente las 6 dimensiones de acción del `so101_follower`.

El entrenamiento se ha realizado con LeRobot 0.7.0 durante 10.000 pasos, batch de 8, AdamW con learning rate 1e-05 y semilla 1000, sobre el dataset `SOARM1/SOARM101_merged`. El dataset contiene 50 episodios teleoperados (19.764 fotogramas a 30 FPS) repartidos en cinco variantes de la tarea "cubo_arancione". No se documenta el uso de RLHF, DPO ni técnicas de refuerzo: es aprendizaje supervisado puro por imitación. Tampoco se especifican detalles del backbone visual ni la longitud del *chunk* de acciones.

## Capacidades

- Control visuomotor de un brazo robótico SO-101 (`so101_follower`) a partir de dos cámaras y el estado articular.
- Predicción de *chunks* de acciones de 6 dimensiones, lo que permite ejecutar movimientos suaves y coherentes.
- Aprendizaje por imitación de tareas de manipulación teleoperadas (en este caso, variantes de "cubo_arancione").
- Integración nativa con LeRobot: `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modos de razonamiento, visión general, audio ni otras habilidades fuera del control robótico.

## Casos de uso

- **Automatización de picking en laboratorio**: el modelo puede ejecutar la secuencia de recogida del cubo naranja sobre un SO-101 real usando `lerobot-rollout`, adecuado para experimentos de manipulación reproducibles con hardware de bajo coste.
- **Prototipado rápido de políticas de imitación**: sirve como plantilla para entrenar nuevas políticas ACT con `lerobot-train` sobre datasets propios, gracias a que el formato de observaciones y acciones está estandarizado.
- **Investigación en aprendizaje por imitación**: útil para comparar variantes de ACT, cambios en el dataset o hiperparámetros, ya que la configuración de entrenamiento está completamente documentada.
- **Docencia y formación en robótica**: el modelo y su dataset permiten reproducir un pipeline completo (teleoperación, grabación, entrenamiento, despliegue) en cursos o talleres con SO-101.
- **Evaluación de robustez visuomotora**: al depender de dos cámaras frontales, permite estudiar cómo afectan cambios de iluminación, posición de objetos o distracciones al éxito de la política.
- **Base para ajuste fino en tareas específicas**: se puede reentrenar sobre un dataset reducido para una nueva tarea de manipulación, partiendo de los pesos publicados y de la misma configuración de LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible de forma oficial; con 51,7 M de parámetros en safetensors, el peso en FP32 ronda los 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con al menos 2-4 GB de VRAM libre, incluyendo las cámaras y el preprocesado.
- **GPU recomendadas**: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento se recomienda al menos una RTX 3090/4090 por el batch de 8 y el codificador visual.
- **GPU consumer**: sí, cabe en tarjetas de gama media y baja; el cuello de botella suele ser el acceso a las cámaras y la latencia del bus del robot, no la GPU.
- **Opciones de despliegue**: `lerobot-rollout` (CLI oficial de LeRobot), con `--policy.path=AEA-HF/nome_del_modello`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- **Latencia y throughput**: no disponibles. La card no reporta métricas de latencia ni de frecuencia de control efectiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEA-HF/nome_del_modello (ACT) | 51,7 M | no aplica | Manipulación SO-101 | no disponible | Hugging Face (0 descargas) |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | Manipulación genérica | según repo | Hugging Face / GitHub |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | Manipulación genérica | según repo | Hugging Face / GitHub |
| Políticas VQ-BeT / SmolVLA (LeRobot) | no disponible | no aplica | Manipulación genérica | según repo | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada. La comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- **Sin licencia declarada**: la model card indica "More Information Needed" y la ficha de Hugging Face no especifica licencia; no se puede asumir uso comercial sin consultar al autor.
- **Sin evaluación publicada**: no hay tasas de éxito en robot real, por lo que se desconoce su robustez fuera del dataset de entrenamiento.
- **Sesgo de dominio**: entrenado exclusivamente con 50 episodios de cinco variantes de "cubo_arancione"; probablemente fallará ante objetos, posiciones, iluminación o tareas distintas.
- **Dependencia de hardware concreto**: asume un `so101_follower` con dos cámaras en posiciones `front` y `front1`; cambios de montaje o calibración pueden degradar el rendimiento.
- **Riesgo de sobreajuste**: 10.000 pasos con batch 8 sobre 19.764 fotogramas es un régimen pequeño; no se documenta regularización ni *early stopping*.
- **Sin capacidades lingüísticas ni de razonamiento**: no debe usarse como modelo de texto, código o agentes.
- **Formato de pesos único**: solo safetensors; no hay versiones GGUF ni cuantizadas para despliegue en CPU.
- **Repositorio con 0 descargas y 0 likes**: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AEA-HF/nome_del_modello
- Dataset de entrenamiento: https://huggingface.co/datasets/SOARM1/SOARM101_merged
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=SOARM1/SOARM101_merged
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
