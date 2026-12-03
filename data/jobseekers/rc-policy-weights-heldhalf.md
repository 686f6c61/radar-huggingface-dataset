# JobSeekers/rc-policy-weights-heldhalf

## Resumen

`rc-policy-weights-heldhalf` es un modelo de percepcion robotica publicado por JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje: se trata de una red de deteccion de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT (soft-argmax) que localiza 10 puntos clave en la cara superior de una pieza de montaje (tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque) a partir de una imagen de muneca de 480x270 pixeles. El modelo se usa para estimar una pose rigida 2D retroproyectando esos keypoints sobre un plano de 115 mm.

El modelo resuelve un problema acotado de un pipeline de robotica de competicion: la localizacion precisa de una pieza en el primer frame de una tarea, para alimentar despues una politica de manipulacion. La relevancia es limitada fuera de ese contexto: es un checkpoint de fixture especifico, entrenado sobre datos renderizados por el motor `rc_engine`, con 49 parametros reportados en safetensors (un dato que no cuadra con una ResNet-18 y que probablemente refleje un recuento erroneo o un empaquetado peculiar) y un repositorio de 0,2 GB.

La validacion declarada sobre semillas de entrenamiento reservadas es notable en su dominio: 930 de 930 muestras con keypoints encontrados (tasa 1,0), error mediano en XY de 0,188 mm, p95 de 0,570 mm y maximo de 0,895 mm; error de yaw mediano de 0,022 grados, p95 de 0,158 grados y maximo de 0,208 grados, con cero casos "confidently wrong". Estos numeros corresponden a datos sinteticos del mismo motor de render, no a imagenes reales de camara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (segun safetensors; no coherente con ResNet-18, dato no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red parte de un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause) y anade un cuello FPN. La cabeza de keypoints emplea DSNT (Differentiable Spatial to Numerical Transform), que aplica soft-argmax sobre mapas de calor para obtener coordenadas subpixel diferenciables de los 10 keypoints. La entrada es una imagen de muneca de 480x270 pixeles correspondiente al frame step-0 de la tarea. El checkpoint publicado corresponde a la epoca 28 de entrenamiento.

Los datos de entrenamiento son renderizados sinteticos generados por el motor `rc_engine` (pack de concursante `a4979fcf`) con la herramienta `record_gt` de la version B35, sobre 31 tareas publicas mas `tasks_extra`, cuatro salas, perfiles de evaluacion publico y ampliado, e incluyendo `real_cell`. El modelo no realiza RLHF ni DPO; es un regresor supervisado de keypoints. La validacion se hizo sobre semillas de entrenamiento reservadas (held-out), lo que implica que la generalizacion a imagenes reales no esta cuantificada en la model card.

## Capacidades

- Deteccion de 10 keypoints sobre la cara superior de una pieza de montaje: tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque.
- Estimacion de pose rigida 2D mediante retroproyeccion de keypoints sobre el plano superior de 115 mm.
- Salida de coordenadas XY en milimetros y angulo yaw en grados, con umbral de confianza implicito (cero casos "confidently wrong" reportados en validacion).
- Procesamiento de imagenes de muneca de 480x270 pixeles en el frame step-0.
- Integracion en pipeline de robotica via `LearnedFixtureEstimator("/weights")`, con ficheros bajo `perception/fixture/`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni capacidades multilingues.

## Casos de uso

- Localizacion de fixture en el arranque de una tarea de manipulacion: el modelo procesa la primera imagen de la camara de muneca y devuelve la pose 2D de la pieza sobre el plano de 115 mm, permitiendo a la politica de agarre planificar el punto de aproximacion con un error mediano sub-milimetrico en el dominio sintetico.
- Calibracion de celula robotica en simulacion: al estar entrenado con el motor `rc_engine`, sirve para validar el pipeline de percepcion completo antes de desplegar en hardware, comparando la pose estimada con la ground truth del simulador.
- Deteccion de taladros para insercion de pasadores: los tres centros de taladro detectados se usan como anclas para alinear la herramienta con los agujeros, con precision p95 inferior a 0,6 mm en validacion sintetica.
- Alineacion de bolsillos hexagonales: los tres centros de bolsillo permiten estimar el yaw de la pieza con error p95 de 0,158 grados, adecuado para orientar una llave o un inserto hexagonal.
- Verificacion de presencia y pose de pieza: la tasa de deteccion de 1,0 sobre 930 muestras held-out permite usarlo como comprobacion de que la pieza esta correctamente colocada antes de iniciar la tarea.
- Generacion de datos de evaluacion: el modelo puede actuar como referencia de percepcion en pruebas de regresion del pipeline de robotica, comparando sus salidas contra las de nuevas versiones del estimador.
- Integracion en bucle de control de bajo nivel: la salida de pose 2D retroproyectada alimenta el controlador de posicion del efector final en tareas de pick-and-place sobre la celda simulada.

## Benchmarks y rendimiento

Resultados de validacion declarados en la model card sobre 930 muestras de semillas de entrenamiento reservadas (datos renderizados, no reales):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Keypoints encontrados | 930 (tasa 1,0) |
| Error XY mediano | 0,188 mm |
| Error XY p95 | 0,570 mm |
| Error XY maximo | 0,895 mm |
| Error yaw mediano | 0,022 grados |
| Error yaw p95 | 0,158 grados |
| Error yaw maximo | 0,208 grados |
| Casos "confidently wrong" | 0 |

No se han publicado comparaciones con otros modelos de keypoints ni resultados sobre imagenes reales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para una ResNet-18 con FPN y cabeza DSNT; el repositorio ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU para inferencia por frame.
- Opciones de despliegue: el modelo se carga mediante `LearnedFixtureEstimator("/weights")` del paquete de robotica del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo). Despliegue tipico via PyTorch/TorchScript o exportacion a ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del backbone se espera del orden de milisegundos por frame en GPU consumer, pero es una estimacion no verificada.

## Comparativa con modelos similares

No disponible. La model card no referencia alternativas y no se dispone de datos de otros estimadores de pose de fixture comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente con datos renderizados por `rc_engine`; el rendimiento sobre imagenes reales de camara no esta cuantificado y puede degradarse por diferencias de iluminacion, textura, ruido de sensor y calibracion.
- La validacion usa semillas de entrenamiento reservadas del mismo motor de render, no un conjunto de test independiente de otro dominio; los errores sub-milimetricos reportados no deben extrapolarse a produccion real sin validacion adicional.
- El recuento de parametros reportado (49) es incoherente con la arquitectura descrita (ResNet-18 + FPN + DSNT) y debe tratarse como dato no fiable.
- Especifico de una unica pieza de montaje y de una camara de muneca a 480x270; no generaliza a otras geometrias, resoluciones ni puntos de vista sin reentrenamiento.
- Sin soporte de texto, idiomas, tool calling ni razonamiento; no es un modelo de lenguaje y no debe evaluarse como tal.
- Licencia CC BY 4.0 permite uso comercial con atribucion; requiere citar "SimReady Hardware" de projectsim y los pesos ImageNet de torchvision (BSD-3-Clause) segun la seccion de atribucion de la model card.
- El modelo depende del pipeline `policy/perception/learned_fixture.py` y de la convencion de planos de 115 mm del autor; reutilizarlo fuera de ese pipeline exige reimplementar la retroproyeccion y el ajuste de pose.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-heldhalf
- Dataset de atribucion (SimReady Hardware): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
