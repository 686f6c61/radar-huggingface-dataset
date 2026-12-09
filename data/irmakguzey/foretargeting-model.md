# irmakguzey/foretargeting-model

## Resumen

`irmakguzey/foretargeting-model` es un conjunto de checkpoints de PyTorch publicados como material complementario del artículo "Dexterous Foretargeting from Human Videos" (Guzey et al., 2026). No se trata de un modelo de lenguaje, sino de un paquete de pesos para robótica: incluye el simulador de intención ("forecaster") propuesto por los autores, las variantes de ablación del mismo y varias políticas de clonación de conducta (behavior cloning) entrenadas sobre dos tareas de manipulación diestra. El forecaster principal tiene 11,5 millones de parámetros y opera a 10 Hz.

El objetivo del trabajo es predecir intenciones futuras (foretargeting) a partir de vídeos de humanos para transferirlas a políticas robóticas de manipulación fina. Los pesos se distribuyen como state dicts de PyTorch, de modo que la librería de código asociada los descarga automáticamente la primera vez que una configuración los referencia. El repositorio ocupa 1,1 GB y se publica bajo licencia MIT.

El modelo es relevante para quien investigue retargeting vídeo-humano a robot, manipulación diestra o aprendizaje por imitación, y sirve como punto de partida reproducible para replicar las tablas del artículo. No ofrece generación de texto, visión general ni tool calling: es un artefacto de investigación en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (forecaster de intención; pesos en PyTorch) |
| Parametros totales | 11,5 M (forecaster principal "Ours") |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen state dicts fp32/fp16 según checkpoint) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dicts (`model_last.pt`, `checkpoint.pt`), legibles con `torch.load(..., weights_only=True)` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del forecaster más allá de su tamaño (11,5 M de parámetros) y su frecuencia de operación (10 Hz). El paquete incluye un forecaster principal ("Ours", correspondiente a la Tabla 3 del artículo), variantes de ablación (`no_mirroring`, `regression_head`, `recordings_10`), forecasters específicos por objeto para la tarea de verter una manzana (`apple_pour/{apple,bowl}`) y forecasters para la tarea de barrido (`sweep`). Además, se incluyen políticas de clonación de conducta humanas para ambas tareas (`bc/apple_pour/`, `bc/sweep/`), con `checkpoint.pt`, `config.yaml` y estadísticas de normalización de acciones.

El entrenamiento se describe como "a partir de vídeos humanos", lo que sugiere un pipeline de retargeting desde demostraciones humanas hacia el espacio de acciones del robot, pero la model card no especifica el número de tokens, la composición del dataset, ni si se emplearon técnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se documentan innovaciones como decodificación especulativa o atención lineal, por lo que esos extremos quedan como "no disponible".

## Capacidades

- Predicción de intenciones futuras (foretargeting) a 10 Hz a partir de observaciones de manipulación.
- Simulación de intención para dos tareas concretas: verter una manzana y barrido.
- Políticas de clonación de conducta (behavior cloning) para las mismas dos tareas.
- Variantes de ablación para estudiar el efecto de componentes como el mirroring o la cabeza de regresión.
- Forecasters específicos por objeto (manzana, cuenco) en la tarea de vertido.
- Integración con la librería `foretargeting` para descarga automática de checkpoints.
- No soporta tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento tipo thinking.

## Casos de uso

- Replicación de resultados del artículo: cargar `forecaster/ours/` y ejecutar `scripts/forecast.py` para reproducir la Tabla 3 y validar el pipeline completo antes de extenderlo.
- Estudio de ablaciones: comparar `forecaster/no_mirroring`, `regression_head` y `recordings_10` frente al modelo principal para aislar la contribución de cada componente en el rendimiento del forecaster.
- Retargeting vídeo-humano a robot: usar los forecasters como módulo de predicción de intención dentro de un pipeline que traduzca demostraciones humanas a trayectorias de manipulación diestra.
- Manipulación diestra específica por objeto: emplear `forecaster/apple_pour/apple/` y `forecaster/apple_pour/bowl/` para tareas de vertido donde la intención depende del objeto manipulado.
- Inicialización de políticas de clonación de conducta: partir de `bc/apple_pour/checkpoint.pt` o `bc/sweep/checkpoint.pt` como baseline para fine-tuning en tareas de barrido o vertido con el mismo robot.
- Evaluación comparativa de forecasters: usar `forecaster/tasks/` como referencia del sweep de rollouts para comparar nuevas propuestas de predicción de intención bajo las mismas condiciones experimentales.
- Docencia e investigación en aprendizaje por imitación: el tamaño reducido (11,5 M de parámetros) permite iterar rápidamente en laboratorios con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 3 del artículo para los resultados del forecaster "Ours" frente a sus ablaciones, pero no incluye cifras numéricas en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 11,5 M de parámetros el forecaster principal ocupa del orden de decenas de MB en fp32, pero la model card no confirma la precisión de los pesos.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería ser suficiente para el forecaster.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del modelo; las políticas BC y los forecasters por objeto no se han dimensionado en la información disponible.
- Opciones de despliegue: PyTorch nativo (`torch.load` con `weights_only=True`), integración con la librería `foretargeting` y descarga vía `hf download`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: el forecaster opera a 10 Hz según la model card; no se proporcionan cifras de latencia por inferencia ni throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de foretargeting o retargeting vídeo-humano con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación: no es un modelo de propósito general ni un asistente conversacional; su uso está acotado a robótica de manipulación.
- Cobertura limitada: solo se incluyen dos tareas (verter una manzana y barrido) y forecasters específicos por objeto para el vertido.
- Sin documentación de sesgos: la model card no describe sesgos conocidos, pero al entrenarse con vídeos humanos puede heredar sesgos de los demostradores y del entorno de captura.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el forecaster puede generar predicciones de intención incorrectas fuera de la distribución de entrenamiento.
- Restricciones de licencia: MIT permite uso comercial, pero el artículo y los pesos no incluyen garantías; verificar la licencia del código asociado en el repositorio de GitHub.
- Reproducibilidad: depende de la librería `foretargeting` y de las versiones de PyTorch; los pesos son state dicts, por lo que cambios en la definición de la clase del modelo pueden romper la carga.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Fecha de creación del repositorio (2026-12-08) y ausencia de descargas o likes: ecosistema muy reciente, sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/irmakguzey/foretargeting-model
- Código: https://github.com/foretargeting/foretargeting
- Página del proyecto: https://foretargeting.github.io
- Artículo (arXiv preprint, 2026): referencia en la model card, sin URL directa disponible
