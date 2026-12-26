# Idontknowmaxime/act_so101_brick_70demos

## Resumen

ACT-70 es una política de imitación basada en ACT (Action Chunking with Transformers) para un brazo robótico SO-101. El modelo convierte dos vistas de cámara web y las posiciones articulares del brazo en una secuencia de 100 acciones futuras a 30 Hz para recoger un ladrillo de juguete y depositarlo en un cuenco. Lo desarrolla el usuario Idontknowmaxime y se publica con licencia Apache 2.0 en el Hub de Hugging Face.

La versión ACT-70 se entrena desde cero con 70 demostraciones teleoperadas (37.827 fotogramas a 30 fps): 50 con el ladrillo en la misma orientación y 20 adicionales en las que el ladrillo aparece girado. Su antecesora, ACT-50, alcanzó 15/20 ensayos correctos; ACT-70 reporta 19/20 (95%) en la misma batería de posiciones fijas de prueba, con una tasa de éxito en la primera prensión de 17/20 y capacidad parcial de recuperación tras un agarre fallido.

Con 51,7 millones de parámetros y un repositorio de 0,2 GB, el modelo es un ejemplo compacto de aprendizaje por imitación reproduccible con bajo coste de entrenamiento (una GPU H100 durante 92 minutos). Su interés principal es metodológico: muestra cómo añadir demostraciones de recuperación mejora la robustez frente a fallos de prensión, aunque el artefacto está fuertemente sobreajustado a un montaje concreto y no es portable sin reelaboración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con backbone visual ResNet-18 |
| Parametros totales | 51.668.614 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2 imágenes de 480 × 640 píxeles y estado de 6 articulaciones; horizonte de acción de 100 pasos a 30 Hz (3,3 s) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No aplica (modelo de robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

ACT es una arquitectura de chunking de acciones: un codificador visual ResNet-18 preentrenado en ImageNet procesa las dos cámaras (`observation.images.top` y `observation.images.side`), y un transformador predice de forma condicionada una secuencia de 100 objetivos articulares para las 6 articulaciones del SO-101 (pan, lift, flex y roll de muñeca en grados, y pinza de 0 a 100). El brazo de decodificación usa atención temporal sobre el estado conjunto y las representaciones visuales.

El entrenamiento emplea 70 demostraciones teleoperadas (37.827 fotogramas a 30 fps) durante 30.000 pasos con tamaño de lote 64, tasa de aprendizaje 3e-5 y aumento de datos solo de color. Se ejecutó en una GPU H100 alquilada en 92 minutos (aproximadamente 9 dólares). La configuración completa está en `train_config.json`; los datos de entrenamiento no son públicos. El autor indica que el software se escribió con asistentes de IA.

## Capacidades

- Generación de planes de acción robóticos: predice 100 objetivos articulares futuros (3,3 s a 30 Hz) a partir de dos imágenes y el estado de las articulaciones.
- Tareas de manipulación: recoger un ladrillo de juguete y dejarlo en un cuenco sobre un brazo SO-101.
- Percepción visual multimodal: procesa dos cámaras RGB simultáneas a 480 × 640.
- Control a partir de estado propioceptivo: consumo de 6 posiciones articulares (5 grados de libertad y apertura de pinza).
- Recuperación parcial tras fallo de prensión: 2 de 3 ensayos recuperados en la batería de prueba, según los datos del autor.
- No tiene soporte de tool calling, agentes, razonamiento textual ni capacidades multilingües.

## Casos de uso

- Reproducción de investigación en aprendizaje por imitación: referencia mínima y de bajo coste (92 minutos de H100) para estudiar cómo afecta la composición de demostraciones (incluidas de recuperación) a la robustez de una política ACT.
- Banco de pruebas para pipelines LeRobot: integración directa con `lerobot.policies.act.modeling_act.ACTPolicy` y `make_pre_post_processors` en LeRobot 0.7.1 para validar procesos de carga y preprocesado.
- Base para adaptación a otro montaje: punto de partida para imitar una tarea pick-and-place equivalente con nuevas demostraciones, cambiando cámara, iluminación o posición de objeto.
- Evaluación de protocolos de medida en robótica: usa posiciones de prueba fijadas a priori, criterio de éxito de 60 s e intervalos de Wilson, útil como plantilla de evaluación reproducible.
- Docencia en robótica de manipulación: ejemplo pedagógico de chunking de acciones, tamaños de lote, horizontes de predicción y límites del sobreajuste a un único setup.
- Pruebas de bucle de control con re-planificación parcial: el autor re-planificaba cada 50 acciones y mezclaba cada nuevo plan con el anterior, una estrategia que se puede reproducir para estudiar suavidad y estabilidad del control.
- Evaluación de riesgos de despliegue: caso de estudio de las salvaguardas que el modelo no incluye (límites de rango articular, velocidad, corte por temperatura) y que deben añadirse por parte del integrador.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (batería de 20 posiciones fijadas a priori, fuera de las demostraciones; éxito si el ladrillo entra en el cuenco en 60 s):

| Metrica | ACT-50 | ACT-70 |
|---|---:|---:|
| Éxito | 15/20 (75 %) | 19/20 (95 %) |
| Intervalo de confianza al 95 % (Wilson) | 53-89 % | 76-99 % |
| Éxito en la primera prensión | 15/20 | 17/20 |
| Recuperación tras fallo de prensión | 0/5 | 2/3 |
| Tiempo mediano de un éxito | 32,2 s | 28,3 s |

El autor advierte que, con 20 ensayos por política, la diferencia puede ser casualidad (prueba exacta de McNemar, p = 0,22). No se publican resultados de MMLU, HumanEval ni GSM8K (no aplican a este tipo de modelo), ni comparaciones frente a políticas ACT de terceros.

## Requisitos de hardware

- Inferencia en GPU: el modelo tiene 51,7 millones de parámetros y el repositorio ocupa 0,2 GB, por lo que cabe con holgura en cualquier GPU de consumo (por ejemplo, RTX 3060 o superior); el autor lo ejecutó en CUDA y también experimentó con MPS y CPU.
- Entrenamiento: el autor usó una GPU H100 alquilada durante 92 minutos; un entrenamiento equivalente a lote 64 y 30.000 pasos es asequible en GPU de centro de datos y probablemente en tarjetas de consumo de gama alta, aunque no se proporcionan tiempos medidos.
- Opciones de despliegue: carga mediante la librería LeRobot (`ACTPolicy.from_pretrained`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no están orientados a políticas robóticas.
- Latencia y throughput: no disponibles de forma numérica; la card detalla que el brazo se ejecutó a la mitad de la velocidad de las demostraciones y que se re-planificaba cada 50 acciones.
- Cámara y cómputo asociado: se requieren dos cámaras RGB de 480 × 640 y un bucle de control que lea las 6 articulaciones del SO-101.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Resultado | Licencia | Observaciones |
|---|---|---|---|---|---|
| ACT-70 (Idontknowmaxime) | 51,7 M | 2 cámaras + estado de 6 articulaciones; 100 acciones a 30 Hz (3,3 s) | 19/20 (95 %) en 20 posiciones fijas de un único setup | Apache 2.0 | Tarea única, un montaje, autor único, software asistido por IA |
| ACT-50 (Idontknowmaxime) | No indicado | Mismo formato | 15/20 (75 %); 0/5 de recuperación tras fallo | Apache 2.0 | 50 demostraciones con el ladrillo siempre en la misma orientación |
| ACT original (Zhao et al., 2023, arXiv:2304.13705) | No disponible | Horizonte de chunk de 100 pasos (paper) | No comparable: tareas y montajes distintos | No disponible en esta ficha | Paper de referencia de la arquitectura |
| Otras políticas LeRobot ACT del Hub | No disponible | No disponible | No disponible | Variable | No se dispone de resultados comparables en la información proporcionada |

## Limitaciones y advertencias

- El modelo está entrenado para un ladrillo concreto, una posición de cuenco, una iluminación y unas posiciones y calibración de cámara fijas; el autor indica que probablemente no funcione en otro setup tal cual.
- Las posiciones de prueba caen dentro del área cubierta por las demostraciones (aproximadamente 10 × 9 cm) y el ladrillo parte siempre en la orientación habitual.
- Un solo entrenamiento y una sola serie de ensayos por política; el operador que puntuaba era también el autor y conocía qué política se estaba ejecutando, por lo que no hay evaluación ciega.
- ACT-70 añade simultáneamente ladrillos girados y 20 demostraciones más, de modo que el experimento no separa efectos.
- Diferencia no concluyente frente a ACT-50 (McNemar exacto, p = 0,22).
- El repositorio no incluye salvaguardas de control: el autor recomienda añadir límites de rango articular, velocidad, corte por temperatura y lag, y permanecer cerca del interruptor de alimentación.
- Antes de cualquier uso en producción: validar en el montaje propio, revisar el contenido de la licencia Apache 2.0 en cuanto a atribución y no distribuir pesos derivados sin mantener la misma licencia.
- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset o reproducir el entrenamiento exacto.
- Riesgo de sobreajuste a la trayectoria de teleoperación: no hay información sobre capacidad de generalización a objetos, pesos o cámaras diferentes.

## Enlaces

- [Hugging Face: Idontknowmaxime/act_so101_brick_70demos](https://huggingface.co/Idontknowmaxime/act_so101_brick_70demos)
- [Paper de ACT (arXiv:2304.13705)](https://huggingface.co/papers/2304.13705)
- [Modelo ACT-50 (antecesor)](https://huggingface.co/Idontknowmaxime/act_so101_brick_50demos)
- [Informe en PDF (6 páginas)](https://huggingface.co/Idontknowmaxime/act_so101_brick_70demos/blob/main/report.pdf)
- [Vídeo de muestra (1 min 48)](https://youtu.be/rLs7RbH7Et0)
