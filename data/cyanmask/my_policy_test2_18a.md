# CyanMask/my_policy_test2_18a

## Resumen

`CyanMask/my_policy_test2_18a` es una política de aprendizaje por imitación para robótica basada en ACT (Action Chunking with Transformers), publicada en Hugging Face Hub mediante la librería LeRobot. El modelo aprende a partir de datos de teleoperación y predice trozos cortos de acciones en lugar de pasos individuales, lo que reduce el error de composición y suele lograr tasas de éxito altas en tareas de manipulación.

Se trata de un modelo de tamaño reducido, con 51.668.614 parámetros almacenados en safetensors y un repositorio de 0,2 GB, entrenado para un robot de tipo `so_follower` con dos cámaras (`wrist` y `top`). Consume el estado del robot de 6 dimensiones y dos imágenes de 480x640, y produce acciones de 6 dimensiones. La tarea concreta para la que fue entrenado es "Grab BLUE cube".

Es relevante ahora porque ejemplifica el flujo actual de políticas robóticas ligeras y reproducibles: entrenamiento sobre un dataset pequeño (18 episodios, 5215 fotogramas a 30 FPS), configuración documentada y ejecución directa con la CLI de LeRobot. No obstante, se trata de un artefacto de prueba sin evaluación publicada ni licencia declarada, por lo que su uso en producción requiere validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; entradas visuales y de estado) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tipo de robot | so_follower |
| Camaras | wrist, top (3x480x640 cada una) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Version de LeRobot | 0.7.1 |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que emplea un transformer para predecir secuencias cortas de acciones (action chunks) en lugar de una única acción por paso. Esta formulación mitiga el problema de la acumulación de errores en el control y permite un control más suave y consistente. La política toma como entrada el estado propioceptivo del robot y dos flujos visuales (cámara de muñeca y cámara superior) y genera un vector de acción de 6 dimensiones.

El entrenamiento se realizó sobre el dataset `CyanMask/record-test_20261211_121855`, compuesto por 18 episodios y 5215 fotogramas a 30 FPS para la tarea "Grab BLUE cube". La configuración reportada incluye 100.000 pasos de entrenamiento, batch size de 8, optimizador AdamW, learning rate de 1e-05 y semilla 1000. No se documentan detalles sobre aumentación de datos, composición exacta del dataset ni si hubo etapas de refinamiento posteriores.

## Capacidades

- Control robótico de manipulación mediante aprendizaje por imitación.
- Predicción de trozos de acción (action chunking) para secuencias de control continuas.
- Fusión de información propioceptiva (estado de 6 dimensiones) y visual (dos cámaras RGB).
- Ejecución de una tarea específica de agarre: "Grab BLUE cube".
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de capacidades multilingües, de visión general ni de audio.

## Casos de uso

- Manipulación de objetos en laboratorio: la política puede ejecutar la tarea de agarre de un cubo azul sobre un robot `so_follower`, sirviendo como base para experimentos de imitación con dos cámaras.
- Reproducción de experimentos de investigación: al estar publicada en LeRobot con configuración de entrenamiento documentada, permite replicar el pipeline y comparar variantes de ACT.
- Punto de partida para fine-tuning: puede reentrenarse con nuevos datasets para adaptar la política a otras tareas de agarre o posicionamiento.
- Docencia y formación en robótica: útil para demostrar el flujo completo de grabación de datos, entrenamiento y despliegue con LeRobot en hardware asequible.
- Evaluación de robustez visual: al usar dos cámaras, permite estudiar cómo afectan cambios de iluminación o posición de la cámara al éxito de la política.
- Prototipado rápido de políticas de control: su tamaño reducido (51,7 M de parámetros) facilita iteraciones rápidas en entornos con recursos limitados.
- Integración en pipelines de investigación con simulación y transferencia a real, siempre que se valide la generalización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (51,7 M de parámetros) es esperable que quepa en GPUs de consumo, pero no se han publicado mediciones.
- GPU recomendadas: no disponibles; LeRobot permite ejecución en CUDA y CPU, aunque no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probable por el tamaño del modelo, pero sin datos oficiales de latencia o throughput.
- Opciones de despliegue: CLI de LeRobot (`lerobot-rollout`) y scripts de entrenamiento (`lerobot-train`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyanMask/my_policy_test2_18a | 51,7 M | ACT (LeRobot) | no aplica | no disponible | Hugging Face |
| Políticas ACT de referencia en LeRobot | no disponible | ACT | no aplica | según repositorio | Hugging Face / GitHub |
| Políticas Diffusion Policy | no disponible | Diffusion | no aplica | según repositorio | Hugging Face / GitHub |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación, por lo que se desconoce la tasa de éxito real de la política.
- El dataset de entrenamiento es muy pequeño (18 episodios, 5215 fotogramas), lo que limita la generalización a nuevas posiciones, iluminación o distracciones.
- La tarea está restringida a "Grab BLUE cube"; no se espera que funcione en otras tareas sin reentrenamiento.
- No se declara licencia, lo que impide conocer las restricciones de uso comercial.
- No se documentan sesgos, pero al ser una política entrenada con datos limitados puede presentar comportamientos frágiles ante cambios de entorno.
- Riesgo de sobreajuste al robot y a las cámaras concretas usadas durante la grabación.
- No apta para uso en producción sin una validación exhaustiva en el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CyanMask/my_policy_test2_18a
- Dataset de entrenamiento: https://huggingface.co/datasets/CyanMask/record-test_20261211_121855
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=CyanMask/record-test_20261211_121855
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
