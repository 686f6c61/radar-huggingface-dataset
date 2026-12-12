# learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-50k

## Resumen

El modelo `learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-50k` es un fine-tuning de política robótica de una sola tarea sobre la base GR00T N1.7 de 3B parámetros de NVIDIA (referencia `nvidia/GR00T-N1.7-3B`). Lo publica el usuario `learner1119` en Hugging Face y está orientado a una tarea industrial concreta: coger con el brazo y la mano derechos una saggar (bandeja/crisol) cuadrada y depositarla en la bandeja derecha, en el contexto de un caso POSCO (v6) que compara tres modalidades de ejecución (TP, MP y GRP).

Se trata de un modelo de robótica de manipulación, no de un LLM conversacional. Usa la arquitectura de GR00T N1.7 con un VLM congelado como backbone de percepción y un cabezal de acciones que predice 30 pasos de horizonte en el espacio de articulaciones (`joint27`: 7 articulaciones del brazo activo más 20 de la mano activa, con objetivos absolutos de articulación). El entrenamiento se realizó sobre episodios de planificación de movimiento en un modelo MuJoCo de real2sim, derivados de layouts y estados iniciales reales.

Es relevante porque ejemplifica el flujo de trabajo actual de adaptación de modelos fundacionales de robótica a tareas de fábrica mediante real2sim y fine-tuning supervisado: 50.000 pasos, batch 32, learning rate 1e-4, VLM congelado, una sola NVIDIA B200 y checkpoints cada 10.000 pasos. El repositorio ocupa 12,6 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 (base `nvidia/GR00T-N1.7-3B`): VLM congelado + cabezal de acciones tipo flow/diffusion sobre espacio de articulaciones |
| Parametros totales | 3B (modelo base GR00T N1.7-3B); no se especifica el numero de parametros entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; horizonte de accion = 30 pasos) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje de proposito general; el backbone VLM subyacente soporta lenguaje, pero la politica esta especializada en una tarea) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,6 GB |
| Espacio de estado/accion | joint27 (7 articulaciones brazo + 20 mano, objetivos absolutos) |
| Horizonte de accion | 30 |
| Camaras de entrada | cabeza + muneca activa (render MuJoCo) |
| Pasos de entrenamiento | 50.000 (checkpoint cada 10.000) |
| Hardware de entrenamiento | 1x NVIDIA B200 |
| Semilla | 42 |

## Arquitectura y entrenamiento

El modelo parte de GR00T N1.7-3B de NVIDIA, un modelo fundacional de robótica que combina un backbone VLM (congelado durante el fine-tuning) con un cabezal de generación de acciones. En este caso el cabezal predice trayectorias de 30 pasos en el espacio de articulaciones (`joint27`), con objetivos absolutos de posición para las 7 articulaciones del brazo activo y las 20 de la mano activa. Las entradas visuales provienen de dos cámaras: la de cabeza y la de la muñeca del brazo que ejecuta la manipulación, renderizadas desde MuJoCo.

El entrenamiento se realizó sobre el dataset `posco_square_round_tray_mp_real2sim_mujoco_v6`, compuesto por episodios generados mediante planificación de movimiento en un modelo MuJoCo de real2sim, construidos a partir de layouts y estados iniciales reales. La configuración usa `gr00t_ffw_sh5_posco_task_joint27_h30_config.py` y un `modality.json` insertado en `meta/` del dataset. Se reservaron 10 layouts reales por tarea como conjunto de validación. Hiperparámetros: learning rate 1e-4, batch 32, VLM congelado, 50.000 pasos, semilla 42. No se documenta el número total de tokens ni la composición exacta del dataset más allá de la descripción de los episodios.

## Capacidades

