# Liu7389/act_cup_v2

## Resumen
`Liu7389/act_cup_v2` es una política de robótica basada en Action Chunking with Transformers (ACT), un método de aprendizaje por imitación que predice fragmentos de acción de varios pasos en lugar de acciones individuales. El modelo ha sido entrenado por el usuario Liu7389 con LeRobot, la librería de robótica de Hugging Face, a partir del dataset de teleoperación `Liu7389/cup-stacking-v2`, orientado a tareas de apilado de vasos.

El checkpoint contiene 51.673.736 parámetros en formato safetensors y ocupa 0,2 GB, lo que lo sitúa en la gama de políticas pequeñas ejecutables en GPUs de consumo e incluso en dispositivos embebidos. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, útil como ejemplo reproducible de entrenamiento e inferencia de ACT con LeRobot.

No se dispone de información sobre idiomas, datos adicionales de entrenamiento ni resultados de evaluación publicados por el autor.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con chunking de acciones (ACT, Action Chunking with Transformers) |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (política de control robótico; ventana de observación definida por la configuración de LeRobot) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
ACT es un método de aprendizaje por imitación presentado en el paper arXiv:2304.13705. La política recibe observaciones (típicamente imágenes de cámara y estado propioceptivo del robot) y predice un chunk de acciones futuras, lo que reduce el error de composición acumulado en el control a largo plazo y mejora la estabilidad frente a la predicción paso a paso. En LeRobot, ACT se implementa como un transformer con codificador de visión y decodificador de acciones condicionado por observaciones.

El entrenamiento se realiza con LeRobot (`lerobot-train`) sobre el dataset `Liu7389/cup-stacking-v2`, compuesto por datos de teleoperación de la tarea de apilado de vasos. Se desconocen el número de episodios, las horas de grabación, la composición exacta del dataset, el número de tokens o pasos de entrenamiento, y si se aplicaron técnicas de regularización o aumento de datos. En la model card no se detallan hiperparámetros ni innovaciones técnicas más allá de las propias de ACT.

## Capacidades
- Predicción de chunks de acciones para control robótico en tareas de manipulación.
- Ejecución de políticas entrenadas por imitación sobre robots compatibles con LeRobot (por ejemplo, SO-100 en modo follower, según el comando de evaluación de la model card).
- Integración con los flujos de entrenamiento y evaluación de LeRobot (`lerobot-train`, `lerobot-record`).
- Grabación de episodios de evaluación y generación de datasets con prefijo `eval_`.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión general, audio ni modo de razonamiento.

## Casos de uso
- Investigación en aprendizaje por imitación: reproducir el entrenamiento de ACT con LeRobot sobre un dataset propio de teleoperación para comparar configuraciones de chunking de acciones.
- Apilado de vasos en laboratorio: desplegar la política sobre un robot SO-100 follower para evaluar la tasa de éxito en la tarea concreta `cup-stacking-v2` mediante `lerobot-record`.
- Generación de datasets de evaluación: usar el modelo como política de referencia para grabar episodios etiquetados con `eval_` y comparar contra otras políticas entrenadas con los mismos datos.
- Benchmarking de pipelines de robótica: emplear el checkpoint como caso de prueba de un flujo completo de entrenamiento, subida al Hub y descarga para inferencia.
- Prototipado docente: ejemplo pequeño (51,7 M de parámetros, 0,2 GB) para explicar el ciclo teleoperación-entrenamiento-evaluación en robótica de manipulación.
- Integración en simuladores o bancos de pruebas: validar la interfaz de observación/acción de LeRobot antes de escalar a políticas mayores o datasets más complejos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB), la inferencia cabe holgadamente en GPUs de consumo. Una estimación orientativa en fp32 ronda los 0,2 GB de pesos, más el coste de las imágenes de entrada.
- GPU recomendadas: no documentadas por el autor; por tamaño, cualquier GPU NVIDIA con CUDA (por ejemplo, RTX 3060 o superior) es suficiente. El comando de entrenamiento de la model card usa `--policy.device=cuda`.
- Cabe en GPU de consumo: sí, por tamaño de parámetros; no se especifican requisitos de memoria para el entrenamiento.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), con soporte de dispositivos `cuda` o `cpu` según la configuración. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia de categoría, ACT es la arquitectura base frente a la que se comparan otras políticas de LeRobot (por ejemplo, Diffusion Policy o TDMPC), pero no hay datos de rendimiento de este checkpoint para establecer una comparativa cuantitativa.

## Limitaciones y advertencias
- Modelo experimental con 0 descargas y 0 likes: no hay evidencia pública de validación ni de tasa de éxito.
- Entrenado para una única tarea (apilado de vasos) y un dataset concreto; no generaliza a otras tareas ni entornos sin reentrenamiento.
- Riesgo de sobreajuste al entorno de teleoperación: cambios de iluminación, cámara, robot o posición de los objetos pueden degradar el rendimiento.
- No es un modelo de lenguaje: no debe usarse para generación de texto, código, razonamiento ni atención al cliente.
- No se documentan sesgos, idiomas ni limitaciones de contexto; al ser una política robótica, estos conceptos no aplican directamente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- En producción, cualquier uso robótico debe contemplar medidas de seguridad física independientes del modelo.

## Enlaces
- Hugging Face: https://huggingface.co/Liu7389/act_cup_v2
- Dataset: https://huggingface.co/datasets/Liu7389/cup-stacking-v2
- Paper ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- LeRobot (repositorio): https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
