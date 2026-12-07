# gangmini/wrench_act_policy

## Resumen

`gangmini/wrench_act_policy` es una política de imitación para robótica basada en el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv 2304.13705. La desarrolla el usuario `gangmini` y se ha entrenado y publicado mediante LeRobot, la librería de Hugging Face para aprendizaje automático en robótica real. El modelo resuelve una tarea concreta de manipulación: apretar una tuerca con una llave inglesa, a partir de observaciones visuales y del estado articular del robot.

A diferencia de un modelo de lenguaje, esta política no genera texto: consume dos flujos de imagen de 480x640 píxeles (cámaras `side` y `front`) y un vector de estado de 6 dimensiones, y produce un vector de acción de 6 dimensiones. Con 51.668.614 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real a 30 FPS sobre un robot `so_follower`.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible que demuestra el flujo completo de LeRobot (grabación de datos, entrenamiento de una política ACT y despliegue en hardware), más que un modelo de propósito general. No incluye resultados de evaluación en robot real ni métricas de éxito publicadas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con predicción de fragmentos de acción |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; ventana de observación definida por la política ACT) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Tipo de robot | `so_follower` |
| Cámaras | `side`, `front` |
| Entrada de estado | `observation.state`, forma `(6,)` |
| Entrada visual | `observation.images.side` y `observation.images.front`, forma `(3, 480, 640)` |
| Salida de acción | `action`, forma `(6,)` |
| Dataset de entrenamiento | `gangmini/wrench-tighten-all` (100 episodios, 76.059 frames, 30 FPS) |
| Tarea | "Tighten the nut with the wrench" |
| Pasos de entrenamiento | 20.000 |
| Tamaño de lote | 8 |
| Optimizador | AdamW |
| Tasa de aprendizaje | 1e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que, en lugar de predecir una única acción por paso, predice fragmentos cortos de acciones futuras (action chunks). Esta formulación reduce el error de acumulación típico de las políticas paso a paso y mejora la estabilidad en tareas de manipulación fina. La arquitectura combina un codificador visual para las dos cámaras con un transformer que modela la secuencia de observaciones y acciones, y una cabeza de predicción que emite el vector de acción de 6 dimensiones. El modelo se entrenó con 20.000 pasos, lote de 8, AdamW y tasa de aprendizaje 1e-05, sobre 100 episodios teleoperados (76.059 frames a 30 FPS) del dataset `wrench-tighten-all`.

No se documenta el número total de tokens de entrenamiento (no aplica en el sentido de un LLM), la composición del dataset más allá de la tarea, ni si hubo RLHF o DPO; en ACT el entrenamiento es supervisado por imitación a partir de demostraciones teleoperadas. Tampoco se detallan innovaciones adicionales como decodificación especulativa o atención lineal: el modelo sigue la implementación estándar de ACT en LeRobot 0.6.2.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 6 dimensiones para un robot `so_follower` a partir de dos cámaras y del estado articular.
- Aprendizaje por imitación: reproduce la tarea "Tighten the nut with the wrench" a partir de demostraciones teleoperadas.
- Predicción de fragmentos de acción (action chunking): emite secuencias cortas de acciones en lugar de pasos individuales, lo que mejora la estabilidad.
- Fusión multimodal visión-estado: integra dos vistas de cámara (lateral y frontal) con el vector de estado de 6 dimensiones.
- Inferencia en tiempo real: diseñado para ejecutarse a 30 FPS sobre el robot.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades fuera del control motor.

## Casos de uso

- Automatización de apriete de tuercas en línea de montaje: la política ejecuta la tarea "Tighten the nut with the wrench" sobre un `so_follower` con dos cámaras, adecuada para demostrar un puesto de trabajo repetitivo de manipulación fina.
- Reproducción de experimentos de imitación: sirve como referencia reproducible del flujo LeRobot (grabación, entrenamiento ACT y despliegue) para investigadores que quieran validar su pipeline.
- Base para fine-tuning en tareas similares: al ser un checkpoint ACT entrenado, puede reutilizarse como inicialización para tareas de atornillado o ensamblaje con datasets propios.
- Pruebas de hardware y calibración: útil para validar la configuración de cámaras `side` y `front`, el puerto del robot y la frecuencia de 30 FPS antes de entrenar políticas propias.
- Docencia y formación en robótica: ejemplo compacto (51,7 M de parámetros, 0,2 GB) para enseñar aprendizaje por imitación con hardware asequible tipo SO-100/SO-101.
- Evaluación comparativa de políticas ACT: punto de partida para medir tasas de éxito de ACT frente a otros métodos en la misma tarea, una vez que el autor publique métricas.
- Despliegue en entornos de laboratorio con `lerobot-rollout`: ejecución controlada con `--duration` para sesiones acotadas de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía). No se dispone de tasas de éxito, latencia ni throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y pesos en safetensors, el modelo ocupa del orden de 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: no especificadas por el autor. Dado el tamaño, una GPU consumer (por ejemplo, RTX 3060 o superior) es suficiente; no se requiere A100 ni H100.
- Cabe en GPU consumer: sí, por tamaño del modelo; no se documenta el hardware exacto utilizado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el sistema está pensado para operar a 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gangmini/wrench_act_policy` | 51,7 M | no aplica | sin evaluación publicada | apache-2.0 | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | no aplica | no disponible | según repositorio | Hugging Face / LeRobot |
| Políticas Diffusion Policy (LeRobot) | no disponible | no aplica | no disponible | según repositorio | Hugging Face / LeRobot |
| Políticas π0 / VLA de propósito general | no disponible | no disponible | no disponible | según modelo | Hugging Face |

No se dispone de datos comparativos verificables en la información proporcionada; las alternativas se citan como categorías y no como modelos concretos con métricas.

## Limitaciones y advertencias

- Sin evaluación publicada: no hay tasas de éxito ni pruebas en robot real, por lo que no puede afirmarse su fiabilidad en producción.
- Tarea única y muy específica: solo se ha entrenado para "Tighten the nut with the wrench"; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del hardware: requiere un robot `so_follower` y dos cámaras con los nombres `side` y `front` exactos; cambios de cámara, iluminación o posiciones de objeto pueden degradar el comportamiento.
- Dataset limitado: 100 episodios y 76.059 frames; la cobertura de condiciones (posiciones, distractores, iluminación) es reducida.
- Riesgo de sobreajuste y de fallo silencioso: al ser imitación pura, puede reproducir comportamientos erróneos de las demostraciones sin señal de incertidumbre.
- Sin capacidades lingüísticas: no procesa texto, no soporta tool calling ni agentes; no debe evaluarse con benchmarks de LLM.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del dataset asociado.
- Fecha de creación futura en los metadatos (2026-12-07): conviene tratar las fechas como no fiables y verificar la versión real del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gangmini/wrench_act_policy
- Dataset de entrenamiento: https://huggingface.co/datasets/gangmini/wrench-tighten-all
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=gangmini/wrench-tighten-all
