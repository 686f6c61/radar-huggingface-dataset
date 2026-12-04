# lair-nyu/pi05_handoff_run3_ultra_real_delta_ee-step19999

## Resumen

El modelo `pi05_handoff_run3_ultra_real_delta_ee-step19999` es una política robótica (policy) entrenada sobre la arquitectura pi05 (Physical Intelligence 0.5) y publicada por el grupo LAIR de la Universidad de Nueva York (lair-nyu). No es un modelo de lenguaje generalista, sino un modelo de control visuomotor especializado en una tarea concreta: el traspaso (handover) de un cubo negro entre robots. Dado un par de imágenes (cámara de cabeza y cámara de muñeca), un prompt de tarea y la propiocepción del gripper relativa al torso, el modelo predice una secuencia de 50 comandos de control a 50 Hz.

Se trata del checkpoint final tras 20.000 actualizaciones del optimizador, entrenado sobre el dataset `lair-nyu/black_cube_handover` con datos reales de traspaso. El modelo está pensado para ejecutarse en un bucle de control robótico, no para inferencia de texto, y su relevancia radica en que ejemplifica el flujo Real2Sim2Real del laboratorio: entrenamiento en simulación, ajuste con datos reales y despliegue con un adaptador de cinemática inversa (IK) acotado.

El repositorio ocupa 12,4 GB y se distribuye con la librería `openpi`. No se dispone de información sobre licencia, idiomas ni parámetros totales en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (política visuomotora, familia Physical Intelligence) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: entrada multimodal imagen + prompt + propiocepción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (snapshot de checkpoint con parámetros y estadísticas de normalización de inferencia) |

## Arquitectura y entrenamiento

La arquitectura corresponde a pi05, una política visuomotora que combina percepción visual (imágenes de cabeza y muñeca) con un prompt de tarea y estado propioceptivo del gripper relativo al torso. El modelo produce 50 controles a 50 Hz, donde los incrementos del brazo se expresan en los marcos del gripper medidos al inicio del chunk. Esta formulación de "delta end-effector" (delta_ee) es una innovación práctica: en lugar de predecir posiciones absolutas, predice desplazamientos relativos al estado inicial del chunk, lo que mejora la robustez ante variaciones de calibración.

El entrenamiento se realizó sobre el dataset `lair-nyu/black_cube_handover` con datos reales de traspaso de cubo negro, durante 20.000 actualizaciones del optimizador. No se dispone de información sobre el número de tokens, composición del dataset ni si se emplearon técnicas de RLHF o DPO. Para la ejecución en robot, la model card indica que las salidas deben decodificarse con un adaptador de IK acotado y convertirse a GEN2.

## Capacidades

- Control visuomotor robótico: genera secuencias de 50 comandos de control a 50 Hz a partir de imágenes y estado propioceptivo.
- Percepción multimodal: procesa simultáneamente imagen de cámara de cabeza e imagen de cámara de muñeca.
- Condicionamiento por prompt de tarea: acepta una instrucción textual que especifica la tarea a ejecutar.
- Predicción en espacio delta end-effector: los incrementos del brazo se expresan en los marcos del gripper al inicio del chunk.
- Integración con adaptador de IK acotado para decodificar las salidas en comandos ejecutables.
- Conversión de objetivos a GEN2 para ejecución en el robot.
- No se dispone de información sobre tool calling, agentes multi-paso, capacidades multilingües, modo thinking, visión general, audio ni otras capacidades fuera del control robótico.

## Casos de uso

- Traspaso de objetos entre robots: el modelo está entrenado específicamente para el handover de un cubo negro, por lo que se usaría como política de control en el lazo de ejecución de la tarea de traspaso, decodificando sus 50 controles con el adaptador de IK acotado.
- Investigación en Real2Sim2Real: sirve como punto de partida para reproducir el flujo del repositorio Multi_Robot_Real2Sim2Real, cargando el snapshot como checkpoint en `openpi.policies.policy_config.create_trained_policy`.
- Evaluación de políticas visuomotoras: al ser un checkpoint final tras 20.000 pasos, es útil como referencia de convergencia para comparar variantes de entrenamiento en la misma tarea.
- Control a 50 Hz en tiempo real: la frecuencia de predicción y el tamaño del chunk (50 controles) lo hacen adecuado para bucles de control de baja latencia en manipulación.
- Reentrenamiento o fine-tuning sobre datos propios: el snapshot incluye parámetros y estadísticas de normalización, lo que permite reutilizarlo como base para tareas de manipulación similares.
- Docencia y divulgación en robótica: permite ilustrar el pipeline completo de una política pi05, desde la percepción multimodal hasta la conversión de comandos a GEN2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior del espacio en disco necesario, pero no se especifica el consumo en VRAM.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es `openpi`, con carga mediante `openpi.policies.policy_config.create_trained_policy` y el config `pi05_handoff_run3_ultra_real_delta_ee`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El modelo predice a 50 Hz, pero no se especifica el tiempo de inferencia real.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros modelos de la misma categoría (políticas visuomotoras pi05 para handover) en la información disponible.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado únicamente para el traspaso de un cubo negro; no es un modelo generalista y no se espera que funcione en otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier despliegue en producción.
- Idiomas no disponibles: no se especifica qué idioma admite el prompt de tarea.
- Dependencia de un pipeline concreto: requiere el config `pi05_handoff_run3_ultra_real_delta_ee`, la revisión `aec5d4d9effe4206d5a92606ab9343a0436fbd24` de LAIR OpenPI y el repositorio Multi_Robot_Real2Sim2Real; fuera de ese entorno la carga puede fallar.
- Decodificación obligatoria: las salidas no son comandos directos; deben pasar por el adaptador de IK acotado y convertirse a GEN2, lo que añade una capa de software imprescindible.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la política puede generar comandos inválidos o inseguros fuera de la distribución de entrenamiento; se recomienda supervisión y límites de seguridad en el robot.
- Sin datos de benchmarks ni de sesgos: no se han publicado evaluaciones cuantitativas ni análisis de sesgos.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/lair-nyu/pi05_handoff_run3_ultra_real_delta_ee-step19999
- Dataset: https://huggingface.co/datasets/lair-nyu/black_cube_handover
- Repositorio Multi_Robot_Real2Sim2Real: https://github.com/lair-research-nyu/Multi_Robot_Real2Sim2Real/tree/5cd1ae59b549aa2e4391582e664fbcd253c7d92b
- Revisión LAIR OpenPI: `aec5d4d9effe4206d5a92606ab9343a0436fbd24` (no se proporciona URL directa)
