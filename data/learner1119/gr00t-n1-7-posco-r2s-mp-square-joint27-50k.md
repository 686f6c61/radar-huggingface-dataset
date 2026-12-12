# learner1119/gr00t-n1.7-posco-r2s-mp-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-mp-square-joint27-50k` es un ajuste fino de política robótica de una sola tarea derivado de GR00T N1.7 (nvidia/GR00T-N1.7-3B), un modelo vision-language-action (VLA) de 3.000 millones de parámetros desarrollado originalmente por NVIDIA. Lo publica el usuario `learner1119` en Hugging Face y su propósito es ejecutar una tarea concreta de manipulación: colocar una bandeja cuadrada (square saggar) con el brazo y la mano derechos sobre la bandeja derecha, en el contexto de un entorno de laboratorio denominado POSCO.

El modelo parte de un backbone VLM congelado y añade una cabeza de acción que predice 27 articulaciones (7 del brazo de trabajo y 20 de la mano) con un horizonte de acción de 30 pasos. Se ha entrenado durante 50.000 pasos sobre datos real2sim generados en MuJoCo a partir de layouts y estados iniciales reales, complementados con episodios reales de los layouts compartidos de entrenamiento.

Es relevante como ejemplo de la tendencia actual hacia políticas VLA especializadas y de bajo coste computacional: un ajuste fino sobre un modelo base grande que se entrena en una sola GPU B200 y se publica como checkpoint de investigación. No obstante, la ausencia de documentación sobre licencia, idiomas o benchmarks limita seriamente su uso fuera del contexto experimental para el que fue creado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) derivada de GR00T N1.7 (nvidia/GR00T-N1.7-3B), con backbone VLM congelado y cabeza de acción |
| Parámetros totales | 3.000 millones (modelo base GR00T-N1.7-3B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimensión de estado/acción | joint27 (7 articulaciones del brazo de trabajo + 20 de la mano), objetivos articulares absolutos |
| Horizonte de acción | 30 pasos |
| Tamaño del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7, un VLA de 3.000 millones de parámetros que combina un backbone de visión-lenguaje congelado con un módulo de generación de acciones. En este ajuste, el VLM permanece congelado y solo se entrena la parte de acción, lo que reduce el coste de entrenamiento y preserva las capacidades de representación del modelo base. La configuración utilizada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, junto con un fichero `modality.json` que se incorpora al directorio `meta/` del dataset.

Los datos de entrenamiento provienen de dos fuentes: episodios real2sim generados en el modelo MuJoCo a partir de los mismos layouts y estados iniciales reales, con planificación de movimiento independiente para cada mano y brazo (`posco_square_round_tray_mp_real2sim_mujoco`), y los episodios reales de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, campo `real_episode`). Se reservan 10 layouts reales por tarea para validación. Las cámaras utilizadas son la de la cabeza y la de la muñeca activa, con renderizado de MuJoCo. El entrenamiento se ejecutó con semilla 42, learning rate 1e-4, batch de 32, 50.000 pasos, checkpoint cada 10.000 pasos y una única GPU NVIDIA B200.

## Capacidades

- Generación de acciones de manipulación robótica en espacio articular absoluto (27 dimensiones) con horizonte de 30 pasos.
- Control coordinado de brazo y mano antropomórfica de 20 articulaciones.
- Percepción visual multimodal a partir de dos cámaras (cabeza y muñeca activa).
- Ejecución de una única tarea especializada: traslado de una bandeja cuadrada con el brazo derecho a la bandeja derecha.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni de generación de texto general.
- No se documenta modo de razonamiento (thinking mode), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Investigación en políticas VLA especializadas: sirve como referencia reproducible para estudiar cómo un ajuste fino sobre GR00T N1.7 con backbone congelado converge en una tarea de manipulación concreta con 50.000 pasos en una sola B200.
- Evaluación de sim-to-real en manipulación: el modelo se entrenó con episodios real2sim de MuJoCo y episodios reales, por lo que es adecuado para medir la brecha entre ambos dominios en tareas de pick-and-place.
- Benchmarking de control articular de mano antropomórfica: al predecir 20 articulaciones de mano junto con 7 del brazo, permite comparar estrategias de coordinación brazo-mano en entornos con dedos articulados.
- Reproducción de experimentos de robótica: la configuración y el `modality.json` documentados permiten replicar el pipeline de entrenamiento y validar la receta sobre otros layouts o tareas.
- Estudio de planificación de movimiento por brazo: los datos de entrenamiento usan planificación independiente por brazo, lo que hace al modelo útil para analizar cómo afecta esa separación al comportamiento final.
- Base para ajustes posteriores en tareas de bandejas: al ser un checkpoint intermedio de una familia de políticas POSCO, puede servir como inicialización para variantes con otras geometrías o bandejas.
- Docencia y demostraciones de VLA en robótica: su tamaño (3B) y su naturaleza de tarea única lo hacen manejable para laboratorios que quieran ilustrar el ciclo completo de datos, entrenamiento y despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 12,6 GB en safetensors, lo que sugiere que en precisión completa (FP32/BF16) el checkpoint completo ronda ese tamaño y requiere al menos ~13-16 GB de VRAM para cargarse, sin contar activaciones ni el renderizador de MuJoCo.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por tamaño del modelo base (3B), cabría esperar viabilidad en GPUs de consumo con suficiente VRAM, pero no se documenta.
- ¿Cabe en GPU de consumo? No confirmado. Un modelo de 3B en BF16 ocupa ~6 GB de pesos, pero el checkpoint publicado es de 12,6 GB y no se especifica qué incluye exactamente.
- Opciones de despliegue: no disponibles; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que además no son adecuados para un VLA con cabeza de acción.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-mp-square-joint27-50k | 3B (base) | no disponible | Tarea única de manipulación (square saggar) | no disponible | Hugging Face (learner1119) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible en la información | Hugging Face (NVIDIA) |
| Otras políticas POSCO de learner1119 | no disponible | no disponible | Variantes de tarea | no disponible | Hugging Face (learner1119) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas del traslado de la bandeja cuadrada con el brazo derecho.
- Entrenado principalmente con datos real2sim de MuJoCo: el rendimiento en el mundo real puede degradarse por la brecha sim-to-real, aunque se incluyeron episodios reales.
- Sesgos conocidos: no documentados; al estar especializado en un layout y una configuración física concretos, hereda los sesgos de esos datos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de predicciones de acción erróneas fuera de la distribución de entrenamiento.
- Limitaciones de idioma: no aplica; el modelo no es de texto general y no se documentan idiomas.
- Restricciones de licencia: la licencia no está disponible, por lo que no se puede confirmar el uso comercial. Es imprescindible contactar con el autor o consultar el modelo base antes de cualquier despliegue productivo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de éxito de la tarea ni comparación con alternativas.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de terceros sobre su funcionamiento.
- Dependencia del entorno: requiere el stack de GR00T N1.7, el fichero `modality.json` y las cámaras y el entorno MuJoCo específicos para funcionar correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-mp-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la información proporcionada papers, blogs, repositorios ni demos adicionales.
