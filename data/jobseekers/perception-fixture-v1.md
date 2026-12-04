# JobSeekers/perception-fixture-v1

## Resumen

perception-fixture-v1 es un modelo de visión por computador orientado a robótica, publicado por el usuario JobSeekers en Hugging Face. Su función concreta es la detección de 10 puntos clave (keypoints) sobre la cara superior de un fixture de mecanizado: tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque. A partir de esas detecciones, un módulo de post-proceso retroproyecta los puntos sobre el plano superior de 115 mm y ajusta una pose rígida 2D (posición y guiñada) para el robot.

El modelo se construye sobre una ResNet-18 inicializada con pesos ImageNet de torchvision, combinada con una FPN y una cabeza de keypoints que emplea DSNT con soft-argmax para obtener coordenadas subpíxel diferenciables. La entrada es una imagen de muñeca de 480x270 píxeles y el checkpoint corresponde a la época 28 de entrenamiento. Es, por tanto, un componente de percepción de alcance muy acotado, no un modelo de propósito general.

La relevancia de esta ficha es doble: por un lado documenta un caso real de modelo de percepción para manipulación robótica con métricas de validación explícitas; por otro, el repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que indica que los pesos pueden no estar efectivamente publicados. El autor etiqueta el modelo con "reality-check", lo que sugiere que se trata de un artefacto de verificación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (backbone) + FPN + cabeza de keypoints con DSNT soft-argmax |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes publicadas) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional para regresión de keypoints. El backbone es una ResNet-18 preentrenada en ImageNet (pesos de torchvision, licencia BSD-3-Clause), sobre la que se añade una FPN para combinar características multiescala. La cabeza de salida usa DSNT (Differentiable Spatial to Numerical Transform) con soft-argmax, una técnica que convierte mapas de calor en coordenadas continuas diferenciables, lo que permite entrenar la localización de puntos con precisión subpíxel sin argmax discreto. El modelo predice 10 keypoints sobre la imagen de muñeca de 480x270 píxeles.

Los datos de entrenamiento fueron generados de forma sintética mediante el motor de renderizado rc_engine (pack de concursante a4979fcf), con ground truth `record_gt` de B35, cubriendo 31 tareas públicas más tareas extra, cuatro habitaciones, perfiles de evaluación públicos y ampliados, e incluyendo el escenario `real_cell`. El checkpoint documentado corresponde a la época 28. No se especifica el número de imágenes, la composición exacta del dataset ni si hubo aumento de datos o regularización adicional. Las piezas renderizadas son "SimReady Hardware" del dataset projectsim/simready-hardware (CC BY 4.0). El post-proceso retroproyecta los keypoints sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

## Capacidades

- Detección de 10 keypoints sobre la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D (traslación en milímetros y guiñada en grados) mediante retroproyección sobre el plano de 115 mm.
- Funcionamiento sobre imágenes de muñeca de cámara con resolución de entrada 480x270.
- Salida de confianza implícita en los mapas de calor DSNT, con informe de casos "confidently_wrong" en la validación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual y de tarea única.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Localización de fixtures en células de mecanizado: el modelo detecta la pose del fixture en la imagen de muñeca al inicio del ciclo (step-0), lo que permite al robot corregir la aproximación antes de la manipulación. Es adecuado porque su error mediano de 0.19 mm y su tasa de detección del 100 % en validación cubren la tolerancia típica de posicionamiento grueso.
- Recalibración de pinza o efector: comparando la pose estimada con la pose nominal del fixture se puede detectar desviación de la herramienta o del montaje sin sensores adicionales.
- Verificación de presencia y orientación de piezas: los cuatro corners y los centros de bolsillo permiten comprobar que la pieza está correctamente asentada y orientada antes de taladrar.
- Automatización de pick-and-place con tolerancia media: la pose 2D estimada (guiñada p95 de 0.16 grados) es suficiente para alinear la pinza con el fixture en tareas de carga y descarga.
- Generación de datos sintéticos y evaluación de pipelines de percepción: el modelo sirve como referencia de "reality-check" para comparar contra otros estimadores de pose en el mismo banco de pruebas.
- Docencia e investigación en robótica: al ser un componente pequeño y con licencia CC BY 4.0, es reutilizable como ejemplo de regresión de keypoints con DSNT en cursos y prototipos.
- Integración en bucles de control de baja latencia: una ResNet-18 a 480x270 es lo bastante ligera para ejecutarse en GPU de borde y alimentar el lazo de control a decenas de hercios, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

