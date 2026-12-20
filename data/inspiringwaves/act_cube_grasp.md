# InspiringWaves/act_cube_grasp

## Resumen

`InspiringWaves/act_cube_grasp` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), un método publicado en el artículo arXiv 2304.13705 que predice bloques cortos de acciones en lugar de pasos individuales. El modelo ha sido entrenado y subido al Hub mediante LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face, y está pensado para controlar un robot seguidor del tipo `so_follower` equipado con dos cámaras (`front` y `wrist`).

La política consume el estado articular del robot (vector de 6 dimensiones) y dos imágenes RGB (480x640 y 720x1280) y produce un vector de acción de 6 dimensiones. Se entrenó sobre el dataset `InspiringWaves/cube_grasp_v2`, que contiene un único episodio de 241 fotogramas a 30 FPS para la tarea "Grasp the cube and lift it off the table".

Su relevancia es limitada: se trata de una política de demostración con un dataset mínimo (1 episodio, 241 fotogramas) y 100 pasos de entrenamiento, sin resultados de evaluación publicados. Es útil como ejemplo reproducible del flujo de trabajo de LeRobot, no como política lista para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | no disponible (el recuento del Hub no está verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de un episodio) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice "chunks" de acciones (secuencias cortas de comandos motores) en lugar de un único paso por inferencia. La arquitectura combina un codificador visual para las imágenes de cámara con un transformer que fusiona la observación del estado articular y las representaciones visuales para emitir el bloque de acciones. El objetivo del chunking es reducir el error de acumulación típico de las políticas paso a paso y mejorar la estabilidad del control.

El entrenamiento se realizó con LeRobot 0.7.1 sobre el dataset `InspiringWaves/cube_grasp_v2`: 1 episodio, 241 fotogramas a 30 FPS, tarea "Grasp the cube and lift it off the table". La configuración fue de 100 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. No se documenta número de tokens ni composición de dataset más allá de esas cifras, ni si hubo etapas de RLHF o DPO (no aplica en un método de imitación supervisada).

## Capacidades

- Control robótico por imitación: genera comandos de acción de 6 dimensiones a partir del estado articular y de dos cámaras.
- Percepción visual multimodal: procesa simultáneamente una cámara frontal (480x640) y una cámara de muñeca (720x1280).
- Predicción de chunks de acción: emite secuencias cortas de acciones, no pasos aislados.
- Ejecución sobre robots `so_follower` mediante `lerobot-rollout`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general ni audio.

## Casos de uso

- Demostración del flujo de trabajo de LeRobot: sirve para validar la instalación de `lerobot`, la configuración de hardware y el comando `lerobot-rollout` antes de entrenar políticas propias.
- Recogida de datos de agarre: como referencia para grabar episodios de la tarea "Grasp the cube and lift it off the table" con un `so_follower` y comprobar el formato de observaciones esperado.
- Punto de partida para fine-tuning: el checkpoint puede reentrenarse con `lerobot-train --policy.type=act` sobre un dataset mayor para obtener una política de agarre más robusta.
- Pruebas de integración de cámaras: valida la configuración de dos cámaras OpenCV (640x480 y 1280x720 a 30 FPS) y la correspondencia de nombres con las claves de observación.
- Benchmark interno de imitación: útil para comparar curvas de entrenamiento de ACT frente a otros métodos de LeRobot (por ejemplo, difusión) con el mismo dataset.
- Educación e investigación: ejemplo mínimo reproducible de ACT con un único episodio para estudiar el efecto del chunking en tareas de agarre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0.6 GB, lo que sugiere que el checkpoint cabe holgadamente en cualquier GPU consumer, pero no se ha verificado el número de parámetros.
- GPU recomendadas: no disponibles. Por el tamaño del repositorio, una GPU consumer (RTX 3060 o superior) debería ser suficiente; no se especifica.
- Cabe en GPU consumer: probablemente sí, dado el tamaño de 0.6 GB, aunque no está confirmado.
- Opciones de despliegue: `lerobot-rollout` (inferencia en robot) y `lerobot-train` (entrenamiento). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución está pensada para 30 FPS según el dataset de entrenamiento.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (políticas ACT para `so_follower`).

## Limitaciones y advertencias

- Dataset de entrenamiento mínimo: 1 episodio y 241 fotogramas, insuficiente para generalizar a posiciones, iluminación o distractores distintos.
- Entrenamiento muy corto: 100 pasos con batch size 8; es probable que la política no haya convergido.
- Sin evaluación: no hay tasas de éxito publicadas en robot real.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Dependencia de hardware específico: asume un robot `so_follower` y dos cámaras con nombres y resoluciones concretos (`front` 480x640, `wrist` 720x1280); cambiar la configuración invalida la política.
- Riesgo de sobreajuste al único episodio y de fallos de agarre fuera de la distribución observada.
- No es un modelo de lenguaje: no debe usarse para tareas de texto, código o razonamiento.
- El recuento de parámetros del Hub no está verificado; no debe inferirse el tamaño del modelo a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InspiringWaves/act_cube_grasp
- Dataset de entrenamiento: https://huggingface.co/datasets/InspiringWaves/cube_grasp_v2
- Artículo ACT (arXiv 2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=InspiringWaves/cube_grasp_v2
