# learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k

## Resumen

El repositorio `learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k` contiene un checkpoint de una política de robot de una sola tarea, entrenada sobre la base del modelo GR00T N1.7 (familia de modelos de visión-lenguaje-acción de NVIDIA para manipulación robótica). El objetivo concreto es la tarea "square saggar" (colocar una bandeja cuadrada en la bandeja correcta) con el brazo y la mano derechos, en el entorno de simulación real2sim MuJoCo denominado POSCO v6.

El entrenamiento se realizó con episodios generados mediante planificación de movimiento (motion planning) dentro de un modelo MuJoCo real2sim construido a partir de los mismos layouts reales y estados iniciales reales, con cada mano planificada por su propio brazo. El dataset corresponde a `posco_square_round_tray_mp_real2sim_mujoco_v6`, con layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) y 10 layouts reales por tarea reservados para evaluación. Las cámaras de entrada son la cámara de cabeza y la muñeca del brazo activo (render MuJoCo).

Se trata de un artefacto de investigación de un autor individual (`learner1119`), con 0 descargas y 0 likes en el momento de la consulta, sin model card completa ni licencia declarada. Su relevancia es acotada: sirve como referencia de un pipeline de entrenamiento sim-a-real para políticas de manipulación, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (checkpoint de política robótica basado en GR00T N1.7; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de acción robótica, no de texto) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 42,9 GB |
| Espacio de estado / acción | 27 articulaciones (`joint27`), según el nombre del checkpoint |
| Entrenamiento | Semilla 43, 50.000 pasos, checkpoint cada 10.000 pasos, una NVIDIA B200 |
| Cámaras de entrada | Cabeza + muñeca del brazo activo (render MuJoCo) |
| Dataset | `posco_square_round_tray_mp_real2sim_mujoco_v6`, layouts v6, 10 layouts reales reservados por tarea |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo más allá de identificarlo como un checkpoint GR00T N1.7 con espacio de acción de 27 articulaciones (`joint27`). GR00T N1.7 es, por el contexto de la familia, un modelo de visión-lenguaje-acción (VLA) para robots, pero no se aportan en la información disponible detalles sobre el backbone, el número de parámetros, el mecanismo de atención ni la composición exacta del dataset.

El entrenamiento se realizó con 50.000 pasos (semilla 43), guardando un checkpoint cada 10.000 pasos, sobre una única NVIDIA B200. Los datos provienen de episodios planificados por movimiento en un modelo MuJoCo real2sim construido a partir de layouts reales y estados iniciales reales; cada mano se planifica con su propio brazo. Se reservaron 10 layouts reales por tarea para evaluación. No se menciona uso de RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Política de manipulación robótica de una sola tarea: colocar la bandeja cuadrada (square saggar) en la bandeja correcta con el brazo y la mano derechos.
- Control de 27 articulaciones (`joint27`) en el espacio de acción.
- Entrada multimodal basada en visión: cámara de cabeza y cámara de muñeca del brazo activo (render MuJoCo).
- Entrenada en simulación real2sim (MuJoCo) a partir de layouts y estados iniciales reales.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modo de pensamiento.

## Casos de uso

- Evaluación de pipelines sim-a-real en manipulación: el checkpoint permite medir la transferencia de políticas entrenadas en MuJoCo real2sim a los 10 layouts reales reservados por tarea, comparando el éxito de la política frente a los datos de planificación.
- Referencia para entrenamiento de políticas de una sola tarea: sirve como línea base reproducible (semilla 43, 50.000 pasos, checkpoint cada 10.000) para comparar variantes de dataset (TP vs MP vs GRP) en la misma tarea.
- Estudio de planificación de movimiento por brazo: al haberse planificado cada mano con su propio brazo, el checkpoint es útil para analizar cómo afecta esa descomposición al rendimiento de la política final.
- Depuración de espacios de acción de 27 articulaciones: el formato `joint27` permite integrar el checkpoint en entornos de simulación con ese espacio articular para validar control de bajo nivel.
- Investigación académica sobre VLA en tareas de pick-and-place: como artefacto de un autor individual con documentación mínima, es adecuado para experimentos exploratorios, no para producción.
- Reproducción de experimentos de layout: los layouts v6 (`layout_real_v6.json`, sha256 `961b7a1b...`) permiten reconstruir las condiciones de entrenamiento y evaluar la sensibilidad a cambios de layout.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 42,9 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM dependerá del número de parámetros y del tipo de precisión, datos no publicados.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una NVIDIA B200, lo que sugiere que la inferencia puede requerir hardware de centro de datos, pero no se especifica.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni frameworks de robótica).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas de una sola tarea sobre GR00T N1.7) ni datos de rendimiento para establecer una comparación.

## Limitaciones y advertencias

- Modelo de una sola tarea y un solo brazo (derecho): no generaliza a otras tareas ni a manipulación bimanual.
- Entrenado íntegramente en simulación real2sim (MuJoCo); el rendimiento en el mundo real no está documentado en la información disponible.
- Licencia no declarada: no se puede asumir uso comercial permitido; hay que contactar con el autor antes de cualquier uso productivo.
- Sin model card completa: faltan arquitectura, número de parámetros, dataset detallado y métricas de evaluación.
- Repositorio con 0 descargas y 0 likes y autor individual: sin evidencia de validación por la comunidad.
- Riesgo de sobreajuste a los layouts v6 y a los estados iniciales reales usados en el entrenamiento; solo 10 layouts reales por tarea quedaron reservados para evaluación.
- Tamaño del repositorio (42,9 GB) y entrenamiento en B200: posibles requisitos de hardware elevados no cuantificados.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el modelo no es de texto; las advertencias aplicables son las de robustez y transferencia sim-a-real.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-s43-50k
