# learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-joint27-50k

## Resumen

Este repositorio contiene un fine-tuning de política robótica de una sola tarea sobre el modelo base GR00T N1.7 (nvidia/GR00T-N1.7-3B), desarrollado por el usuario learner1119. El modelo aprende una habilidad concreta de manipulación: colocar el saggar redondo (un crisol cerámico usado en siderurgia) sobre la bandeja izquierda utilizando el brazo y la mano izquierdos. Es un artefacto de investigación aplicada orientado a un entorno industrial específico (POSCO), no un modelo de lenguaje de propósito general.

La arquitectura subyacente es GR00T N1.7, un modelo visión-lenguaje-acción (VLA) de 3B parámetros con un VLM congelado durante el entrenamiento y una cabeza de acción que predice comandos articulares absolutos con un horizonte de acción de 30 pasos. El entrenamiento se realizó durante 50.000 pasos sobre un único NVIDIA B200, con checkpoints cada 10.000 pasos.

El repositorio tiene 12,6 GB y formato safetensors, sin descargas ni likes en el momento de la consulta. Los metadatos públicos son mínimos: no se declara licencia, idiomas ni pipeline. Su interés es acotado: sirve como ejemplo de adaptación de un VLA a una tarea industrial concreta y como punto de partida para quien trabaje con GR00T N1.7 en manipulación de precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA: VLM + cabeza de acción), VLM congelado durante el fine-tuning |
| Parametros totales | 3B (modelo base nvidia/GR00T-N1.7-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Otros parámetros relevantes: horizonte de acción 30, espacio de estado/acción joint27 (7 articulaciones del brazo + 20 de la mano), objetivos articulares absolutos, learning rate 1e-4, batch 32, semilla 42, 50.000 pasos de entrenamiento con checkpoint cada 10.000.

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7, un VLA que combina un modelo visión-lenguaje congelado con un módulo de acción que genera trayectorias de control. En este fine-tuning se mantiene el VLM fijo y se entrena la parte de acción para una única tarea, lo que reduce el coste computacional y el riesgo de olvido catastrófico del conocimiento visual-lingüístico del modelo base. La configuración empleada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos de entrenamiento provienen del conjunto MP_MuJoCo_GRP v6: episodios de movimiento planificado (MP) ejecutados en MuJoCo con una banda de trayectoria gaussiana aleatoria alrededor de la ruta planificada (sigma 0,15 rad, escala de longitud 0,5 s, con banda lejana y banda cercana al agarre). La etiqueta es el comando ejecutado. Se usan los layouts v6 (layout_real_v6.json, sha256 961b7a1b..., con bandejas y el saggar en el marco del brazo) y los episodios redondos de los layouts compartidos de entrenamiento (meta/episodes.jsonl, campo real_episode). Se reservan 10 layouts reales por tarea como conjunto de validación. Las cámaras son la de cabeza y la de la muñeca en operación, renderizadas en MuJoCo.

## Capacidades

- Manipulación robótica de una sola tarea: colocar el saggar redondo sobre la bandeja izquierda con brazo y mano izquierdos.
- Control articular absoluto en espacio joint27 (7 articulaciones de brazo + 20 de mano).
- Predicción de trayectorias con horizonte de acción de 30 pasos.
- Percepción visual multimodal a partir de cámara de cabeza y cámara de muñeca.
- Generalización limitada a variaciones de trayectoria dentro de la banda gaussiana de entrenamiento y a los layouts v6.
- No se documentan capacidades de tool calling, razonamiento multi-paso, generación de texto ni multilingüismo; es un modelo de política, no un asistente conversacional.

## Casos de uso

- Automatización de una estación de colocación de crisoles: el modelo ejecuta la secuencia de agarre y depósito del saggar sobre la bandeja izquierda, adecuado porque fue entrenado exactamente para esa tarea con objetivos articulares absolutos.
- Investigación en aprendizaje por imitación con VLA: sirve como referencia de cómo adaptar GR00T N1.7 a una tarea industrial con VLM congelado y bajo coste de entrenamiento (50.000 pasos en una B200).
- Evaluación de robustez ante variaciones de trayectoria: la banda gaussiana (sigma 0,15 rad) permite estudiar la tolerancia del modelo a desviaciones respecto a la ruta planificada.
- Simulación a realidad (sim-to-real): al entrenarse en MuJoCo con layouts reales reservados, es un banco de pruebas para medir la brecha de transferencia antes de desplegar en un robot físico.
- Generación de datos sintéticos de manipulación: el par cámara de cabeza + cámara de muñeca y las etiquetas de comando ejecutado permiten reutilizar los episodios como datos de entrenamiento para otros modelos.
- Estudio de políticas de una sola tarea frente a políticas multitarea: comparar este fine-tuning con el modelo base GR00T N1.7 en la misma tarea permite cuantificar la ganancia de especialización.
- Docencia y reproducción: la configuración y el `modality.json` publicados permiten reproducir el pipeline de entrenamiento en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error articular ni comparaciones cuantitativas con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 12,6 GB en safetensors, lo que da una cota inferior del peso en precisión de entrenamiento.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32.
- GPU recomendadas para inferencia: no disponible; por el tamaño del modelo base (3B) cabría esperar GPUs de gama alta, pero no se confirma en la documentación.
- ¿Cabe en GPU de consumo? no disponible.
- Opciones de despliegue: no disponible (no se documenta vLLM, llama.cpp, Ollama ni TGI; al ser un VLA, el despliegue típico requeriría el stack de GR00T y un entorno de simulación o robot).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-joint27-50k | 3B (base) | no disponible | Colocación de saggar (una tarea) | no disponible | Hugging Face (0 descargas) |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA generalista | no disponible en esta ficha | Hugging Face (modelo base) |
| Otras políticas de una tarea derivadas de GR00T N1.7 | 3B (base) | no disponible | Tareas industriales específicas | variable | no disponible |

La comparación cuantitativa con alternativas no está disponible: no hay métricas publicadas ni datos de rendimiento del modelo base en esta tarea.

## Limitaciones y advertencias

- Es una política de una sola tarea: no generaliza a otras habilidades ni a otros objetos distintos del saggar redondo.
- Entrenado principalmente en MuJoCo con layouts v6; el rendimiento en el robot físico no está documentado y puede degradarse por la brecha sim-to-real.
- Depende de la configuración exacta de cámaras (cabeza y muñeca) y del espacio joint27; cambios en la morfología del robot invalidan el modelo.
- Sin licencia declarada: no se puede asumir permiso para uso comercial; hay que contactar con el autor o consultar la licencia del modelo base.
- Sin datos de sesgos, alucinación o robustez ante condiciones de iluminación, oclusión o variaciones de la bandeja.
- Repositorio sin descargas ni likes y con metadatos incompletos (sin pipeline, idiomas ni licencia): la reproducibilidad no está verificada por terceros.
- El checkpoint concreto (50k pasos) puede no ser el óptimo; la model card indica checkpoints cada 10.000 pasos, pero no se publican curvas de validación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-s015-l05-round-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
