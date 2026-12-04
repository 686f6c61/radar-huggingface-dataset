# JobSeekers/rc-policy-weights-pptilt-partial-release

## Resumen

`rc-policy-weights-pptilt-partial-release` es un modelo de percepcion para robotica publicado por JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje: es una red de deteccion de puntos clave (keypoints) que estima la pose 2D de una pieza o utillaje (fixture) a partir de una imagen de muneca de 480x270 pixeles. Su funcion es localizar 10 puntos clave en la cara superior de una pieza de 115 mm (3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque) y, a partir de ellos, ajustar una transformacion rigida 2D.

Tecnicamente se trata de una ResNet-18 preentrenada en ImageNet como backbone, aumentada con una FPN y una cabeza de keypoints con decodificacion DSNT (soft-argmax diferenciable). El modelo se entreno hasta la epoca 28 sobre renders sinteticos generados por un motor propio (`rc_engine`) con anotacion ground-truth (`record_gt`) sobre 31 tareas publicas mas tareas extra, en 4 salas y con perfiles de evaluacion ampliados, incluyendo una `real_cell`.

La relevancia de esta publicacion es limitada y muy especifica: se trata de una "partial release" (publicacion parcial) de pesos de un pipeline de robotica, con solo 27 descargas y sin likes, orientada a reproducir el modulo de percepcion de un sistema mayor. No es un modelo de proposito general ni compite en tareas de NLP, vision general o generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN + cabeza de keypoints con DSNT (soft-argmax) |
| Parametros totales | 49 (segun metadatos de safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica, no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ResNet-18 inicializado con pesos de torchvision preentrenados en ImageNet (licencia BSD-3-Clause), una FPN para agregar caracteristicas multiescala y una cabeza de deteccion de keypoints que emplea DSNT (Differentiable Spatial to Numerical Transform), es decir, soft-argmax para obtener coordenadas continuas y diferenciables de los 10 puntos clave. La entrada es una imagen de muneca de 480x270 pixeles correspondiente al paso 0 del episodio. Los keypoints detectados se reproyectan sobre el plano superior de 115 mm y se ajusta una pose rigida 2D mediante el modulo `policy/perception/learned_fixture.py`.

El entrenamiento se realizo sobre datos sinteticos renderizados por el motor `rc_engine` (pack de concursante `a4979fcf`) con anotacion ground-truth `record_gt` de la variante B35. El dataset cubre 31 tareas publicas mas tareas adicionales, 4 salas, perfiles de evaluacion publicos y ampliados, e incluye una `real_cell`. El modelo se entreno hasta la epoca 28. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0. No se documenta el numero de tokens ni el volumen exacto de imagenes de entrenamiento.

## Capacidades

- Deteccion de 10 puntos clave en la cara superior de una pieza: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Estimacion de pose rigida 2D (traslacion en mm y rotacion en grados) a partir de la reproyeccion sobre el plano de 115 mm.
- Procesamiento de imagenes de muneca de 480x270 pixeles.
- Salida de confianza implicita mediante soft-argmax (DSNT), sin umbral de confianza explicito documentado.
- Integracion en un pipeline de robotica mayor a traves de la clase `LearnedFixtureEstimator("/weights")`.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision general ni audio.

## Casos de uso

- Localizacion de utillaje en celulas roboticas: el modelo detecta los keypoints de la pieza en la imagen de muneca y permite al brazo robotico calcular la pose de agarre o insercion con precision sub-milimetrica (mediana de 0,19 mm en validacion).
- Reproduccion de experimentos de robotica de competicion: al estar asociado a un `rc_engine` y a un pack de concursante concretos, sirve para replicar el modulo de percepcion de un sistema de competicion.
- Calibracion y verificacion de pipelines de vision: la validacion publicada sobre 930 semillas retenidas (tasa de deteccion 1,0, p95 de 0,57 mm) permite usarlo como referencia de calidad en pruebas de regresion de percepcion.
- Investigacion en estimacion de pose 2D con keypoints: la combinacion ResNet-18 + FPN + DSNT es un caso de estudio reproducible para comparar metodos de soft-argmax frente a regresion directa de coordenadas.
- Generacion de datos sinteticos y evaluacion sim-to-real: al haberse entrenado con renders que incluyen una `real_cell`, sirve para estudiar la brecha entre dominio sintetico y real en tareas de keypoint detection.
- Prototipado rapido en robotica de laboratorio: con un repo de 0,2 GB y pesos safetensors, se puede cargar en una estacion de trabajo con GPU consumer para pruebas de integracion antes de desplegar en el robot.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card sobre semillas de entrenamiento retenidas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Tasa de deteccion (found_rate) | 1,0 |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error de yaw mediano | 0,0217 grados |
| Error de yaw p95 | 0,1582 grados |
| Error de yaw maximo | 0,2082 grados |
| Falsos positivos con alta confianza (confidently_wrong) | 0 |

No se han publicado comparaciones con otros modelos de keypoint detection en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repo (0,2 GB) y una ResNet-18, la inferencia cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU moderna; para produccion en celula robotica, una RTX 4090, A100 o H100 es sobredimensionada para este modulo, pero puede compartirse con el resto del pipeline.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer (GTX 1650, RTX 3060, etc.).
- Opciones de despliegue: carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rc-policy-weights-pptilt-partial-release` (este) | 49 | Imagen 480x270 | Keypoint detection de fixture | CC BY 4.0 | Hugging Face, parcial |
| ResNet-18 (torchvision, backbone base) | ~11,7 M | Imagen variable | Clasificacion ImageNet | BSD-3-Clause | Amplia |
| Modelos de keypoint detection genericos (p. ej. HRNet, RTMPose) | no disponible | Imagen variable | Pose/keypoints | variable | Amplia |

La comparacion directa no es posible con los datos disponibles: el modelo es un artefacto muy especifico de un pipeline de robotica y no se han publicado comparaciones con alternativas en la model card. No disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: solo funciona con la pieza y el utillaje concretos para los que fue entrenado (10 keypoints definidos, plano de 115 mm); no generaliza a otras geometrias sin reentrenamiento.
- Entrenado principalmente con renders sinteticos; aunque incluye una `real_cell`, el rendimiento en dominios reales distintos del de entrenamiento no esta cuantificado en la informacion disponible.
- Publicacion parcial ("partial release"): pueden faltar pesos o componentes del pipeline completo; verificar que los ficheros bajo `perception/fixture/` estan completos antes de usarlo.
- Sin datos publicados sobre sesgos, alucinacion (no aplica en el sentido de NLP) ni comportamiento ante oclusiones, iluminacion adversa o desenfoque.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero los activos de entrenamiento "SimReady Hardware" de projectsim y los pesos de torchvision (BSD-3-Clause) imponen sus propias condiciones de atribucion que deben respetarse.
- Sin soporte de texto, tool calling ni agentes; no debe evaluarse como modelo de lenguaje.
- Repo con solo 27 descargas y sin likes: escasa validacion comunitaria; usar con cautela en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pptilt-partial-release
- Dataset de activos de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Licencia BSD-3-Clause (pesos torchvision ResNet-18): referencia en `perception/fixture/LICENSE` y `ORIGIN.txt` del repo (no se proporciona URL directa)
