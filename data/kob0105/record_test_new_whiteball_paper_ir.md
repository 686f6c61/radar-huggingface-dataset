# kob0105/record_test_new_whiteball_paper_IR

## Resumen

`kob0105/record_test_new_whiteball_paper_IR` es una politica de robótica basada en ACT (Action Chunking with Transformers), la arquitectura de aprendizaje por imitación presentada en el paper arXiv:2304.13705 y popularizada por LeRobot. El modelo predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error acumulado en tareas de manipulación y mejora la tasa de éxito en control robótico real. Lo publica el usuario `kob0105` en el Hub de Hugging Face.

Es una politica específica para el robot `so_follower` (SO-100/SO-101), entrenada sobre el dataset propio `kob0105/record_test_new_whiteball_paper_IR` con 70 episodios, 28.931 frames a 30 FPS y la tarea única "pick place white ball". Recibe estado articular (6 dimensiones) y dos cámaras RGB (480x640), y emite una acción continua de 6 articulaciones. Su relevancia es práctica: demuestra el flujo completo de extremo a extremo de LeRobot (grabar datos con teleoperación, entrenar con `lerobot-train` y desplegar con `lerobot-rollout`) para un caso concreto de recogida y colocación de una pelota blanca.

El modelo ocupa aproximadamente 0,2 GB en el repositorio y cuenta con 51.668.614 parámetros, lo que lo hace ejecutable en hardware modesto, incluso en CPU o GPU de consumo, con latencias compatibles con un bucle de control a 30 Hz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; el modelo opera sobre observaciones por paso (estado 6-D y dos imágenes 3x480x640) y predice un chunk de acciones |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; LeRobot no publica variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de lenguaje natural) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer de imitación supervisada que combina un backbone visual (típicamente ResNet o ViT, según configuración de LeRobot) para codificar las observaciones de cámara, un codificador de estado articular y un decodificador con queries aprendidas que predice de forma paralela un chunk de acciones futuras. Al predecir K pasos a la vez con un transformer estilo CVAE, el modelo mitiga la dispersión temporal que afecta a políticas de imitación paso a paso y suaviza las trayectorias en tareas de precisión.

El entrenamiento se realizó con LeRobot 0.6.1 durante 25.000 pasos, batch size 8, optimizador AdamW con learning rate 1e-05 y semilla 1000, sobre el dataset propio de 70 episodios (28.931 frames a 30 FPS) grabados por teleoperación en la tarea "pick place white ball" con cámaras `global` y `palm`. No se mencionan etapas de RLHF, DPO ni ajuste por refuerzo; es aprendizaje por imitación puro. Tampoco se documentan innovaciones adicionales más allá de las del paper original de ACT.

## Capacidades

- Control robótico continuo de 6 grados de libertad orientado a la tarea "pick place white ball".
- Aprendizaje por imitación a partir de datos teleoperados; no requiere modelado explícito de la dinámica del robot.
- Predicción de chunks de acciones, lo que reduce el jitter y el error acumulado durante la ejecución.
- Fusión multimodal de dos cámaras RGB (`global` y `palm`) más estado articular, todo en una única politica.
- Ejecución en bucle cerrado con `lerobot-rollout` a 30 FPS (misma tasa que la grabación).
- Compatible con el ecosistema LeRobot: entrenamiento, evaluación y despliegue con los mismos comandos CLI.
- No soporta tool calling, agentes, razonamiento multilingüe ni generación de texto: su salida es exclusivamente un vector de acciones (6,).

## Casos de uso

