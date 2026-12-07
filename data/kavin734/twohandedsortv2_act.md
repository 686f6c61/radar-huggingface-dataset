# kavin734/twohandedsortv2_act

## Resumen

`kavin734/twohandedsortv2_act` es una política de aprendizaje por imitación basada en Action Chunking with Transformers (ACT), publicada en el Hub de Hugging Face mediante la librería LeRobot. El modelo ha sido entrenado sobre el dataset `kavin734/twohandedsortv2`, orientado a una tarea de clasificación o manipulación con dos brazos robóticos, y su propósito es predecir secuencias cortas de acciones (action chunks) a partir de observaciones visuales y propioceptivas del robot.

ACT es un método presentado en el artículo arXiv:2304.13705 que aborda uno de los problemas clásicos de la imitación robótica: la predicción paso a paso amplifica errores y produce movimientos poco naturales. En lugar de predecir una única acción, el modelo genera un chunk de varias acciones futuras, lo que mejora la estabilidad y la tasa de éxito en tareas de manipulación entrenadas con datos de teleoperación.

El modelo tiene 51.689.104 parámetros y un tamaño de repositorio de 0,2 GB, lo que lo sitúa en el rango de políticas ligeras aptas para inferencia en tiempo real en estaciones de trabajo con GPU consumer. Su relevancia actual radica en que forma parte del ecosistema LeRobot, que estandariza el entrenamiento, la evaluación y el despliegue de políticas robóticas open source con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers): transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.689.104 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende de la ventana de observaciones configurada en LeRobot) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un transformer diseñado para imitación robótica que combina un backbone visual (típicamente ResNet preentrenado) con un encoder transformer que procesa las observaciones y un decoder que genera chunks de acciones. La innovación principal del método es la predicción de secuencias de acciones de longitud fija en lugar de acciones individuales, lo que reduce el error compounding y suaviza las trayectorias. Además, ACT incorpora una técnica de ensamblaje temporal (temporal ensembling) que promedia predicciones solapadas durante la inferencia para mejorar la robustez.

El entrenamiento se realiza por imitación supervisada sobre episodios de teleoperación almacenados en el dataset `kavin734/twohandedsortv2`. No se dispone de información sobre el número de episodios, la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto). El modelo fue entrenado y subido con la herramienta `lerobot-train`, lo que implica que sigue la configuración por defecto de ACT en LeRobot para número de chunks, dimensión latente y resolución de imagen, aunque estos valores concretos no se detallan en la model card.

## Capacidades

- Predicción de chunks de acciones para control robótico de manipulación.
- Aprendizaje por imitación a partir de datos de teleoperación.
- Procesamiento de observaciones visuales (cámaras) y estado propioceptivo del robot.
- Control de robots de dos brazos (two-handed manipulation), según el nombre del dataset.
- Integración nativa con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- Ejecución de inferencia en tiempo real en GPU (se recomienda CUDA según la guía de entrenamiento).
- Soporte de ensamblaje temporal de predicciones para suavizar trayectorias.
- No soporta tool calling, agentes multi-step, ni capacidades multilingües: es una política motora, no un modelo de lenguaje.

## Casos de uso

- Clasificación de objetos con dos brazos: el modelo puede ejecutar la tarea de sorting sobre la que fue entrenado, recogiendo y depositando objetos en contenedores según su categoría, aprovechando la predicción de chunks para movimientos fluidos.
- Investigación en aprendizaje por imitación: sirve como baseline reproducible para comparar variantes de ACT, cambios en el dataset o técnicas de ensamblaje temporal, ya que el checkpoint y el dataset están publicados.
- Prototipado de pipelines de robótica con LeRobot: permite validar el flujo completo `lerobot-train` → `lerobot-record` → evaluación en un robot SO-100 follower, tal como indica la model card.
- Evaluación de políticas en simulación o hardware de bajo coste: con 51,7 M de parámetros y 0,2 GB de pesos, cabe en GPUs consumer y facilita iteraciones rápidas en laboratorios con recursos limitados.
- Generación de datos sintéticos de trayectorias: las predicciones del modelo pueden usarse para aumentar datasets de imitación o para inicializar políticas en tareas relacionadas.
- Docencia y formación en robótica: el modelo y su dataset asociado permiten ilustrar el ciclo completo de teleoperación, entrenamiento y despliegue en un caso real de manipulación bimanual.
- Benchmark interno de manipulación bimanual: al estar entrenado específicamente en `twohandedsortv2`, puede emplearse como referencia de éxito en tareas de sorting con dos brazos dentro de un mismo laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP32 para los 51,7 M de parámetros, más el overhead del backbone visual y de los buffers de imagen; en la práctica, menos de 4 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. La model card indica `--policy.device=cuda` para entrenamiento.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna con al menos 4-6 GB de VRAM.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de checkpoints locales o del Hub. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del hardware, de la resolución de las cámaras y de la frecuencia de control del robot.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/twohandedsortv2_act | 51,7 M | no disponible | no disponible | Apache 2.0 | Hugging Face (LeRobot) |
| ACT original (arXiv:2304.13705) | no disponible | no disponible | reportado en el paper | según implementación | paper y repositorios de referencia |
| Otras políticas LeRobot (p. ej. Diffusion Policy, TDMPC) | variable | no disponible | no disponible | generalmente Apache 2.0 | Hugging Face (LeRobot) |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado para una tarea y un robot concretos (`twohandedsortv2` con configuración SO-100 follower); no generaliza a otras tareas, objetos o morfologías sin reentrenamiento.
- Riesgo de fallo ante cambios en la iluminación, la disposición de los objetos o la cámara respecto a las condiciones del dataset de entrenamiento.
- No es un modelo de lenguaje: no procesa texto ni mantiene conversaciones; cualquier expectativa de razonamiento simbólico o tool calling es inaplicable.
- La model card no documenta sesgos, límites de contexto ni composición del dataset, por lo que no es posible evaluar sesgos de comportamiento ni cobertura de escenarios.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de documentación sobre el dataset subyacente impide verificar la procedencia y los derechos de los datos de teleoperación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de reproducibilidad ni de tasas de éxito independientes.
- Para producción, es imprescindible validar la política en el hardware objetivo con `lerobot-record` y un número suficiente de episodios antes de desplegarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/twohandedsortv2_act
- Dataset asociado: https://huggingface.co/datasets/kavin734/twohandedsortv2
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio LeRobot: https://github.com/huggingface/lerobot
