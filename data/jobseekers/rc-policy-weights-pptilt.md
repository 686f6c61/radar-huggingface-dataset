# JobSeekers/rc-policy-weights-pptilt

## Resumen

`rc-policy-weights-pptilt` es un modelo de visión para robótica publicado por el usuario JobSeekers en Hugging Face bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje: se trata de una red de detección de puntos clave (keypoints) diseñada para localizar la pose de una pieza de fijación (fixture) en imágenes de muñeca de un brazo robótico. Concretamente, detecta 10 keypoints en la cara superior de la pieza (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloques) y, a partir de ellos, ajusta una pose rígida 2D.

El modelo emplea una arquitectura ResNet-18 con un cuello FPN y una cabeza de regresión de keypoints con soft-argmax DSNT. Trabaja sobre imágenes de 480x270 píxeles y fue entrenado durante 28 épocas con datos renderizados por un motor de simulación propio (`rc_engine`). Su relevancia radica en que forma parte del pipeline de percepción de un sistema robótico de competición, donde la estimación precisa de la pose de la pieza es un paso crítico para la manipulación.

El repositorio es muy ligero (0,2 GB) y el recuento de parámetros reportado en safetensors es de 49, un dato que no se corresponde con una ResNet-18 estándar (que ronda los 11 millones de parámetros). Esta discrepancia sugiere que el campo de parámetros del repo no refleja el tamaño real de la red o que los pesos están almacenados de forma fragmentada; conviene tratarlo con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors; no coherente con ResNet-18, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 480x270 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red parte de un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause). Sobre el backbone se añade un cuello FPN (Feature Pyramid Network) que combina características multiescala, y una cabeza de detección de keypoints que usa DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax para producir coordenadas continuas de los 10 puntos de interés. La entrada es una imagen de muñeca de 480x270 píxeles correspondiente al paso 0 de la tarea. Las coordenadas detectadas se retroproyectan sobre el plano superior de la pieza (a 115 mm) y se ajusta una pose rígida 2D que devuelve traslación (x, y) y orientación (yaw).

El entrenamiento se realizó durante 28 épocas con datos sintéticos renderizados por el motor `rc_engine` (pack de concursante a4979fcf), usando la herramienta `record_gt` sobre 31 tareas públicas más tareas extra, cuatro habitaciones y perfiles de evaluación públicos y ampliados, incluyendo el perfil `real_cell`. Los renders incorporan activos "SimReady Hardware" del proyecto projectsim, licenciados bajo CC BY 4.0. No se documenta el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de percepción.

## Capacidades

