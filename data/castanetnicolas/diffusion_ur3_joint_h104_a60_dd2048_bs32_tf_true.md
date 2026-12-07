# castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_true

## Resumen

Este repositorio contiene una política de control visuomotor entrenada con el algoritmo Diffusion Policy sobre el framework LeRobot de Hugging Face. No se trata de un modelo de lenguaje, sino de un modelo de robótica que aprende a generar trayectorias de acción a partir de observaciones visuales y del estado de las articulaciones del robot. El autor es el usuario de Hugging Face castanetnicolas y el modelo está diseñado específicamente para un brazo robótico Universal Robots UR3 con dos cámaras (frontal y de muñeca).

El modelo resuelve el problema de la manipulación robótica de contacto mediante un proceso generativo de difusión: en lugar de predecir una única acción, genera secuencias multi-paso suaves que mejoran el rendimiento en tareas que requieren contacto físico. La política consume el estado articular (7 dimensiones) y dos imágenes RGB de 240x320 píxeles, y produce un vector de acción de 7 dimensiones a 30 FPS.

Con 277,9 millones de parámetros y un tamaño de repositorio de 1,1 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robótica. Su relevancia radica en que ejemplifica el flujo completo de LeRobot para entrenar y desplegar políticas de imitación en robots reales, aunque carece de resultados de evaluación publicados y de datos de benchmarks que permitan valorar su rendimiento real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (modelo generativo de difusion para control visuomotor) |
| Parametros totales | 277.900.231 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observacion de 2 imagenes + estado) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tipo de robot | UR3 (Universal Robots UR3) |
| Camaras | front, wrist (2 camaras RGB) |
| Entrada observation.state | (7,) |
| Entrada observation.images.front | (3, 240, 320) |
| Entrada observation.images.wrist | (3, 240, 320) |
| Salida action | (7,) |
| Frecuencia de control | 30 FPS |
| Version de LeRobot | 0.6.1 |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma de Diffusion Policy (paper arXiv:2303.04137), que formula el control visuomotor como un proceso generativo de difusión. El modelo aprende a denoising trayectorias de acción condicionadas a las observaciones (estado articular y dos imágenes de cámara), lo que produce secuencias de acción suaves y multimodales, especialmente adecuadas para tareas de manipulación con contacto rico. El nombre del repositorio sugiere hiperparámetros concretos: horizonte de predicción de 104 pasos, 60 pasos de acción, dimensión de difusión 2048, batch size 32 y un flag de transformación verdadero.

El entrenamiento se realizó sobre el dataset castanetnicolas/ur3_50_test_0_joint, compuesto por 100 episodios y 47.701 frames a 30 FPS, con una única tarea denominada "test". La configuración de entrenamiento incluye 300.000 pasos, optimizador Adam, learning rate 0,0001, semilla 1000 y LeRobot 0.6.1. No se documenta el uso de RLHF, DPO ni ninguna fase de ajuste posterior; se trata de aprendizaje por imitación supervisado puro sobre demostraciones de teleoperación.

## Capacidades

- Generación de trayectorias de acción multi-paso para control de un brazo UR3 de 7 grados de libertad.
- Control visuomotor a partir de dos cámaras RGB (frontal y de muñeca) más el estado articular.
- Manipulación de contacto rico gracias a la naturaleza generativa del proceso de difusión.
- Inferencia en tiempo real a 30 FPS sobre el robot físico.
- Ejecución de la tarea "test" definida en el dataset de entrenamiento.
- Integración con el ecosistema LeRobot para rollout, entrenamiento y despliegue.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo ejecuta la tarea "test" sobre un UR3 con dos cámaras, sirviendo como base para experimentos de imitación en entornos controlados.
- Prototipado de políticas de difusión: investigadores pueden usar este repositorio como referencia de configuración (H104, A60, dd2048) para entrenar sus propias políticas con LeRobot.
- Despliegue con lerobot-rollout: el comando documentado permite ejecutar la política en un UR3 real durante 60 segundos sin grabar episodios, útil para validación rápida.
- Reentrenamiento sobre nuevos datasets: la configuración de entrenamiento publicada (300k pasos, Adam, lr 1e-4) sirve de plantilla para adaptar la política a otras tareas de manipulación.
- Investigación en control generativo: permite estudiar el comportamiento de Diffusion Policy en tareas de contacto con un brazo UR3 y cámaras de bajo coste.
- Docencia y formación en robótica de imitación: el flujo completo (dataset, entrenamiento, rollout) es reproducible con la documentación de LeRobot.
- No es adecuado para tareas de lenguaje, visión general, código o matemáticas, al no ser un modelo fundacional de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que no hay tabla de éxito por tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 277,9 M de parámetros en safetensors (1,1 GB), la inferencia en FP32 requeriría aproximadamente 1,1 GB de pesos más activaciones, por lo que cabría en GPUs consumer de 8 GB o superiores.
- GPU recomendadas: no documentadas por el autor; por tamaño, una RTX 3060/4060 o superior sería suficiente, aunque no hay datos de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo, aunque no se confirma en la model card.
- Opciones de despliegue: LeRobot (lerobot-rollout) con PyTorch y CUDA; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; el control se ejecuta a 30 FPS según la frecuencia del dataset, pero no se publican medidas reales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_true | 277,9 M | 2 imagenes 240x320 + estado (7,) | Sin evaluacion publicada | apache-2.0 | Hugging Face |
| Diffusion Policy (paper original, arXiv:2303.04137) | no disponible | depende de la implementacion | Resultados en paper, no en este repo | no disponible | Paper |
| Otras politicas LeRobot (p. ej. ACT, TDMPC) | no disponible | depende de configuracion | no disponible | no disponible | Hugging Face / LeRobot |

No se dispone de datos comparativos de rendimiento entre esta política y alternativas de la misma categoría, ya que no se han publicado evaluaciones.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación; se desconoce la tasa de éxito real de la política.
- Entrenada sobre una única tarea denominada "test" con 100 episodios, lo que limita su generalización a otras tareas u objetos.
- Específica para el robot UR3 y para la configuración exacta de cámaras (front, wrist) a 240x320; no es transferible a otros robots sin reentrenamiento.
- El dataset de entrenamiento parece ser de prueba ("ur3_50_test_0_joint"), por lo que la calidad de las demostraciones no está garantizada.
- Riesgo de sobreajuste al entorno de grabación (iluminación, posiciones de objetos, fondo) no documentado.
- No aplica sesgo lingüístico ni alucinación textual, pero sí puede fallar ante distribuciones visuales distintas a las del entrenamiento.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se documentan limitaciones de contexto ni de idioma porque no es un modelo de lenguaje.
- Para producción, es imprescindible validar la política en el robot real antes de cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/castanetnicolas/diffusion_ur3_joint_H104_A60_dd2048_bs32_tf_true
- Dataset de entrenamiento: https://huggingface.co/datasets/castanetnicolas/ur3_50_test_0_joint
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=castanetnicolas/ur3_50_test_0_joint
- Paper Diffusion Policy: https://huggingface.co/papers/2303.04137
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
