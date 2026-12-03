# JobSeekers/rc-policy-weights-inhand

## Resumen

`rc-policy-weights-inhand` es un conjunto de pesos publicado por el usuario JobSeekers en Hugging Face bajo el identificador `perception-fixture-v1`, una red de deteccion de keypoints basada en ResNet-18 con un cuello FPN y decodificacion DSNT (soft-argmax) entrenada para localizar la pose de una pieza de tipo "fixture" en imagenes de muneca de un brazo robotico. El modelo detecta 10 keypoints concretos en la cara superior de la pieza (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque) y, mediante retroproyeccion sobre el plano superior de 115 mm, ajusta una pose rigida 2D (traslacion y guinada).

El modelo forma parte de un pipeline de robotica de competicion (el autor menciona `rc_engine`, un "contestant pack" y perfiles de evaluacion), y su funcion es proporcionar una estimacion de pose suficientemente precisa como para inicializar o verificar la politica de manipulacion. Los resultados de validacion reportados son notables para una tarea de percepcion industrial: sobre 930 muestras de validacion, una tasa de deteccion del 100 %, un error mediano en el plano XY de 0,188 mm, un percentil 95 de 0,570 mm y un error maximo de 0,895 mm; el error angular mediano es de 0,022 grados con un maximo de 0,208 grados.

Es relevante ahora porque demuestra un enfoque practico y ligero (repo de 0,2 GB, backbone ResNet-18 preentrenado en ImageNet) para perception en robotica de precision sub-milimetrica, con datos de entrenamiento generados por simulacion y validacion sobre semillas retenidas. No obstante, se trata de un artefacto muy especifico de un dominio concreto (una pieza y una camara determinadas), no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone) + FPN + cabeza de keypoints con DSNT soft-argmax |
| Parametros totales | 49 (segun metadatos de safetensors; no coherente con un ResNet-18, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red de deteccion de keypoints para vision por computador: un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause), un cuello FPN para combinar caracteristicas multi-escala y una cabeza que predice mapas de calor decodificados mediante DSNT (Differentiable Spatial to Numerical Transform), es decir, soft-argmax que permite entrenamiento end-to-end con gradientes sobre las coordenadas. La entrada es una imagen de 480x270 pixeles procedente de la camara de muneca en el paso 0 de la tarea. El checkpoint corresponde a la epoca 28.

Los datos de entrenamiento fueron generados por el motor de simulacion `rc_engine` (contestant pack a4979fcf) usando `record_gt` de la version B35, sobre 31 tareas publicas mas tareas extra, por 4 salas, con perfiles de evaluacion publicos y ampliados, incluyendo el perfil `real_cell`. La validacion se realizo sobre semillas de entrenamiento retenidas (n=930), con 930 detecciones encontradas, tasa de exito del 100 % y cero casos "confidently wrong". No se documenta el numero total de tokens ni de imagenes de entrenamiento, ni si hubo etapas de RLHF/DPO (no aplicables en este dominio).

## Capacidades

- Deteccion de 10 keypoints en la cara superior de una pieza (fixture) a partir de una imagen de muneca de 480x270.
- Localizacion de 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Retroproyeccion de keypoints sobre el plano superior de 115 mm y ajuste de pose rigida 2D (traslacion XY y guinada).
- Estimacion de pose con error sub-milimetrico en validacion (mediana 0,188 mm en XY).
- Salida con indicador de deteccion (found/found_rate) y ausencia de casos "confidently wrong" en el conjunto de validacion reportado.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de percepcion visual.
- No dispone de modo "thinking", vision general, audio ni generacion de texto.

## Casos de uso

