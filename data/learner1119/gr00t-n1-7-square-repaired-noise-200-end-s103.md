# learner1119/gr00t-n1.7-square-repaired-noise-200-end-s103

## Resumen

`gr00t-n1.7-square-repaired-noise-200-end-s103` es un modelo de política visomotora para robótica obtenido mediante fine-tuning de NVIDIA GR00T N1.7-3B sobre la tarea Square del entorno robomimic en simulación. Lo publica el usuario learner1119 en Hugging Face y está pensado como artefacto experimental de investigación: se ha entrenado con 200 demostraciones scriptadas generadas con código de recogida reparado e inyección de ruido en las acciones.

El modelo trabaja con dos cámaras (exterior y muñeca), estado compuesto por la pose de la mano y la apertura de los dedos, etiqueta de embodiment `LIBERO_PANDA` y secuencias de 16 acciones a 20 Hz. El entrenamiento emplea todos los pasos de cada demostración como entrada, repitiendo la última acción más allá del final (el cargador público descarta los últimos 15 pasos), con batch 64 y learning rate 1e-4.

Su relevancia es acotada: no es un modelo generalista de lenguajes, sino un checkpoint de control para manipulación robótica en una única tarea de simulación. La ficha recoge exclusivamente la información publicada; el resto de apartados se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de política basada en NVIDIA GR00T N1.7-3B según la model card; detalles internos no disponibles) |
| Parámetros totales | No disponible (el nombre de la base indica 3B, sin confirmar en la card) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de control robótico, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Task y dominio | Tarea Square de robomimic (manipulación de brazo único, simulación) |
| Inputs | Dos cámaras (exterior y muñeca), pose de mano y apertura de dedos, tag de embodiment LIBERO_PANDA |
| Horizonte de acción | 16 acciones por chunk a 20 Hz |
| Tamaño del repositorio | 12,6 GB |
| Entrenamiento | 200 demostraciones scriptadas con ruido en acciones, batch 64, LR 1e-4 |

## Arquitectura y entrenamiento

La model card indica que el punto de partida es NVIDIA GR00T N1.7 en su variante de 3 B (`nvidia/GR00T-N1.7-3B`) y que se ha realizado fine-tuning supervisado sobre la tarea Square del conjunto robomimic. No se detallan el backbone interno, la composición del dataset ni técnicas adicionales de motivación (inicialización, precisión de entrenamiento, número de épocas o scheduler); estos datos se consideran no disponibles.

La particularidad documentada del protocolo de datos es el tratamiento del límite de las trayectorias: se usan todos los pasos de cada demostración como entrada y, a partir del final, se repite la última acción, frente al comportamiento del cargador público que excluye los últimos 15 pasos. Las demostraciones proceden de código de recogida "reparado" con ruido añadido a la acciones, y la alimentación del modelo se compone de dos vistas de cámara más estado continuo (pose de mano, apertura de dedos) bajo la etiqueta `LIBERO_PANDA`, produciendo ventanas de 16 acciones a 20 Hz.

## Capacidades

- Control visomotor para manipulación robótica en la tarea Square de robomimic (brazo único, entorno simulado).
- Consumo de observaciones multimodales: cámara exterior, cámara de muñeca y estado discreto/continuo (pose de mano y apertura de dedos).
- Generación de chunks de 16 acciones a 20 Hz a partir de una condición de embodiment (`LIBERO_PANDA`).
- Entrenamiento con acción ruidosa como estrategia de robustez ante perturbaciones en las trayectorias.
- Soporte de tool calling: no disponible.
- Razonamiento multi-step o modo agente: no disponible.
- Capacidades multilingües: no disponibles; el modelo no procesa texto.
- Visión generalista o descripción de imágenes: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación en simulación: usar este checkpoint como punto de partida o línea base para comparar variantes de datos (demostraciones ruidosas, tratamiento de bordes de trayectoria) en la tarea Square.
- Réplica de experimentos de fine-tuning de GR00T N1.7: reproducir la receta con 200 demostraciones, batch 64 y LR 1e-4 para validar la sensibilidad a la señal de acción ruidosa.
- Evaluación de robustez a ruido de acciones: comparar la política aquí entrenada con otras de la familia `square-repaired-noise-*` disponibles en el mismo perfil de usuario.
- Integración en pipelines de simulación con robomimic: cargar los safetensors desde un script de evaluación y medir las métricas estándar de la tarea Square.
- Transferencia posterior a hardware real: servir como inicialización para, al menos, experimentos de sim-a-real dentro del ecosistema GR00T, siempre que la salida de 16 acciones a 20 Hz encaje en la frecuencia de control del robot.
- Análisis de diseño de bucle cerrado: puesto que el modelo entrega chunks de 16 acciones, se puede estudiar su comportamiento con ejecución en bucle abierto sobre el chunk frente a reevaluación por paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no reporta tasas de éxito ni métricas de evaluación de la tarea Square, y el repositorio tiene 0 descargas y 0 likes a la fecha.

