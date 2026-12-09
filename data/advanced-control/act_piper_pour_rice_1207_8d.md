# advanced-control/act_piper_pour_rice_1207_8d

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones en lugar de pasos individuales, lo que reduce el error de acumulación y mejora las tasas de éxito en tareas de manipulación. Este repositorio concreto, `advanced-control/act_piper_pour_rice_1207_8d`, es una política entrenada con LeRobot sobre un robot Piper para la tarea de verter arroz, a partir de un dataset de 57 episodios teleoperados.

El modelo tiene 51.671.687 parámetros (aproximadamente 51,7 millones) y consume tres flujos de imagen de 360x640 píxeles (cámaras de mano, pecho y vista superior) junto con un vector de estado de 8 dimensiones, produciendo un vector de acción de 7 dimensiones. Es, por tanto, una política de robótica de extremo a extremo, no un modelo de lenguaje, y su relevancia radica en ser un ejemplo reproducible de entrenamiento de imitación con LeRobot 0.6.1 sobre hardware asequible.

La licencia Apache 2.0 y el formato safetensors facilitan su reutilización y despliegue. No obstante, al ser una política específica de tarea y robot, su utilidad fuera del entorno Piper y de la tarea de verter arroz es limitada; sirve principalmente como referencia de pipeline y como base para fine-tuning con datos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.671.687 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación definida por el chunking de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica; la tarea se etiqueta como "task") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

ACT es un transformer que combina un codificador visual (procesa las tres cámaras de 3x360x640) con un codificador de estado y un decodificador que genera un chunk de acciones de forma autorregresiva. La innovación clave del método es predecir varios pasos de acción a la vez (action chunking), lo que mitiga el problema de la acumulación de errores típico de las políticas paso a paso y permite un control más suave. El paper de referencia es arXiv:2304.13705.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, con batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset `advanced-control/piper_pour_rice_1207` contiene 57 episodios y 70.917 frames a 15 FPS, grabados mediante teleoperación sobre un robot Piper. No se documenta el uso de RLHF ni de DPO, lo cual es esperable en aprendizaje por imitación puro.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones (típicamente 6 grados de libertad más pinza) a partir de observaciones visuales y de estado.
- Percepción multimodal: integra tres vistas de cámara (mano, pecho y superior) para estimar la pose de objetos y del efector final.
- Ejecución de tareas de vertido: entrenado específicamente para la tarea de verter arroz con un robot Piper.
- Aprendizaje por imitación: reproduce comportamientos aprendidos de demostraciones teleoperadas.
- Integración con LeRobot: compatible con los comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Automatización de tareas de vertido en laboratorio: la política puede ejecutar la secuencia de verter arroz sobre un robot Piper, liberando al operario de una tarea repetitiva y de precisión media.
- Base para fine-tuning con datos propios: partiendo de estos pesos, un equipo puede reentrenar con su propio dataset de teleoperación para adaptar la política a otra tarea de manipulación, aprovechando el pipeline de LeRobot.
- Referencia de pipeline de imitación: sirve como ejemplo completo (dataset, configuración de entrenamiento y checkpoint) para validar una instalación de LeRobot antes de grabar datos propios.
- Investigación en action chunking: permite reproducir y comparar el comportamiento de ACT frente a políticas paso a paso en un entorno controlado.
- Docencia y formación en robótica: útil para demostrar el ciclo completo de teleoperación, entrenamiento y despliegue en un robot de bajo coste.
- Pruebas de integración de cámaras y calibración: el modelo exige tres cámaras con nombres y resoluciones concretas, por lo que sirve para validar la configuración hardware antes de entrenar políticas nuevas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa aproximadamente 0,2 GB en safetensors (51,7 M de parámetros en fp32), por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más; el cuello de botella es el procesamiento de tres imágenes de 360x640, no el tamaño del modelo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060, RTX 4090, A100, H100); para entrenamiento se recomienda al menos 8-12 GB de VRAM por el batch de imágenes.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con CUDA; también es viable en CPU para inferencia a baja frecuencia, aunque no recomendable para control en tiempo real.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con backend PyTorch; no se documentan exportaciones a ONNX, TensorRT ni llama.cpp.
- Latencia y throughput: no disponibles; el dataset se grabó a 15 FPS, lo que sugiere que la política debe ejecutarse al menos a esa frecuencia para un control fluido, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / observacion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_1207_8d (este) | 51,7 M | 3 camaras 360x640 + estado (8,) | Vertido de arroz con Piper | Apache 2.0 | Hugging Face |
| ACT original (paper 2304.13705) | no disponible | configurable | Manipulacion general (benchmark) | codigo abierto (repositorio del paper) | Paper y repositorio |
| Otras politicas LeRobot (p. ej. Diffusion Policy, SmolVLA) | variable | variable | Manipulacion general | variable | Hugging Face / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Especificidad de tarea y robot: la política está entrenada únicamente para verter arroz con un robot Piper; no generaliza a otras tareas ni a otros brazos sin reentrenamiento.
- Dataset pequeño: 57 episodios y 70.917 frames son insuficientes para una robustez alta; es probable que aparezcan fallos ante cambios de posición de objetos, iluminación o distracciones.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que no se puede afirmar su fiabilidad en producción.
- Dependencia de hardware concreto: requiere tres cámaras con nombres y resoluciones exactas (`camera_hand`, `camera_chest`, `camera_top` a 3x360x640) y un robot Piper; cualquier desviación invalida la inferencia.
- Riesgo de sobreajuste: con 100.000 pasos y batch 8 sobre un dataset reducido, el riesgo de sobreajuste a las trayectorias demostradas es alto.
- Sin capacidades lingüísticas: no procesa instrucciones en lenguaje natural; la tarea se fija en el prompt "task".
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de validar la seguridad física del despliegue robótico.
- Sesgos: no se documentan sesgos específicos, pero los datos de teleoperación reflejan las condiciones y el operario concretos de la grabación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_1207_8d
- Dataset de entrenamiento: https://huggingface.co/datasets/advanced-control/piper_pour_rice_1207
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_1207