- Inicializacion de la politica de manipulacion: el estimador de pose proporciona la pose inicial de la pieza en el paso 0, que la politica de agarre usa como condicion de partida; la precision sub-milimetrica reportada (mediana 0,188 mm) es adecuada para tareas de insercion y alineacion.
- Verificacion de percepcion en entornos simulados: al estar entrenado con renders de `rc_engine`, sirve para comprobar que el pipeline de simulacion genera observaciones coherentes antes de transferir a celda real.
- Control de calidad en lineas de montaje: deteccion de la pose de una pieza concreta en imagenes de camara de muneca para comprobar que esta correctamente presentada antes de la operacion.
- Benchmark interno de percepcion robotica: el conjunto de validacion de 930 muestras con metricas de error XY y de guinada permite comparar variantes de backbone, cuantizacion o preprocesado de imagen.
- Prototipado de tareas pick-and-place: la salida de pose rigida 2D (x, y, yaw) se integra directamente en el controlador del brazo para aproximaciones y agarres.
- Investigacion en deteccion de keypoints con DSNT: el checkpoint y la configuracion (ResNet-18 + FPN + soft-argmax, entrada 480x270) sirven como referencia reproducible para experimentos de regresion de coordenadas.
- Docencia y divulgacion: ejemplo compacto (0,2 GB) de pipeline completo de percepcion (backbone preentrenado, FPN, DSNT, retroproyeccion y ajuste de pose) que cabe en recursos modestos.

## Benchmarks y rendimiento

Resultados de validacion reportados por el autor (semillas retenidas, n=930):

| Metrica | Valor |
|---|---|
| Muestras de validacion | 930 |
| Detecciones encontradas | 930 |
| Tasa de deteccion (found_rate) | 1,0 |
| Error XY mediano (mm) | 0,188 |
| Error XY p95 (mm) | 0,570 |
| Error XY maximo (mm) | 0,895 |
| Error de guinada mediano (grados) | 0,022 |
| Error de guinada p95 (grados) | 0,158 |
| Error de guinada maximo (grados) | 0,208 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,2 GB) y un backbone ResNet-18, se espera un consumo de memoria muy bajo, apto para GPU de gama baja, aunque no se confirma en la informacion.
- GPU recomendadas: no disponibles en la informacion; un ResNet-18 a 480x270 es compatible con GPUs consumer (por ejemplo, RTX 3060 o superiores) y con aceleradores de borde, pero no se aportan datos de latencia.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del modelo; sin cifras oficiales de VRAM.
- Opciones de despliegue: la model card indica la carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-inhand (perception-fixture-v1) | 49 (metadatos) | no aplica | Deteccion de keypoints y pose 2D de fixture | CC BY 4.0 | Hugging Face |
| ResNet-18 (torchvision, ImageNet) | ~11,7 M | no aplica | Clasificacion de imagen | BSD-3-Clause | torchvision |
| Otros detectores de keypoints roboticos | no disponible | no disponible | Pose de objetos | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas directas en la informacion proporcionada; la comparativa con modelos de la misma categoria (estimadores de pose de objetos para robotica) no esta disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una unica pieza (fixture), una unica camara de muneca y una unica configuracion de tarea; no generaliza a otras piezas, camaras ni disposiciones sin reentrenamiento.
- Dependencia del simulador: los datos de entrenamiento son renders de `rc_engine`; el salto a celda real (`real_cell` se incluye en el entrenamiento, pero no se aportan metricas separadas) puede degradar la precision.
- Los metadatos de safetensors indican 49 parametros totales, incoherente con un ResNet-18 (del orden de millones); probablemente el campo refleja otra magnitud (por ejemplo, numero de tensores o ficheros). No debe interpretarse como el tamano real del modelo.
- No es un modelo de lenguaje: no tiene contexto, idiomas, tool calling ni razonamiento; cualquier uso en esos dominios es inadecuado.
- Riesgo de fallo silencioso en escenarios fuera de distribucion: aunque la validacion reporta cero casos "confidently wrong", esta metrica solo cubre semillas retenidas del mismo simulador.
- Licencia CC BY 4.0: permite uso comercial con atribucion; deben respetarse las atribuciones de terceros (SimReady Hardware de projectsim, CC BY 4.0, y pesos ImageNet de torchvision, BSD-3-Clause).
- No se documentan sesgos, cuantizaciones soportadas ni requisitos minimos de hardware; la ausencia de estos datos dificulta la planificacion de produccion.
- El identificador del repo (`rc-policy-weights-inhand`) sugiere pesos de politica, pero la model card describe exclusivamente un modulo de percepcion; conviene verificar el contenido real de los ficheros antes de integrarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-inhand
- Dataset de atribucion (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (origen del backbone): no disponible en la informacion proporcionada
- Paper o blog del metodo DSNT: no disponible en la informacion proporcionada
- Repositorio del motor `rc_engine`: no disponible en la informacion proporcionada