- Detección de 10 keypoints en la cara superior de una pieza de fijación: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Regresión de coordenadas continuas mediante soft-argmax (DSNT), lo que permite estimaciones subpíxel.
- Retroproyección de keypoints sobre un plano de 115 mm y ajuste de pose rígida 2D (traslación y yaw).
- Funcionamiento sobre imágenes de muñeca de 480x270 píxeles en el paso 0 de la tarea.
- Salida con puntuación de confianza implícita en el ajuste (el informe de validación incluye el campo `confidently_wrong`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un componente de percepción puro.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de piezas en células de montaje: el modelo estima la pose de la pieza de fijación a partir de una sola imagen de muñeca, lo que permite al brazo robótico planificar la aproximación y el agarre con una precisión de décimas de milímetro en el plano.
- Enclavamiento de agarre (grasp alignment): con la pose 2D ajustada, el sistema puede alinear la pinza con los taladros o alojamientos hexagonales antes de insertar componentes.
- Verificación de presencia y orientación de pieza: la tasa de detección reportada (930 de 930 en validación) permite usar el modelo como comprobación de que la pieza está presente y correctamente orientada antes de iniciar una maniobra.
- Calibración y validación de pipelines de percepción: al ser un componente aislado con métricas de error publicadas, sirve como referencia para comparar estimadores de pose alternativos en el mismo banco de pruebas.
- Automatización de tareas de competición robótica: encaja en el pipeline de un concursante que necesite estimar la pose de la pieza en el primer paso de una secuencia de manipulación.
- Generación de datos sintéticos y aumento de dataset: la combinación de renders del motor `rc_engine` con el modelo permite etiquetar automáticamente nuevas imágenes y ampliar el conjunto de entrenamiento.
- Inspección de calidad en el plano: la retroproyección sobre el plano superior permite medir desplazamientos y rotaciones de la pieza respecto a la pose nominal.

## Benchmarks y rendimiento

La model card reporta métricas de validación sobre semillas de entrenamiento reservadas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Detecciones encontradas | 930 (found_rate = 1,0) |
| Error xy mediano | 0,1884 mm |
| Error xy p95 | 0,5697 mm |
| Error xy máximo | 0,8947 mm |
| Error yaw mediano | 0,0217 grados |
| Error yaw p95 | 0,1582 grados |
| Error yaw máximo | 0,2082 grados |
| Falsos positivos confiados (confidently_wrong) | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. Tampoco se ofrecen comparaciones con otros estimadores de pose en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura ResNet-18, la inferencia cabría holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna con al menos 4 GB de VRAM; una RTX 3060, RTX 4090 o A100 son suficientes. Para entrenamiento o lotes grandes se recomienda A100 o H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más, aunque el dato exacto no está publicado.
- Opciones de despliegue: al ser un modelo de visión con pesos safetensors, se integra mediante el cargador `LearnedFixtureEstimator("/weights")` del propio proyecto; también podría exportarse a ONNX o TensorRT para inferencia de baja latencia, aunque no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros estimadores de pose de piezas en la información proporcionada. Como referencia cualitativa, se puede comparar con alternativas genéricas de la misma categoría:

| Modelo | Tipo | Entrada | Salida | Licencia |
|---|---|---|---|---|
| rc-policy-weights-pptilt (este) | ResNet-18 + FPN + DSNT | Imagen 480x270 | 10 keypoints y pose 2D | CC BY 4.0 |
| Estimadores de pose 6D genéricos (p. ej. FoundationPose, no verificado) | Varía | RGB-D o RGB | Pose 6D | Varía |
| Detección de keypoints con HRNet (no verificado) | CNN multiescala | Imagen | Mapas de calor | Varía |

Los datos de los modelos alternativos no están verificados en la información disponible y se incluyen solo como orientación; no se han publicado comparativas numéricas frente a ellos.

## Limitaciones y advertencias

- El recuento de parámetros reportado (49) no es coherente con una ResNet-18, lo que sugiere un error en los metadatos del repo o un almacenamiento fragmentado de pesos; conviene verificar el tamaño real antes de integrarlo.
- El modelo está entrenado exclusivamente con datos sintéticos renderizados por `rc_engine`; su generalización a imágenes reales no está validada en la model card, aunque se menciona un perfil `real_cell` en el entrenamiento.
- La validación se realizó sobre semillas de entrenamiento reservadas, no sobre un conjunto externo independiente, lo que puede sobreestimar el rendimiento real.
- Depende de una pieza de fijación concreta y de una cámara de muñeca en el paso 0; no es un estimador de pose genérico ni funciona con otras geometrías sin reentrenamiento.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.
- Riesgo de alucinación en el sentido de falsos positivos: aunque la model card reporta 0 falsos positivos confiados en validación, no se documenta el comportamiento fuera de distribución.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar el modelo y los activos "SimReady Hardware" de projectsim, así como los pesos ImageNet de torchvision (BSD-3-Clause).
- No se documentan sesgos demográficos ni de otro tipo, al no procesar personas ni texto.
- La fecha de creación del repo (2026-11-29) es futura respecto a la fecha habitual de consulta; conviene verificar la vigencia del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pptilt
- Dataset de activos de entrenamiento: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (origen del backbone): no disponible como enlace directo en la información proporcionada
- Repositorio del motor `rc_engine`: no disponible en la información proporcionada
