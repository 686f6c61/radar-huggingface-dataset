# learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacphys-square-joint27-50k

## Resumen

`gr00t-n1.7-posco-r2s-v6-tp-isaacphys-square-joint27-50k` es un checkpoint de política robótica de una sola tarea derivado del modelo fundacional `nvidia/GR00T-N1.7-3B` (3.000 millones de parámetros). Lo publica el usuario `learner1119` en Hugging Face y está especializado en una tarea concreta de manipulación: colocar el "square saggar" (una bandeja cuadrada) con el brazo y la mano derechos sobre la bandeja derecha.

El entrenamiento combina datos de teleoperación real (episodios del 12-09) replicados en un modelo MuJoCo real2sim, reejecutados en Isaac Sim PhysX y renderizados en Isaac Lab con aleatorización de dominio (domain randomization). La acción se expresa como objetivos absolutos de articulación en un espacio `joint27` (7 articulaciones del brazo + 20 de la mano) con un horizonte de acción de 30 pasos.

Su relevancia radica en que documenta un flujo completo de real2sim2real para políticas de manipulación bimanual/una mano con el backbone GR00T N1.7, mostrando la configuración exacta (fichero de config, `modality.json`, semilla 42, 50.000 pasos, batch 32, VLM congelado) para reproducir el entrenamiento en una única NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (backbone VLM congelado + cabeza de política de acción; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 3B (según `nvidia/GR00T-N1.7-3B`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje conversacional; es una política de robótica) |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 42,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `nvidia/GR00T-N1.7-3B`, un modelo fundacional para robótica de tipo VLM + política de acción. En este checkpoint el VLM se mantiene congelado y solo se entrena la cabeza de política. La acción se representa en un espacio de 27 articulaciones (`joint27`: 7 del brazo operativo + 20 de la mano) como objetivos absolutos de articulación, con horizonte de acción de 30 pasos. Las cámaras de entrada son la de cabeza y la de la muñeca operativa, renderizadas con domain randomization en Isaac Lab.

El dataset de entrenamiento (`TP_Isaac_DR v6`) se construye a partir de episodios reales de teleoperación del 12-09, replicados en un modelo MuJoCo real2sim (`posco_square_round_tray_tp_real2sim_isaacphys_dr_v6`), con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`), reejecutados en Isaac Sim PhysX para obtener estados y poses de objetos, y renderizados en Isaac Lab con aleatorización de dominio. La acción es idéntica a la de los datos MuJoCo v6. Se incluyen además los episodios cuadrados de los layouts compartidos de entrenamiento (`meta/episodes.jsonl real_episode`), con 10 layouts reales por tarea reservados para validación. No se indica en la información disponible si hubo RLHF/DPO ni el número total de tokens o episodios.

Hiperparámetros de entrenamiento: learning rate 1e-4, batch 32, semilla 42, 50.000 pasos con un checkpoint cada 10.000, entrenado en una única NVIDIA B200. Ficheros de configuración: `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json` (ubicado en `meta/` del dataset).

## Capacidades

- Política de manipulación robótica de una sola tarea: colocar el square saggar con el brazo y la mano derechos sobre la bandeja derecha.
- Control de 27 articulaciones (7 del brazo + 20 de la mano) mediante objetivos absolutos de articulación.
- Horizonte de acción de 30 pasos, adecuado para planificación de movimiento a corto plazo.
- Entrada multimodal de visión: cámara de cabeza y cámara de muñeca operativa.
- Generalización a variaciones de layout y apariencia gracias al domain randomization aplicado en Isaac Lab.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling ni agentes; el VLM está congelado y actúa como extractor de representaciones.

## Casos de uso

- Automatización de tareas de pick-and-place en laboratorio: el modelo ejecuta la colocación del square saggar sobre la bandeja derecha a partir de las observaciones de las cámaras de cabeza y muñeca, sirviendo como política de referencia para comparar flujos real2sim2real.
- Validación de pipelines real2sim: al haberse entrenado con datos MuJoCo reejecutados en Isaac Sim PhysX, el checkpoint permite medir la brecha entre simulación y realidad en una tarea concreta antes de escalar a otras tareas.
- Benchmark de políticas de manipulación con mano articulada: el espacio `joint27` con 20 articulaciones de mano lo convierte en un caso de prueba exigente para evaluar control fino de dedos en tareas de agarre y colocación.
- Investigación en domain randomization: el checkpoint documenta la configuración exacta (layouts v6, SHA-256 del fichero de layouts, semilla 42) para reproducir experimentos sobre el efecto de la aleatorización visual y física en la transferencia.
- Base para fine-tuning en tareas relacionadas: al ser un checkpoint de GR00T N1.7 con VLM congelado, puede reutilizarse como inicialización para otras tareas de manipulación con el mismo espacio de acción `joint27`.
- Evaluación de robustez ante cambios de layout: los 10 layouts reales reservados por tarea permiten medir la generalización fuera de distribución del modelo en condiciones reales.
- Integración en entornos de simulación para pruebas de regresión: el checkpoint puede cargarse en Isaac Lab o MuJoCo para validar que cambios en el entorno no degradan el rendimiento de la política antes de desplegarla en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 42,9 GB en safetensors, por lo que la carga completa en memoria requiere del orden de 43 GB de VRAM/RAM; no se dispone de datos de cuantización publicados para reducir este requisito.
- GPU de entrenamiento documentada: una única NVIDIA B200 (50.000 pasos, batch 32).
- GPU recomendadas para inferencia: no disponibles en la información proporcionada; por el tamaño de pesos (3B parámetros del backbone más cabeza de política), cabría esperar viabilidad en GPUs de gama alta con al menos 48 GB de VRAM en precisión completa, pero no se confirma en la model card.
- Compatibilidad con GPU de consumo: no disponible; no se documenta si cabe en RTX 4090 u otras.
- Opciones de despliegue: no se documentan en la información disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo es una política de robótica, no un LLM de chat).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacphys-square-joint27-50k` | 3B (backbone GR00T N1.7) | no disponible | Política de manipulación de una tarea (square saggar) | no disponible | Hugging Face, 0 descargas, 0 likes |
| `nvidia/GR00T-N1.7-3B` | 3B | no disponible | Modelo fundacional de robótica (base del anterior) | no disponible en la información proporcionada | Hugging Face (referenciado en la model card) |
| Otras políticas derivadas de GR00T N1.7 | no disponible | no disponible | Manipulación robótica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola tarea: solo está entrenado para colocar el square saggar con el brazo y la mano derechos sobre la bandeja derecha; no generaliza a otras tareas sin fine-tuning.
- Licencia no especificada: no se indica la licencia del checkpoint ni la del modelo base en la información disponible, por lo que el uso comercial queda sin aclarar y debe verificarse antes de cualquier despliegue.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas; no hay evidencia externa de validación por la comunidad.
- Dependencia de la configuración de entrenamiento: el rendimiento está ligado a `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y `modality.json`; usar otra configuración de espacio de acción o de cámaras puede invalidar la política.
- Riesgo de brecha sim2real: aunque se usan datos reales de teleoperación y domain randomization, el entrenamiento se realiza en simulación (MuJoCo/Isaac), por lo que el comportamiento en hardware real puede degradarse.
- Sin benchmarks publicados: no hay métricas de éxito de la tarea ni comparaciones con otras políticas, lo que impide evaluar su rendimiento de forma objetiva.
- Tamaño del repositorio elevado (42,9 GB): dificulta la descarga, el almacenamiento y la carga en equipos con recursos limitados.
- No es un modelo de lenguaje: no debe esperarse generación de texto, razonamiento lingüístico ni soporte multilingüe; el VLM está congelado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-tp-isaacphys-square-joint27-50k
- Modelo base referenciado: https://huggingface.co/nvidia/GR00T-N1.7-3B
