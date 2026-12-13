# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-square-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-square-joint27-50k` es una política de robótica de una sola tarea publicada por el usuario `learner1119` en Hugging Face. Se trata de un checkpoint de la familia GR00T N1.7 (NVIDIA Isaac GR00T), entrenado específicamente para una tarea de manipulación con el brazo y la mano derechos: colocar un "square saggar" (una pieza cuadrada tipo bandeja o azulejo) sobre la bandeja derecha. El nombre codifica el experimento: variante POSCO v6, comparación entre TP, MP y GRP, banda de ruido gaussiano sigma 0.15 rad con escala de longitud 1.0 s, 10 layouts retenidos, renderizado con domain randomization en Isaac Lab, 27 articulaciones y 50 000 pasos de entrenamiento.

El modelo se entrenó sobre datos sintéticos generados en Isaac Lab con domain randomization, partiendo de episodios ejecutados en MuJoCo v6 y re-renderizados. La etiqueta de entrenamiento es el comando ejecutado, y se usan cámaras de cabeza y de muñeca. El checkpoint se guardó cada 10 000 pasos, con un total de 50 000 pasos, sobre una única NVIDIA B200.

Es relevante como ejemplo de política de imitación a escala reducida para manipulación diestra con manos articuladas, y por su interés para quienes trabajan en sim-to-real, domain randomization y evaluación de políticas robóticas de una sola tarea. La información pública es muy escasa: no hay pipeline declarado, ni licencia, ni idiomas, ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de política GR00T N1.7 para control robótico) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/accion | 27 articulaciones (joint27) |
| Entradas | cámaras de cabeza y muñeca derecha (render Isaac DR) |
| Pasos de entrenamiento | 50 000 (checkpoint cada 10 000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del checkpoint. Por el nombre y la familia (GR00T N1.7) se trata de una política de imitación para control robótico, con entradas visuales (cámara de cabeza y cámara de muñeca) y un espacio de acción de 27 articulaciones. El entrenamiento se realizó sobre datos sintéticos: episodios de MuJoCo v6 re-renderizados en Isaac Lab con domain randomization, incluyendo una banda de ruido gaussiano alrededor de la trayectoria planificada (sigma 0.15 rad, escala de longitud 1.0 s, con banda lejana y banda cercana al agarre). La etiqueta es el comando ejecutado, no la trayectoria planificada.

El conjunto de datos combina episodios sintéticos (MP_Isaac_DR_GRP v6) con los episodios cuadrados de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`), y se reservan 10 layouts reales por tarea para evaluación. Los layouts v6 están definidos en `layout_real_v6.json` (sha256 961b7a1b...), con bandejas y la pieza agarrada en el marco del brazo. El entrenamiento se ejecutó durante 50 000 pasos en una NVIDIA B200, guardando checkpoints cada 10 000 pasos.

## Capacidades

- Manipulación robótica de una sola tarea: colocar una pieza cuadrada ("square saggar") en la bandeja derecha con brazo y mano derechos.
- Control de 27 articulaciones (joint27) a partir de observaciones visuales de cabeza y muñeca.
- Política de imitación entrenada con datos sintéticos con domain randomization, orientada a transferencia sim-to-real.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Investigación en manipulación diestra: usar el checkpoint como referencia para reproducir el experimento POSCO v6 (TP vs MP vs GRP) en un entorno Isaac Lab con la misma configuración de layout y cámara.
- Evaluación sim-to-real: comparar el rendimiento del checkpoint en los 10 layouts reales retenidos frente a los layouts sintéticos, midiendo la brecha de dominio.
- Estudio de domain randomization: analizar el efecto de la banda gaussiana (sigma 0.15 rad) en la robustez de la política al variar condiciones de renderizado e iluminación.
- Baseline para comparación de políticas: servir como punto de partida para comparar variantes de entrenamiento (número de pasos, checkpoints intermedios, configuraciones de cámara) en la misma tarea.
- Docencia y demostraciones de robótica: ilustrar un pipeline completo de datos sintéticos, re-renderizado y entrenamiento de una política de imitación de una sola tarea.
- Reproducibilidad de experimentos: al estar publicados los checkpoints cada 10 000 pasos, permite estudiar la evolución del aprendizaje y la estabilidad del entrenamiento a lo largo de 50 000 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior aproximada del espacio de pesos.
- GPU de entrenamiento documentada: 1x NVIDIA B200.
- GPU recomendadas para inferencia: no disponible; por el tamaño del checkpoint, se requiere una GPU con al menos 16-24 GB de VRAM como orientación, aunque no está confirmado.
- ¿Cabe en GPU de consumo? No confirmado; probablemente sí en modelos con 24 GB o más (RTX 4090, RTX 3090), sujeto a verificación.
- Opciones de despliegue: no documentadas; al ser una política robótica, el despliegue típico sería mediante el stack de Isaac Lab / Isaac GR00T, no mediante vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-square-joint27-50k | no disponible | no aplica | Manipulación de una tarea (square saggar) | no disponible | Hugging Face (0 descargas) |
| GR00T N1.7 (base, NVIDIA) | no disponible | no aplica | Política generalista de manipulación | no disponible en la información | No confirmado en la información |
| Otras políticas de imitación de una tarea (p. ej. Diffusion Policy, ACT) | variable | no aplica | Manipulación de una tarea | variable | Repositorios públicos |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea (colocar la pieza cuadrada en la bandeja derecha); no generaliza a otras tareas ni objetos.
- Sin licencia declarada: no se puede asumir permiso de uso comercial; es necesario contactar con el autor.
- Sin model card completa: faltan detalles de arquitectura, parámetros, preprocesado y formato exacto de observaciones/acciones.
- Dependencia del entorno: los resultados dependen de la configuración de cámaras, layouts (`layout_real_v6.json`) y renderizado Isaac Lab; cambios en el entorno pueden degradar el rendimiento.
- Riesgo de brecha sim-to-real: aunque se usó domain randomization, no se publican métricas de éxito en los 10 layouts reales retenidos.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones incorrectas o inseguras en el robot.
- Sin datos de sesgos, idiomas ni contexto: no es un modelo de lenguaje y no se le aplican esas categorías.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni evidencia de uso externo.
- Fecha de creación en 2026: verificar la vigencia y posibles actualizaciones del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-isaacdr-square-joint27-50k
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
