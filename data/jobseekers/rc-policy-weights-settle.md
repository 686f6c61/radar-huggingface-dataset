# JobSeekers/rc-policy-weights-settle

## Resumen

`rc-policy-weights-settle` es un conjunto de pesos publicado por el usuario JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-settle`, orientado a robótica y detección de keypoints. A pesar del nombre genérico del repositorio, la model card describe un componente concreto: `perception-fixture-v1`, un estimador de pose aprendido que localiza la posición de una pieza (fixture) en la imagen de muñeca de un brazo robótico durante el paso inicial de una tarea de manipulación.

El modelo resuelve un problema clásico de percepción en robótica de manipulación: dada una imagen de 480x270 píxeles, detecta 10 keypoints en la cara superior de la pieza (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque) y, a partir de ellos, retroproyecta sobre el plano superior de 115 mm para ajustar una pose rígida 2D (traslación en milímetros y giro en grados). Es relevante porque demuestra un flujo de trabajo completo de percepción aprendida con validación cuantitativa explícita y métricas de error publicadas.

El repositorio es muy ligero (0,2 GB) y el recuento de parámetros declarado en safetensors es de 49, lo que sugiere que el fichero de pesos principal no contiene la red completa o que los tensores están almacenados de forma fragmentada. La arquitectura descrita es una ResNet-18 con FPN y cabeza de keypoints con DSNT (soft-argmax), inicializada desde pesos ImageNet de torchvision. La licencia es CC BY 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; no coherente con una ResNet-18 completa, ver limitaciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional para detección de keypoints: backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause), un cuello FPN para combinar características multiescala y una cabeza que produce mapas de calor de keypoints resueltos mediante DSNT (soft-argmax diferenciable). La entrada es una imagen de muñeca de 480x270 píxeles del paso 0 de la tarea. Los 10 keypoints detectados se retroproyectan sobre el plano superior de 115 mm y se ajusta una pose rígida 2D. El checkpoint corresponde a la época 28 de entrenamiento.

Los datos de entrenamiento fueron renderizados por el motor `rc_engine` (pack de concursante `a4979fcf`) usando `record_gt` de la variante B35, sobre 31 tareas públicas más `tasks_extra`, por 4 salas, con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. La model card atribuye los elementos renderizados a "SimReady Hardware" de projectsim (CC BY 4.0). No se especifica el número total de muestras de entrenamiento, la composición exacta del dataset ni si hubo aumento de datos, regularización o ajuste fino posterior.

## Capacidades

- Detección de 10 keypoints en la cara superior de una pieza: 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D: traslación en milímetros y orientación (yaw) en grados, mediante retroproyección sobre el plano de 115 mm.
- Procesamiento de imágenes de muñeca de 480x270 píxeles en el paso 0 de una tarea de manipulación.
- Salida con puntuación de confianza por keypoint (la validación reporta `confidently_wrong: 0`).
- Integración con el pipeline `policy/perception/learned_fixture.py` mediante la clase `LearnedFixtureEstimator("/weights")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- Localización de piezas en celdas de manipulación: el estimador detecta la pose de la pieza en la imagen de muñeca antes del agarre, con un error mediano de 0,19 mm en XY y 0,02 grados en yaw sobre el conjunto de validación, lo que permite planificar el agarre con precisión submilimétrica.
- Alineación de taladros para inserción: los 3 centros de taladro detectados se usan para calcular la trasformación rígida necesaria antes de insertar un vástago o tornillo, con un p95 de error de 0,57 mm.
- Calibración y verificación de células robóticas: al comparar la pose estimada con la pose ground truth registrada, se puede auditar la calibración cámara-brazo y detectar desviaciones.
- Generación de datos sintéticos etiquetados: el pipeline de renderizado descrito (rc_engine con record_gt) permite producir pares imagen-pose para reentrenar o aumentar el modelo en nuevas piezas.
- Control de calidad en líneas de ensamblaje: la detección de esquinas de bloque y alojamientos hexagonales permite verificar que la pieza está correctamente orientada antes de continuar el ciclo.
- Investigación en percepción robótica: sirve como baseline reproducible de detección de keypoints con DSNT sobre imágenes de muñeca de baja resolución, con métricas de validación publicadas y pesos abiertos.

## Benchmarks y rendimiento

La model card publica métricas de validación sobre semillas de entrenamiento retenidas (n = 930):

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Tasa de deteccion (`found_rate`) | 1,0 (930/930) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY maximo | 0,8947 mm |
| Error yaw mediano | 0,0217 grados |
| Error yaw p95 | 0,1582 grados |
| Error yaw maximo | 0,2082 grados |
| Falsos positivos con alta confianza (`confidently_wrong`) | 0 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; una ResNet-18 con FPN y cabeza de keypoints ocupa del orden de decenas de MB en FP32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes para inferencia en tiempo real.
- Cabe en GPU consumer: sí, en todas las NVIDIA RTX y en muchas iGPU; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al ser un modelo de visión personalizado, se integra mediante la clase `LearnedFixtureEstimator("/weights")` del pipeline del autor; para exportación genérica se puede usar TorchScript u ONNX Runtime, aunque no se documenta en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamaño de la red y la resolución de entrada (480x270), se espera latencia de milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no cita alternativas ni establece comparaciones con otros estimadores de pose o detectores de keypoints.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-settle (perception-fixture-v1) | 49 (según metadatos) | no aplica | error XY mediano 0,19 mm; yaw mediano 0,02 grados | CC BY 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El recuento de parámetros de safetensors (49) es incompatible con una ResNet-18 completa (unos 11,7 millones de parámetros); es probable que el repositorio contenga solo una parte de los tensores o metadatos incompletos, por lo que conviene verificar la integridad de los pesos antes de usarlos en producción.
- El modelo está entrenado exclusivamente sobre renders sintéticos del motor `rc_engine`; el rendimiento en imágenes reales de cámara no está cuantificado en la model card, aunque se menciona `real_cell` en el conjunto de entrenamiento.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente de otro dominio; el error real en producción puede ser mayor.
- Depende de una resolución y montaje de cámara concretos (imagen de muñeca de 480x270 en el paso 0); cambios de calibración, iluminación o geometría de la celda pueden degradar la detección.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero obliga a citar al autor y a projectsim (SimReady Hardware) y a torchvision (BSD-3-Clause) según corresponda.
- No es un modelo de lenguaje: no procesa texto, no soporta instrucciones en lenguaje natural ni tool calling, y su uso está acotado a percepción visual de pose.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de detecciones erróneas con alta confianza en escenarios fuera de distribución; la métrica `confidently_wrong` es 0 solo en el conjunto de validación descrito.
- No se documentan sesgos demográficos ni lingüísticos por la naturaleza del modelo, pero puede heredar sesgos de los renders sintéticos y de los pesos ImageNet de partida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-settle
- Dataset de atribución (SimReady Hardware): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (ResNet-18): no disponible en la informacion proporcionada
- Paper o blog del método DSNT: no disponible en la informacion proporcionada
