# Irzah/agentic-robotics-ex2

## Resumen
El modelo `Irzah/agentic-robotics-ex2` es un repositorio de aprendizaje por imitación para el robot diferencial Magni, publicado por el autor Irzah en Hugging Face. Contiene checkpoints entrenados con dos políticas distintas: ACT (Action Chunking with Transformers) y SmolVLA (una política de visión-lenguaje-acción basada en SmolVLM), junto con los datasets de demostraciones teleoperadas y los resultados de evaluación en bucle cerrado. El objetivo es que el robot navegue hasta la bandera de color indicada en una instrucción en lenguaje natural usando únicamente su cámara RGB frontal (160×120), un LiDAR de 360 haces y las velocidades de sus ruedas.

El repositorio tiene un tamaño de 14,0 GB e incluye 349 episodios de demostraciones exitosas (91.329 fotogramas a 20 Hz) y múltiples ejecuciones de entrenamiento documentadas. La política final de la tarea 3 (ACT) alcanza un 77,1 % de éxito en 48 episodios de validación, mientras que la política final de la tarea 4 (SmolVLA) alcanza un 74,7 % en 87 episodios. Es relevante porque documenta de forma reproducible el proceso completo de entrenamiento y evaluación de políticas de imitación para robótica con LeRobot, incluyendo estudios de ablación sobre tamaño de chunk, variantes de entrada LiDAR y número de pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) y SmolVLA (política VLA basada en SmolVLM) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idioma no especificado) |
| Licencia | MIT |
| Formato de pesos | safetensors y checkpoints `.pt` (PyTorch); librería LeRobot |

## Arquitectura y entrenamiento
El repositorio contiene dos familias de políticas. La primera es ACT, un transformer que predice chunks de acciones de tamaño K (K = 20 en la política final) y se ejecuta con ensamblado temporal (temporal ensemble). Se entrenó sobre 308 episodios durante 20.000 pasos. La segunda es SmolVLA, una política de visión-lenguaje-acción que recibe la instrucción en lenguaje natural junto con la observación visual; la variante final (C3, batch 32, 12.000 pasos) se entrenó sobre 320 episodios y se ejecuta con `n_action_steps = 10`.

Los datos de entrenamiento son 349 episodios teleoperados por humanos (91.329 fotogramas a 20 Hz), grabados en tres rondas: episodios 0–208 (primera entrega), 209–307 (v2, dirigida) y 308–348 (v3, dirigida). La partición de validación de 29 episodios es idéntica en las tres versiones. Se documentan estudios de ablación sobre tamaño de chunk (K = 1, 10, 20, 40), semilla, peso KL, resolución de imagen, demostraciones sin pausas y variantes de entrada LiDAR (solo cámara, cámara + imagen cenital del LiDAR, y una tercera variante C). No se menciona el uso de RLHF ni DPO.

## Capacidades
- Navegación robótica guiada por instrucción en lenguaje natural: el robot se desplaza hasta la bandera del color nombrado.
- Control de un robot diferencial Magni a partir de cámara RGB frontal (160×120, fovy 90°), LiDAR de 360 haces (alcance máximo 4 m) y velocidades de rueda.
- Aprendizaje por imitación con predicción de chunks de acciones (ACT) y ensamblado temporal.
- Política de visión-lenguaje-acción (SmolVLA) que condiciona la acción en la instrucción textual.
- Evaluación en bucle cerrado con métricas de éxito, colisión, timeout y SPL.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking mode), visión general o audio: no disponible; la visión se limita a la cámara del robot.

## Casos de uso
- Navegación autónoma a objetivos por color en interiores: el robot recibe una instrucción como "ve a la bandera roja" y la política SmolVLA o ACT genera las acciones de las ruedas a partir de la cámara y el LiDAR. Es adecuado porque las políticas están entrenadas específicamente para esa tarea con 349 episodios y evaluación en bucle cerrado.
- Investigación en aprendizaje por imitación con LeRobot: el repositorio sirve como referencia reproducible para comparar ACT frente a SmolVLA con los mismos datos y métricas. Es adecuado porque incluye datasets, configuraciones, curvas de entrenamiento y resultados por episodio.
- Estudio de ablación de entradas sensoriales: las variantes A (solo cámara), B (cámara + LiDAR cenital) y C permiten analizar el impacto del LiDAR en el éxito (43,7 % frente a 49,4 % en la comparativa documentada). Es adecuado para diseñar experimentos de fusión de sensores.
- Desarrollo de políticas de chunking de acciones: los checkpoints con K = 1, 10, 20 y 40 permiten estudiar el efecto del tamaño de chunk en el éxito y la suavidad del movimiento. Es adecuado porque el repositorio documenta que K = 1 sin chunking obtiene un 0 % de éxito.
- Docencia y formación en robótica: el material incluye datasets en formato LeRobotDataset v3, scripts de evaluación (`scripts/eval_policy.py`) y registros de experimentos. Es adecuado para prácticas de aprendizaje por imitación con hardware de bajo coste.
- Evaluación de robustez en entornos con colisiones: las métricas de colisión (8,3 % en la política ACT final frente a 41,7 % en la primera entrega) permiten analizar el comportamiento en bucle cerrado. Es adecuado para estudiar la seguridad de políticas de navegación.

## Benchmarks y rendimiento
Resultados en bucle cerrado sobre layouts de validación reservados.

Tarea 3 – ACT (48 episodios, layouts de un solo objetivo):

