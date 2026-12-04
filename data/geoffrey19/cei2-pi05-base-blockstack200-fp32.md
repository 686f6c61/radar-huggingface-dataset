# Geoffrey19/cei2-pi05-base-blockstack200-fp32

## Resumen

cei2-pi05-base-blockstack200-fp32 es una política robótica de imitación (visión-lenguaje-acción) derivada de pi05, el modelo de la familia openpi de Physical Intelligence. El autor, Geoffrey19, la ha afinado completamente durante 20.000 pasos sobre 200 episodios de demostraciones reales de teleoperación para una tarea concreta: apilar bloques con un brazo UR7e de seis ejes y una mano Inspire de seis actuadores. El modelo resuelve el mapeo directo de observaciones (una cámara RGB exterior de 640×480 más el estado articular de 12 dimensiones) a comandos de acción de 12 dimensiones, sin necesidad de planificación simbólica.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de post-entrenamiento de pi05 sobre hardware asequible (un UR7e no es un robot de laboratorio de gran presupuesto) y con un conjunto de datos pequeño (46.531 fotogramas a 15 Hz). Por otro, expone con transparencia las decisiones de entrenamiento: normalización por cuantiles, chunks de 16 acciones absolutas, estado discretizado en el prompt y precisión mixta fp32/bf16. El resultado es un checkpoint de 3.616.757.520 parámetros (812 tensores) en float32, con un tamaño de repositorio de 14,5 GB.

Se trata de un modelo de nicho, sin descargas ni valoraciones en el momento de redactar esta ficha, y sin evaluación de éxito de tarea: los 200 episodios se usaron íntegramente para entrenamiento y el dataset marca cada episodio como `not_assessed`. Por tanto, debe interpretarse como un artefacto de investigación reproducible, no como un sistema validado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política visión-lenguaje-acción pi05 (openpi), basada en transformer con flow matching; configuración `cei2_pi05_blockstack200_absq` |
| Parámetros totales | 3.616.757.520 (812 tensores) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | pesos publicados en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la instrucción de tarea se introduce como texto en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`), más `metadata.pt` de openpi |
| Entradas | 1 cámara RGB exterior 640×480; estado de 12 dimensiones (6 articulaciones UR en radianes + 6 actuadores Inspire normalizados 0–1) |
| Salidas | chunks de 16 acciones absolutas de 12 dimensiones |
| Frecuencia de datos | 15 Hz |
| Pasos de entrenamiento | 20.000, batch 32, 4 GPU (8 por GPU) |
| Precisión de entrenamiento | fp32 en pesos maestros y optimizador, autocast bf16, sin EMA |
| Librería | openpi (commit `215abfb` con parche `transformers_replace`) |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se afina de forma completa (no se indica congelación de capas) sobre la tarea de apilado. pi05 es una política de imitación que combina un backbone de visión-lenguaje con un cabezal de acciones entrenado mediante flow matching; el estado se cuantiliza y se discretiza dentro del prompt (`discrete_state_input=True`), de modo que la política recibe la instrucción textual de la tarea junto con el estado numérico tokenizado. Las acciones se emiten como chunks de 16 pasos de objetivos articulares absolutos, una decisión que evita la acumulación de error típica de las acciones relativas en tareas de contacto.

Los datos proceden del conjunto `cei/block_stack_zwx_pi05_top200`: 200 episodios, 46.531 fotogramas a 15 Hz, con episodios de entre 145 y 371 fotogramas (15,5 s de media). La instrucción es «Stack the blocks from the left and right sides of the table onto the middle block one by one». La normalización se calculó con `compute_norm_stats` de openpi sobre esos mismos 200 episodios, mapeando q01/q99 a −1/+1, y se guarda en `assets/blockstack200/norm_stats.json`. El entrenamiento usó una tasa de aprendizaje de 2e-5 tras 500 pasos de calentamiento con decaimiento coseno hasta 1e-6. La pérdida media de flow matching bajó de 0,0683 en los pasos 0–100 a 0,0032 en los pasos 19.000–20.000; son ajustes al conjunto de entrenamiento, no medidas de calidad de la política.

Un detalle crítico es el orden articular: las dimensiones 0–5 son las articulaciones `ur_joint_0.pos` a `ur_joint_5.pos` en radianes y las 6–11 son los actuadores Inspire (`pinky`, `ring`, `middle`, `index`, `thumb_flexion`, `thumb_rotation`) en 0–1. La mano tiene 6 actuadores, no las 12 articulaciones del modelo de robot `ur7e_inspirehand` de CEI, por lo que no existe una permutación directa entre ambos y una política entrenada solo con renders de CEI no puede controlarse con estos valores sin un mapeo explícito.

## Capacidades

- Generación de comandos de acción de 12 dimensiones (6 articulaciones UR7e + 6 actuadores Inspire) a partir de una imagen RGB y el estado actual.
- Ejecución de la tarea concreta de apilado de bloques descrita en la instrucción textual.
- Condicionamiento por instrucción en lenguaje natural: la política recibe el texto de la tarea como parte del prompt.
- Producción de chunks de 16 acciones absolutas, lo que permite control a 15 Hz sin replanificación en cada paso.
- Manejo de una única vista de cámara exterior; no se documenta soporte multi-cámara.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni capacidades de visión general más allá de la observación de la escena.
- No se documentan capacidades multilingües ni modo de razonamiento explícito.

## Casos de uso

- Investigación en imitación robótica: reproducir el pipeline completo de openpi sobre un brazo UR7e y una mano Inspire, usando el checkpoint como referencia de post-entrenamiento desde `pi05_base`.
- Apilado de bloques en laboratorio: desplegar la política con la cámara y el estado articular documentados para validar el comportamiento del modelo en la tarea exacta para la que se entrenó.
- Comparación de arquitecturas: al existir checkpoints GR00T N1.7 entrenados sobre los mismos 200 episodios, sirve para contrastar pi05 frente a GR00T en igualdad de datos y hardware.
- Estudio de normalización y representación de acciones: el repositorio incluye `norm_stats.json` y `joint_order.json`, lo que permite analizar el efecto de la normalización por cuantiles y de las acciones absolutas frente a relativas.
- Base para fine-tuning en tareas de manipulación similares: al ser apache-2.0 y estar en safetensors, puede reutilizarse como inicialización para otras tareas de ensamblaje con el mismo robot.
- Docencia y divulgación: ejemplo reproducible de entrenamiento de una política VLA con un dataset pequeño (46.531 fotogramas) y recursos moderados (4 GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no hay split de evaluación, que los 200 episodios se usaron para entrenamiento y que el resultado de la tarea no se evaluó (`task_outcome: not_assessed` en todos los episodios). La única métrica reportada es la pérdida de entrenamiento:

| Pasos | Pérdida de entrenamiento (flow matching) |
|---|---|
| 0–100 | 0,0683 |
| 4.900–5.000 | 0,0092 |
| 9.900–10.000 | 0,0062 |
| 14.900–15.000 | 0,0049 |
| 19.000–20.000 | 0,0032 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 14,5 GB; con activaciones y buffers de inferencia conviene prever al menos 16–24 GB de VRAM.
- GPU recomendadas: A100 o H100 para entrenamiento (el autor usó 4 GPU con 8 muestras por GPU); para inferencia, una RTX 4090 (24 GB) es suficiente para cargar los pesos fp32, aunque no se documenta latencia medida.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090); en tarjetas de 16 GB requeriría conversión a bf16 o cuantización, no documentada por el autor.
- Opciones de despliegue: openpi en el commit `215abfb` con el parche `transformers_replace` y la configuración `cei2_pi05_blockstack200_absq` registrada en `src/openpi/training/config.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para este tipo de política.
- Latencia y throughput: no disponibles. El control opera a 15 Hz con chunks de 16 acciones, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos de entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cei2-pi05-base-blockstack200-fp32 | 3,62 B | no disponible | 200 episodios, 46.531 fotogramas | apache-2.0 | Hugging Face, 0 descargas |
| Geoffrey19/cei2-groot-n17-base-blockstack200-40k | no disponible | no disponible | mismos 200 episodios, 40.000 pasos desde el checkpoint base de GR00T N1.7 | no disponible | Hugging Face |
| Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k | no disponible | no disponible | mismos 200 episodios, 40.000 pasos desde el mid-training CEI UR7e + Inspire | no disponible | Hugging Face |
| pi05_base (openpi) | no disponible en esta información | no disponible | preentrenamiento general de openpi | no disponible en esta información | GitHub de Physical Intelligence |

