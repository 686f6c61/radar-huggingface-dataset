# JobSeekers/rc-policy-weights

## Resumen

`rc-policy-weights` es un repositorio de pesos publicado por JobSeekers que contiene un modelo de percepción para robótica, concretamente un estimador de pose de una pieza (fixture) a partir de una imagen de muñeca (wrist image) en un entorno de manipulación robótica. El modelo se denomina internamente `perception-fixture-v1` y resuelve el problema de localizar la pose 2D rígida de una pieza de hardware sobre un plano superior de 115 mm, detectando 10 puntos clave (keypoints) en la imagen.

Arquitectónicamente es una ResNet-18 con un cuello FPN y una cabeza de detección de keypoints con decodificación DSNT (soft-argmax), entrenada sobre imágenes de 480x270 píxeles. El checkpoint corresponde a la época 28 de entrenamiento y se distribuye en formato safetensors con un tamaño de repositorio de 0,3 GB. A pesar de que la ficha de Hugging Face reporta 49 parámetros totales, este dato es inconsistente con una ResNet-18 (que tiene del orden de 11 millones de parámetros); el valor de 49 probablemente refleja un recuento erróneo o un campo mal poblado en los metadatos, no el tamaño real de la red.

El modelo es relevante para pipelines de robótica industrial y de investigación que necesiten estimación de pose de piezas con precisión sub-milimétrica en el plano, sin depender de marcadores fiduciales. Su licencia CC BY 4.0 permite uso comercial con atribución, y su naturaleza ligera (ResNet-18) lo hace desplegable en GPUs de consumo o incluso en CPU para inferencia de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN + cabeza de keypoints con DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; inconsistente con ResNet-18, que tiene ~11M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de percepción visual) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tarea | keypoint-detection (detección de 10 keypoints y pose 2D rígida) |
| Resolución de entrada | 480x270 |
| Época del checkpoint | 28 |
| Tamaño del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es una red convolucional ResNet-18 inicializada con pesos ImageNet de torchvision (licencia BSD-3-Clause), a la que se añade un cuello Feature Pyramid Network (FPN) y una cabeza de detección de keypoints que emplea DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax para producir coordenadas continuas de 10 puntos clave: 3 centros de taladros (bore centres), 3 centros de alojamientos hexagonales (hex-pocket centres) y 4 esquinas de bloque (block corners). La entrada es la imagen de muñeca del paso 0 (step-0 wrist image) a 480x270 píxeles. A partir de los keypoints detectados, el pipeline `policy/perception/learned_fixture.py` retroproyecta los puntos sobre el plano superior de 115 mm y ajusta una pose 2D rígida (traslación xy y yaw).

Los datos de entrenamiento fueron generados sintéticamente mediante el motor `rc_engine` (contestant pack a4979fcf) con `record_gt` de B35, cubriendo 31 tareas públicas más `tasks_extra`, en 4 salas, con perfiles de evaluación públicos y ampliados, e incluyendo `real_cell`. No se especifica el número total de tokens ni de imágenes de entrenamiento, ni si hubo RLHF/DPO (no aplica a un modelo de percepción). La validación se realizó sobre semillas de entrenamiento retenidas (held-out train seeds) con 930 muestras, obteniendo una tasa de detección del 100% y errores de pose muy bajos (ver sección de benchmarks).

## Capacidades

