# kiteml/V3-tray-pick-place-act

## Resumen

V3-tray-pick-place-act es una política de robótica basada en ACT (Action Chunking with Transformers) desarrollada por kiteml y publicada en Hugging Face bajo la librería LeRobot. El modelo se entrenó desde cero sobre el dataset `kiteml/so101-v3-tray-pick-place` para resolver una tarea concreta de pick and place sobre bandejas con un brazo robótico SO-101. No es un modelo de lenguaje: es un checkpoint de control robótico que mapea observaciones (estado articular y dos cámaras) a acciones de 6 dimensiones.

Con 51.668.614 parámetros totales y un tamaño de repositorio de 0,2 GB, es un modelo compacto pensado para ejecutarse en el bucle de control de un robot de bajo coste. Su relevancia radica en que ejemplifica el flujo actual de entrenamiento de políticas robóticas con LeRobot: dataset abierto, entrenamiento reproducible y checkpoint listo para inferencia con `get_policy_class("act")`. El autor no publica tasa de éxito ni licencia, lo que limita su uso en producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Entradas | `observation.state` (6), `observation.images.top` (3x480x640), `observation.images.gripper` (3x480x640) |
| Salida | `action` (6) |
| Pasos de entrenamiento | 30.000 |
| Batch size | 8 |
| Dataset | kiteml/so101-v3-tray-pick-place |
| Tamano del repo | 0,2 GB |
| Descargas / likes | 1 / 0 |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de imitación que predice bloques de acciones futuras en lugar de una sola acción por paso. Combina un backbone transformer con un codificador de visión para procesar las dos cámaras (`top` y `gripper`) y el estado articular de 6 dimensiones del brazo SO-101, y genera una secuencia de acciones de 6 dimensiones. El "chunking" de acciones reduce el error de composición acumulado típico de políticas que predicen paso a paso.

El entrenamiento se realizó desde cero (sin inicialización desde un checkpoint previo) durante 30.000 pasos con batch size 8 sobre el dataset `kiteml/so101-v3-tray-pick-place`. No se documenta en la información disponible el número de tokens, la composición del dataset, ni si hubo etapas de RLHF o DPO (en robótica por imitación, habitualmente no aplican). Tampoco se detalla si se usó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Control robótico de pick and place sobre bandejas con un brazo SO-101.
- Política de imitación que mapea estado articular (6D) y dos vistas de cámara (480x640 RGB) a acciones de 6D.
- Predicción de chunks de acciones (Action Chunking), lo que reduce el error acumulado en tareas de manipulación.
- Inferencia integrada con LeRobot mediante `get_policy_class("act")` y `make_pre_post_processors`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking mode) ni capacidades de audio.

## Casos de uso

- Automatización de pick and place en laboratorio: el modelo ejecuta la tarea de recoger y colocar objetos en bandejas con el brazo SO-101, usando las dos cámaras para localizar el objeto y el estado articular para planificar la acción.
- Reproducción de experimentos de imitación robótica: al estar entrenado sobre un dataset abierto y con un flujo LeRobot documentado, sirve como referencia para comparar políticas ACT frente a otras arquitecturas en la misma tarea.
- Base para fine-tuning en tareas similares: el checkpoint puede reentrenarse con nuevos datos de pick and place sobre bandejas para adaptar la política a variaciones de objetos, posiciones o iluminación.
- Validación de pipelines de control en bucle cerrado: permite probar la integración de LeRobot con el hardware SO-101 y medir latencia y estabilidad del bucle de control antes de escalar a tareas más complejas.
- Educación y prototipado en robótica de bajo coste: el tamaño compacto (0,2 GB, ~51,7 M de parámetros) permite ejecutar la política en equipos modestos junto a un brazo SO-101, útil en docencia y laboratorios con presupuesto limitado.
- Generación de datos sintéticos de evaluación: la política puede ejecutar rollouts en simulación o en hardware para generar trayectorias y comparar su comportamiento frente a políticas entrenadas con otros hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se publica tasa de éxito para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~51,7 M de parámetros y pesos en safetensors, el modelo es muy compacto y cabe holgadamente en GPUs de consumo, aunque no se detalla el consumo exacto.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero no hay datos oficiales.
- Cabe en consumer GPU: sí, por el tamaño del checkpoint (0,2 GB), aunque no se especifica una lista de GPUs validadas.
- Opciones de despliegue: LeRobot (librería oficial, con `get_policy_class("act")` y `make_pre_post_processors`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas ACT para brazos SO-101 o tareas de pick and place) con datos de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se publica tasa de éxito ni métricas de evaluación, por lo que no hay evidencia cuantitativa de su rendimiento en la tarea.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial o redistribución.
- El modelo está entrenado para una tarea y un hardware concretos (SO-101, bandejas, dataset `kiteml/so101-v3-tray-pick-place`); su generalización a otros objetos, posiciones o brazos no está documentada.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües, y no debe evaluarse con benchmarks de LLM.
- El dataset de entrenamiento tiene un número reducido de pasos (30.000) y batch size 8, lo que puede limitar la robustez ante variaciones de iluminación, fondo o posición de los objetos.
- No se documentan sesgos, riesgos de alucinación (no aplican en el sentido de LLM) ni restricciones de contexto o idioma.
- Para producción, es necesario validar la política en el hardware real y considerar riesgos de seguridad propios de la robótica (colisiones, fallos de agarre, paradas de emergencia).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kiteml/V3-tray-pick-place-act
- Dataset: https://huggingface.co/datasets/kiteml/so101-v3-tray-pick-place
- Paper ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Repositorio kite-ml/open-source-bio-lab: https://github.com/kite-ml/open-source-bio-lab
- Documentación de entrenamiento de Kite: https://docs.kiteml.com/platform-api/training-runs
- Sitio de Kite: https://kiteml.com
