# JobSeekers/rc-policy-weights-lean30

## Resumen

rc-policy-weights-lean30 es un conjunto de pesos de un modelo de percepción para robótica publicado por JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-lean30`. A pesar de su nombre orientado a "policy", el contenido real del repositorio corresponde a `perception-fixture-v1`, un estimador de pose aprendido que detecta puntos clave (keypoints) sobre la parte superior de un fixture de ensamblaje en imágenes de muñeca de un brazo robótico. El modelo resuelve el problema de localizar y orientar con precisión un objeto de mecanizado (con taladros, alojamientos hexagonales y bloques) a partir de una sola imagen de 480x270 píxeles.

La arquitectura es una ResNet-18 inicializada con pesos de ImageNet de torchvision, combinada con una FPN (Feature Pyramid Network) y una cabeza de detección de keypoints con DSNT (soft-argmax) que localiza 10 puntos: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque. A partir de esos puntos, el pipeline retroproyecta sobre el plano superior de 115 mm y ajusta una pose rígida 2D. El modelo se entrenó durante 28 épocas sobre datos renderizados sintéticamente por el motor `rc_engine` (pack de concursante a4979fcf) con 31 tareas públicas más `tasks_extra`, en 4 salas y perfiles de evaluación público y ampliado.

Es relevante en el contexto de robótica de manipulación y competiciones tipo "reality check" porque demuestra una aproximación de percepción puramente aprendida (frente a visión clásica con marcadores) con métricas de validación muy ajustadas: error mediano de 0,19 mm en XY y 0,02° en yaw sobre 930 muestras retenidas, con una tasa de detección del 100 % y cero casos de "confiadamente incorrecto". El repositorio es pequeño (0,2 GB) y la licencia CC BY 4.0 facilita su reutilización con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone, inicializado con ImageNet) + FPN + cabeza de keypoints con DSNT soft-argmax |
| Parametros totales | 49 (según metadatos de safetensors; el dato parece incompleto o referido a un tensor concreto, no al total del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada fija de 480x270 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de percepción visual) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red de detección de keypoints compuesta por un backbone ResNet-18 preentrenado en ImageNet (pesos de torchvision, licencia BSD-3-Clause) y una FPN que agrega características multi-escala. La cabeza de predicción usa DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax, lo que permite obtener coordenadas subpíxel diferenciables de los 10 keypoints objetivo. La entrada es una imagen de muñeca de 480x270 píxeles correspondiente al paso 0 (step-0 wrist image). Posteriormente, el módulo `policy/perception/learned_fixture.py` retroproyecta los keypoints sobre el plano superior de 115 mm y ajusta una pose rígida 2D (translación XY y rotación yaw).

El entrenamiento se realizó durante 28 épocas sobre datos renderizados sintéticamente por el motor `rc_engine` (contestant pack a4979fcf) usando B35 `record_gt`, abarcando 31 tareas públicas más `tasks_extra`, en 4 salas, con perfiles de evaluación público y ampliado, e incluyendo `real_cell`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de percepción. Los renders de entrenamiento incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0.

## Capacidades

- Detección de 10 keypoints sobre la parte superior de un fixture: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D (translación XY en milímetros y rotación yaw en grados) mediante retroproyección sobre el plano de 115 mm.
- Funcionamiento con una única imagen de muñeca de 480x270 píxeles (sin necesidad de secuencias ni múltiples vistas).
- Tasa de detección del 100 % en el conjunto de validación retenido (930 muestras).
- Precisión subpíxel gracias a la cabeza DSNT soft-argmax.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de fixtures en líneas de ensamblaje: el modelo detecta los keypoints del fixture en la imagen de muñeca y estima su pose con error sub-milimétrico, lo que permite al robot corregir la aproximación antes de insertar piezas en los taladros o alojamientos hexagonales.
- Alineación de precisión para inserción de componentes: con un error mediano de 0,19 mm en XY y 0,02° en yaw, es adecuado para tareas de ensamblaje que requieren tolerancias por debajo del milímetro.
- Verificación de colocación en celdas de fabricación: el pipeline puede comprobar que el fixture está en la pose esperada antes de iniciar el ciclo, reduciendo colisiones y errores de posicionamiento.
- Automatización de competiciones de robótica tipo "reality check": el modelo está entrenado con el motor `rc_engine` y perfiles de evaluación del concurso, por lo que sirve como componente de percepción listo para integrarse en un agente de manipulación.
- Calibración y ajuste fino de un pipeline de visión: al ser un modelo pequeño (0,2 GB) y con licencia CC BY 4.0, puede reentrenarse o adaptarse a nuevos fixtures con datos renderizados propios.
- Investigación en percepción aprendida frente a visión clásica: sirve como referencia para comparar detección de keypoints con DSNT frente a métodos basados en marcadores o segmentación, en entornos simulados y con `real_cell`.
- Prototipado rápido en robótica de laboratorio: su reducido tamaño permite desplegarlo en GPUs de consumo para pruebas de concepto de estimación de pose 2D.

## Benchmarks y rendimiento

Resultados de validación publicados en la model card (conjunto retenido de semillas de entrenamiento, n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Tasa de deteccion (found_rate) | 1,0 (930/930) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error yaw mediano | 0,0217° |
| Error yaw p95 | 0,1582° |
| Error yaw maximo | 0,2082° |
| Casos "confiadamente incorrectos" | 0 |

No se han publicado comparaciones con otros modelos de keypoints en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y el backbone ResNet-18, es probable que quepa holgadamente en GPUs de consumo, aunque no se confirma en la información.
- GPU recomendadas: no disponible. Un modelo de este tamaño puede ejecutarse en GPUs de gama media o incluso en CPU para inferencia puntual, pero no se documenta.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo y la arquitectura ResNet-18, aunque no se especifica.
- Opciones de despliegue: la model card indica la carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de detección de keypoints o estimación de pose para robótica.

## Limitaciones y advertencias

- Modelo de percepción específico para un fixture concreto: los 10 keypoints y el plano de 115 mm están definidos para este fixture; no generaliza a otros objetos sin reentrenamiento.
- Entrenado principalmente con datos renderizados sintéticamente; el rendimiento en entornos reales puede diferir, aunque se incluye `real_cell` en el entrenamiento.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto externo independiente, lo que puede sobreestimar la generalización.
- El campo "parámetros totales" de los metadatos (49) es inconsistente con la arquitectura descrita (ResNet-18 + FPN); debe tratarse con cautela.
- Sin información sobre sesgos, alucinación (no aplica en el sentido generativo) ni comportamiento fuera de distribución.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar a JobSeekers, projectsim (SimReady Hardware) y torchvision (BSD-3-Clause) según corresponda.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; su uso está acotado a percepción visual y estimación de pose.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-lean30
- Dataset de activos de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos de ImageNet ResNet-18 de torchvision (BSD-3-Clause): no disponible como enlace directo en la información proporcionada.