- Manipulación robótica de una sola tarea: coger una saggar cuadrada con el brazo y mano derechos y colocarla en la bandeja derecha.
- Predicción de acciones en espacio de articulaciones (`joint27`) con horizonte de 30 pasos y objetivos absolutos.
- Percepción multimodal a partir de dos cámaras (cabeza y muñeca activa) renderizadas en MuJoCo.
- Condicionamiento por estado de articulaciones y por layout/estado inicial (v6 layouts, `layout_real_v6.json`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, visión genérica, audio ni capacidades multilingües de propósito general.
- No se documenta razonamiento simbólico, código ni matemáticas; el backbone VLM está congelado y la política está especializada.

## Casos de uso

- Automatización de una celda de manipulación en fábrica: el modelo ejecuta la secuencia de pick-and-place de la saggar cuadrada sobre la bandeja derecha con el brazo derecho, adecuado porque está entrenado exactamente sobre esa tarea y esos layouts.
- Evaluación de estrategias de planificación (TP vs MP vs GRP): sirve como política de referencia para comparar modalidades de generación de episodios en el pipeline POSCO v6.
- Validación de pipelines real2sim: permite comprobar en MuJoCo si los episodios planificados se traducen en políticas que generalizan a los 10 layouts reales reservados.
- Prototipado de control articular de bajo nivel: al predecir objetivos absolutos de 27 articulaciones con horizonte 30, se integra en un bucle de control que envía consignas al brazo y la mano.
- Investigación en adaptación de modelos fundacionales de robótica: ejemplo reproducible de fine-tuning de GR00T N1.7 con VLM congelado, útil para estudiar el efecto del número de pasos y del tamaño del dataset.
- Benchmark interno de manipulación diestra: la tarea exige coordinar brazo y mano de 20 articulaciones, por lo que sirve para medir la calidad de la política en manipulación fina.
- No se recomienda su uso fuera de la tarea y el entorno descritos; no es un modelo de propósito general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de éxito, tasas de acierto ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 12,6 GB en safetensors, lo que sugiere que en bf16 el modelo completo ronda los 6-7B equivalentes en disco (incluyendo posibles estados de optimizador u otros artefactos). Para el backbone de 3B en bf16 se necesitan aproximadamente 6-8 GB solo para pesos, más memoria para activaciones y renderizado MuJoCo.
- GPU recomendadas: el entrenamiento se hizo en una NVIDIA B200; para inferencia se recomienda al menos una GPU con 16-24 GB (A100, H100, L40S, RTX 4090) para acomodar el modelo y el simulador.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 (24 GB) y posiblemente en RTX 4080/4070 Ti con cuantización, aunque no se documenta soporte de cuantización.
- Opciones de despliegue: no se documentan; al ser un modelo de robótica con cabezal de acciones, el despliegue típico sería mediante el stack de GR00T/Isaac de NVIDIA y un simulador MuJoCo, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t-n1.7-posco-r2s-v6-mp-square-joint27-50k (este) | 3B (base) | Horizonte de accion 30 | Pick-and-place de saggar cuadrada (POSCO v6) | no disponible | Hugging Face, 0 descargas |
| nvidia/GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robotica generalista | no disponible en la informacion | Hugging Face (NVIDIA) |
| Otras variantes POSCO del mismo autor | no disponible | no disponible | Variantes TP/MP/GRP de la misma tarea | no disponible | no disponible |

No se dispone de datos cuantitativos de rendimiento para establecer una comparación numérica con alternativas.

## Limitaciones y advertencias

- Modelo de una sola tarea: no generaliza a otras tareas, objetos, brazos ni entornos distintos de los descritos.
- Entrenado principalmente sobre episodios de planificación de movimiento en MuJoCo (real2sim); la brecha sim-a-real puede degradar el rendimiento en el robot físico.
- Solo se reservaron 10 layouts reales por tarea para validación; el riesgo de sobreajuste a los layouts de entrenamiento no se cuantifica.
- No se documentan sesgos, pero al ser una política especializada no aplican las categorías habituales de sesgo de LLM; sí puede heredar sesgos del backbone VLM congelado.
- Riesgo de alucinación en el sentido de acciones no válidas o inseguras: no hay garantías de seguridad documentadas para operar en un robot real.
- Licencia no disponible: no se puede confirmar el uso comercial; la licencia del modelo base de NVIDIA debe verificarse por separado.
- Idiomas no disponibles: no es un modelo de lenguaje de propósito general.
- Sin métricas de éxito publicadas: no se puede evaluar su calidad objetiva frente a alternativas.
- Repositorio con 0 descargas y 0 likes: sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/gr00t-n1.7-posco-r2s-v6-mp-square-joint27-50k
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios ni demos adicionales.
