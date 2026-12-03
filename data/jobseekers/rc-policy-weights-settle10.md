# JobSeekers/rc-policy-weights-settle10

## Resumen

rc-policy-weights-settle10 es un checkpoint de pesos publicado por el usuario JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-settle10`, orientado a robótica y, más concretamente, a estimación de pose de un fixture (útil de montaje) a partir de una imagen de muñeca. Según la model card, el componente principal es `perception-fixture-v1`, una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT con soft-argmax que localiza 10 keypoints en la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.

El modelo no es un LLM ni un modelo generativo de texto: es un estimador perceptivo de regresión de pose que, a partir de una imagen de entrada de 480x270 píxeles, retroproyecta los keypoints sobre el plano superior de 115 mm y ajusta una pose rígida 2D (traslación en milímetros y guiñada en grados). Está pensado para integrarse en un pipeline de control robótico (`policy/perception/learned_fixture.py`) y se distribuye como pesos safetensors dentro de un repositorio de 0,2 GB.

Su relevancia es acotada y específica: sirve como pieza de percepción en un sistema mayor de manipulación o ensamblaje, con métricas de validación declaradas muy ajustadas (mediana de error XY de 0,188 mm y P95 de 0,570 mm sobre 930 muestras). No obstante, el dato de "49 parámetros totales" reportado por el repositorio es inconsistente con una ResNet-18, por lo que debe tratarse con cautela y verificarse contra los ficheros reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 con cuello FPN y cabeza de keypoints DSNT con soft-argmax; ajuste posterior de pose rígida 2D |
| Parametros totales | 49 (según metadatos safetensors del repo; inconsistente con una ResNet-18, verificar) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Entrada | Imagen de muñeca de 480x270 píxeles |
| Salida | 10 keypoints, retroproyección sobre plano de 115 mm y pose rígida 2D (XY en mm, yaw en grados) |
| Pipeline declarado | robotics |
| Tamaño del repositorio | 0,2 GB |
| Epoca de entrenamiento | 28 |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause) con un cuello FPN que agrega características multiescala, y una cabeza de detección de keypoints DSNT (Differentiable Spatial to Numerical Transform) que emplea soft-argmax para producir coordenadas subpíxel de forma diferenciable. El modelo detecta 10 keypoints en la imagen de muñeca del paso 0 y, en una etapa posterior fuera de la red, retroproyecta esos puntos sobre el plano superior de 115 mm del fixture y ajusta una transformación rígida 2D para obtener posición y orientación.

Los datos de entrenamiento fueron generados por el motor `rc_engine` (pack de concursante a4979fcf) mediante renderizado con `record_gt` de B35, cubriendo 31 tareas públicas más `tasks_extra`, con 4 salas por tarea y perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0. No se especifica en la información disponible el número total de imágenes, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización más allá de lo indicado.

## Capacidades

- Detección de 10 keypoints sobre la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D: traslación en el plano (XY en milímetros) y orientación (yaw en grados).
- Retroproyección geométrica sobre un plano conocido de 115 mm de altura.
- Funcionamiento sobre imágenes de muñeca de 480x270 píxeles en el paso 0 de la secuencia.
- Integración como módulo de percepción en un pipeline de control robótico (`LearnedFixtureEstimator("/weights")`).
- No soporta tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: es un modelo puramente perceptivo y de regresión.

## Casos de uso

- Localización de fixtures en una celda de ensamblaje: el modelo estima la pose del útil de montaje a partir de una sola imagen de muñeca, lo que permite al robot corregir la aproximación antes de la manipulación con errores sub-milimétricos declarados.
- Calibración de pinza y verificación de agarre: la detección de los centros de taladro y de las esquinas del bloque proporciona puntos de referencia para validar que la herramienta está alineada con el fixture antes de cerrar la pinza.
- Enclavamiento de piezas con bolsillos hexagonales: los tres centros de bolsillo permiten calcular el yaw del fixture y orientar el efector para insertar componentes hexagonales con la rotación correcta.
- Control de calidad en línea: la comparación entre la pose estimada y la pose nominal del fixture sirve para detectar desplazamientos o piezas mal colocadas en la celda.
- Reanudación tras fallo de percepción: al operar sobre la imagen del paso 0, el modelo puede reinicializar la estimación de pose si el tracking previo se pierde, sin necesidad de recalibrar la celda.
- Generación de datos sintéticos y aumento: el pipeline de renderizado con `record_gt` descrito en la model card puede reutilizarse para producir nuevos pares imagen-etiqueta y reentrenar o afinar el estimador en variantes del fixture.
- Integración en bucles de control visual: la salida de pose en milímetros y grados puede alimentar directamente un controlador de posición y orientación del brazo robótico.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de validación sobre semillas de entrenamiento retenidas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Keypoints encontrados | 930 |
| Tasa de detección (found_rate) | 1,0 |
| Error XY mediano | 0,1884 mm |
| Error XY P95 | 0,5697 mm |
| Error XY máximo | 0,8947 mm |
| Error de yaw mediano | 0,0217 grados |
| Error de yaw P95 | 0,1582 grados |
| Error de yaw máximo | 0,2082 grados |
| Falsos positivos confiados (confidently_wrong) | 0 |

No se han publicado resultados en benchmarks estándar de visión (por ejemplo, MMLU, HumanEval o GSM8K no aplican; tampoco se reportan métricas tipo PCK, ADD o ADD-S) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-18, es previsible que quepa holgadamente en GPUs de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible. Una ResNet-18 a 480x270 es ligera y probablemente ejecutable en GPUs de gama media o incluso en CPU, pero no hay datos oficiales.
- ¿Cabe en GPU de consumo? Muy probablemente sí, dado el tamaño del checkpoint, aunque no se especifica.
- Opciones de despliegue: carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un checkpoint muy específico de un pipeline propietario de robótica, sin referencias a alternativas como otros estimadores de pose de fixtures o detectores de keypoints genéricos. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-settle10 | 49 (según metadatos; verificar) | no aplica | Error XY mediano 0,188 mm (n=930) | cc-by-4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El dato de "49 parámetros totales" de los metadatos safetensors es incompatible con una ResNet-18; conviene inspeccionar los ficheros reales antes de asumir el tamaño del modelo.
- El modelo está entrenado y validado sobre datos renderizados por `rc_engine`; el salto a imágenes reales de una celda física no está cuantificado en la información disponible, aunque se menciona `real_cell` en el entrenamiento.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente ni sobre escenarios fuera de distribución.
- Depende de una geometría concreta: plano superior de 115 mm y un fixture con 3 taladros, 3 bolsillos hexagonales y 4 esquinas. Cambios en el útil o en la cámara requieren reentrenamiento o recalibración.
- No procesa texto ni admite instrucciones en lenguaje natural; no es un modelo de propósito general.
- Riesgo de alucinación en el sentido de detecciones erróneas no cuantificado más allá del campo `confidently_wrong = 0` en validación; en producción pueden aparecer falsos positivos con iluminación u oclusión adversas.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero obliga a citar los activos "SimReady Hardware" de projectsim y los pesos ImageNet de torchvision (BSD-3-Clause) según lo indicado en la model card.
- El repositorio tiene 316 descargas y 0 likes, sin señales de adopción comunitaria ni mantenimiento continuado; la fecha de creación indicada (2026-11-29) es futura respecto a la información habitual, lo que conviene verificar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-settle10
- Activos de entrenamiento "SimReady Hardware" (projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (BSD-3-Clause): no disponible como enlace directo en la información proporcionada
- Paper, blog o demo del modelo: no disponible
