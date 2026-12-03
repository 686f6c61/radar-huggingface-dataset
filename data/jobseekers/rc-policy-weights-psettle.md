# JobSeekers/rc-policy-weights-psettle

## Resumen

`rc-policy-weights-psettle` es un conjunto de pesos de percepción para robótica publicado en Hugging Face por el usuario JobSeekers bajo el identificador `perception-fixture-v1`. No es un modelo de lenguaje: se trata de una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT con soft-argmax, entrenada para localizar 10 puntos clave en la parte superior de un fixture (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloques) a partir de una imagen de muñeca de 480x270 píxeles.

El modelo resuelve un problema de estimación de pose 2D en un entorno de manipulación robótica: a partir de los keypoints detectados, el código asociado (`policy/perception/learned_fixture.py`) los reproyecta sobre el plano superior de 115 mm y ajusta una pose rígida 2D. Es relevante para pipelines de robótica que necesitan inicialización de pose de objetos con precisión sub-milimétrica antes de ejecutar una política de control.

El repositorio es pequeño (0,2 GB) y los metadatos de safetensors indican 49 parámetros totales, un dato que no concuerda con la arquitectura descrita (ResNet-18 + FPN), por lo que debe interpretarse con cautela: probablemente corresponda a un recuento parcial o a tensores auxiliares, no al total real de la red. La validación reportada por el autor sobre semillas de entrenamiento retenidas muestra una tasa de detección del 100 % y errores medianos de 0,19 mm en XY y 0,02 grados en yaw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; no coherente con la arquitectura descrita, tratar como no fiable) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause), un cuello FPN para agregación multiescala y una cabeza de detección de keypoints con DSNT y soft-argmax, que permite gradientes diferenciables sobre coordenadas espaciales. La entrada es una imagen de muñeca de 480x270 píxeles correspondiente al paso 0 de la tarea, y la salida son 10 keypoints que se reproyectan sobre el plano superior de 115 mm para ajustar una pose rígida 2D.

El entrenamiento se realizó con datos renderizados por `rc_engine` (pack de concursante a4979fcf) usando `record_gt` sobre 31 tareas públicas más tareas extra, en 4 salas y con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. El checkpoint corresponde a la época 28. No se especifican en la información disponible el número de tokens ni la composición exacta del dataset, ni si hubo RLHF o DPO (no aplica en este dominio). La atribución indica que los renders de entrenamiento usan "SimReady Hardware" de projectsim bajo CC BY 4.0.

## Capacidades

- Detección de 10 keypoints de la parte superior de un fixture: 3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloques.
- Estimación de pose rígida 2D mediante reproyección sobre el plano superior de 115 mm.
- Funcionamiento sobre imágenes de muñeca de 480x270 píxeles en el paso 0 de la tarea.
- Integración con el pipeline de percepción del autor mediante `LearnedFixtureEstimator("/weights")`.
- Precisión reportada en validación: error XY mediano de 0,19 mm, p95 de 0,57 mm y máximo de 0,89 mm; error de yaw mediano de 0,02 grados, p95 de 0,16 grados y máximo de 0,21 grados.
- Tasa de detección del 100 % (930 de 930) sobre semillas retenidas, con 0 casos "confidently wrong".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Inicialización de pose de fixtures en células robóticas: el modelo detecta los keypoints del fixture en la imagen de muñeca y el código asociado ajusta la pose 2D, proporcionando el estado inicial necesario antes de ejecutar una política de manipulación.
- Control de precisión en ensamblaje: con errores XY por debajo de 0,2 mm en mediana, es adecuado para tareas de inserción o alineación donde la tolerancia es sub-milimétrica.
- Verificación de calibración cámara-robot: la reproyección sobre el plano de 115 mm permite validar la cadena de calibración comparando la pose estimada con la pose de ground truth.
- Automatización de recogida y colocación (pick-and-place): la pose estimada del fixture alimenta el planificador de agarre y la trayectoria del efector final.
- Generación de datos sintéticos y evaluación: al estar entrenado con renders de `rc_engine`, puede usarse para comparar el rendimiento sim-a-real en el perfil `real_cell`.
- Detección de fallos de percepción en producción: la métrica `confidently_wrong` a 0 en validación permite monitorizar la fiabilidad de la estimación y disparar una reclasificación si la confianza cae.
- Investigación en percepción robótica: sirve como baseline reproducible de detección de keypoints con DSNT sobre un dominio de fixtures concreto.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados son los de validación interna del autor sobre semillas de entrenamiento retenidas (n = 930):

| Métrica | Mediana | p95 | Máximo |
|---|---|---|---|
| Error XY (mm) | 0,188 | 0,570 | 0,895 |
| Error yaw (grados) | 0,022 | 0,158 | 0,208 |

| Métrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Detecciones encontradas | 930 |
| Tasa de detección | 1,0 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura ResNet-18, es esperable que quepa holgadamente en GPUs de consumo, pero no se confirma en la información.
- GPU recomendadas: no disponibles; una ResNet-18 a 480x270 es ligera y probablemente funcione en GPUs de gama media, pero el autor no lo especifica.
- ¿Cabe en GPU de consumo? Probablemente sí, dado el tamaño del checkpoint, aunque no se confirma.
- Opciones de despliegue: el autor indica la carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de detección de keypoints o estimación de pose para robótica.

## Limitaciones y advertencias

- El dato de 49 parámetros totales en safetensors no es coherente con la arquitectura descrita (ResNet-18 + FPN); conviene verificar el recuento real antes de usarlo en producción.
- El modelo está entrenado exclusivamente con renders sintéticos de `rc_engine`; el rendimiento en imágenes reales fuera de las condiciones del perfil `real_cell` no está documentado.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente ni sobre datos reales externos.
- Es un modelo específico de dominio: solo detecta los 10 keypoints del fixture descrito y no generaliza a otros objetos o configuraciones.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- Licencia CC BY 4.0: permite uso comercial con atribución; deben respetarse las atribuciones de "SimReady Hardware" (projectsim) y de los pesos ImageNet de torchvision (BSD-3-Clause).
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de detecciones erróneas con alta confianza en condiciones de imagen distintas a las de entrenamiento; el autor reporta 0 casos "confidently wrong" solo en validación interna.
- No se documentan sesgos demográficos ni lingüísticos por la naturaleza del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-psettle
- Dataset de atribución "SimReady Hardware" (projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (BSD-3-Clause): no se proporciona URL en la información disponible.
