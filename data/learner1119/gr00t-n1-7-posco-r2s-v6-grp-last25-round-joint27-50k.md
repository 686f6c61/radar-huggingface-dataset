# learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-round-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-grp-last25-round-joint27-50k` es una política robótica de una sola tarea derivada de NVIDIA GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), publicada por el usuario learner1119 en Hugging Face. Concretamente resuelve una tarea de manipulación con el brazo izquierdo: colocar el "round saggar" (una bandeja/recipiente circular) sobre la bandeja izquierda, dentro de un entorno de simulación MuJoCo con datos de tipo POSCO v6.

El modelo se ha afinado sobre el VLM congelado del GR00T N1.7 mediante 50.000 pasos de entrenamiento (checkpoint cada 10.000), con un horizonte de acción de 30 pasos, learning rate 1e-4 y batch de 32, ejecutado sobre una única NVIDIA B200. La representación de estado y acción es `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano, con objetivos articulares absolutos. El repositorio pesa 12,6 GB y contiene pesos en formato safetensors.

Su relevancia es acotada: no es un modelo de propósito general ni un LLM, sino un artefacto de investigación muy específico para una tarea y un dataset concretos (MP_MuJoCo_GRP v6), útil para reproducir experimentos de imitación/refuerzo en robótica con el stack GR00T N1.7.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (modelo base `nvidia/GR00T-N1.7-3B`), VLM congelado + cabeza de política de acciones; no se detalla la arquitectura interna en la model card |
| Parametros totales | no disponible (el modelo base se denomina 3B, no se confirma el recuento exacto de la política afinada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el horizonte de acción es 30 pasos, no es contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La política se construye sobre NVIDIA GR00T N1.7 (`nvidia/GR00T-N1.7-3B`) manteniendo el VLM congelado y entrenando la cabeza de acciones. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en `meta/` del dataset. El espacio de estado/acción es `joint27`: 7 articulaciones del brazo de trabajo más 20 articulaciones de la mano, con objetivos articulares absolutos y un horizonte de acción de 30.

El entrenamiento se realizó durante 50.000 pasos con un checkpoint cada 10.000, learning rate 1e-4, batch de 32 y semilla 42, sobre una NVIDIA B200. Los datos provienen de `MP_MuJoCo_GRP v6`: episodios MP v6 ejecutados con una banda de trayectoria gaussiana aleatoria alrededor de la trayectoria planificada (sigma 0,15 rad, escala de longitud 1 s), más una última banda F3 = G1 de 0,5 s antes del cierre de la mano hasta el cierre (escala de longitud 0,25 s, 2,5 cm). La etiqueta es el comando ejecutado (`posco_square_round_tray_mp_grp_last25_real2sim_mujoco_v6`). Se usan los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`, bandejas y el saggar recogido en el marco del brazo), los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, `real_episode`) y se reservan 10 layouts reales por tarea. Las cámaras son la cabeza y la muñeca de trabajo (render MuJoCo).

## Capacidades

- Política de manipulación robótica de una sola tarea: colocar el round saggar con el brazo y la mano izquierdos sobre la bandeja izquierda.
- Control articular de 27 dimensiones (7 del brazo + 20 de la mano) con objetivos articulares absolutos.
- Predicción de acciones con horizonte de 30 pasos.
- Entrada multimodal basada en cámaras: cámara de cabeza y cámara de muñeca de trabajo (render MuJoCo).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación en imitación robótica: servir como referencia reproducible de una política GR00T N1.7 afinada sobre el dataset MP_MuJoCo_GRP v6 para comparar configuraciones de horizonte, learning rate o tamaño de batch.
- Evaluación de robustez frente a perturbaciones de trayectoria: al haberse entrenado con bandas gaussianas (sigma 0,15 rad) y una banda final antes del cierre, el modelo es adecuado para medir tolerancia a desviaciones respecto a la trayectoria planificada.
- Simulación en MuJoCo de tareas de pick-and-place con brazo y mano de 20 articulaciones: permite validar pipelines de control articular `joint27` antes de transferir a hardware real.
- Generación de datos sintéticos de entrenamiento: usar la política como generador de episodios en simulación para ampliar datasets de la misma tarea.
- Estudio de transferencia real-a-sim: los layouts v6 (`layout_real_v6.json`) y los layouts reales reservados permiten analizar la brecha entre el dominio simulado y el real.
- Benchmarking interno de GR00T N1.7: comparar el efecto de congelar el VLM y entrenar solo la cabeza de acciones frente a otros ajustes del mismo modelo base.
- Reproducción de experimentos: el repositorio incluye los hiperparámetros y la configuración, lo que facilita repetir el entrenamiento con la semilla 42.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 12,6 GB en safetensors, lo que da una cota inferior aproximada del espacio en disco; la VRAM real depende del modelo base GR00T N1.7-3B y de la precisión de carga, datos no especificados.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, pero no se documentan requisitos de inferencia.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama, TGI ni otros servidores).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La model card no proporciona comparaciones con otras políticas ni con otros checkpoints de GR00T N1.7.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo cubre la colocación del round saggar con el brazo izquierdo sobre la bandeja izquierda; no generaliza a otras tareas ni a otras configuraciones de brazo.
- Entrenado exclusivamente en simulación MuJoCo con datos MP_MuJoCo_GRP v6; el rendimiento en hardware real no está documentado.
- El VLM está congelado durante el ajuste, por lo que no se ha adaptado la representación visual al dominio de la tarea.
- Licencia no disponible: no se puede confirmar el uso comercial ni las obligaciones de atribución.
- Idiomas y cuantizaciones no disponibles; no es un modelo de lenguaje y no debe usarse como tal.
- Riesgo de sobreajuste a los layouts v6 y a las bandas gaussianas de entrenamiento (sigma 0,15 rad, banda final de 0,5 s); no hay métricas publicadas de éxito en los 10 layouts reales reservados.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- La fecha de creación y actualización indicada (2026-12-14) debe tratarse con cautela como metadato de la plataforma.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-grp-last25-round-joint27-50k
- Modelo base citado en la model card: `nvidia/GR00T-N1.7-3B` (no se proporciona URL en la información disponible)
