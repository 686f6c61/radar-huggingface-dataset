# JobSeekers/rc-policy-weights-heldtilt

## Resumen

`rc-policy-weights-heldtilt` es un modelo de percepción para robótica publicado por JobSeekers bajo el identificador `perception-fixture-v1`. No es un modelo de lenguaje: es una red de detección de puntos clave (keypoints) basada en ResNet-18 con un cuello FPN y una cabeza DSNT con soft-argmax, entrenada para localizar la pose de una pieza (fixture) en imágenes de muñeca de un brazo robótico durante una tarea de ensamblaje. El modelo detecta 10 puntos clave en la cara superior del fixture (3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque) y, a partir de ellos, el código de política retroproyecta las coordenadas sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

El modelo resuelve un problema concreto de un pipeline de robótica de competición: estimar de forma fiable la posición y orientación de una pieza a partir de una única imagen de cámara de muñeca de 480x270 píxeles, en el paso 0 de la tarea. La relevancia es acotada: se trata de un componente interno de un sistema mayor (el `rc_engine`), con 50 descargas y sin métricas de benchmarks estándar, pero con una validación interna detallada sobre 930 muestras retenidas del conjunto de entrenamiento.

El tamaño del repositorio es de 0,2 GB y el recuento de parámetros reportado en safetensors es de 49, un dato que no es coherente con una ResNet-18 (que ronda los 11 millones de parámetros) y que probablemente refleja un recuento de tensores o un error de metadatos. El contexto, los idiomas y las capacidades generativas no aplican a este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN + cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors; no coherente con ResNet-18, probablemente recuento de tensores) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Tarea | robotics / keypoint-detection |
| Entrada | imagen 480x270 (imagen de muñeca, paso 0) |
| Salida | 10 keypoints (3 taladros, 3 alojamientos hexagonales, 4 esquinas) |
| Epoca de entrenamiento | 28 |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de detección de puntos clave: un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause), un cuello FPN para combinar características multi-escala y una cabeza DSNT que usa soft-argmax para producir coordenadas continuas de los 10 keypoints en lugar de mapas de calor discretos. La entrada es una imagen de muñeca de 480x270 píxeles. El modelo se entrenó durante 28 épocas.

Los datos de entrenamiento fueron renderizados sintéticamente por el motor `rc_engine` (pack de concursante `a4979fcf`) con `record_gt` de la versión B35, cubriendo 31 tareas públicas más `tasks_extra`, cuatro salas, perfiles de evaluación públicos y ampliados, e incluyendo `real_cell`. La validación se realizó sobre semillas de entrenamiento retenidas (n=930), con una tasa de detección del 100 % y errores de posición y orientación muy bajos (ver sección de benchmarks). No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de percepción.

## Capacidades

- Detección de 10 puntos clave en la cara superior de un fixture a partir de una imagen de muñeca de 480x270.
- Estimación de pose rígida 2D (posición xy y ángulo yaw) mediante retroproyección sobre el plano superior de 115 mm.
- Funcionamiento en el paso 0 de la tarea, es decir, con la pieza en su posición inicial.
- Integración con el pipeline de política mediante la clase `LearnedFixtureEstimator("/weights")`, con archivos bajo `perception/fixture/`.
- Alta fiabilidad en el conjunto de validación: tasa de detección del 100 % y cero casos "confidently wrong".
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües, por su naturaleza de modelo de percepción especializado.

## Casos de uso

- Estimación de pose de pieza en ensamblaje robótico: el modelo localiza los 10 keypoints del fixture en la imagen de muñeca y permite al brazo calcular la posición y orientación de la pieza antes de agarrarla o insertarla, con un error mediano de 0,19 mm en xy.
- Inicialización de tareas de manipulación: al ejecutarse en el paso 0, proporciona la pose inicial necesaria para planificar la trayectoria de aproximación sin necesidad de calibración manual por pieza.
- Control de calidad en línea de montaje: la baja tasa de falsos positivos ("confidently_wrong": 0) permite usarlo como verificador de que la pieza está correctamente colocada antes de continuar el ciclo.
- Sustitución de percepción basada en marcadores: al detectar geometría del propio fixture (taladros, alojamientos hexagonales y esquinas), evita depender de marcadores fiduciales impresos.
- Prototipado en simulación: los datos de entrenamiento se generan con `rc_engine`, por lo que el modelo puede reentrenarse o adaptarse a nuevas piezas dentro del mismo entorno simulado antes de desplegar en celda real.
- Investigación en robótica de competición: sirve como componente de referencia para pipelines de percepción en tareas de ensamblaje con cámara de muñeca, dado que la model card documenta el proceso de generación de datos y la validación.

## Benchmarks y rendimiento

La model card reporta una validación sobre semillas de entrenamiento retenidas (n=930), no benchmarks estándar de visión como MMLU o HumanEval (no aplicables). Los datos son:

| Metrica | Valor |
|---|---|
| Muestras de validacion (n) | 930 |
| Tasa de deteccion (found_rate) | 1,0 (930/930) |
| Error xy mediano (mm) | 0,1884 |
| Error xy p95 (mm) | 0,5697 |
| Error xy maximo (mm) | 0,8947 |
| Error yaw mediano (grados) | 0,0217 |
| Error yaw p95 (grados) | 0,1582 |
| Error yaw maximo (grados) | 0,2082 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados de benchmarks estándar ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura ResNet-18, es previsible que quepa en GPUs de consumo con pocos GB, pero no se confirma en la información.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del modelo, pero no se especifica.
- Opciones de despliegue: carga mediante `LearnedFixtureEstimator("/weights")` con archivos bajo `perception/fixture/`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de detección de keypoints para robótica ni métricas que permitan una comparación rigurosa. Se trata de un componente interno de un pipeline concreto, sin alternativas documentadas en la fuente.

## Limitaciones y advertencias

- Modelo de percepción especializado, no un modelo de lenguaje: no genera texto ni razona; cualquier expectativa de capacidades generativas es errónea.
- Entrenado exclusivamente con datos renderizados por `rc_engine`; el rendimiento en dominios visuales distintos (iluminación, cámaras, piezas) no está validado.
- La validación se hace sobre semillas de entrenamiento retenidas del mismo generador, no sobre un conjunto externo independiente, lo que puede sobreestimar la generalización.
- El recuento de parámetros reportado (49) es inconsistente con la arquitectura descrita; conviene verificar los pesos antes de usarlos en producción.
- No se documentan sesgos, pero al ser un modelo entrenado en simulación puede heredar sesgos del renderizador y del conjunto de tareas.
- Licencia cc-by-4.0: permite uso comercial con atribución; hay que respetar la atribución de "SimReady Hardware" de projectsim (CC BY 4.0) y de los pesos ImageNet de torchvision (BSD-3-Clause).
- No se especifican requisitos de hardware ni latencia, lo que dificulta planificar el despliegue en tiempo real.
- El modelo solo funciona en el paso 0 y con la pieza en su posición inicial; no cubre seguimiento durante la manipulación.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-heldtilt
- Dataset de atribución (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