## Requisitos de hardware

- VRAM estimada: no se publica. El repositorio pesa 12,6 GB en safetensors; si el checkpoint incluye la base de 3 B en fp32, el peso bruto en memoria podría situarse en ese orden de magnitud, pero el footprint de inferencia con procesadores de visión adicionales no está documentado.
- GPUs recomendadas: no disponibles. Para políticas de este tamaño es habitual partir de GPU con 24 GB de VRAM o superior, pero no es un dato aportado por el autor.
- Cabida en GPU de consumo: sin confirmar. Con 12,6 GB de pesos, requerirá al menos una tarjeta de gama alta con memoria suficiente o cuantización, que no se documenta.
- Opciones de despliegue: el formato es safetensors; no aparecen scripts de inferencia, configuraciones de vLLM/Ollama/TGI ni utilidades GGUF.
- Latencia y throughput: no disponibles. El modelo genera 16 acciones a 20 Hz por design del entrenamiento, pero no se reportan tiempos reales de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-square-repaired-noise-200-end-s103` | No disponible (base 3B indicada en el nombre) | 16 acciones a 20 Hz | Square de robomimic (simulación) | No disponible | Hugging Face, repo de 12,6 GB, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible en esta ficha | Política visomotora generalista | No confirmada aquí | Modelo base citado en la model card como origen del fine-tuning |
| Otras variantes `square-repaired-noise-*` del mismo autor | No disponible | 16 acciones a 20 Hz | Square de robomimic | No disponible | Disponibles solo si aparecen publicadas; no confirmado en la información proporcionada |

No conviene equiparar este checkpoint con políticas generalistas grandes ni con modelos de lenguaje: los únicos comparables razonables son los checkpoints derivados de GR00T N1.7 para la misma tarea, de los que no hay datos suficientes para comparar métricas.

## Limitaciones y advertencias

- Alcance muy restringido: está entrenado específicamente para la tarea Square en simulación con el embodiment `LIBERO_PANDA`. No se ha validado en hardware real ni en otras tareas.
- Conjunto de datos pequeño: 200 demostraciones scriptadas, lo que limita la generalización fuera de la distribución de la recogida.
- Ruido de acción inyectado deliberadamente en el entrenamiento: podría degradar la precisión en ejecución silenciosa si la métrica objetivo prima la precisión sobre la robustez.
- Tratamiento no estándar del final de trayectoria: repetir la última acción más allá del final puede introducir sesgo en el horizonte final del chunk; debe tenerse en cuenta al compararse con el cargador público que omite los últimos 15 pasos.
- Licencia no disponible: no hay declaración de licencia; no debe asumirse uso comercial permitido ni redistribución sin confirmación previa.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa de rendimiento en la información disponible.
- Repositorio sin actividad: 0 descargas y 0 likes, creado y actualizado el 29 de diciembre de 2026, sin documentación de pipeline ni idiomas.
- Riesgo de dependencia de la versión de GR00T N1.7 y de la convención de observaciones (cámaras alineadas, pose de mano normalizada, `LIBERO_PANDA`); cambios en esos formatos romperán silenciosamente el control.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-square-repaired-noise-200-end-s103
- Modelo base citado en la card: https://huggingface.co/nvidia/GR00T-N1.7-3B (referencia nominal; no verificado en la búsqueda)
- Benchmark robomimic: no incluido en la información proporcionada
- Paper, blog o demo adicionales: no disponibles
