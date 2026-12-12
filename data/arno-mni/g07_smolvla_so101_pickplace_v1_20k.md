# arno-mni/g07_smolvla_so101_pickplace_v1_20k

## Resumen

SmolVLA SO-101 pick and place v1 (20k) es una política de control robótico basada en SmolVLA, un modelo de visión-lenguaje-acción (VLA) de tipo transformer que combina un codificador visual con un experto en acciones entrenado mediante flow matching. Lo publica el usuario arno-mni en Hugging Face y deriva de una cadena de ajustes finos: parte de `lerobot/smolvla_base`, pasa por un primer ajuste de 2.500 pasos de tigrouboom y continúa 20.000 pasos adicionales sobre el dataset `so101_pickplace_v1`. El modelo resuelve una tarea concreta de manipulación: coger un cubo y dejarlo dentro de una caja con un brazo robótico SO-101.

El interés es práctico: demuestra el ciclo completo de especialización de un VLA pequeño (450 millones de parámetros, 0,9 GB de pesos en safetensors) sobre hardware de consumo, en concreto una RTX 3070 Laptop de 8 GB. Es un ejemplo reproducible de fine-tuning de políticas robóticas con LeRobot 0.7.0 sobre un dataset pequeño (20 episodios, 10.732 fotogramas a 30 fps), útil para quien quiera replicar el flujo o desplegar una política específica de pick-and-place.

No hay evaluación en robot real publicada ni resultados de benchmarks, y el modelo no está pensado como modelo de lenguaje general: su salida son acciones motoras condicionadas por observaciones visuales y el estado del brazo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (visión-lenguaje-acción, transformer con experto en acciones y flow matching) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot 0.7.0) |

## Arquitectura y entrenamiento

SmolVLA es una política VLA que procesa observaciones multimodales (dos cámaras, `front` mapeada a `camera1` y `wrist` mapeada a `camera2`, más el estado del brazo) y genera acciones mediante un experto en acciones entrenado con flow matching. En este ajuste fino solo se entrenan el experto en acciones y la proyección de estado; el codificador visual permanece congelado, lo que reduce coste y riesgo de sobreajuste sobre un dataset tan pequeño.

El entrenamiento consistió en 20.000 pasos adicionales sobre el checkpoint de tigrouboom (que a su vez había entrenado 2.500 pasos desde `lerobot/smolvla_base`). Se usó AdamW con LR máximo 1e-4, decaimiento coseno a lo largo de los 20.000 pasos y 1.000 pasos de warmup, batch de 8 (unas 14,9 épocas sobre 20 episodios y 10.732 fotogramas a 30 fps), en una RTX 3070 Laptop de 8 GB. La pérdida de flow matching (MSE registrada) bajó de 0,100 en el paso 100 a 0,058 en el 8k, 0,040 en el 12k y 0,031 en el 20k. Existe un checkpoint intermedio de 10.000 pasos publicado por el mismo autor.

## Capacidades

