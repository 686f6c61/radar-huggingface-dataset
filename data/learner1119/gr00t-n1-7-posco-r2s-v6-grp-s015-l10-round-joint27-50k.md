# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-50k` es un ajuste fino de la politica robótica GR00T N1.7 (NVIDIA) publicado por el usuario `learner1119` en Hugging Face. No es un modelo de lenguaje generalista, sino una politica de una sola tarea (*one-task policy*) para control robótico de manipulación: el objetivo concreto es que un brazo roboticó con mano de 20 articulaciones coja una vasija redonda (*round saggar*) y la deposite en la bandeja izquierda.

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo de visión-lenguaje-acción (VLA) de aproximadamente 3.000 millones de parámetros con el backbone VLM congelado durante el ajuste. La salida de acción es un vector de 27 articulaciones (7 del brazo de trabajo + 20 de la mano) en forma de objetivos articulares absolutos, con un horizonte de acción de 30 pasos.

La relevancia de esta ficha es acotada: se trata de un experimento de investigación sobre generalización de politicas de manipulación (variantes TP, MP y GRP), no de un modelo para uso general. No hay descargas ni interacción en el repositorio, la licencia no está declarada y la información pública es muy limitada. El repositorio ocupa 12,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7 (nvidia/GR00T-N1.7-3B); backbone VLM congelado, cabeza de accion para 27 articulaciones |
| Parametros totales | aproximadamente 3.000 millones (modelo base GR00T-N1.7-3B; no se detalla el recuento exacto del ajuste) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (politica de accion; el componente VLM hereda los idiomas del modelo base, sin especificar) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de GR00T N1.7 (3B), una arquitectura de visión-lenguaje-acción que combina un backbone VLM con un módulo de generación de acciones. En este ajuste el VLM se mantiene congelado y se entrena la cabeza de acción para producir objetivos articulares absolutos de 27 dimensiones (7 del brazo + 20 de la mano) con un horizonte de acción de 30 pasos. La configuración de entrenamiento referenciada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset.

Los datos de entrenamiento corresponden al conjunto MP_MuJoCo_GRP v6: episodios MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 1,0 s, con banda lejana y banda cercana al agarre), etiquetados con el comando ejecutado. Se usan los layouts v6 (`layout_real_v6.json`, sha256 961b7a1b..., bandejas y la vasija recogida en el marco del brazo), los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl real_episode`) y se reservan 10 layouts reales por tarea como conjunto de validación. Las cámaras son la de cabeza y la de la muñeca de trabajo (render de MuJoCo). El entrenamiento se ejecutó con semilla 42, 50.000 pasos, learning rate 1e-4, batch 32, guardando un checkpoint cada 10.000 pasos, en una única NVIDIA B200. No se documenta uso de RLHF/DPO ni innovaciones de decodificación.

## Capacidades

- Control de manipulación robótica de una sola tarea: coger una vasija redonda con el brazo y la mano izquierdos y depositarla en la bandeja izquierda.
- Generación de acciones como objetivos articulares absolutos de 27 dimensiones (7 articulaciones del brazo + 20 de la mano).
- Predicción con horizonte de acción de 30 pasos.
- Entrada multimodal basada en imágenes de cámara (cabeza y muñeca de trabajo) y estado articular.
- Robustez parcial a variaciones de trayectoria gracias al entrenamiento con banda gaussiana aleatoria (sigma 0,15 rad).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento explícitos (etiquetas think).

## Casos de uso

- Investigación en generalización de politicas de manipulación: comparar las variantes TP, MP y GRP sobre la misma tarea para medir cómo afecta la augmentación de trayectoria a la tasa de éxito en layouts no vistos.
- Evaluación de ajuste fino de VLA con backbone congelado: usar este checkpoint como referencia de cuánto rendimiento se obtiene entrenando solo la cabeza de acción sobre GR00T N1.7-3B.
- Reproducción de experimentos en simulación: ejecutar la politica en MuJoCo con los layouts v6 y las cámaras de cabeza y muñeca para replicar el pipeline de entrenamiento descrito.
- Benchmark interno de control articular: medir el error de seguimiento de objetivos articulares absolutos de 27 dimensiones con horizonte 30 en tareas de pick-and-place.
- Estudio de robustez a ruido de trayectoria: analizar el efecto de la banda gaussiana (sigma 0,15 rad, escala 1,0 s) en la estabilidad del agarre y el depósito.
- Base para ajustes posteriores: partir de este checkpoint para entrenar variantes sobre nuevas tareas de manipulación bimanual o con otras geometrías de objeto.
- Validación de pipelines de entrenamiento en hardware B200: usar la receta (lr 1e-4, batch 32, 50.000 pasos, checkpoints cada 10.000) como plantilla reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 12,6 GB en safetensors, lo que sugiere que la inferencia en precisión completa requiere del orden de 12-16 GB de VRAM, aunque no se confirma en la model card.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200; para inferencia se puede usar cualquier GPU con memoria suficiente para el checkpoint, sin datos oficiales.
- Cabe en GPU de consumo: no confirmado; por tamaño del repositorio podría caber en GPUs de 16 GB o más, pero no hay validación publicada.
- Opciones de despliegue: no disponibles; al ser una politica VLA específica de robótica, no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-50k | ~3B (base GR00T N1.7-3B) | no disponible | Manipulación de una tarea (pick-and-place) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | ~3B | no disponible | VLA generalista | no disponible en esta ficha | Modelo base en Hugging Face |
| Otras variantes POSCO v6 del mismo autor (TP, MP, GRP) | ~3B | no disponible | Misma tarea con distinta augmentación | no disponible | No confirmadas en la información disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas del pick-and-place descrito.
- Sin licencia declarada: no se puede asumir uso comercial; es necesario contactar con el autor.
- Sin descargas ni validación externa: no hay evidencia pública de rendimiento fuera del entorno de entrenamiento del autor.
- Dependencia del simulador: los datos y cámaras provienen de MuJoCo; el transfer a robot real no está documentado.
- Riesgo de sobreajuste a los layouts v6 y a las 10 configuraciones reservadas; la generalización a layouts nuevos no está cuantificada.
- Sin información sobre sesgos, alucinación (en el sentido de acciones inválidas) ni límites de contexto.
- Repositorio de 12,6 GB: requiere almacenamiento y ancho de banda considerables para su descarga y despliegue.
- No se documentan requisitos de software, dependencias ni instrucciones de inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l10-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B (referenciado en la model card)
