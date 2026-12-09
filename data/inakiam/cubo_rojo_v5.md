# InakiAM/cubo_rojo_v5

## Resumen

`InakiAM/cubo_rojo_v5` es una política robótica de imitación basada en ACT (Action Chunking with Transformers) entrenada con LeRobot 0.6.1 para el brazo SO-101. Forma parte de un sistema de dispensación de medicamentos presentado en el Robotekin Hackathon LeRobot 2026: la web solicita el medicamento (por voz o receta), se selecciona la política según el color del cubo y el brazo deposita el cubo en la zona de entrega. Esta versión concreta corresponde al cubo rojo.

El modelo es un transformer pequeño (51.668.614 parámetros según los pesos en safetensors) que consume el estado articular de 6 dimensiones y dos flujos de imagen RGB de 480x640 (cámaras `Robot` y `Webcam`) para predecir chunks de acciones de 6 dimensiones. No es un modelo de lenguaje: no procesa texto ni genera lenguaje, sino que mapea observaciones visuales y proprioceptivas a comandos motores.

Su relevancia es acotada y práctica: demuestra un pipeline completo de imitación con hardware de bajo coste (SO-101), datos teleoperados propios y despliegue reproducible vía CLI de LeRobot. Es un artefacto de hackathon con dataset de 80 episodios y 28.629 frames a 30 FPS, sin resultados de evaluación publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de imitación; ventana de observación por chunk) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precisión de entrenamiento) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot 0.6.1 |
| Tipo de robot | so_follower (SO-101) |
| Camaras | Robot, Webcam (3x480x640 cada una) |
| Entrada observation.state | (6,) |
| Salida action | (6,) |
| Tamano del repo | 0.2 GB |
| Descargas | 30 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice chunks de acciones (varios pasos futuros de una vez) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza el control. La red combina un backbone visual (codificador de las dos cámaras) con un transformer que fusiona estado y visión para emitir secuencias de acciones de 6 dimensiones. El paper de referencia es arXiv:2304.13705 (Zhao et al., 2023).

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `InakiAM/cubo_rojo_v4_20261024_115706`: 80 episodios, 28.629 frames a 30 FPS, con las tareas "cubo rojo", "cubo rojo 2" y "cubo rojo 3". Configuración: 40.000 pasos, batch size 32, optimizador AdamW, learning rate 1e-05, semilla 1000. No se documenta composición adicional del dataset, aumento de datos ni fases de RLHF/DPO (no aplicables a imitación supervisada).

## Capacidades

- Control robótico de imitación para el brazo SO-101: predice chunks de acciones de 6 dimensiones a partir de estado y dos cámaras.
- Percepción visual multi-cámara: procesa simultáneamente las vistas `Robot` y `Webcam` a 480x640.
- Ejecución de la tarea "cubo rojo" (y variantes "cubo rojo 2" y "cubo rojo 3") dentro del flujo del dispensador de medicamentos.
- Integración con el pipeline LeRobot: `lerobot-rollout` para inferencia y `lerobot-train` para reentrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Dispensación de medicamentos por color: el sistema web selecciona esta política cuando el medicamento solicitado corresponde al cubo rojo y el brazo ejecuta la entrega en la zona designada.
- Demostración de pipeline de imitación end-to-end: sirve como ejemplo reproducible de grabación teleoperada, entrenamiento ACT y despliegue con LeRobot para equipos que quieran replicar el flujo.
- Prototipado de manipulación pick-and-place: la política puede adaptarse a tareas de recogida y depósito de objetos de un solo color tras reentrenar con datos propios.
- Base para fine-tuning en hackathons y docencia: su tamaño reducido (51,7 M de parámetros) y licencia Apache-2.0 permiten reentrenar en GPU de consumo.
- Integración en sistemas multi-política: junto a las variantes amarilla, verde y azul del mismo autor, permite enrutar por color dentro de una misma aplicación robótica.
- Validación de hardware SO-101: útil para verificar calibración de cámaras y articulaciones antes de entrenar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real (tabla de éxito vacía).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 51,7 M de parámetros, los pesos ocupan del orden de 0,2 GB en el repo, por lo que cabe holgadamente en cualquier GPU de consumo (8 GB o menos).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA (RTX 3060, RTX 4090, A100, H100); el cuello de botella es la captura de cámaras y el control del robot, no el cómputo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier modelo con al menos 4 GB de VRAM.
- Opciones de despliegue: `lerobot-rollout` (CLI oficial), librería `lerobot` en Python; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no aplicables a una política robótica).
- Latencia y throughput: no disponibles; dependen del hardware del robot, las cámaras y la frecuencia de control a 30 FPS.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InakiAM/cubo_rojo_v5 | 51,7 M | ACT (imitación) | no aplica | apache-2.0 | Hugging Face, 30 descargas |
| InakiAM/cubo_amarillo_v2 | no disponible | ACT (imitación) | no aplica | no disponible | Hugging Face |
| InakiAM/cubo_verde_5080 | no disponible | ACT (imitación) | no aplica | no disponible | Hugging Face |
| InakiAM/cubo_azul_5080 | no disponible | ACT (imitación) | no aplica | no disponible | Hugging Face |

Las tres alternativas son variantes del mismo autor para otros colores dentro del mismo sistema; no se dispone de datos de parámetros ni de rendimiento comparado. No se conocen benchmarks públicos que permitan comparar con políticas ACT de terceros.

## Limitaciones y advertencias

- Sin resultados de evaluación en robot real: no hay tasas de éxito publicadas; el rendimiento en producción es desconocido.
- Dataset pequeño y específico: 80 episodios y 28.629 frames para una única tarea de color; probable sobreajuste al entorno, iluminación y posiciones de entrenamiento.
- Dependencia de calibración: las cámaras deben coincidir con los nombres `Robot` y `Webcam` y con la configuración de resolución 480x640 a 30 FPS.
- No generaliza a otros objetos o colores sin reentrenamiento; el enrutamiento por color es externo al modelo.
- No procesa lenguaje ni instrucciones textuales; la tarea se selecciona por política y por el campo `--task`.
- Riesgo de alucinación no aplica en el sentido de LLM, pero sí de acciones erróneas ante distribuciones de entrada fuera de las vistas en entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar el cumplimiento de la licencia de LeRobot y del hardware.
- Artefacto de hackathon: sin mantenimiento documentado ni versionado semántico; la fecha de creación (2026-10-24) y actualización (2026-10-25) sugieren un ciclo de vida muy corto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InakiAM/cubo_rojo_v5
- Dataset de entrenamiento: https://huggingface.co/datasets/InakiAM/cubo_rojo_v4_20261024_115706
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=InakiAM/cubo_rojo_v4_20261024_115706
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio del proyecto: https://github.com/JossFlor/dispensador-medicamentos
- Variante amarilla: https://huggingface.co/InakiAM/cubo_amarillo_v2
- Variante verde: https://huggingface.co/InakiAM/cubo_verde_5080
- Variante azul: https://huggingface.co/InakiAM/cubo_azul_5080
