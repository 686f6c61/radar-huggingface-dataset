# Ekuthon2026/act_chocoramo

## Resumen

act_chocoramo es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y distribuida a través de la librería LeRobot de Hugging Face. El modelo lo publica el usuario Ekuthon2026 y resuelve una tarea concreta de manipulación: pick-n-place-chocoramo, es decir, recoger y colocar un objeto tipo chocoramo con un brazo robótico SO-ARM101. No es un modelo de lenguaje: es un policy de robótica que mapea observaciones visuales y de estado a comandos de acción de 6 dimensiones.

La arquitectura es ACT, un transformer con encoder visual y decodificador de acciones que predice chunks de acciones cortas en lugar de pasos individuales, lo que reduce el error de compounding y mejora la estabilidad en tiempo real. El modelo tiene 51.668.614 parámetros totales y se distribuye en formato safetensors dentro de un repositorio de 1,9 GB, con licencia Apache 2.0.

Es relevante ahora porque forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas de imitación en robots de bajo coste como el SO-ARM101. Aunque es un modelo muy específico de una sola tarea, sirve como ejemplo reproducible de un pipeline completo de imitation learning con datos teleoperados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de robótica, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de imitation learning que combina un encoder visual (procesa las imágenes de las cámaras wrist y static, ambas de 3x480x480) con un transformer que predice chunks de acciones de longitud fija en lugar de un único paso. El modelo recibe observation.images.wrist, observation.images.static y observation.state de shape (6,), y produce action de shape (6,). Esta formulación de action chunking reduce el error acumulado y permite un control más suave y estable en tareas de manipulación.

El entrenamiento se realizó con LeRobot 0.6.0 sobre el dataset Ekuthon2026/eku-phy-chocoramo, compuesto por 61 episodios, 41.194 frames a 50 FPS, para la tarea pick-n-place-chocoramo. La configuración incluye 10.700 pasos de entrenamiento, batch size 32, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, algo esperable en una política de imitación supervisada.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para el brazo SO-ARM101.
- Percepción visual multimodal: procesa dos cámaras simultáneas (wrist y static) a resolución 480x480.
- Imitation learning: reproduce la tarea pick-n-place-chocoramo aprendida de datos teleoperados.
- Action chunking: predice secuencias cortas de acciones, lo que mejora la estabilidad del control.
- Integración con LeRobot: se ejecuta mediante lerobot-rollout y se entrena con lerobot-train.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de recoger y colocar el objeto chocoramo sobre el SO-ARM101, útil como banco de pruebas de manipulación.
- Reproducción de pipelines de imitation learning: sirve como referencia para entrenar políticas ACT con datos teleoperados propios usando LeRobot.
- Evaluación de hardware SO-ARM101: permite validar cámaras, calibración y cinemática del brazo antes de escalar a tareas más complejas.
- Docencia y formación en robótica: ejemplo completo y reproducible de entrenamiento y despliegue de una política de imitación.
- Benchmark interno de políticas: base para comparar variantes de ACT, cambios de dataset o configuraciones de entrenamiento.
- Prototipado rápido de tareas de manipulación: al ser una política ligera (51,7 M de parámetros), se puede iterar rápidamente en un solo equipo con GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos en safetensors, la huella es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 3060 o superior es suficiente para inferencia en tiempo real.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPUs modernas de gama media.
- Opciones de despliegue: LeRobot (lerobot-rollout), con backend PyTorch/CUDA. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles; dependen del hardware, de las dos cámaras a 480x480 y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_chocoramo (este) | 51,7 M | no aplica | pick-n-place-chocoramo en SO-ARM101 | Apache 2.0 | Hugging Face |
| Otras políticas ACT en LeRobot | variable | no aplica | tareas de manipulación diversas | normalmente Apache 2.0 | Hugging Face |
| Políticas Diffusion Policy | variable | no aplica | manipulación con difusión de acciones | variable | Hugging Face / repos |
| Políticas VLA (p. ej. RT-2, OpenVLA) | cientos de M a miles de M | contexto de lenguaje | manipulación generalista | variable | repos públicos |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente específico: entrenado solo para la tarea pick-n-place-chocoramo con el robot SO-ARM101; no generaliza a otras tareas ni robots sin reentrenamiento.
- Sin evaluación publicada: la model card indica que no hay resultados de éxito en robot real, por lo que se desconoce su tasa de acierto.
- Dataset pequeño: 61 episodios y 41.194 frames, lo que limita la robustez ante variaciones de iluminación, posiciones de objetos o distractores.
- Dependencia de hardware: requiere el brazo SO-ARM101 y dos cámaras configuradas con los nombres exactos wrist y static.
- Sin capacidades de lenguaje: no admite tool calling, agentes ni razonamiento; no debe confundirse con un LLM.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Riesgo de sobreajuste al entorno de grabación: cambios en la escena o en la calibración pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ekuthon2026/act_chocoramo
- Dataset de entrenamiento: https://huggingface.co/datasets/Ekuthon2026/eku-phy-chocoramo
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Ekuthon2026/eku-phy-chocoramo
