# JobSeekers/rc-policy-weights-ppt50

## Resumen

rc-policy-weights-ppt50 es un checkpoint de pesos publicado por el usuario JobSeekers bajo el identificador `JobSeekers/rc-policy-weights-ppt50`. Pese a su nombre genérico de "policy weights", la model card describe un componente de percepción concreto: `perception-fixture-v1`, una red de detección de puntos clave (keypoint detection) basada en ResNet-18 con un cuello FPN y una cabeza DSNT con soft-argmax. El modelo localiza 10 puntos clave en la cara superior de un útil de fijación (fixture) a partir de la imagen de muñeca del paso 0, y el pipeline asociado retroproyecta esos puntos sobre el plano superior de 115 mm para ajustar una pose rígida 2D.

El modelo está pensado para un entorno de robótica de competición (etiqueta "reality-check") y resuelve el problema de estimar de forma robusta la posición y la orientación (yaw) de una pieza de hardware antes de manipularla. La entrada es una imagen de 480x270 y la salida son coordenadas de puntos clave que se convierten en una pose métrica en milímetros y grados.

Es relevante por su carácter de componente especializado y ligero: el repositorio ocupa 0,2 GB y el recuento de parámetros reportado en safetensors es de 49 (dato que probablemente refleja únicamente tensores de una parte del artefacto, no el total de la red ResNet-18 + FPN). La validación reportada por el autor sobre semillas de entrenamiento retenidas muestra una tasa de detección del 100 % y errores medianos de 0,19 mm en XY y 0,02 grados en yaw.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors del repo; no representa el total de la red) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional para detección de puntos clave: un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (BSD-3-Clause), un cuello FPN para combinar características multiescala y una cabeza DSNT que aplica soft-argmax para producir coordenadas subpíxel de 10 puntos clave. Esos 10 puntos corresponden a 3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloques en la cara superior del fixture. El modelo opera sobre la imagen de muñeca del paso 0 con resolución 480x270 y el checkpoint corresponde a la época 28.

Los datos de entrenamiento fueron generados por el motor `rc_engine` (pack de concursante a4979fcf) usando `record_gt` de B35 sobre 31 tareas públicas más `tasks_extra`, con 4 salas, perfiles de evaluación públicos y ampliados, e incluyendo `real_cell`. No se documenta el número total de imágenes ni si hubo aumento de datos adicional más allá de la variación de salas y perfiles. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0.

## Capacidades

- Detección de 10 puntos clave sobre la cara superior de un fixture en imágenes de muñeca de 480x270.
- Estimación de pose rígida 2D (traslación XY en milímetros y yaw en grados) mediante retroproyección sobre el plano superior de 115 mm.
- Tasa de detección reportada del 100 % sobre 930 muestras de validación con semillas de entrenamiento retenidas.
- Salida de confianza implícita mediante soft-argmax; el autor reporta 0 casos "confidently_wrong" en validación.
- Integración con el pipeline de percepción del entorno `rc_engine` a través de `LearnedFixtureEstimator("/weights")`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un componente perceptivo de un solo paso.

## Casos de uso

- Localización de fixtures en células robotizadas: el modelo estima la pose del útil antes de que el robot lo agarre, usando la imagen de muñeca del paso 0 y retroproyectando los puntos clave sobre el plano de 115 mm.
- Alimentación de pipelines de agarre (grasping): las coordenadas XY y el yaw alimentan el planificador de agarre para alinear la pinza con los alojamientos hexagonales y los taladros del fixture.
- Verificación de colocación de piezas: comparar la pose estimada con la pose nominal permite detectar piezas mal posicionadas antes de continuar el ciclo.
- Calibración y comprobación de realidad (reality check): el componente sirve para validar que la simulación y la célula real coinciden, dado que se entrenó con renders que incluyen `real_cell`.
- Automatización de tareas de competición: integrado en el motor `rc_engine`, permite a un concursante resolver tareas de manipulación que requieren conocer la pose del fixture con precisión submilimétrica.
- Generación de datos sintéticos y evaluación: el mismo pipeline de renderizado y `record_gt` puede reutilizarse para producir nuevos conjuntos de validación y medir la degradación del estimador en perfiles de evaluación ampliados.

## Benchmarks y rendimiento

El autor publica métricas de validación sobre 930 muestras de semillas de entrenamiento retenidas:

| Metrica | Valor |
|---|---|
| Muestras | 930 |
| Tasa de deteccion (found_rate) | 1,0 |
| Error XY mediano (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY maximo (mm) | 0,8947 |
| Error yaw mediano (grados) | 0,0217 |
| Error yaw p95 (grados) | 0,1582 |
| Error yaw maximo (grados) | 0,2082 |
| Casos "confidently_wrong" | 0 |

No se han publicado resultados comparativos con otros modelos de keypoint detection en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para una ResNet-18 con FPN y entrada de 480x270; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas consumer como GTX 1650, RTX 3050 o superiores son suficientes. Para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: inferencia directa con PyTorch/TorchVision; exportación a ONNX o TensorRT para reducir latencia; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-ppt50 (perception-fixture-v1) | 49 según safetensors (red ResNet-18 + FPN) | Imagen 480x270 | Keypoints de fixture y pose 2D | CC BY 4.0 | Hugging Face |
| Alternativas genéricas de keypoint detection (p. ej. HRNet, HigherHRNet) | no disponible | Resolución variable | Keypoints humanos/objetos | según implementación | Repositorios públicos |
| Detectores de pose 6D (p. ej. FoundationPose, DenseFusion) | no disponible | RGB/RGB-D | Pose 6D de objetos | según implementación | Repositorios públicos |

No se dispone de datos de rendimiento de estas alternativas en la información proporcionada para una comparación cuantitativa; la comparativa es únicamente categórica.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre renders sintéticos del motor `rc_engine`; el rendimiento en imágenes reales fuera de la célula `real_cell` no está documentado.
- La validación se realizó sobre semillas de entrenamiento retenidas, no sobre un conjunto de test independiente ni sobre datos reales, por lo que las métricas pueden ser optimistas.
- El recuento de parámetros de 49 en safetensors no refleja el tamaño real de la red; conviene verificar la carga completa del checkpoint antes de usarlo en producción.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero los activos "SimReady Hardware" de projectsim y los pesos ImageNet de torchvision (BSD-3-Clause) imponen sus propias condiciones de atribución que deben respetarse.
- El modelo asume una geometría concreta (plano superior de 115 mm, 10 puntos clave definidos) y no generaliza a otros fixtures sin reentrenamiento.
- No hay información sobre sesgos, robustez a oclusiones, iluminación adversa o cambios de cámara; estos factores deben evaluarse empíricamente antes de desplegarlo.
- Riesgo de alucinación en el sentido de detecciones falsas: aunque el autor reporta 0 casos "confidently_wrong", no se documenta el comportamiento ante imágenes fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-ppt50
- Dataset de activos SimReady Hardware: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (BSD-3-Clause): no disponible en la información proporcionada
