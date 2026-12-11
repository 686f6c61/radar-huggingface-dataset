# advanced-control/act_piper_pour_rice_merged_clean

## Resumen

ACT (Action Chunking with Transformers) es un método de aprendizaje por imitación para robótica que predice fragmentos cortos de acciones en lugar de pasos individuales. Este repositorio concreto, `advanced-control/act_piper_pour_rice_merged_clean`, es una política entrenada con LeRobot sobre un dataset propio de demostraciones teleoperadas para la tarea de verter arroz con un robot Piper. El modelo consume el estado articular (8 dimensiones) y tres cámaras (mano, pecho y vista superior) a resolución 640x360, y produce acciones de 7 dimensiones.

El modelo tiene 51.671.687 parámetros y un tamaño de repositorio de 0,2 GB en formato safetensors. Fue entrenado durante 100.000 pasos con batch size de 8, optimizador AdamW y learning rate de 1e-5 sobre 96 episodios y 125.205 frames a 15 FPS. La licencia es Apache 2.0.

Es relevante como ejemplo práctico de política de manipulación entrenada con el stack LeRobot y publicada en el Hub, útil para quien quiera reproducir el pipeline de entrenamiento o desplegar una política ACT sobre hardware Piper. No se trata de un modelo de lenguaje: no procesa texto ni genera lenguaje natural, sino que mapea observaciones sensoriales a comandos motores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), aprendizaje por imitación |
| Parametros totales | 51.671.687 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política robótica; ventana de observación de imágenes y estado, longitud no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un transformer que aprende una política de imitación a partir de demostraciones teleoperadas. En lugar de predecir una única acción por paso, genera chunks de acciones, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La entrada combina el estado del robot (`observation.state`, vector de 8 dimensiones) con tres flujos visuales (`camera_hand`, `camera_chest`, `camera_top`, cada uno de 3x360x640) y la salida es un vector de acción de 7 dimensiones.

El entrenamiento se realizó con LeRobot 0.6.1 durante 100.000 pasos, batch size 8, AdamW y learning rate 1e-5, con semilla 1000. El dataset `advanced-control/piper_pour_rice_merged_clean` contiene 96 episodios y 125.205 frames grabados a 15 FPS para la tarea de verter arroz. No se documenta el uso de RLHF, DPO ni otras técnicas de ajuste por preferencias, algo coherente con el paradigma de imitación supervisada de ACT. No se especifica el número de tokens ni la composición detallada del dataset más allá de la tarea y las cámaras.

## Capacidades

- Control robótico de manipulación: genera comandos de acción de 7 dimensiones para un robot Piper.
- Aprendizaje por imitación a partir de demostraciones teleoperadas.
- Predicción de chunks de acciones (no pasos aislados), lo que aporta estabilidad temporal.
- Fusión multimodal de estado articular y tres vistas de cámara.
- Ejecución de la tarea específica de verter arroz ("pour rice") en el entorno de entrenamiento.
- Integración con el ecosistema LeRobot para rollout y reentrenamiento.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües.

## Casos de uso

- Automatización de la tarea de verter arroz: desplegar la política con `lerobot-rollout` sobre un robot Piper para reproducir la tarea aprendida en el laboratorio.
- Reproducción de experimentos de imitación: servir como referencia para validar el pipeline de entrenamiento ACT de LeRobot sobre datos propios.
- Base para fine-tuning: reentrenar o ajustar la política con nuevos episodios del mismo robot y tarea para mejorar la robustez.
- Investigación en manipulación robótica: comparar la estabilidad de chunks de acción frente a políticas paso a paso en tareas de vertido.
- Validación de hardware y calibración: usar el rollout como prueba funcional de cámaras, cinemática y teleoperación del Piper.
- Docencia y prototipado: ejemplo completo y ligero (0,2 GB) para enseñar el flujo grabación-entrenamiento-despliegue en robótica de imitación.
- Benchmark interno de éxito: medir tasas de éxito en la tarea tras variaciones de posición de objetos o iluminación, aunque el autor no publica resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros y tres cámaras a 640x360, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente. Para entrenamiento se recomienda una GPU con más memoria (RTX 4090, A100) por el batch de imágenes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna de gama media.
- Opciones de despliegue: LeRobot (`lerobot-rollout`, `lerobot-train`), con soporte de dispositivo CUDA.
- Latencia y throughput: no disponibles; dependen del hardware y de la frecuencia de control del robot (dataset a 15 FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_piper_pour_rice_merged_clean | 51,7 M | no aplica | sin evaluación publicada | Apache 2.0 | Hugging Face (LeRobot) |
| Otras políticas ACT en LeRobot Hub | variable | no aplica | variable, generalmente sin evaluación | variable | Hugging Face |
| Políticas Diffusion Policy (LeRobot) | variable | no aplica | variable | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Específica de tarea y robot: entrenada para verter arroz con un Piper y tres cámaras concretas; no generaliza a otras tareas ni hardware sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito medidas, por lo que el rendimiento real es desconocido.
- Dataset pequeño: 96 episodios y 125.205 frames limitan la robustez ante variaciones de iluminación, posición de objetos o distracciones.
- Dependencia de calibración: requiere que las cámaras y el estado articular coincidan con los nombres y formatos de observación del entrenamiento.
- Riesgo de sobreajuste al entorno de grabación y de fallos ante cambios de mesa, objetos o robot.
- Sin capacidades lingüísticas ni de razonamiento simbólico; no apta para tareas de texto.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de seguridad en el despliegue físico recae en el integrador.
- No se documentan sesgos de datos ni restricciones adicionales más allá de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/advanced-control/act_piper_pour_rice_merged_clean
- Dataset: https://huggingface.co/datasets/advanced-control/piper_pour_rice_merged_clean
- Paper ACT: https://huggingface.co/papers/2304.13705
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=advanced-control/piper_pour_rice_merged_clean
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
