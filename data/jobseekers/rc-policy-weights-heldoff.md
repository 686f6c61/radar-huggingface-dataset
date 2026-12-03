# JobSeekers/rc-policy-weights-heldoff

## Resumen

perception-fixture-v1 es un modelo de percepcion para robotica publicado por JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-heldoff`. No es un modelo de lenguaje: es un detector de puntos clave (keypoint detection) que localiza la pose de un utillaje fisico (fixture) en imagenes de muneca de un brazo robotico. Concretamente, estima 10 puntos clave en la cara superior del fixture (3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque) y, a partir de ellos, ajusta una pose rigida 2D sobre el plano superior de 115 mm.

La arquitectura es una ResNet-18 con cuello FPN y cabeza de regresion de keypoints con DSNT (soft-argmax diferenciable), entrenada durante 28 epocas sobre imagenes renderizadas de 480x270 pixeles. El modelo forma parte de un pipeline mayor de robotica (el modulo `policy/perception/learned_fixture.py`) y se distribuye como pesos safetensors con licencia CC BY 4.0.

Su relevancia es acotada pero concreta: sirve como componente de percepcion de precision sub-milimetrica en tareas de manipulacion robotica, con una tasa de deteccion del 100% sobre el conjunto de validacion declarado y errores medianos de 0,19 mm en XY y 0,02 grados en yaw. Es un artefacto de investigacion aplicada, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (segun metadatos safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red convolucional para vision: un backbone ResNet-18 inicializado con pesos ImageNet de torchvision, un cuello FPN para combinar caracteristicas multi-escala y una cabeza que regresa 10 mapas de calor de keypoints mediante DSNT (soft-argmax), lo que permite entrenamiento end-to-end sin post-procesado de argmax discreto. La entrada son imagenes de muneca de 480x270 pixeles.

Los datos de entrenamiento son renders sinteticos generados por el motor `rc_engine` (pack de concursante a4979fcf) con `record_gt` de B35, cubriendo 31 tareas publicas mas `tasks_extra`, por 4 habitaciones, con perfiles de evaluacion publicos y ampliados, incluyendo `real_cell`. El modelo se entreno hasta la epoca 28. La validacion se realizo sobre semillas de entrenamiento reservadas (held-out). No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, por no ser aplicables a este tipo de modelo.

## Capacidades

- Deteccion de 10 puntos clave en la cara superior del fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Retroproyeccion de los puntos clave sobre el plano superior de 115 mm y ajuste de una pose rigida 2D (traslacion XY y rotacion yaw).
- Entrada de imagen de muneca de 480x270 pixeles.
- Tasa de deteccion del 100% sobre el conjunto de validacion declarado (930 de 930).
- Precision sub-milimetrica: error mediano de 0,1884 mm en XY, p95 de 0,5697 mm y maximo de 0,8947 mm.
- Precision angular: error mediano de 0,0217 grados en yaw, p95 de 0,1582 grados y maximo de 0,2082 grados.
- Cero casos de "confidently wrong" en el conjunto de validacion declarado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, por no ser un modelo de lenguaje.

## Casos de uso

- Localizacion de utillaje en celdas de manipulacion robotica: el modelo estima la pose 2D del fixture en la imagen de muneca para que el planificador pueda calcular puntos de agarre y aproximacion con precision sub-milimetrica.
- Calibracion de pinza y verificacion de posicionamiento: con errores medianos de 0,19 mm, sirve para comprobar que el fixture esta donde se espera antes de iniciar una secuencia de montaje.
- Tareas de insercion de precision (peg-in-hole): los 3 centros de taladro detectados permiten alinear el efector con los agujeros del fixture con tolerancias por debajo del milimetro.
- Manipulacion de bloques y piezas hexagonales: las 4 esquinas de bloque y los 3 bolsillos hexagonales dan puntos de referencia para tareas de colocacion y encaje.
- Pipeline de percepcion en simulacion y transferencia a celda real: al haberse entrenado con renders que incluyen `real_cell`, el modelo esta pensado para desplegarse tanto en simulacion como en la celda fisica.
- Componente de un sistema mayor de politica robotica: se integra como modulo `perception/fixture/` dentro del stack de JobSeekers para alimentar al controlador con la pose estimada.
- Validacion de modelos de percepcion en entornos controlados: su conjunto de validacion held-out con metricas detalladas (found_rate, medianas, p95, maximo, confidently_wrong) lo hace util como referencia para comparar detectores de keypoints en el mismo dominio.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son los de validacion sobre semillas de entrenamiento reservadas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Detectadas | 930 |
| Tasa de deteccion | 1,0 (100%) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error yaw mediano | 0,0217 grados |
| Error yaw p95 | 0,1582 grados |
| Error yaw maximo | 0,2082 grados |
| Casos "confidently wrong" | 0 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,2 GB) y una ResNet-18, se espera un consumo muy bajo, compatible con GPU de gama de entrada, aunque no se confirma en la model card.
- GPU recomendadas: no disponible. Por la naturaleza del modelo (ResNet-18, entrada 480x270), cualquier GPU consumer reciente deberia ser suficiente, pero no se documenta.
- Cabida en GPU consumer: previsiblemente si, dado el tamano del checkpoint, aunque no se especifica.
- Opciones de despliegue: la model card indica la carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Se trata de un detector de keypoints especifico de un dominio (fixture concreto en celdas de robotica), por lo que las alternativas genericas no son directamente comparables. No disponible.

## Limitaciones y advertencias

- El modelo esta especializado en un unico tipo de fixture (cara superior de 115 mm con 3 taladros, 3 bolsillos hexagonales y 4 bloques); no generaliza a otros objetos sin reentrenamiento.
- La validacion se realizo sobre semillas de entrenamiento reservadas del mismo generador de renders (`rc_engine`), no sobre imagenes reales independientes; el rendimiento en dominio real puede diferir.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma por no ser un modelo linguistico.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero obliga a citar la autoria y la licencia del modelo y de los datos de entrenamiento (SimReady Hardware de projectsim, CC BY 4.0, y pesos ImageNet ResNet-18 de torchvision, BSD-3-Clause).
- El checkpoint incluye pesos inicializados desde torchvision; deben conservarse los avisos de licencia indicados en `perception/fixture/LICENSE` y `ORIGIN.txt`.
- No se documentan requisitos de preprocesado mas alla de la entrada 480x270 ni el rango de confianza para descartar detecciones; el campo `confidently_wrong` sugiere que existe un mecanismo de confianza, pero no se detalla su umbral.
- Para produccion, conviene validar el modelo en la celda fisica objetivo antes de confiar en las metricas de validacion sintetica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-heldoff
- Dataset de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet ResNet-18 de torchvision (BSD-3-Clause): no disponible como enlace en la informacion proporcionada.
