# Idontknowmaxime/act_so101_brick_70demos

## Resumen

ACT-70 es una política de imitación basada en la arquitectura ACT (Action Chunking with Transformers, arXiv:2304.13705) entrenada para controlar un brazo robótico SO-101 en una tarea concreta: coger un ladrillo de juguete y dejarlo en un cuenco. El modelo, publicado por el usuario Idontknowmaxime en Hugging Face, toma como entrada dos cámaras web (vista superior y vista lateral) y las posiciones de las seis articulaciones del brazo, y genera como salida 100 objetivos futuros de esas mismas articulaciones a 30 Hz (un horizonte de 3,3 segundos).

El modelo cuenta con 51,7 millones de parámetros en formato safetensors, un tamaño de repositorio de 0,2 GB y licencia Apache 2.0. Se entrenó desde cero con 70 demostraciones teleoperadas (37.827 fotogramas a 30 fps) en una única H100 durante 92 minutos, y el autor reporta una tasa de éxito de 19 de 20 ensayos en el robot real, frente a los 15 de 20 de su predecesor ACT-50.

Su relevancia es doble: por un lado, demuestra que con un presupuesto mínimo (aproximadamente 9 dólares de cómputo) y un dataset pequeño se puede obtener una política robusta para una tarea de manipulación; por otro, documenta de forma transparente cómo añadir 20 demostraciones con el ladrillo girado mejora la recuperación tras un agarre fallido (de 0/5 a 2/3). Es un ejemplo útil de iteración empírica en aprendizaje por imitación con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con backbone visual ResNet-18 preentrenado en ImageNet |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; el modelo opera sobre observaciones por paso, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador visual (ResNet-18 con pesos de ImageNet) con un transformer que predice secuencias de acciones futuras en lugar de una sola acción por paso. Esta predicción por bloques (action chunking) reduce el error de acumulación típico de las políticas paso a paso y permite un control más suave. En este caso, el modelo recibe dos imágenes RGB de 480 × 640 (cámara superior y cámara lateral) y un vector de estado de 6 dimensiones (cinco ángulos articulares en grados y apertura del gripper de 0 a 100), y devuelve 100 objetivos futuros para esas mismas 6 articulaciones a 30 Hz.

El entrenamiento se realizó desde cero con 70 demostraciones teleoperadas: 50 con el ladrillo siempre en la misma orientación y 20 adicionales con el ladrillo girado. En total, 37.827 fotogramas a 30 fps. Se usaron 30.000 pasos con batch size 64, tasa de aprendizaje 3e-5 y aumento de datos solo de color. El cómputo fue una única H100 alquilada durante 92 minutos (coste aproximado de 9 dólares). La configuración completa está en `train_config.json` del repositorio, aunque los datos de entrenamiento no son públicos.

## Capacidades

- Control robótico de manipulación: genera planes de acción de 100 pasos (3,3 s) para un brazo SO-101 de 6 grados de libertad.
- Percepción visual multimodal: procesa dos cámaras RGB simultáneas (vista superior y lateral) a 480 × 640.
- Aprendizaje por imitación: reproduce una tarea de pick-and-place (coger un ladrillo y dejarlo en un cuenco) aprendida de demostraciones teleoperadas.
- Recuperación de errores: en el conjunto de prueba, recuperó 2 de 3 agarres fallidos reorientando la muñeca y volviendo a intentarlo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de robótica.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un ladrillo y depositarlo en un cuenco con un 95% de éxito en 20 posiciones de prueba, lo que lo hace adecuado para validar prototipos de manipulación con un brazo SO-101 antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible para estudiar el efecto del número y la diversidad de demostraciones (comparando ACT-50 frente a ACT-70) en la robustez de políticas ACT.
- Benchmark de políticas robóticas: el repositorio incluye resultados detallados (éxito, intervalo de Wilson, tiempo mediano, recuperación tras fallo) que permiten usarlo como línea base en experimentos de imitación con LeRobot.
- Formación y docencia: el código de ejemplo (carga con `ACTPolicy.from_pretrained`, preprocesadores y `predict_action_chunk`) y la configuración de entrenamiento documentada facilitan su uso en cursos de robótica y aprendizaje profundo.
- Desarrollo de sistemas de control con action chunking: el modelo ilustra cómo integrar planes de 100 acciones con re-planificación cada 50 pasos y mezcla de planes, un patrón reutilizable en otros brazos y tareas.
- Prototipado de bajo coste: con 92 minutos de H100 y 70 demostraciones, el flujo de entrenamiento es replicable para nuevas tareas de pick-and-place con presupuestos reducidos.

