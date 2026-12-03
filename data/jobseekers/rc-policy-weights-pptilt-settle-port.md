# JobSeekers/rc-policy-weights-pptilt-settle-port

## Resumen

`rc-policy-weights-pptilt-settle-port` es un conjunto de pesos de un modelo de percepcion para robotica publicado por el usuario JobSeekers en Hugging Face. A pesar del nombre del repositorio, la model card describe un componente concreto: `perception-fixture-v1`, una red de deteccion de puntos clave (keypoints) basada en ResNet-18 con un cuello FPN y una cabeza DSNT (soft-argmax) que localiza 10 puntos clave en la cara superior de una pieza de fijacion (fixture) a partir de la imagen de muneca del robot en el paso 0.

El modelo no es un LLM ni un modelo generativo: es un estimador de pose 2D especializado que, tras detectar los keypoints, los reproyecta sobre el plano superior de 115 mm y ajusta una pose rigida 2D (traslacion en mm y angulo de guinada). Su relevancia es la de un componente de percepcion dentro de un pipeline de control robotico mas amplio, con un rendimiento de validacion muy ajustado (error mediano en XY de 0,19 mm y error de guinada mediano de 0,02 grados sobre 930 muestras).

Los pesos ocupan 0,2 GB y el recuento de parametros reportado por safetensors es de 49, un valor que no es coherente con una ResNet-18 y que probablemente refleja solo un subconjunto de tensores o un error de metadatos; debe tratarse con cautela. El modelo se distribuye bajo licencia CC BY 4.0 y esta pensado para tareas de manipulacion robotica con fixtures conocidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 segun safetensors (no coherente con ResNet-18; dato no fiable) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause), un cuello FPN para agregar caracteristicas multiescala y una cabeza de regresion de puntos clave con DSNT (Differentiable Spatial to Numerical Transform), que aplica soft-argmax sobre mapas de calor para obtener coordenadas subpixel de 10 keypoints: 3 centros de taladros, 3 centros de bolsillos hexagonales y 4 esquinas de bloque. La entrada es una imagen de 480x270 y el modelo se entreno hasta la epoca 28.

Los datos de entrenamiento se generaron con el motor de render `rc_engine` (pack de concursante a4979fcf) usando `record_gt` sobre 31 tareas publicas mas `tasks_extra`, en 4 salas y con perfiles de evaluacion publicos y ampliados, incluyendo `real_cell`. Las piezas renderizadas son "SimReady Hardware" de projectsim (CC BY 4.0). No se especifica en la informacion disponible el numero de imagenes, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento o regularizacion mas alla de lo indicado.

## Capacidades

- Deteccion de 10 puntos clave en la cara superior de un fixture a partir de una imagen de muneca de 480x270.
- Estimacion de pose rigida 2D: reproyeccion de keypoints sobre el plano superior de 115 mm y ajuste de traslacion (mm) y guinada (grados).
- Salida con tasa de deteccion completa en validacion (930/930 muestras encontradas).
- Integracion en pipelines de robotica mediante la clase `LearnedFixtureEstimator("/weights")`, con pesos bajo `perception/fixture/`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento; es un modelo puramente perceptivo.

## Casos de uso

- Localizacion de fixtures en celdas de montaje: el modelo estima la pose del fixture en la imagen inicial de muneca, permitiendo al robot planificar la aproximacion con un error sub-milimetrico en XY (0,19 mm mediano).
- Calibracion de agarre: a partir de la guinada estimada (0,02 grados mediana) el sistema puede orientar la herramienta antes de la captura, reduciendo fallos de alineacion.
- Verificacion de colocacion de piezas: comparar la pose estimada con la pose nominal del fixture para detectar desviaciones en la celda.
- Automatizacion de tareas de inspeccion: los 10 keypoints (taladros, bolsillos hexagonales y esquinas) sirven como referencia geometrica para inspeccion visual de la pieza.
- Reentrenamiento y adaptacion a nuevos fixtures: al ser un modelo pequeno y con licencia permisiva, puede reentrenarse con datos renderizados del mismo motor para nuevas geometrias.
- Simulacion y gemelos digitales: el estimador puede ejecutarse sobre imagenes renderizadas para validar pipelines de percepcion antes del despliegue en celda real.
- Docencia e investigacion en robotica: componente ligero (0,2 GB) para experimentar con deteccion de keypoints y ajuste de pose en entornos controlados.

## Benchmarks y rendimiento

Resultados de validacion sobre semillas de entrenamiento retenidas (n = 930), segun la model card:

| Metrica | Valor |
|---|---|
| Muestras | 930 |
| Encontradas | 930 |
| Tasa de deteccion | 1,0 |
| Error XY mediano (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY maximo (mm) | 0,8947 |
| Error de guinada mediano (grados) | 0,0217 |
| Error de guinada p95 (grados) | 0,1582 |
| Error de guinada maximo (grados) | 0,2082 |
| Falsos positivos con alta confianza | 0 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para el modelo completo en precision FP32 dado el tamano del repo (0,2 GB); en FP16 aproximadamente la mitad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: inferencia directa con PyTorch (la clase `LearnedFixtureEstimator`), exportacion a ONNX o TensorRT para latencia reducida; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de deteccion de keypoints para fixtures roboticos ni datos que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El recuento de parametros reportado (49) no es coherente con una ResNet-18; conviene verificar los pesos antes de usarlos en produccion.
- El modelo esta entrenado exclusivamente con datos renderizados del motor `rc_engine`; el salto a imagenes reales puede degradar el rendimiento (no se reportan metricas en celda real).
- La validacion se realizo sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente ni sobre dominios distintos.
- Depende de un fixture y una geometria concretos (10 keypoints definidos, plano de 115 mm); no generaliza a otras piezas sin reentrenamiento.
- No dispone de mecanismos de abstención mas alla del umbral de confianza; la tasa de falsos positivos confiados reportada es 0, pero solo en el conjunto de validacion.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario mantener la atribucion a projectsim (SimReady Hardware) y a torchvision (BSD-3-Clause) segun lo indicado en la model card.
- No apto para tareas de lenguaje, razonamiento o agentes; su uso fuera de percepcion robotica no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pptilt-settle-port
- Dataset SimReady Hardware (projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Los resultados de busqueda web proporcionados (eed-a.org) no guardan relacion con el modelo y no se incluyen.
