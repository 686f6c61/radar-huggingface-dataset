# learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s43-50k

## Resumen

El modelo `learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s43-50k` es un ajuste fino de política robótica de una sola tarea sobre la base GR00T N1.7 de NVIDIA (identificada en la model card como `nvidia/GR00T-N1.7-3B`). Lo desarrolla el usuario `learner1119` y resuelve una tarea muy concreta de manipulación bimanual: con el brazo y la mano izquierdos, coger una saggar redonda y colocarla en la bandeja izquierda. No es un modelo de lenguaje general, sino un modelo visomotor que mapea observaciones (cámaras de cabeza y muñeca) y estado articular a acciones articulares absolutas.

La arquitectura subyacente es GR00T N1.7, un modelo de tipo vision-language-action (VLA) con backbone VLM congelado durante el entrenamiento y una cabeza de acción con horizonte de 30 pasos. El espacio de acción y estado es `joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con objetivos articulares absolutos. El entrenamiento se realizó sobre episodios de planificación de movimiento en MuJoCo (real2sim) derivados de layouts reales v6, con 50.000 pasos, semilla 43 y checkpoints cada 10.000 pasos en una NVIDIA B200.

Su relevancia es acotada pero clara: documenta un flujo de real2sim para entrenar políticas de manipulación fina (incluye 20 grados de libertad de mano) y sirve como referencia reproducible de cómo ajustar GR00T N1.7 para una tarea industrial concreta (POSCO v6). El repositorio pesa 12,6 GB y no tiene descargas ni likes, por lo que es un artefacto de investigación más que un modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (VLA con backbone VLM congelado y cabeza de acción; base `nvidia/GR00T-N1.7-3B`) |
| Parametros totales | 3B (según la base GR00T-N1.7-3B; no se detalla el desglose del ajuste) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 30 pasos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visomotor, no de texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Espacio de estado/acción | joint27 (7 articulaciones de brazo + 20 de mano, objetivos absolutos) |
| Entradas | cámaras de cabeza y muñeca activa (render MuJoCo) + estado articular |
| Semilla / pasos | seed 43; 50.000 pasos; checkpoint cada 10.000 |
| Hardware de entrenamiento | 1x NVIDIA B200 |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B, un VLA que combina un backbone de visión-lenguaje con un módulo de generación de acciones. En este ajuste el VLM se mantiene congelado y solo se entrena la parte de acción, con un horizonte de 30 pasos y objetivos articulares absolutos en el espacio `joint27`. La configuración usada es `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` junto con un `modality.json` colocado en el directorio `meta/` del dataset.

Los datos provienen de `posco_square_round_tray_mp_real2sim_mujoco_v6`: episodios planificados por movimiento en un modelo MuJoCo real2sim construido a partir de layouts reales v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), donde cada mano se planifica con su propio brazo. Se incluyen además los episodios redondos de los layouts compartidos de entrenamiento (`meta/episodes.jsonl`, `real_episode`). Se reservan 10 layouts reales por tarea como conjunto de evaluación. El entrenamiento usó learning rate 1e-4, batch 32, semilla 43 y 50.000 pasos en una B200. No se documentan fases de RLHF/DPO ni decodificación especulativa.

## Capacidades

- Manipulación robótica de una sola tarea: coger una saggar redonda con brazo y mano izquierdos y depositarla en la bandeja izquierda.
- Control articular absoluto de 27 grados de libertad (7 de brazo + 20 de mano).
- Política visomotora que consume imágenes de cámara de cabeza y muñeca activa junto con el estado articular.
- Generación de secuencias de acción con horizonte de 30 pasos.
- Entrenamiento en real2sim (MuJoCo) con evaluación sobre layouts reales reservados.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Automatización de una celda de manipulación concreta: el modelo ejecuta la secuencia de recogida y colocación de la saggar redonda en la bandeja izquierda, adecuado porque fue entrenado exactamente para ese layout y esa tarea.
- Validación de pipelines real2sim: sirve para comprobar si una política entrenada en MuJoCo con layouts v6 transfiere a los 10 layouts reales reservados, midiendo la brecha sim-to-real.
- Investigación en manipulación fina con mano articulada: al cubrir 20 grados de libertad de mano, permite estudiar el control de dedos en tareas de agarre y colocación.
- Base para ajustes posteriores de una tarea: el checkpoint y la configuración (`joint27`, horizonte 30) pueden reutilizarse como punto de partida para variantes de la misma celda POSCO.
- Reproducción de experimentos: la semilla 43, el número de pasos y los checkpoints cada 10.000 permiten replicar el entrenamiento y comparar curvas.
- Evaluación de robustez ante cambios de layout: los 10 layouts reales reservados por tarea permiten medir degradación al variar posiciones de bandeja y saggar.
- Docencia o demostración de flujos GR00T N1.7: ejemplo completo de configuración de modalidad, dataset y entrenamiento en una GPU B200.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo pesa 12,6 GB en safetensors, lo que da una cota inferior orientativa para cargar los pesos en precisión original.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA B200; para inferencia se desconoce la GPU mínima validada.
- Cabe en GPU de consumo: no disponible (no se documenta cuantización ni requisitos reducidos).
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser una política VLA, el despliegue típico sería el runtime de GR00T, no documentado aquí).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s43-50k | 3B (base) | horizonte de acción 30 | Una tarea POSCO v6 (saggar redonda) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | VLA general base | no disponible en la información | Hugging Face (modelo base) |
| Otras políticas VLA de manipulación | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos o layouts fuera de los contemplados en POSCO v6.
- Entrenado principalmente en real2sim (MuJoCo); el rendimiento real depende de la fidelidad del modelo y de los 10 layouts reservados, cuyo resultado no se publica.
- Sin métricas de éxito, benchmarks ni curvas de evaluación en la información disponible.
- Licencia no especificada: no se puede confirmar el uso comercial; la licencia de la base GR00T N1.7-3B debe verificarse por separado.
- Riesgo de sobreajuste a los layouts de entrenamiento y a las condiciones de iluminación y cámara del simulador.
- Sin información sobre sesgos, alucinación (en el sentido de acciones no válidas) ni límites de contexto.
- Repositorio sin descargas ni likes: no hay evidencia de validación por terceros.
- Dependencia de la configuración exacta (`modality.json`, `joint27`, horizonte 30) para reproducir el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-round-joint27-s43-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