- Control robótico de manipulación: ejecuta la tarea "Pick the cube and place it in the box" con un brazo SO-101.
- Política condicionada por visión: consume dos flujos de cámara (frontal y de muñeca) a 640x480 y 30 fps.
- Integración con estado propioceptivo del robot mediante proyección de estado.
- Generación de acciones por flow matching, adecuada para control continuo de articulaciones.
- Despliegue nativo en LeRobot 0.7.0 con el comando `lerobot-rollout` en estrategia episódica.
- No soporta tool calling, agentes multi-paso, razonamiento lingüístico ni otras capacidades de modelos de lenguaje: es una política especializada de una sola tarea.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la secuencia de coger un cubo y depositarlo en una caja sobre un SO-101, lo que permite montar una celda de manipulación básica sin programar cinemática a mano.
- Replicación de experimentos de fine-tuning VLA: sirve como referencia para reproducir el pipeline de LeRobot 0.7.0 con un dataset de 20 episodios y una GPU de 8 GB, útil en docencia e investigación.
- Punto de partida para nuevas tareas: al estar ajustado sobre `smolvla_base`, se puede continuar el entrenamiento con un dataset propio de otra tarea de manipulación manteniendo el codificador visual congelado.
- Pruebas de robustez visual: al depender de dos cámaras, permite evaluar cómo afectan cambios de iluminación, oclusión o posición de cámara al éxito de la política en un entorno controlado.
- Benchmark interno de políticas robóticas: comparar este checkpoint de 20k con el de 10k y con el modelo base para estudiar la relación entre pasos de entrenamiento y pérdida de flow matching.
- Demostración de despliegue en hardware de consumo: el modelo cabe en 0,9 GB y se entrenó en una RTX 3070 Laptop, por lo que es viable en estaciones de trabajo modestas para prototipos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay evaluación en robot real ("No real-robot evaluation yet"). El único dato cuantitativo de rendimiento es la pérdida de entrenamiento (flow-matching MSE): 0,100 en el paso 100, 0,058 en el 8k, 0,040 en el 12k y 0,031 en el 20k.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0,9 GB en safetensors; con overhead de runtime y dos cámaras a 640x480 se puede ejecutar holgadamente en GPUs de 8 GB.
- GPU recomendadas: RTX 3070 Laptop (la usada en entrenamiento), RTX 4060/4070, RTX 3090, A100 o H100 para mayor margen; cualquier GPU con al menos 8 GB es suficiente para inferencia.
- Cabe en GPU de consumo: sí, el propio autor entrenó en una RTX 3070 Laptop de 8 GB.
- Opciones de despliegue: LeRobot 0.7.0 con `lerobot-rollout` (estrategia episódica, `--device=cuda`); no se documentan otros runtimes como vLLM, llama.cpp u Ollama, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles; dependen del robot, las cámaras y el hardware de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| arno-mni/g07_smolvla_so101_pickplace_v1_20k | 450 M | no disponible | Pick-and-place SO-101 | Apache 2.0 | Hugging Face (0 descargas) |
| tigrouboom/g07_smolvla_so101_pickplace_v1 | no disponible | no disponible | Pick-and-place SO-101 (2.500 pasos) | no disponible | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | Política VLA base, multi-tarea | no disponible | Hugging Face |
| arno-mni/g07_smolvla_so101_pickplace_v1_10k | no disponible | no disponible | Pick-and-place SO-101 (checkpoint 10k) | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparado entre estos modelos; la comparación se limita a linaje, tarea y licencia.

## Limitaciones y advertencias

- Sin evaluación en robot real: no hay evidencia publicada de tasa de éxito en la tarea; el único indicador es la pérdida de entrenamiento.
- Dataset muy pequeño: 20 episodios y 10.732 fotogramas, lo que limita la generalización a variaciones de posición, iluminación u objetos.
- Especialización extrema: solo está entrenado para "Pick the cube and place it in the box" en un SO-101; no es un modelo de propósito general.
- Dependencia de la configuración de cámaras: el mapeo `front` → `camera1` y `wrist` → `camera2` debe respetarse; cambios de montaje o resolución pueden degradar el comportamiento.
- Riesgo de sobreajuste y de alucinación motora: con 14,9 épocas sobre 20 episodios, la política puede memorizar trayectorias y fallar ante perturbaciones.
- Sin datos de sesgos ni de idiomas: al no ser un modelo de lenguaje, no aplican sesgos lingüísticos, pero tampoco hay análisis de sesgos visuales.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base y del dataset en la cadena de derivación.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_20k
- Modelo base inmediato: https://huggingface.co/tigrouboom/g07_smolvla_so101_pickplace_v1
- Modelo raíz: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/tigrouboom/so101_pickplace_v1
- Checkpoint intermedio de 10k: https://huggingface.co/arno-mni/g07_smolvla_so101_pickplace_v1_10k
