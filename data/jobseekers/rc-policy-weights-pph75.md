# JobSeekers/rc-policy-weights-pph75

## Resumen

`rc-policy-weights-pph75` es un conjunto de pesos de percepción para robótica publicado por el usuario JobSeekers bajo el identificador interno "perception-fixture-v1". No es un modelo de lenguaje: es una red neuronal convolucional especializada en detectar puntos clave (keypoints) sobre una pieza mecánica concreta, denominada "fixture", en imágenes de una muñeca robótica. El modelo forma parte de un pipeline mayor de control de robots (rc_engine) y se carga mediante la clase `LearnedFixtureEstimator`.

La arquitectura combina una ResNet-18 preentrenada en ImageNet con una FPN (Feature Pyramid Network) y una cabeza de regresión de coordenadas basada en DSNT (soft-argmax), que localiza 10 puntos clave: 3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque. A partir de esos puntos, el sistema retroproyecta sobre el plano superior de 115 mm y ajusta una pose rígida 2D (traslación y guiñada).

Es relevante como ejemplo de modelo de percepción de dominio muy específico, entrenado con datos sintéticos renderizados por el propio motor de simulación del proyecto, con métricas de validación muy ajustadas (error mediano de 0,19 mm en XY y 0,02° en guiñada sobre 930 muestras). Su utilidad práctica está acotada al ecosistema para el que fue entrenado y no constituye un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; el dato parece incompleto o referido a tensores concretos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de visión, no procesa texto) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una red de percepción visual compuesta por un backbone ResNet-18 inicializado con pesos de ImageNet (licencia BSD-3-Clause de torchvision), una FPN para agregar características multiescala y una cabeza de detección de keypoints que emplea DSNT con soft-argmax para producir coordenadas subpíxel de forma diferenciable. La entrada es una imagen de muñeca de 480x270 píxeles correspondiente al paso 0 (step-0), y la salida son 10 puntos clave que posteriormente se retroproyectan sobre el plano superior de 115 mm para ajustar una pose rígida 2D.

El entrenamiento se realizó con datos sintéticos generados por el motor de renderizado rc_engine (pack de concursante a4979fcf), usando la herramienta `record_gt` sobre 31 tareas públicas más tareas extra, distribuidas en 4 salas y perfiles de evaluación públicos y ampliados, incluyendo el escenario `real_cell`. El checkpoint corresponde a la época 28. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0. No se especifican en la información disponible el número total de imágenes, la composición exacta del dataset ni si hubo aumento de datos o técnicas de regularización adicionales.

## Capacidades

- Detección de 10 puntos clave sobre la parte superior de la pieza ("fixture"): 3 centros de taladro, 3 centros de alojamiento hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D (traslación en milímetros y ángulo de guiñada) mediante retroproyección sobre el plano de 115 mm.
- Funcionamiento sobre imágenes de muñeca robótica de 480x270 píxeles en el paso 0 del episodio.
- Tasa de detección del 100 % en el conjunto de validación (930 de 930 muestras encontradas).
- Precisión subpíxel: error mediano de 0,188 mm en XY y 0,022° en guiñada.
- Sin casos de "confidently_wrong" (0) en validación, es decir, no se detectaron detecciones erróneas con alta confianza.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un componente de percepción puro.

## Casos de uso

- Localización de piezas en células de montaje robótico: el modelo detecta los puntos clave de la pieza en la imagen de la muñeca y permite calcular la pose para que el robot agarre o manipule la pieza con precisión submilimétrica.
- Alineación fina de componentes antes de inserción: gracias al error mediano de 0,022° en guiñada, es adecuado para tareas de ensamblaje que requieren orientación precisa de alojamientos hexagonales y taladros.
- Calibración y verificación de percepción en simulación: al estar entrenado con renders del propio motor, sirve como referencia para validar que el pipeline de percepción funciona antes de desplegar en hardware real.
- Automatización de tareas de "pick and place" en entornos simulados: integrado en rc_engine, permite cerrar el bucle de control usando la pose estimada como entrada del planificador.
- Generación de datos de validación para otros modelos de percepción: sus predicciones sobre el conjunto de validación (930 muestras) pueden usarse como pseudoetiquetas o como línea base en experimentos comparativos.
- Investigación en estimación de pose basada en keypoints: el uso de DSNT con soft-argmax sobre ResNet-18 + FPN es un ejemplo reproducible de regresión de coordenadas diferenciable para objetos rígidos.
- Detección de la pieza en el paso inicial de un episodio: el modelo está especializado en la imagen step-0, por lo que encaja en rutinas de inicialización que requieren una pose de referencia antes de comenzar la manipulación.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son los de validación sobre semillas de entrenamiento retenidas:

| Metrica | Valor |
|---|---|
| Muestras de validación (n) | 930 |
| Tasa de detección (found_rate) | 1,0 (930/930) |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY máximo | 0,8947 mm |
| Error de guiñada mediano | 0,0217° |
| Error de guiñada p95 | 0,1582° |
| Error de guiñada máximo | 0,2082° |
| Detecciones erróneas con alta confianza | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 1-2 GB de memoria libre.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutar el modelo sin problemas. Para entrenamiento se recomienda una GPU con al menos 8-16 GB.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo con soporte CUDA.
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, se carga mediante la clase `LearnedFixtureEstimator("/weights")` del proyecto rc_engine. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (detección de keypoints y estimación de pose para una pieza específica en un pipeline de robótica concreto). Las alternativas genéricas como ResNet-18 con cabezas de keypoints o arquitecturas tipo PoseCNN no se han evaluado en este mismo conjunto de datos, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo detecta los 10 puntos clave de la pieza "fixture" para la que fue entrenado; no generaliza a otros objetos ni a otras tareas.
- Dependencia del renderizado sintético: el entrenamiento se realizó con imágenes generadas por rc_engine, por lo que puede degradarse en imágenes reales con condiciones de iluminación, textura o cámara distintas a las de simulación.
- Especializado en la imagen step-0: no está diseñado para funcionar en otros pasos del episodio ni con la pieza en movimiento.
- Entrada fija de 480x270 píxeles: requiere que la cámara de la muñeca proporcione imágenes en ese formato o un preprocesado equivalente.
- Sin información sobre sesgos: al no tratar texto ni datos personales, los sesgos sociales no aplican, pero no se documentan sesgos de dominio (por ejemplo, sensibilidad a oclusiones o reflejos).
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero existe riesgo de detecciones erróneas fuera de la distribución de entrenamiento; la model card reporta 0 casos "confidently_wrong" en validación, aunque esto no garantiza un comportamiento equivalente en producción.
- Licencia CC BY 4.0: permite uso comercial con atribución. Es obligatorio atribuir a projectsim los activos "SimReady Hardware" y a torchvision los pesos de ImageNet (BSD-3-Clause), según se indica en la model card.
- El dato de "parámetros totales: 49" procedente de los metadatos de safetensors es inconsistente con una ResNet-18 (que ronda los 11 millones de parámetros); conviene verificar el contenido real del repositorio antes de asumir un tamaño concreto.
- Sin información sobre cuantización ni sobre latencia, lo que dificulta planificar un despliegue en tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-pph75
- Dataset de activos "SimReady Hardware" de projectsim: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos de ImageNet de torchvision (referencia del backbone): no disponible como enlace en la información proporcionada
