# learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-eef29-50k

## Resumen

`learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-eef29-50k` es un checkpoint de política robótica de una sola tarea derivado de GR00T N1.7 (NVIDIA), un modelo de visión-lenguaje-acción (VLA) orientado a control de robots manipuladores. El modelo ha sido ajustado por el usuario `learner1119` para una tarea concreta: colocar el "round saggar" (una pieza circular) con el brazo y la mano izquierdos sobre la bandeja izquierda, en un entorno simulado con MuJoCo a partir de episodios de teleoperación real.

El ajuste se realizó sobre datos real2sim (episodios reales reproducidos en un modelo MuJoCo denominado `posco_square_round_tray_tp_real2sim_mujoco_v6`), con cámaras de cabeza y muñeca, representación de estado/acción `eef29` (pose de la palma en `arm_base_link` como xyz más dos filas de la matriz de rotación, más 20 articulaciones de la mano) y horizonte de acción 30. El entrenamiento duró 50.000 pasos con el VLM congelado, semilla 42, batch 32, learning rate 1e-4 y una sola NVIDIA B200.

El repositorio ocupa 12,6 GB, no tiene descargas ni likes, y no publica licencia, idiomas ni pipeline. Es un artefacto de investigación/experimentación de nicho, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA: VLM congelado + cabeza de acción; acción en espacio `eef29`) |
| Parametros totales | No disponible (el modelo base `nvidia/GR00T-N1.7-3B` indica 3B en su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, una arquitectura VLA que combina un modelo de visión-lenguaje congelado con una cabeza de política que predice acciones. En este ajuste concreto, el VLM se mantiene congelado y solo se entrena la parte de acción, con horizonte de 30 pasos, learning rate 1e-4, batch 32 y semilla 42, durante 50.000 pasos en una NVIDIA B200 con un checkpoint cada 10.000 pasos.

La representación de estado y acción es `eef29`: pose del sitio de la palma activa (`lpalm`/`rpalm`) en `arm_base_link` como xyz más las dos primeras filas de la matriz de rotación (9 valores, obtenidos por cinemática directa de las articulaciones medidas para el estado y de las comandadas para la acción, sobre el modelo `rim_v6 ffw_sh5`), más las 20 articulaciones de la mano activa. En inferencia, los objetivos articulares se recuperan mediante la cinemática inversa `rim_v6`. Los datos de entrenamiento provienen de episodios de teleoperación real del 12-09 reproducidos en el simulador MuJoCo `posco_square_round_tray_tp_real2sim_mujoco_v6`, con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), episodios redondos del conjunto compartido de entrenamiento (`meta/episodes.jsonl`, `real_episode`) y 10 layouts reales por tarea reservados para validación. Las cámaras son cabeza y muñeca activa (render MuJoCo).

## Capacidades

- Política de manipulación robótica de una sola tarea: recoger el round saggar con el brazo y la mano izquierdos y colocarlo en la bandeja izquierda.
- Predicción de acciones en espacio de efector final (`eef29`) con horizonte de 30 pasos.
- Consumo de observaciones multimodales: cámaras de cabeza y muñeca activa más estado propioceptivo (pose de palma y articulaciones de la mano).
- Recuperación de objetivos articulares mediante cinemática inversa (`rim_v6 IK`) en inferencia.
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo; el VLM base está congelado y no se expone como modelo de lenguaje general.

## Casos de uso

- Investigación en manipulación robótica real2sim: reproducir la tarea de colocación del round saggar en MuJoCo para evaluar la transferencia de políticas entrenadas con datos reales re-simulados.
- Evaluación de representaciones de acción `eef29` frente a alternativas (TP, MP, GRP): el propio nombre del checkpoint indica que forma parte de una comparativa entre espacios de acción para la misma tarea.
- Validación de pipelines de teleoperación a simulación: comprobar si los episodios reales del 12-09, re-proyectados al modelo MuJoCo v6, producen políticas que generalizan a los 10 layouts reales reservados.
- Control de brazo y mano izquierdos en brazos manipuladores con mano articulada de 20 grados de libertad, usando cinemática directa/inversa sobre el modelo `rim_v6 ffw_sh5`.
- Experimentación con ajuste fino de VLA con VLM congelado: sirve como referencia reproducible (semilla 42, 50.000 pasos, checkpoints cada 10.000) para estudiar el coste y el rendimiento de congelar el backbone visual-lenguaje.
- Base para entrenamiento posterior en tareas de pick-and-place sobre bandejas con piezas circulares, reutilizando la configuración `gr00t_ffw_sh5_posco_task_eef29_h30_config.py` y `modality.json`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 12,6 GB en safetensors; el modelo base se identifica como `nvidia/GR00T-N1.7-3B`, por lo que la inferencia en precisión completa requiere del orden de 6-8 GB de VRAM solo para pesos, más memoria para observaciones de cámara y estado. No se publican cifras oficiales de VRAM.
- GPU de entrenamiento documentada: una NVIDIA B200 para 50.000 pasos con batch 32. No se documenta el tiempo total de entrenamiento.
- No se indica si cabe en GPU de consumo (RTX 4090, etc.); por tamaño de pesos sería viable en GPUs de 24 GB en precisión reducida, pero no hay confirmación del autor.
- Opciones de despliegue: no documentadas. El ecosistema GR00T de NVIDIA suele usar PyTorch con checkpoints safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de política robótica.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-eef29-50k` | No disponible (base 3B) | No disponible | Política robótica de una tarea (round saggar) | No disponible | Hugging Face, 0 descargas |
| `nvidia/GR00T-N1.7-3B` | 3B (según nombre) | No disponible | VLA base para manipulación | No disponible en la información | Hugging Face (modelo base) |
| Otros checkpoints de la serie POSCO v6 (TP/MP/GRP) | No disponible | No disponible | Misma tarea, distinto espacio de acción | No disponible | No disponible en la información |

No se dispone de datos de rendimiento de ninguno de los comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación ni a otros objetos o bandejas fuera del round saggar y la bandeja izquierda.
- Entrenado sobre datos real2sim (episodios reales re-simulados en MuJoCo): el rendimiento en el robot real no está validado en la información disponible, y existe brecha sim-to-real.
- Licencia no publicada: no se puede asumir uso comercial ni redistribución; hay que consultar al autor y a la licencia del modelo base `nvidia/GR00T-N1.7-3B`.
- Sin descargas ni likes: no hay evidencia comunitaria de reproducibilidad ni de calidad del checkpoint.
- Depende de cinemática directa e inversa específicas (`rim_v6 ffw_sh5`, `rim_v6 IK`) y de una configuración concreta (`gr00t_ffw_sh5_posco_task_eef29_h30_config.py`, `modality.json`): cambios en el robot, en el modelo cinemático o en las cámaras invalidan la política.
- El VLM está congelado: no se puede consultar ni reutilizar como modelo de lenguaje; las capacidades lingüísticas del base no están expuestas.
- Riesgo de sobreajuste a los layouts de entrenamiento: solo 10 layouts reales por tarea quedan reservados para validación, lo que limita la estimación de generalización.
- No se documentan sesgos, idiomas ni comportamiento fuera de distribución; cualquier uso en producción requeriría evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-eef29-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