- Detección de 10 keypoints en imágenes de muñeca de 480x270 píxeles: 3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque.
- Estimación de pose 2D rígida (traslación en xy y ángulo yaw) mediante retroproyección sobre un plano de 115 mm y ajuste rígido.
- Precisión sub-milimétrica en el plano: error mediano de 0,188 mm en xy y 0,022° en yaw sobre el conjunto de validación.
- Tasa de detección del 100% (930/930) en el conjunto de validación, sin casos de "confidently wrong" (0).
- Integración con el pipeline de robótica `policy/perception/learned_fixture.py` mediante la clase `LearnedFixtureEstimator("/weights")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente perceptivo).
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- **Manipulación robótica de precisión en ensamblaje**: el modelo localiza la pose de la pieza sobre el plano de trabajo con error sub-milimétrico (0,188 mm mediano), lo que permite al brazo robótico calcular la aproximación y el agarre sin necesidad de marcadores fiduciales en la pieza.
- **Recogida y colocación (pick-and-place) en celdas flexibles**: al estimar yaw con error mediano de 0,022°, el robot puede alinear la pieza con tolerancias estrechas antes de insertarla en un alojamiento, reduciendo fallos de inserción.
- **Calibración y verificación de célula robotizada**: el pipeline de retroproyección sobre el plano de 115 mm permite validar que la pose estimada coincide con la geometría esperada, útil para detectar desviaciones de calibración cámara-robot.
- **Automatización de tareas de tipo "reality check"**: dado que el modelo fue entrenado con renders sintéticos y validado sobre semillas retenidas, sirve como componente de percepción en entornos simulados para validar políticas de control antes de transferirlas a hardware real.
- **Inspección de posición de componentes en línea de producción**: con una sola imagen de muñeca y latencia baja (ResNet-18), el modelo puede ejecutarse a alta frecuencia para verificar que la pieza está correctamente posicionada antes de cada operación.
- **Prototipado rápido en robótica de investigación**: al ser un checkpoint ligero (0,3 GB) con licencia CC BY 4.0, investigadores pueden integrarlo en pipelines existentes (`LearnedFixtureEstimator`) y adaptarlo a nuevas piezas reentrenando la cabeza de keypoints.
- **Despliegue en hardware de borde**: por el tamaño reducido de la red (ResNet-18), es viable ejecutarlo en GPUs de consumo o en CPU junto al controlador del robot, sin depender de infraestructura cloud.

## Benchmarks y rendimiento

Resultados de validación reportados en la model card sobre semillas de entrenamiento retenidas (n=930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Keypoints encontrados | 930 |
| Tasa de deteccion (found_rate) | 1,0 (100%) |
| Error xy mediano (mm) | 0,1884 |
| Error xy p95 (mm) | 0,5697 |
| Error xy maximo (mm) | 0,8947 |
| Error yaw mediano (grados) | 0,0217 |
| Error yaw p95 (grados) | 0,1582 |
| Error yaw maximo (grados) | 0,2082 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados comparativos con otros modelos de estimación de pose en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de una ResNet-18 (~11M parámetros reales, aunque los metadatos indiquen 49), la inferencia en FP32 requiere del orden de 0,5-1 GB de VRAM para un batch pequeño; en FP16 o INT8, menos de 0,5 GB. Cifra estimada, no confirmada en la model card.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente; se puede usar RTX 3060, RTX 4090, A100 o H100 sin problema. También es viable en CPU para inferencia de baja frecuencia.
- **¿Cabe en GPU de consumo?**: sí, en cualquier GPU de consumo moderna (GTX 1650 en adelante) e incluso en placas integradas con suficiente memoria compartida.
- **Opciones de despliegue**: al ser un checkpoint safetensors con código Python asociado (`LearnedFixtureEstimator`), el despliegue natural es mediante PyTorch/TorchScript. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de visión de este tipo). Se puede exportar a ONNX o TensorRT para optimización.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada. Por el tamaño de la red, se espera latencia de pocos milisegundos por imagen en GPU moderna, pero es una estimación no confirmada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de estimadores de pose 2D basados en keypoints con backbone CNN ligero (ResNet-18 + FPN + DSNT), alternativa a enfoques clásicos de visión por computador (detección de contornos, plantillas) o a modelos de pose 6D más pesados. No se han publicado comparativas numéricas con alternativas en la información disponible.

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights (perception-fixture-v1) | ~11M (metadatos: 49) | Imagen 480x270 | Keypoints + pose 2D | CC BY 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Especificidad de la pieza y del dominio**: el modelo está entrenado para una pieza concreta (fixture con 3 taladros, 3 alojamientos hexagonales y 4 esquinas) y un plano de 115 mm; no generaliza a otras geometrías sin reentrenamiento.
- **Dependencia de la cámara y del montaje**: la entrada es la imagen de muñeca del paso 0 a 480x270; cambios en la cámara, iluminación o calibración pueden degradar la precisión.
- **Entrenamiento puramente sintético**: los datos provienen de renders del motor `rc_engine`, con inclusión de `real_cell`, pero no se documenta una validación extensa en hardware real; existe riesgo de brecha sim-to-real.
- **Riesgo de alucinación de keypoints**: aunque la validación reporta 0 casos "confidently wrong", el modelo podría producir detecciones erróneas con alta confianza en imágenes fuera de distribución.
- **Metadatos inconsistentes**: el campo de parámetros totales (49) no concuerda con la arquitectura ResNet-18 declarada; conviene verificar el checkpoint real antes de confiar en ese dato.
- **Licencia CC BY 4.0**: permite uso comercial con atribución; es necesario citar a JobSeekers, a projectsim (SimReady Hardware, CC BY 4.0) y a torchvision (BSD-3-Clause) según la sección de atribución de la model card.
- **Sin soporte multilingüe ni de texto**: no es un modelo de lenguaje; no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- **Caveat para producción**: no se documentan pruebas de robustez ante oclusiones, reflejos o piezas deformadas; se recomienda validar en la celda real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights
- Dataset de atribución (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet ResNet-18 de torchvision (BSD-3-Clause): no disponible como enlace directo en la información proporcionada
