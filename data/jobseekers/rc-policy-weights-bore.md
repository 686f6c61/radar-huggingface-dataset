# JobSeekers/rc-policy-weights-bore

## Resumen

rc-policy-weights-bore es un modelo de percepción para robótica publicado por JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-bore`. No es un modelo de lenguaje: se trata de una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza de regresión DSNT (soft-argmax) que localiza 10 puntos clave en la parte superior de un utillaje (fixture) a partir de una imagen de muñeca de 480x270 píxeles. Concretamente detecta 3 centros de taladro (bore), 3 centros de bolsillo hexagonal y 4 esquinas de bloque.

El modelo resuelve un problema muy concreto dentro de un pipeline de manipulación robótica: estimar la pose rígida 2D de un fixture en el paso 0 a partir de la imagen de la cámara de muñeca, retroproyectando los keypoints sobre el plano superior de 115 mm y ajustando una transformación rígida. Es relevante para quien evalúe componentes de percepción en entornos de competición o simulación, porque publica métricas de validación muy detalladas sobre semillas de entrenamiento retenidas.

El repositorio es pequeño (0,2 GB) y el recuento de parámetros reportado en safetensors es de 49, un dato que no es coherente con una ResNet-18 + FPN y que probablemente refleja un problema de serialización o de recuento en los metadatos. La model card indica que los pesos se cargan mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 segun metadatos safetensors (no coherente con la arquitectura descrita; no disponible el recuento real) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de detección de keypoints: backbone ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause), cuello FPN para combinar características multiescala y cabeza de regresión DSNT con soft-argmax para producir coordenadas continuas de los 10 keypoints. La entrada es una imagen de muñeca de 480x270. El modelo se entrena hasta la época 28 y la inferencia se integra en `policy/perception/learned_fixture.py`, que retroproyecta los keypoints sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

Los datos de entrenamiento son renders sintéticos generados por el motor rc_engine (pack de concursante a4979fcf) con `record_gt` de B35, cubriendo 31 tareas públicas más tareas extra, 4 salas, perfiles de evaluación públicos y ampliados, e incluyendo `real_cell`. La model card no indica el número de tokens ni de imágenes de entrenamiento, ni si hubo ajuste fino con datos reales más allá de la mención a `real_cell`. Los renders incorporan "SimReady Hardware" de projectsim bajo CC BY 4.0.

## Capacidades

- Detección de 10 keypoints en la parte superior del fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D (traslación en mm y rotación en grados) mediante retroproyección sobre el plano de 115 mm.
- Funcionamiento sobre imagen de muñeca de 480x270 en el paso 0 del episodio.
- Métricas de validación publicadas sobre semillas retenidas: found_rate 1,0 sobre 930 muestras, error XY mediano de 0,188 mm, p95 de 0,570 mm y máximo de 0,895 mm; error de yaw mediano de 0,022 grados, p95 de 0,158 grados y máximo de 0,208 grados; cero casos de "confidently wrong".
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un componente de percepción específico.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de fixtures en células de montaje: el modelo estima la pose del utillaje en la imagen de muñeca antes de que el robot agarre o inserte piezas, con error sub-milimétrico en XY según la validación publicada.
- Alineación de precisión para inserción de pasadores: los centros de taladro detectados permiten calcular el offset necesario para alinear el efector con los agujeros del fixture.
- Calibración de cámara de muñeca en simulación: al retroproyectar keypoints sobre un plano conocido de 115 mm, sirve para verificar la cadena de transformaciones cámara-robot.
- Evaluación de pipelines de percepción en competición: las métricas de validación publicadas (found_rate, error XY y yaw, confidently_wrong) permiten comparar variantes del componente sin reentrenar.
- Generación de datos sintéticos anotados: el pipeline de renders con `record_gt` descrito puede reutilizarse para producir pares imagen-pose para otras tareas de manipulación.
- Detección de esquinas de bloque para tareas de apilado o clasificación: las 4 esquinas permiten estimar la orientación de bloques sobre el fixture.
- Control visual basado en pose en el paso 0: la pose estimada alimenta la política de agarre antes de que empiece el bucle de control.

## Benchmarks y rendimiento

La model card publica una validación sobre semillas de entrenamiento retenidas (n=930):

| Metrica | Valor |
|---|---|
| Muestras | 930 |
| Keypoints encontrados | 930 (found_rate 1,0) |
| Error XY mediano | 0,188 mm |
| Error XY p95 | 0,570 mm |
| Error XY maximo | 0,895 mm |
| Error yaw mediano | 0,022 grados |
| Error yaw p95 | 0,158 grados |
| Error yaw maximo | 0,208 grados |
| Casos "confidently wrong" | 0 |

No se han publicado comparaciones con otros modelos de keypoints ni resultados en conjuntos de datos externos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; una ResNet-18 con FPN y entrada 480x270 es un modelo pequeno que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna deberian ser suficientes para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada de los ultimos anos.
- Opciones de despliegue: el modelo se carga mediante `LearnedFixtureEstimator("/weights")` en el codigo del autor; al ser safetensors de PyTorch, puede exportarse a ONNX o TensorRT para despliegue embebido. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. A nivel cualitativo, la categoria equivalente seria la de detectores de keypoints 2D para robotica (por ejemplo, variantes de ResNet + heatmap o DSNT), pero no se han encontrado resultados publicados que permitan una comparacion numerica fiable.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rc-policy-weights-bore | no disponible (metadatos indican 49) | no aplica | CC BY 4.0 | Hugging Face |
| Alternativas de keypoint detection | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: solo detecta los 10 keypoints definidos sobre un fixture concreto; no generaliza a otras geometrias sin reentrenamiento.
- Entrenado principalmente con renders sinteticos de rc_engine; el rendimiento en imagenes reales fuera de la celda `real_cell` no esta cuantificado en la model card.
- El recuento de parametros reportado (49) es incoherente con la arquitectura descrita; conviene verificar los pesos reales antes de usarlos en produccion.
- Las metricas de validacion se calculan sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente de otro dominio.
- Riesgo de alucinacion en el sentido de detecciones erroneas con alta confianza: la model card reporta 0 casos "confidently wrong" en validacion, pero no cubre dominios fuera de distribucion.
- Licencia CC BY 4.0 permite uso comercial con atribucion; hay que mantener la atribucion a projectsim (SimReady Hardware) y a torchvision (BSD-3-Clause) segun lo indicado.
- No es un modelo de lenguaje: no soporta texto, tool calling ni agentes; cualquier uso en ese sentido es un error de categoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-bore
- Dataset SimReady Hardware (projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Repositorio de pesos torchvision (ResNet-18, BSD-3-Clause): no disponible como enlace directo en la informacion proporcionada
