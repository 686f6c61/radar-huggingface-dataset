# learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-joint27-50k

## Resumen

El modelo `gr00t-n1.7-posco-r2s-v6-tp-round-joint27-50k` es un fine-tuning de política robótica de una sola tarea sobre la base NVIDIA GR00T N1.7-3B, publicado por el usuario learner1119 en Hugging Face. No se trata de un modelo de lenguaje general, sino de un checkpoint de control motor entrenado para ejecutar una tarea concreta: coger con el brazo y la mano izquierdos el saggar redondo (un recipiente metalúrgico) y depositarlo en la bandeja izquierda. El prefijo del nombre indica el contexto POSCO v6 y la comparación entre configuraciones TP, MP y GRP.

El modelo parte de GR00T N1.7, un modelo fundacional visión-lenguaje-acción de NVIDIA de aproximadamente 3.000 millones de parámetros con el VLM congelado durante el ajuste. La política emite acciones en el espacio `joint27`, correspondiente a los 7 joints del brazo de trabajo más los 20 joints de la mano de trabajo, como objetivos articulares absolutos, con un horizonte de acción de 30 pasos. El entrenamiento se realizó durante 50.000 pasos con learning rate 1e-4, batch de 32 y semilla 42 sobre una única GPU NVIDIA B200.

Su relevancia es acotada y muy específica: sirve como artefacto reproducible de un experimento de sim-to-real en robótica manipulativa, no como modelo de propósito general. El repositorio ocupa 12,6 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta. La model card está redactada en inglés y describe únicamente el pipeline de datos y entrenamiento, sin resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional visión-lenguaje-acción GR00T N1.7 (base nvidia/GR00T-N1.7-3B), VLM congelado durante el fine-tuning |
| Parametros totales | Aproximadamente 3.000 millones (heredados de la base, según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Horizonte de accion | 30 pasos |
| Espacio de accion | joint27: 7 joints del brazo de trabajo + 20 joints de la mano de trabajo, objetivos absolutos |
| Tamano del repositorio | 12,6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de la política GR00T N1.7-3B de NVIDIA, una arquitectura visión-lenguaje-acción que combina un backbone VLM con un cabezal de generación de acciones. Durante el ajuste el VLM permaneció congelado, de modo que el entrenamiento se concentró en el módulo de acción. La configuración utilizada se denomina `gr00t_ffw_sh5_posco_task_joint27_h30_config.py`, acompañada de un `modality.json` colocado en el directorio `meta/` del dataset, y el entrenamiento se ejecutó con horizonte de acción 30, learning rate 1e-4, batch de 32 y semilla 42 durante 50.000 pasos, guardando un checkpoint cada 10.000 pasos, todo ello en una NVIDIA B200.

Los datos proceden del conjunto TP_MuJoCo v6: los episodios de teleoperación real del 12-09 reproducidos en el modelo MuJoCo real2sim `posco_square_round_tray_tp_real2sim_mujoco_v6`, con layouts v6 (fichero `layout_real_v6.json`, sha256 961b7a1b..., que incluye bandejas y el saggar recogido en el marco del brazo), más los episodios redondos de los layouts de entrenamiento compartidos (`meta/episodes.jsonl`, campo `real_episode`). Se reservaron 10 layouts reales por tarea como conjunto de retención. Las cámaras de entrada son la de cabeza y la de la muñeca activa, ambas renderizadas en MuJoCo. No se documenta en la información disponible el número de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación de una sola tarea: coger el saggar redondo con el brazo y la mano izquierdos y colocarlo en la bandeja izquierda.
- Generación de acciones articulares absolutas en el espacio joint27 (7 joints de brazo más 20 de mano).
- Política multi-paso con horizonte de acción de 30 pasos.
- Entrada visual multimodal mediante dos cámaras (cabeza y muñeca activa).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo; al ser un modelo de política robótica, estas capacidades no aplican en el sentido habitual.
- No se documenta modo de razonamiento ni etiquetas think en la información disponible.

## Casos de uso

- Automatización de una celda de manipulación POSCO: el modelo ejecuta de forma autónoma la secuencia de recogida y depósito del saggar redondo en la bandeja izquierda, sustituyendo la teleoperación por una política entrenada en real2sim.
- Evaluación de sim-to-real: sirve para medir la brecha entre el entrenamiento en MuJoCo real2sim v6 y la ejecución en el entorno real con los 10 layouts retenidos por tarea.
- Comparación de configuraciones TP, MP y GRP: al formar parte de una familia de experimentos (v6 TP vs MP vs GRP), permite contrastar el rendimiento de cada variante sobre la misma tarea y los mismos layouts.
- Reproducción de experimentos de fine-tuning de GR00T N1.7: la model card detalla configuración, hiperparámetros y dataset, lo que facilita replicar el entrenamiento sobre una B200.
- Base para nuevos fine-tunings de una sola tarea: el checkpoint puede reutilizarse como inicialización para tareas de manipulación similares con el mismo espacio joint27 y horizonte 30.
- Validación de pipelines de datos real2sim: el uso de layouts versionados con sha256 y de episodios de teleoperación reproducidos permite auditar la trazabilidad del conjunto de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio pesa 12,6 GB en safetensors, lo que da una referencia del orden de magnitud de los pesos en precisión de entrenamiento.
- GPU de entrenamiento documentada: una NVIDIA B200.
- GPU recomendadas para inferencia: no disponible.
- ¿Cabe en GPU de consumo? No disponible; no se documenta cuantización ni requisitos de memoria en inferencia.
- Opciones de despliegue: no disponible; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son el stack habitual para políticas robóticas de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-tp-round-joint27-50k | ~3.000 M (base) | no disponible | Política de una tarea (saggar redondo a bandeja) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | ~3.000 M | no disponible | Modelo fundacional visión-lenguaje-acción | no disponible en esta ficha | Hugging Face (modelo base) |
| Variantes v6 MP y GRP del mismo autor | ~3.000 M (base) | no disponible | Misma tarea, distinta configuración | no disponible | No confirmada en la información disponible |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas de manipulación distintas de la recogida y depósito del saggar redondo en la bandeja izquierda.
- Entrenado principalmente sobre datos real2sim (MuJoCo), por lo que existe riesgo de brecha sim-to-real no cuantificada en la información disponible.
- Solo se documentan 10 layouts reales retenidos por tarea; el conjunto de evaluación es reducido.
- Sin descargas ni likes registrados: no hay evidencia de validación por parte de la comunidad.
- Licencia no especificada: no puede confirmarse el uso comercial; debe consultarse al autor antes de cualquier despliegue en producción.
- Idiomas no aplicables o no disponibles; el modelo no es un modelo de lenguaje.
- No se documentan sesgos, tasas de alucinación ni métricas de robustez; al ser una política motora, los riesgos relevantes son de seguridad física en la celda robótica.
- El VLM permaneció congelado durante el entrenamiento, lo que limita la adaptación de la comprensión visual a dominios distintos del dataset v6.
- Fecha de creación del repositorio en 2026-12-12 según los metadatos; verificar la vigencia de los artefactos antes de reutilizarlos.

## Enlaces

- [Hugging Face: learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-joint27-50k](https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-round-joint27-50k)
- Modelo base citado en la model card: nvidia/GR00T-N1.7-3B (enlace no proporcionado en la información disponible)
- Dataset citado: posco_square_round_tray_tp_real2sim_mujoco_v6 (enlace no proporcionado en la información disponible)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la búsqueda web realizada.