## Benchmarks y rendimiento

| Metrica | ACT-50 | ACT-70 |
|---|---:|---:|
| Exito | 15/20 (75%) | 19/20 (95%) |
| Intervalo del 95% (Wilson) | 53-89% | 76-99% |
| Exito en el primer agarre | 15/20 | 17/20 |
| Recuperacion tras agarre fallido | 0/5 | 2/3 |
| Tiempo mediano de exito | 32,2 s | 28,3 s |

Los 20 ensayos se realizaron en posiciones fijadas de antemano y ausentes de las demostraciones, con reglas de puntuación predefinidas. Un ensayo de ACT-50, detenido por una lectura falsa de temperatura antes de cualquier contacto, se repitió. El autor señala que, con 20 ensayos por política, la diferencia entre ambas podría deberse al azar (prueba exacta de McNemar, p = 0,22). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,2 GB en pesos, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el autor entrenó con una H100, pero para inferencia basta una GPU consumer (RTX 3060 o superior) o incluso CPU/MPS, según el código de ejemplo (`device = "cuda"`, `"mps"` o `"cpu"`).
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: LeRobot 0.7.1 (probado por el autor) mediante `ACTPolicy.from_pretrained` y `make_pre_post_processors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. El autor indica que en sus ensayos el brazo se movía a la mitad de la velocidad de las demostraciones y que el plan se recalculaba cada 50 acciones, con mezcla entre planes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ACT-70 (este) | 51,7 M | no aplica | 19/20 (95%) en la tarea | Apache 2.0 | Hugging Face |
| ACT-50 | no disponible | no aplica | 15/20 (75%) en la tarea | Apache 2.0 | Hugging Face |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | no disponible |

La única comparación directa documentada es con ACT-50, del mismo autor y entrenado con las mismas configuraciones salvo el dataset (50 demostraciones frente a 70, con 20 de ellas con el ladrillo girado). No se han publicado comparativas con otras políticas robóticas en la información disponible.

## Limitaciones y advertencias

- Probablemente no funcione en otro montaje tal cual: aprendió un ladrillo, una posición de cuenco, una iluminación, unas posiciones de cámara y una calibración de un brazo concretos.
- Las posiciones de prueba están dentro del área cubierta por las demostraciones (aproximadamente 10 × 9 cm) y el ladrillo partía siempre en la orientación habitual.
- Solo se realizó una ejecución de entrenamiento y una serie de ensayos por política; además, el operador puntuó los ensayos conociendo qué política estaba en marcha, lo que introduce posible sesgo.
- ACT-70 combina ladrillos girados y 20 demostraciones adicionales; el experimento no separa el efecto de cada factor.
- La diferencia entre ACT-50 y ACT-70 no es estadísticamente significativa con 20 ensayos (p = 0,22).
- El repositorio no incluye las protecciones de seguridad usadas en los ensayos (límites de rango y velocidad articular, parada por retraso o sobrecalentamiento, re-planificación y mezcla de planes); el autor recomienda añadirlas y permanecer junto al interruptor de corriente.
- Los datos de entrenamiento no son públicos, lo que limita la reproducibilidad completa.
- Licencia Apache 2.0: permite uso comercial, pero el modelo está entrenado para una tarea y un hardware específicos, por lo que su uso en producción fuera de ese contexto no está respaldado por evidencia.

## Enlaces

- Hugging Face: https://huggingface.co/Idontknowmaxime/act_so101_brick_70demos
- Modelo predecesor ACT-50: https://huggingface.co/Idontknowmaxime/act_so101_brick_50demos
- Paper ACT: https://huggingface.co/papers/2304.13705
