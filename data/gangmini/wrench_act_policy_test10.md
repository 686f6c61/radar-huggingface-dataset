# gangmini/wrench_act_policy_test10

## Resumen

`gangmini/wrench_act_policy_test10` es una política de robótica entrenada con el método Action Chunking with Transformers (ACT), un enfoque de aprendizaje por imitación que predice fragmentos de acciones (chunks) en lugar de pasos individuales. El modelo ha sido desarrollado por el usuario `gangmini` y publicado en Hugging Face mediante la librería LeRobot de Hugging Face. Su propósito concreto es controlar un robot `so_follower` (tipo SO-100/SO-101 follower) para ejecutar la tarea "Tighten the nut with the wrench" (apretar una tuerca con una llave inglesa).

La política consume el estado articular de 6 dimensiones y dos flujos de vídeo de 480x640 píxeles (cámaras `side` y `front`), y produce un vector de acción de 6 dimensiones. Con 51,67 millones de parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware modesto, no a despliegue en servidores de gran escala.

Es relevante como ejemplo de política de manipulación entrenada con datos teleoperados de pocos episodios (10 episodios, 39.285 frames a 30 FPS) y como referencia práctica para quien quiera reproducir el flujo de entrenamiento e inferencia de ACT con LeRobot 0.6.2. No es un modelo de lenguaje ni un modelo fundacional general: es un controlador específico de tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; usa ventana de observación de imágenes y estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | `so_follower` |
| Cámaras de entrada | `side`, `front` (3x480x640 cada una) |
| Entrada de estado | `observation.state` de forma (6,) |
| Salida de acción | `action` de forma (6,) |
| Dataset de entrenamiento | `gangmini/wrench-tighten_20261208_054052` (10 episodios, 39.285 frames, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La arquitectura combina un codificador visual (procesa las dos imágenes de cámara), un codificador del estado articular y un decodificador transformer que genera un chunk de acciones de longitud fija en lugar de una única acción por paso. Esta predicción por chunks reduce el error de acumulación y mejora la estabilidad en tareas de manipulación fina, a costa de una latencia de control algo mayor. El modelo incluye un mecanismo de estilo CVAE (variable latente) para modelar la multimodalidad de las demostraciones humanas.

El entrenamiento se realizó con LeRobot 0.6.2 sobre el dataset `wrench-tighten_20261208_054052`, compuesto por 10 episodios teleoperados (39.285 frames a 30 FPS) de la tarea "Tighten the nut with the wrench". La configuración reportada es: 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta el uso de RLHF, DPO ni fases de ajuste posteriores; es aprendizaje supervisado por imitación puro. No se especifica el número de tokens ni la composición del dataset más allá de los episodios y frames indicados.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower` a partir de estado y visión.
- Percepción visual multi-cámara: procesa simultáneamente dos flujos de imagen de 480x640 (cámaras `side` y `front`).
- Ejecución de una tarea específica: apretar una tuerca con una llave inglesa, según el dataset de entrenamiento.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que aporta suavidad y robustez frente al ruido.
- Integración con LeRobot: compatible con `lerobot-rollout` para despliegue y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, matemáticas, código ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Automatización de apriete de tuercas en línea de montaje: la política ejecuta la tarea "Tighten the nut with the wrench" sobre un robot SO follower, adecuada para prototipos de ensamblaje repetitivo donde se quiere validar un flujo de imitación con datos teleoperados.
- Reproducción de experimentos de ACT: sirve como referencia para comparar configuraciones de entrenamiento (pasos, batch, learning rate) en tareas de manipulación fina con LeRobot 0.6.2.
- Base para fine-tuning con nuevos datasets: al ser una política ACT estándar, puede reentrenarse con `lerobot-train` sobre datos propios del mismo tipo de robot para adaptarla a variantes de la tarea.
- Validación de pipeline de hardware y calibración: útil para comprobar que las cámaras `side` y `front` y el robot `so_follower` están correctamente configurados antes de escalar a datasets mayores.
- Docencia y formación en robótica de imitación: ejemplo compacto (51,7 M de parámetros, 0,2 GB) para demostrar el ciclo completo grabación-entrenamiento-despliegue en un taller o curso.
- Pruebas de despliegue en hardware de bajo coste: el tamaño reducido permite inferencia en GPU de consumo o incluso CPU, lo que facilita prototipos con presupuesto limitado.
- Benchmark interno de éxito de tarea: aunque el autor no reporta evaluación, el modelo puede usarse como línea base para medir tasas de éxito en la tarea de apriete frente a nuevas políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se dispone de tasas de éxito, número de ensayos ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 51,67 M de parámetros en safetensors (aproximadamente 0,2 GB en fp32), la inferencia cabe holgadamente en cualquier GPU con 2-4 GB de VRAM; en fp16 o bf16 el uso es aún menor.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100). Para entrenamiento con batch size 8 y dos cámaras a 480x640 se recomienda al menos 8-12 GB de VRAM, aunque no se especifica en la información disponible.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 20xx en adelante) e incluso en CPU para inferencia, aunque la latencia de control puede verse afectada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es el método documentado por el autor. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La tarea se ejecuta a 30 FPS según el dataset, pero no se reporta la latencia real de inferencia ni el throughput medido.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia conceptual, otras políticas de imitación compatibles con LeRobot (por ejemplo, Diffusion Policy o TDMPC) podrían compararse, pero no se aportan datos de parámetros, contexto ni rendimiento para establecer una comparativa rigurosa. Se indica "no disponible".

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con solo 10 episodios teleoperados de una única tarea, la política está fuertemente sesgada hacia las posiciones, iluminación y configuración de la escena de recogida; generalizará mal a variaciones no vistas.
- Riesgo de alucinación: en robótica, el equivalente es la ejecución de acciones no válidas o inseguras cuando la observación se sale de la distribución de entrenamiento; no hay evaluación que cuantifique este riesgo.
- Limitaciones de contexto e idioma: no aplica idioma; la ventana de observación se limita a dos imágenes 480x640 y un estado de 6 dimensiones. No hay soporte para instrucciones en lenguaje natural más allá del campo `task` fijo.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Caveats para producción: no hay resultados de evaluación publicados, el modelo se etiqueta como "test10" y tiene 0 descargas y 0 likes, lo que sugiere un estado experimental. No se recomienda su uso directo en entornos industriales sin una validación exhaustiva de seguridad y tasa de éxito.
- Dependencia de hardware concreto: requiere un robot `so_follower` y dos cámaras con nombres `side` y `front`; cambiar la configuración invalida la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangmini/wrench_act_policy_test10
- Dataset de entrenamiento: https://huggingface.co/datasets/gangmini/wrench-tighten_20261208_054052
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=gangmini/wrench-tighten_20261208_054052