Los únicos datos publicados son la validación del autor sobre semillas de entrenamiento reservadas (held-out), con n = 930:

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Tasa de deteccion (found_rate) | 1.0 (930/930) |
| Error XY mediano | 0.188 mm |
| Error XY p95 | 0.570 mm |
| Error XY maximo | 0.895 mm |
| Error de guinada mediano | 0.022 grados |
| Error de guinada p95 | 0.158 grados |
| Error de guinada maximo | 0.208 grados |
| Casos "confidently_wrong" | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con otros estimadores de pose.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño de una ResNet-18 con FPN y entrada 480x270, el uso esperado es de menos de 1 GB en FP32 y del orden de cientos de MB en FP16, aunque el autor no publica cifras.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 4090 o A100 están sobradamente dimensionadas para esta carga.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (GTX 1650 en adelante), aunque no hay confirmación del autor.
- Opciones de despliegue: el autor documenta la carga mediante `LearnedFixtureEstimator("/weights")` con los ficheros bajo `perception/fixture/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo. Un export a ONNX o TensorRT sería viable, pero no está documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| perception-fixture-v1 | ResNet-18 + FPN + DSNT | no disponible | 480x270 imagen | CC BY 4.0 | Repo de 0.0 GB, 0 descargas |
| Detectores de keypoints genéricos (p. ej. HRNet, RTMPose) | CNN para pose | 2-30 M típicamente | variable | variable (MIT, Apache) | Públicos y ampliamente usados |
| Estimadores de pose 6D (p. ej. FoundationPose, GDR-Net) | CNN/Transformer | variable | RGB/RGB-D | variable | Públicos |

No se dispone de datos comparativos de rendimiento entre perception-fixture-v1 y estas alternativas en la información proporcionada, por lo que la comparación se limita a categoría, licencia y disponibilidad.

## Limitaciones y advertencias

- Dominio extremadamente estrecho: solo detecta los 10 keypoints de un fixture concreto; no generaliza a otras piezas, iluminaciones o cámaras sin reentrenamiento.
- Entrenamiento exclusivamente sintético (rc_engine), con el riesgo de brecha sim-to-real que ello implica; el autor incluye `real_cell` en los datos, pero no se publican métricas en dominio real.
- Validación sobre semillas de entrenamiento reservadas, no sobre un conjunto real independiente; la tasa de detección del 100 % debe interpretarse con cautela.
- El repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que sugiere que los pesos pueden no estar efectivamente disponibles; verificar antes de cualquier uso.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar al autor y respetar las licencias de las piezas SimReady Hardware y de los pesos ImageNet de torchvision (BSD-3-Clause).
- No se documentan sesgos demográficos (no procesa personas), pero sí un posible sesgo de dominio hacia los renderizados sintéticos del motor rc_engine.
- Riesgo de alucinación en el sentido de detecciones falsas: el autor reporta cero casos "confidently_wrong" en validación, pero no se evalúa el comportamiento fuera de distribución.
- Sin soporte de lenguaje, tool calling ni agentes; no debe confundirse con un modelo de propósito general.
- No se publican requisitos de hardware, latencia ni instrucciones de exportación a formatos de despliegue estándar.

## Enlaces

- Hugging Face: https://huggingface.co/JobSeekers/perception-fixture-v1
- Dataset de piezas SimReady Hardware: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (referencia del backbone): no disponible en la información proporcionada
- Paper de DSNT (referencia técnica de la cabeza): no disponible en la información proporcionada
