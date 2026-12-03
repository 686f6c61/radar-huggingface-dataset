# JobSeekers/rc-policy-weights-halftilt

## Resumen

`rc-policy-weights-halftilt` es un conjunto de pesos de percepción para robótica publicado por el usuario JobSeekers bajo el identificador `perception-fixture-v1`. No es un modelo de lenguaje: es una red de detección de puntos clave (keypoint detection) diseñada para localizar la pose de un útil o fixture en imágenes de muñeca (wrist camera) dentro de una celda robótica. Su función es estimar la posición y orientación de una pieza de hardware concreta a partir de una imagen de 480x270 píxeles.

El modelo se construye sobre una ResNet-18 preentrenada en ImageNet, a la que se añade un cuello FPN y una cabeza de keypoints con decodificación DSNT (soft-argmax). Detecta 10 puntos clave en la cara superior del fixture (3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque) y, a partir de ellos, retroproyecta sobre un plano de 115 mm para ajustar una pose rígida 2D. El checkpoint corresponde a la época 28 de entrenamiento.

Es relevante porque ejemplifica el uso de modelos pequeños y especializados (49 parámetros declarados en safetensors, repo de 0,2 GB) para tareas de percepción industrial con requisitos de precisión sub-milimétrica. La validación reportada sobre 930 muestras retenidas muestra una tasa de detección del 100 % y errores medianos de 0,19 mm en XY y 0,02° en yaw, lo que lo hace apto para tareas de manipulación de precisión en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN + cabeza de keypoints con DSNT (soft-argmax) |
| Parametros totales | 49 (dato declarado en safetensors; no coherente con ResNet-18, ver limitaciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tarea | keypoint-detection (fixture pose estimation) |
| Resolución de entrada | 480x270 píxeles |
| Puntos clave | 10 (3 centros de taladro, 3 centros de bolsillo hexagonal, 4 esquinas de bloque) |
| Época del checkpoint | 28 |
| Tamaño del repo | 0,2 GB |
| Descargas | 516 |
| Fecha de creación | 2026-11-29 |

## Arquitectura y entrenamiento

La arquitectura combina una ResNet-18 (inicializada con pesos ImageNet de torchvision, licencia BSD-3-Clause) como backbone, un cuello FPN para agregar características multiescala y una cabeza de detección de puntos clave que emplea DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax. Esta técnica produce coordenadas sub-píxel diferenciables, lo que permite entrenar la localización de keypoints de forma totalmente supervisada sin post-procesado de argmax discreto. La entrada es una imagen de muñeca de 480x270 píxeles; a partir de los 10 keypoints detectados, el pipeline retroproyecta sobre el plano superior de 115 mm y ajusta una pose rígida 2D (posición XY y yaw).

Los datos de entrenamiento fueron generados por el motor de render `rc_engine` (pack de concursante a4979fcf) con `record_gt` B35, cubriendo 31 tareas públicas más `tasks_extra`, por 4 salas, con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. No se especifica el número total de imágenes ni la composición exacta del dataset. Los renders incorporan activos "SimReady Hardware" de projectsim (CC BY 4.0). No se menciona uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de percepción.

## Capacidades

- Detección de 10 puntos clave sobre la cara superior de un fixture concreto en imágenes de cámara de muñeca.
- Estimación de pose rígida 2D (posición XY en milímetros y ángulo yaw en grados) mediante retroproyección sobre un plano de 115 mm.
- Localización sub-píxel gracias a la decodificación DSNT soft-argmax.
- Funcionamiento sobre imágenes de 480x270 píxeles.
- Integración en pipelines de robótica a través de la clase `LearnedFixtureEstimator("/weights")`, con ficheros bajo `perception/fixture/`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente perceptivo.

## Casos de uso

- **Manipulación de precisión en celda robótica**: el modelo estima la pose del fixture con error mediano de 0,19 mm en XY y 0,02° en yaw, lo que permite al brazo robot posicionarse sobre los taladros o bolsillos hexagonales con tolerancias sub-milimétricas.
- **Calibración automática de la celda**: al detectar los 10 keypoints y retroproyectarlos sobre el plano de 115 mm, el sistema puede verificar la colocación del útil antes de iniciar una tarea de ensamblaje.
- **Verificación de presencia y orientación de pieza**: la tasa de detección reportada del 100 % sobre 930 muestras permite usar el modelo como comprobación previa (pre-flight check) antes de operaciones críticas.
- **Automatización de tareas de pick-and-place**: la pose rígida 2D estimada se usa como entrada para el planificador de agarre, seleccionando el punto de agarre correcto entre las esquinas de bloque detectadas.
- **Generación de datos sintéticos y evaluación en simulación**: al entrenarse con renders del motor `rc_engine`, encaja en pipelines de evaluación automatizada de políticas robóticas en entornos simulados con variaciones de sala y perfil.
- **Inspección de calidad en línea**: la detección de los centros de taladro y bolsillo puede emplearse para verificar que el mecanizado del fixture cumple las tolerancias esperadas.
- **Investigación en percepción con DSNT**: sirve como referencia reproducible de una cabeza de keypoints con soft-argmax aplicada a un problema industrial concreto.

## Benchmarks y rendimiento

Datos de validación reportados en la model card sobre 930 muestras retenidas (held-out train seeds):

| Métrica | Valor |
|---|---|
| Muestras evaluadas (n) | 930 |
| Detecciones encontradas | 930 |
| Tasa de detección (found_rate) | 1,0 |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY máximo | 0,8947 mm |
| Error yaw mediano | 0,0217° |
| Error yaw p95 | 0,1582° |
| Error yaw máximo | 0,2082° |
| Falsos positivos confiados (confidently_wrong) | 0 |

No se han publicado comparaciones con otros modelos de keypoint detection en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura ResNet-18, la inferencia cabe holgadamente en GPUs de consumo.
- **GPU recomendadas**: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090 o A100 funcionarían sin problema, aunque el modelo no aprovecharía la capacidad de las GPUs de gama alta.
- **Consumer GPU**: sí, cabe en cualquier GPU de consumo moderna e incluso en CPU para inferencia por lotes pequeños.
- **Opciones de despliegue**: al ser un modelo PyTorch con safetensors y una clase de carga específica (`LearnedFixtureEstimator`), el despliegue se realiza mediante PyTorch/TorchScript; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de keypoint detection o estimación de pose de fixtures.

## Limitaciones y advertencias

- **Especialización extrema**: el modelo está entrenado para un fixture concreto con 10 keypoints definidos; no generaliza a otras piezas sin reentrenamiento.
- **Discrepancia en el recuento de parámetros**: el dato de safetensors indica 49 parámetros totales, incoherente con una ResNet-18 (aproximadamente 11,7 M de parámetros). Conviene verificar el recuento real antes de sacar conclusiones sobre el tamaño del modelo.
- **Dependencia de la cámara de muñeca**: la entrada es una imagen de 480x270 tomada en la posición step-0; cambios de cámara, iluminación o calibración pueden degradar el rendimiento.
- **Entrenamiento exclusivamente sintético**: los datos provienen de renders del motor `rc_engine`; aunque se incluye `real_cell`, no se reporta validación en celda real, por lo que el gap sim-to-real es un riesgo abierto.
- **Sin datos de sesgo o alucinación**: al no ser un modelo generativo, no aplican sesgos lingüísticos ni alucinación de texto, pero sí puede producir detecciones erróneas en condiciones fuera de distribución (no se reportan falsos positivos confiados en la validación, pero el conjunto es limitado).
- **Licencia CC BY 4.0**: permite uso comercial con atribución; es necesario atribuir tanto al autor del modelo como a los activos "SimReady Hardware" de projectsim y a los pesos ImageNet de torchvision (BSD-3-Clause).
- **Sin soporte multilingüe ni de texto**: no es apto para tareas de NLP, generación de código ni razonamiento.
- **Documentación mínima**: la model card es breve y no detalla hiperparámetros, composición exacta del dataset ni procedimiento de entrenamiento completo.

## Enlaces

- [Hugging Face: JobSeekers/rc-policy-weights-halftilt](https://huggingface.co/JobSeekers/rc-policy-weights-halftilt)
- [SimReady Hardware (projectsim) en Hugging Face](https://huggingface.co/datasets/projectsim/simready-hardware)
- [Licencia CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