| Modelo / ejecución | Éxito [IC 95 %] | Colisión | Timeout | SPL |
|---|---|---|---|---|
| K = 20 v2 (308 ep.), ensamblado temporal (final) | 77,1 % [63,5, 86,7] | 8,3 % | 14,6 % | 0,71 |
| K = 20 v2, bucle abierto | 79,2 % [65,7, 88,3] | 8,3 % | 12,5 % | 0,71 |
| K = 20 v2, horizonte deslizante 10 | 68,8 % [54,7, 80,1] | 12,5 % | 18,8 % | 0,63 |
| K = 20 v3 (349 ep.), ensamblado temporal / bucle abierto / horizonte 10 | 72,9 % / 77,1 % / 75,0 % | 18,8 / 22,9 / 16,7 % | 8,3 / 0 / 8,3 % | 0,64 / 0,66 / 0,64 |
| K = 20 (209 ep., primera entrega), ensamblado temporal | 56,2 % [42,3, 69,3] | 41,7 % | 2,1 % | 0,48 |
| K = 20 (209 ep.), horizonte deslizante 10 | 54,2 % | 41,7 % | 4,2 % | 0,44 |
| K = 20 (209 ep.), bucle abierto | 60,4 % | 35,4 % | 4,2 % | 0,54 |
| K = 1 (sin chunking, 209 ep.) | 0 % | 0 % | 100 % | 0 |

Tarea 4 – SmolVLA (87 episodios, layouts de uno y varios objetivos):

| Variante (entrada LiDAR) | n_action_steps | Éxito [IC 95 %] | Un objetivo | Varios objetivos | Colisión |
|---|---|---|---|---|---|
| A – solo cámara | 10 | 43,7 % [33,7, 54,1] | 60,4 % | 23,1 % | 50,6 % |
| B – cámara + imagen cenital LiDAR | 10 | 49,4 % [39,2, 59,7] | 62,5 % | 33,3 % | 46,0 % |

La política final de la tarea 4 (C3, batch 32, 12.000 pasos, `n_action_steps = 10`) obtiene un 74,7 % de éxito. Los checkpoints intermedios de esa ejecución obtienen 64,4 % (6.000 pasos) y 73,6 % (9.000 pasos). La variante C3 con batch 8 obtiene 43,7 % y la ejecución C3 con 6.000 pasos (política final anterior) obtiene 62,1 %. No se dispone del resto de desgloses de la variante C en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 14,0 GB, pero incluye datasets, checkpoints y registros de múltiples ejecuciones, no solo pesos de una política.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot con PyTorch (checkpoints `.pt`); el repo usa la librería `lerobot` y el script `scripts/eval_policy.py`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. Se reportan tiempos de llegada al objetivo en la política ACT final (12,9 s con ensamblado temporal frente a 15,6 s en bucle abierto), pero no latencia por paso ni throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irzah/agentic-robotics-ex2 (ACT, K = 20 v2) | no disponible | no disponible | 77,1 % éxito en 48 episodios | MIT | Hugging Face, LeRobot |
| Irzah/agentic-robotics-ex2 (SmolVLA, C3 12k) | no disponible | no disponible | 74,7 % éxito en 87 episodios | MIT | Hugging Face, LeRobot |
| SmolVLA (política base) | no disponible | no disponible | no disponible | no disponible | no disponible |
| ACT (implementación de referencia LeRobot) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de la misma categoría (por ejemplo, políticas ACT o SmolVLA de otros autores) en parámetros, contexto o rendimiento.

## Limitaciones y advertencias
- El modelo está entrenado para una tarea concreta (navegar a una bandera de color con el robot Magni) y no es un modelo de propósito general.
- El éxito en layouts de varios objetivos es notablemente inferior: en SmolVLA, 23,1 % (variante A) y 33,3 % (variante B) frente a 60,4 % y 62,5 % en layouts de un solo objetivo.
- Las tasas de colisión son elevadas en varias configuraciones (hasta 50,6 % en la variante A de SmolVLA y 41,7 % en la primera entrega de ACT).
- El éxito depende fuertemente del modo de ejecución: K = 1 sin chunking obtiene un 0 % de éxito con 100 % de timeout.
- Los intervalos de confianza son amplios debido al tamaño reducido de la validación (48 y 87 episodios).
- Los idiomas soportados no están especificados; las instrucciones en lenguaje natural se han probado probablemente en un único idioma, no indicado.
- La licencia MIT permite uso comercial, pero el modelo depende de hardware y sensores específicos del robot Magni y de la librería LeRobot.
- No se documentan sesgos, riesgo de alucinación en el sentido de modelos de lenguaje, ni comportamiento fuera de la distribución de entrenamiento.
- El repositorio incluye múltiples checkpoints de experimentos que no son políticas finales; usar el checkpoint incorrecto degrada el rendimiento (por ejemplo, 56,2 % frente a 77,1 % en ACT).

## Enlaces
- Hugging Face: https://huggingface.co/Irzah/agentic-robotics-ex2
- Checkpoint ACT final: https://huggingface.co/Irzah/agentic-robotics-ex2/tree/main/task3_act/k20_v2
- Checkpoint SmolVLA final: https://huggingface.co/Irzah/agentic-robotics-ex2/tree/main/task4_smolvla/C3_batch32_12k/checkpoint_012000
- Estudio ACT: https://huggingface.co/Irzah/agentic-robotics-ex2/blob/main/task3_act/ACT_STUDY.md
- Repositorio de código del grupo (TIK, carpeta `ex2_imitation_learning`): no disponible como URL en la información proporcionada.
