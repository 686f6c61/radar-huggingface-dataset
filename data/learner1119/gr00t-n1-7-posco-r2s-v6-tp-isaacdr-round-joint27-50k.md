# learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr-round-joint27-50k

## Resumen

Este repositorio aloja una política robótica de una sola tarea entrenada sobre la arquitectura Gr00t N1.7, el modelo fundacional de robótica humanoide de NVIDIA. El modelo ejecuta una tarea concreta: colocar la saggar redonda (un recipiente industrial) con el brazo y la mano izquierdos sobre la bandeja izquierda, en el contexto de un entorno de fabricación POSCO. No es un modelo de lenguaje: es una política de control visuomotor que mapea observaciones (cámaras de cabeza y muñeca) y estados del robot a acciones articulares.

El autor, identificado como `learner1119`, ha entrenado la política durante 50 000 pasos sobre una única GPU NVIDIA B200, guardando un checkpoint cada 10 000 pasos. Los datos de entrenamiento provienen de episodios de teleoperación real reejecutados en un modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_isaac_dr_v6`) y posteriormente renderizados en Isaac Lab con domain randomization. La acción se representa como `joint27`, es decir, 27 dimensiones de articulaciones.

La relevancia de esta ficha es acotada: se trata de un artefacto de entrenamiento de nicho, sin descargas ni interacciones, sin licencia declarada y sin model card completa (los campos `{space}`, `{model}` y `{seed}` aparecen sin sustituir en el README). Sirve como ejemplo de flujo real2sim-to-sim-to-real para manipulación robótica, pero no como modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gr00t N1.7 (política visuomotora; detalles internos no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no aplica como modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | no disponible (checkpoints cada 10 000 pasos, formato no especificado) |

## Arquitectura y entrenamiento

La política se basa en Gr00t N1.7, el modelo fundacional de NVIDIA para robótica humanoide, que combina percepción visual y control motor. El repositorio no detalla la arquitectura interna (número de capas, dimensión de embeddings, mecanismo de atención), por lo que no es posible describirla con precisión. La salida de acción se estructura como `joint27`, un vector de 27 articulaciones, y la entrada de estado sigue el esquema `{space}` indicado en la model card (sin concretar).

El entrenamiento se realizó durante 50 000 pasos con un checkpoint cada 10 000, sobre una única NVIDIA B200. Los datos proceden de episodios de teleoperación real (12-09) reejecutados en MuJoCo dentro del modelo real2sim `posco_square_round_tray_tp_real2sim_isaac_dr_v6`, con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`). Las imágenes se re-renderizaron en Isaac Lab aplicando domain randomization, manteniendo estados y acciones idénticos a los datos MuJoCo v6. Se incluyeron los episodios redondos de los layouts compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservaron 10 layouts reales por tarea como conjunto de validación. Las cámaras empleadas son la de cabeza y la de la muñeca activa, ambas con render Isaac DR.

## Capacidades

- Manipulación robótica de una sola tarea: colocar la saggar redonda con el brazo y mano izquierdos sobre la bandeja izquierda.
- Control visuomotor a partir de dos cámaras (cabeza y muñeca) y estado articular de 27 dimensiones.
- Generalización limitada a variaciones de layout e iluminación/textura gracias al domain randomization de Isaac Lab.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras capacidades fundacionales más allá del control motor.

## Casos de uso

- Automatización de una celda de fabricación POSCO: la política ejecuta el pick-and-place de la saggar redonda sobre la bandeja izquierda, sustituyendo la teleoperación manual en esa estación concreta.
- Validación de pipelines real2sim: sirve como banco de pruebas para verificar que los datos reejecutados en MuJoCo y renderizados en Isaac Lab producen políticas que transfieren al robot real.
- Estudio de domain randomization: permite medir el impacto del DR de Isaac Lab en la robustez de una política de manipulación de una sola tarea.
- Evaluación comparativa TP vs MP vs GRP: el nombre del modelo indica que se entrenó en la variante TP, por lo que puede usarse como referencia en experimentos que comparen estas configuraciones.
- Docencia e investigación en robótica: ejemplo reproducible de entrenamiento de una política Gr00t con checkpoints intermedios cada 10 000 pasos.
- Pruebas de hardware B200: referencia de consumo y tiempos de entrenamiento para 50 000 pasos en una sola GPU B200.
- No es adecuado para tareas fuera de la colocación de la saggar redonda ni para entornos distintos a los layouts v6 contemplados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Entrenamiento: una NVIDIA B200 según la model card (50 000 pasos, checkpoint cada 10 000).
- VRAM para inferencia: no disponible (el tamaño del modelo no se declara).
- GPU recomendadas para inferencia: no disponible; por la familia Gr00t se espera hardware de datacenter (A100/H100/B200), pero no se confirma.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al ser una política robótica, el despliegue típico sería mediante el runtime de Gr00t/Isaac, no confirmado aquí).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-isaacdr-round-joint27-50k | no disponible | no aplica | Pick-and-place saggar redonda (1 tarea) | no disponible | Hugging Face, 0 descargas |
| Gr00t N1.7 base (NVIDIA) | no disponible en esta ficha | no aplica | Política fundacional humanoide | no disponible en esta ficha | no disponible en esta ficha |
| Otras políticas POSCO del mismo autor (MP, GRP) | no disponible | no aplica | Variantes de la misma tarea | no disponible | no verificadas en esta búsqueda |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card incompleta: los campos `{space}`, `{model}` y `{seed}` no se sustituyeron, por lo que se desconoce el esquema exacto de observación/acción y la semilla.
- Sin licencia declarada: no se puede asumir uso comercial; contactar con el autor antes de cualquier despliegue.
- Cero descargas y cero likes: no hay evidencia de validación por terceros ni de reproducibilidad.
- Especialización extrema: solo funciona en la tarea y los layouts v6 descritos; fuera de ellos el comportamiento no está garantizado.
- Riesgo de sobreajuste al simulador: aunque se usó domain randomization, no se reportan métricas de transferencia al robot real.
- Idiomas: no aplica, pero conviene señalar que no es un modelo lingüístico y no debe evaluarse como tal.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erráticas fuera de distribución.
- Fecha de creación futura (2026-12-13) en los metadatos: posible error de registro; verificar antes de citar.
- Sin información sobre sesgos, latencia ni requisitos de seguridad en el puesto de trabajo.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacdr-round-joint27-50k
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