- Automatización de pick-and-place de objetos pequeños: el modelo replica la tarea "pick place white ball" con las cámaras `global` y `palm` entrenadas, sirviendo de base para pilotos de manipulación en laboratorio o aula.
- Prototipado rápido de politicas de imitación: útil como plantilla de partida para validar el pipeline completo de LeRobot (grabación, entrenamiento y rollout) antes de escalar a tareas más complejas.
- Docencia e investigación en robótica: permite reproducir el paper de ACT con un SO-100/SO-101 y un dataset pequeño, sin necesidad de infraestructura de entrenamiento pesada.
- Banchmark interno de hardware: con 51,7 M de parámetros y ~0,2 GB de pesos, sirve para medir latencia y throughput de inferencia de ACT en distintos equipos (CPU, Jetson, RTX) antes de desplegar politicas mayores.
- Base para fine-tuning específico: al ser una politica ACT estándar de LeRobot, se puede reentrenar con `lerobot-train --policy.type=act` sobre nuevos datasets del mismo robot y misma tarea con cambios de objeto o de iluminación.
- Integración con cadenas de evaluación de imitation learning: útil para comprobar interoperabilidad de checkpoints ACT con las herramientas de visualización y evaluación de LeRobot.
- Demostración de despliegue en robot real de bajo coste: el reducido tamaño del modelo permite ejecutarlo en un PC con GPU de consumo conectado al SO-100 vía `so_follower`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica expresamente que no se han aportado resultados de evaluación en robot real ni tasa de éxito de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: los 51,7 M de parámetros ocupan ~0,2 GB en fp32; con activaciones y buffers de imagen (dos cámaras 3x480x640) la huella típica queda por debajo de 1-2 GB, aunque no se han publicado mediciones oficiales.
- GPU recomendadas: no hay recomendación oficial del autor; para entrenamiento se usó `--policy.device=cuda` (model card) y, por tamaño, cualquier GPU NVIDIA con CUDA es suficiente (RTX 3060, RTX 4090, A100, H100).
- Compatibilidad con GPU de consumo: sí, cabe cómodamente en cualquier RTX moderna, e incluso en GPUs integradas o en CPU (aunque la latencia a 30 Hz puede verse comprometida en CPU).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). Al ser un modelo de robótica y no un LLM, no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma medida; el bucle de control está pensado para ejecutarse a 30 FPS, igual que la frecuencia del dataset de entrenamiento.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Observaciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kob0105/record_test_new_whiteball_paper_IR | ACT | 51,7 M | estado 6-D + 2 cámaras 480x640 | apache-2.0 | Hub HF |
| lerobot/act_aloha_sim_transfer_cube_human | ACT | no disponible | estado + cámaras (configuración Aloha) | apache-2.0 (según repo LeRobot) | Hub HF / LeRobot |
| lerobot/diffusion_pusht | Diffusion Policy | no disponible | estado 2-D + imagen 96x96 | apache-2.0 (según repo LeRobot) | Hub HF / LeRobot |
| lerobot/smolvla_base | VLA (Molmo+VLM) | ~450 M (aprox.) | imágenes + instrucción en lenguaje | Apache 2.0 | Hub HF |

La comparativa con modelos oficiales de LeRobot es meramente estructural: este modelo es un ACT estándar del ecosistema y comparte arquitectura con la familia `act_*`, mientras que Diffusion Policy o SmolVLA representan enfoques alternativos (difusión o visión-lenguaje-acción) con distintas ventajas y costes de cómputo.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo reproduce únicamente la tarea "pick place white ball"; cualquier cambio de objeto, color, fondo, iluminación o posición inicial fuera de la distribución de entrenamiento degradará significativamente el éxito.
- Riesgo de fallo y comportamientos no seguros: al ser aprendizaje por imitación sin modelado de dinámica ni mecanismos de seguridad, puede colisionar o aplicar fuerzas inesperadas ante perturbaciones; conviene ejecutarlo con límites en el robot.
- Generalización limitada: 70 episodios y una sola tarea es un dataset pequeño; no debe esperarse robustez ante nuevas condiciones ni nuevos robots.
- Sin resultados de evaluación publicados: no hay tasa de éxito y no se recomienda su uso en producción sin validar en el robot objetivo.
- Restricción de licencia: apache-2.0 permite uso comercial y modificación, pero no se ofrece garantía; tampoco se citan requisitos de atribución particulares más allá de las del propio ACT y LeRobot.
- Dependencia del stack LeRobot 0.6.1: ejecutar con versiones muy distintas de LeRobot puede requerir ajustes en la configuración de observaciones.
- Nombres de cámaras obligatorios: las claves de observación deben coincidir con `observation.images.global` y `observation.images.palm`; renombrarlas rompe la carga del checkpoint.
- Frecuencia de control: entrenado a 30 FPS, ejecutar a otra frecuencia alterará el comportamiento sin reentrenamiento.
- Por su naturaleza no textual ni generativa, no es aplicable en escenarios donde se espere salida en lenguaje natural; el uso es exclusivamente robótico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kob0105/record_test_new_whiteball_paper_IR
- Dataset de entrenamiento: https://huggingface.co/datasets/kob0105/record_test_new_whiteball_paper_IR
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kob0105/record_test_new_whiteball_paper_IR
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación general de LeRobot: https://huggingface.co/docs/lerobot/index
