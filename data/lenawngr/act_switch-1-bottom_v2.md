# lenawngr/ACT_switch-1-bottom_v2

## Resumen

El modelo `lenawngr/ACT_switch-1-bottom_v2` es una política de aprendizaje por imitación basada en la arquitectura ACT (Action Chunking with Transformers), desarrollada por el usuario `lenawngr` y publicada en Hugging Face bajo licencia Apache 2.0. Está entrenado con el framework LeRobot de Hugging Face y el dataset `lenawngr/SWITCH-1-bottom`, que contiene demostraciones teleoperadas de un brazo robótico SO-100 realizando una tarea de manipulación de un interruptor en su parte inferior. El modelo predice secuencias de acciones (chunks) en lugar de pasos individuales, lo que mejora la estabilidad y el éxito en tareas de control continuo.

Con 51,6 millones de parámetros, este modelo es ligero y está pensado para ejecutarse en tiempo real sobre hardware de gama media, incluida una GPU de consumo. Su relevancia radica en que demuestra cómo se puede aplicar ACT a tareas de manipulación fina con datos de demostración limitados, y su publicación en el Hub facilita su reproducción y evaluación mediante LeRobot. No se dispone de información sobre el contexto de entrada (observaciones visuales o de estado) ni sobre el proceso de entrenamiento detallado.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) |
| Parametros totales | 51.602.054 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (el modelo procesa observaciones de estado y acciones, no texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizacion publicada) |
| Idiomas soportados | no disponible (modelo de robotica, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
ACT (Action Chunking with Transformers) es una arquitectura de transformador que combina un codificador de vision (tipicamente un ResNet preentrenado) con un decodificador basado en transformers. En lugar de predecir una unica accion por paso, el modelo genera un "chunk" de acciones (por ejemplo, 50 o 100 pasos futuros) de forma autoregresiva. Esto reduce la acumulacion de errores y mejora la estabilidad en tareas de manipulacion. El entrenamiento se realiza mediante imitacion directa sobre datos teleoperados, sin pasos de RLHF ni DPO.

El modelo fue entrenado con el framework LeRobot de Hugging Face, que gestiona el dataset, el entrenamiento y la evaluacion. El dataset `lenawngr/SWITCH-1-bottom` contiene episodios de demostracion de un brazo SO-100 (un robot de bajo coste con 6 grados de libertad) interactuando con un interruptor en posicion inferior. No se han publicado detalles sobre el numero de tokens (no aplica), la composicion del dataset, ni si se aplicaron tecnicas de aumentacion de datos o regularizacion especificas.

## Capacidades
- Control de robotica: genera secuencias de acciones de alta frecuencia (posiciones de los motores) para ejecutar tareas de manipulacion.
- Imitacion de demostraciones: aprende a partir de teleoperacion humana o programada.
- Chunking de acciones: predice bloques de acciones futuras, lo que reduce la acumulacion de errores y mejora la suavidad del movimiento.
- Integracion con LeRobot: se puede cargar y ejecutar directamente con la libreria LeRobot para inferencia en robots SO-100.
- No tiene capacidades de lenguaje, vision generalista, tool calling, ni agentes.

## Casos de uso
- Control de un brazo robotico SO-100 en tareas de precision (p.ej., accionar un interruptor inferior). El modelo se cargaria con LeRobot y se ejecutaria en tiempo real sobre el robot.
- Evaluacion de politicas de imitacion en entornos de bajo coste: al ser ligero (51 M de parametros), puede ejecutarse en un GPU de consumo o incluso en CPU para pruebas rapidas.
- Investigacion en aprendizaje por imitacion: su codigo abierto y su publicacion en Hub facilitan la reproduccion de experimentos y la comparacion con otras politicas.
- Desarrollo de robots domesticos o educativos: su tamaño reducido y licencia Apache 2.0 permiten integrarlo en proyectos de robotica de hobby.
- Generacion de trayectorias para planificacion de movimiento: aunque no es su uso principal, el modelo puede generar secuencias de acciones que sirven como referencia para planificadores clasicos.
- Estudio de generalizacion a variaciones de la tarea: se puede evaluar la robustez del modelo ante cambios de posicion del interruptor o de la configuracion del robot.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. No hay datos sobre tasa de exito, precision de posicion, ni comparaciones con otros modelos. El autor no ha incluido metricas en la model card.

## Requisitos de hardware
- VRAM estimada: al ser un modelo de 51 millones de parametros, la inferencia requiere menos de 1 GB de VRAM en float32 (aprox. 200 MB de pesos). Con cuantizacion (no disponible) podria bajar a ~100 MB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM (ej. NVIDIA GTX 1050 Ti, RTX 2060, integradas en algunos SoCs). El entrenamiento, sin embargo, se puede hacer en una GPU de 8 GB (ej. RTX 2070) con batch pequeno.
- Cabe en GPUs de consumo: si, perfectamente en cualquier GPU de los ultimos 8 años.
- Opciones de despliegue: LeRobot (recomendado), tambien se puede exportar a ONNX para inferencia en CPU o con otros frameworks.
- Latencia y throughput: no disponible, pero al ser un modelo pequeno, se espera inferencia en milisegundos en GPU moderna.

## Comparativa con modelos similares
No se dispone de informacion sobre modelos comparables en el contexto de esta ficha. Existen otras politicas ACT publicadas en Hugging Face (por ejemplo, `lerobot/act` o modelos de la comunidad), pero no se han encontrado datos especificos de comparacion. Se podria comparar con otros modelos de aprendizaje por imitacion como Diffusion Policy o RISE, pero no hay datos de rendimiento disponibles.

## Limitaciones y advertencias
- Sesgos: al ser un modelo entrenado con datos de un solo robot y una tarea especifica, puede no generalizar a otros robots o entornos sin reentrenamiento.
- Riesgo de alucinacion: no aplica (no es un modelo de lenguaje).
- Limitaciones de contexto: no se conoce la longitud de contexto; las observaciones son imagenes y estados, no texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero se recomienda citar al autor original.
- Caveat de produccion: no se ha validado en entornos de produccion; requiere evaluacion adicional para garantizar seguridad en tareas reales de robotica.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/lenawngr/ACT_switch-1-bottom_v2
- Dataset: https://huggingface.co/datasets/lenawngr/SWITCH-1-bottom
- Paper de ACT: https://huggingface.co/papers/2304.13705 (Arxiv 2304.13705)
- LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index

Nota: la informacion sobre el modelo es limitada; se recomienda consultar el repositorio de LeRobot para entender el formato de datos y el proceso de entrenamiento.</think>## Resumen
El modelo `ACT_switch-1-bottom_v2` es una política de aprendizaje por imitación basada en la arquitectura ACT (Action Chunking with Transformers), desarrollada por el usuario `lenawngr` y publicada en Hugging Face bajo licencia Apache 2.0. Está entrenada con el framework LeRobot de Hugging Face y el dataset `lenawngr/SWITCH-1-bottom`, que contiene demostraciones teleoperadas de un brazo robótico SO-100 realizando una tarea de manipulación de un interruptor en posición inferior. El modelo predice secuencias de acciones (chunks) en lugar de pasos individuales, lo que mejora la estabilidad y la precisión en tareas de control continuo.

Con 51.602.054 parámetros, es un modelo ligero diseñado para ejecutarse en tiempo real sobre hardware de bajo coste, incluidas GPU de consumo. Su relevancia radica en que demuestra cómo aplicar ACT a tareas de manipulación fina con datos de demostración limitados, y su publicación en el Hub facilita la reproducción, evaluación y extensión mediante LeRobot. No se dispone de información sobre la longitud de contexto, los detalles del dataset de entrenamiento ni métricas de rendimiento publicadas.
