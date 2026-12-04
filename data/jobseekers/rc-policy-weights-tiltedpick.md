# JobSeekers/rc-policy-weights-tiltedpick

## Resumen

`rc-policy-weights-tiltedpick` es un modelo de percepcion para robotica publicado por JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-tiltedpick`. No es un modelo de lenguaje: se trata de una red de deteccion de puntos clave (keypoints) que estima la pose de una pieza o utillaje (fixture) a partir de una imagen de muneca de un brazo robotico. Concretamente, localiza 10 keypoints en la cara superior de un fixture de 115 mm (3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque) y, mediante retroproyeccion sobre el plano superior, ajusta una pose rigida 2D.

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision con una FPN y una cabeza de keypoints con soft-argmax DSNT. El modelo se entreno hasta la epoca 28 sobre renders sinteticos generados por el motor `rc_engine` (pack de concursante a4979fcf) con anotacion `record_gt` sobre 31 tareas publicas mas `tasks_extra`, cuatro salas y perfiles de evaluacion publicos y ampliados, incluyendo la celda real.

Su relevancia es acotada y muy especifica: forma parte del pipeline `policy/perception/learned_fixture.py` de un sistema de competicion robotica (aparentemente un reto de tipo "reality check"). No es un modelo generalista ni reutilizable fuera de ese contexto sin adaptacion. La validacion reportada sobre semillas de entrenamiento retenidas es excelente en el dominio sintetico (tasa de deteccion 1.0 sobre 930 muestras, error mediano de 0.19 mm en XY y 0.02 grados en yaw), lo que lo hace interesante como ejemplo de estimador de pose entrenado de forma puramente sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (segun safetensors; el dato no es coherente con un ResNet-18, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional para deteccion de keypoints. El backbone es un ResNet-18 preentrenado en ImageNet (pesos de torchvision, licencia BSD-3-Clause), al que se anade una FPN para combinar caracteristicas multiescala y una cabeza que predice mapas de calor de 10 keypoints. La localizacion final se obtiene mediante soft-argmax DSNT (Differentiable Spatial to Numerical Transform), una tecnica que permite entrenar de extremo a extremo la regresion de coordenadas sin postprocesado no diferenciable. La entrada es una imagen de 480x270 pixeles procedente de la camara de muneca en el paso 0.

El entrenamiento se realizo sobre datos sinteticos generados por `rc_engine` con anotacion automatica `record_gt`, cubriendo 31 tareas publicas mas tareas extra, cuatro salas y distintos perfiles de evaluacion, con inclusion de la celda real. El checkpoint publicado corresponde a la epoca 28. No se documenta el numero de imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplico aumento de datos, regularizacion o ajuste fino posterior. La validacion se hizo sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente ni sobre datos reales, lo que limita la interpretacion de las metricas.

## Capacidades

- Deteccion de 10 keypoints en la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimacion de pose rigida 2D (traslacion XY en milimetros y rotacion yaw en grados) mediante retroproyeccion sobre el plano superior de 115 mm.
- Funcionamiento con imagenes de muneca de 480x270 pixeles en el paso 0 de la secuencia.
- Salida con puntuacion de confianza por keypoint (el campo `confidently_wrong` de la validacion sugiere un mecanismo de filtrado de predicciones erroneas).
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, codigo, matematicas, vision general, audio ni capacidades multilingues.
- Integracion prevista como modulo `LearnedFixtureEstimator` dentro del pipeline `policy/perception/learned_fixture.py`.

## Casos de uso

- Estimacion de pose de utillaje en celulas robotica de ensamblaje: el modelo localiza los keypoints del fixture en la imagen de muneca y devuelve la pose 2D para que el planificador ajuste la trayectoria de agarre o insercion.
- Calibracion de pinza y correccion de desviaciones: con errores medianos de 0.19 mm en XY y 0.02 grados en yaw en el dominio sintetico, sirve para compensar pequenas desviaciones de posicionamiento antes de una operacion de precision.
- Generacion de datos sinteticos y aumento de dataset: al estar entrenado sobre renders de `rc_engine`, puede reutilizarse como profesor o generador de pseudoetiquetas para otras tareas de percepcion del mismo entorno.
- Benchmark interno de percepcion en competiciones de robotica: sirve como referencia de "reality check" para comparar estimadores clasicos frente a aprendidos dentro del mismo pipeline.
- Deteccion de piezas en entornos simulados tipo SimReady Hardware: los renders de entrenamiento usan activos de projectsim, por lo que el modelo es adecuado para escenarios de simulacion con esos mismos activos.
- Prototipado rapido de pipelines de pose sin necesidad de datos reales: al entrenarse solo con sintetico, permite iterar en simulacion antes de disponer de anotaciones reales.
- Docencia e investigacion en estimacion de pose con DSNT: es un ejemplo compacto (repo de 0.2 GB) de ResNet-18 + FPN + DSNT para keypoints con soft-argmax.

## Benchmarks y rendimiento

Validacion reportada por el autor sobre semillas de entrenamiento retenidas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Keypoints encontrados | 930 |
| Tasa de deteccion | 1.0 |
| Error XY mediano | 0.1884 mm |
| Error XY p95 | 0.5697 mm |
| Error XY maximo | 0.8947 mm |
| Error yaw mediano | 0.0217 grados |
| Error yaw p95 | 0.1582 grados |
| Error yaw maximo | 0.2082 grados |
| Predicciones confiadamente erroneas | 0 |

No se han publicado resultados de benchmarks en la informacion disponible para comparacion con otros modelos, ni metricas sobre datos reales o conjuntos de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone (ResNet-18) y la entrada 480x270, es esperable que quepa en cualquier GPU consumer con 4 GB o mas, aunque el dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Un ResNet-18 a 480x270 es ligero y deberia ejecutarse en GPUs de gama media (por ejemplo, RTX 3060 o superiores) e incluso en CPU para inferencia por lotes pequenos, pero no hay mediciones publicadas.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del backbone y del repo (0.2 GB), aunque no se confirma.
- Opciones de despliegue: integracion nativa via `LearnedFixtureEstimator("/weights")` con ficheros bajo `perception/fixture/`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision de este tipo). El formato safetensors es compatible con PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de estimacion de pose de fixture con ResNet-18 + DSNT ni metricas cruzadas con alternativas.

## Limitaciones y advertencias

- El dato de "parametros totales = 49" procedente de safetensors es incoherente con un ResNet-18 + FPN; probablemente refleja solo un subconjunto de tensores o un recuento erroneo. No debe interpretarse como el tamano real del modelo.
- La validacion se realizo sobre semillas de entrenamiento retenidas, no sobre un test independiente ni datos reales; las metricas pueden no generalizar a condiciones de iluminacion, oclusion o camaras distintas.
- El modelo esta entrenado exclusivamente con renders sinteticos de `rc_engine`; el gap sim2real no se ha cuantificado en la informacion disponible.
- Depende de activos concretos (SimReady Hardware de projectsim) y de un fixture de 115 mm con una geometria especifica (3 taladros, 3 bolsillos hexagonales, 4 esquinas); no es reutilizable para otras piezas sin reentrenamiento.
- No es un modelo de lenguaje ni un modelo de vision general: no soporta texto, codigo, tool calling ni agentes.
- Licencia CC BY 4.0: permite uso comercial con atribucion, pero obliga a citar al autor y a projectsim por los activos de entrenamiento; el backbone ResNet-18 conserva su licencia BSD-3-Clause.
- Riesgo de alucinacion en el sentido de predicciones erroneas con alta confianza: el autor reporta 0 casos `confidently_wrong` en validacion, pero no se documenta el umbral ni el mecanismo de deteccion fuera de ese conjunto.
- Solo 25 descargas y 0 likes en el momento de la ficha: ecosistema de validacion muy limitado, sin reportes independientes de terceros.
- No se documentan sesgos, limitaciones de idioma (no aplica) ni restricciones adicionales de uso comercial mas alla de CC BY 4.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-tiltedpick
- Activos de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de ResNet-18 (torchvision, BSD-3-Clause): no se proporciona URL directa en la informacion disponible.