## Limitaciones y advertencias

- No existe evaluación de éxito de tarea: todos los episodios están marcados como `not_assessed` y no hay split de validación, por lo que se desconoce la tasa de éxito real de la política.
- La pérdida de entrenamiento de 0,0032 es un ajuste a los datos, no una garantía de generalización; el riesgo de sobreajuste a las 200 demostraciones es alto.
- El modelo está entrenado para una única tarea y un único montaje físico (UR7e + Inspire, cámara exterior 640×480); cualquier cambio de cámara, iluminación o disposición de la mesa puede degradar el comportamiento.
- El orden y la semántica de las 12 dimensiones son estrictos: mezclar el orden o usar los 12 actuadores de la mano del modelo CEI `ur7e_inspirehand` sin mapeo produce comandos incorrectos.
- La normalización debe aplicarse exclusivamente con `assets/blockstack200/norm_stats.json` a través de la configuración indicada; usar otras estadísticas invalida el comportamiento.
- La instrucción de tarea se fijó manualmente por los autores tras revisar tiempos de sesión y fotogramas, ya que el dataset original almacenaba la instrucción de otra tarea (pan) en la misma carpeta.
- Los pesos están en float32 y el optimizador (26 GB) no se incluye, lo que limita la reanudación exacta del entrenamiento.
- No se documentan sesgos, comportamiento multilingüe ni riesgos de alucinación textual, ya que el modelo no es un generador de texto de propósito general.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantías y el modelo no ha sido validado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Geoffrey19/cei2-pi05-base-blockstack200-fp32
- Modelo GR00T N1.7 desde checkpoint base: https://huggingface.co/Geoffrey19/cei2-groot-n17-base-blockstack200-40k
- Modelo GR00T N1.7 desde mid-training CEI: https://huggingface.co/Geoffrey19/cei2-groot-n17-ur7e-inspirehand-112h-blockstack200-40k
- Repositorio openpi de Physical Intelligence: https://github.com/Physical-Intelligence/openpi
