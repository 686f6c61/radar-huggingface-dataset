# JobSeekers/rc-policy-weights-psettleprec

## Resumen

`rc-policy-weights-psettleprec` es un conjunto de pesos de percepción para robótica publicado por el usuario JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje ni un modelo generativo: es una red de detección de keypoints (puntos clave) que estima la pose 2D de una pieza o útil de montaje (fixture) en una imagen de muñeca de robot, dentro de un pipeline de control de robots de competición. El repositorio contiene los pesos en formato safetensors con un tamaño total de 0,2 GB.

El modelo resuelve un problema muy concreto: localizar diez puntos clave en la cara superior de un fixture (tres centros de taladro, tres centros de bolsillo hexagonal y cuatro esquinas de bloque) a partir de una imagen de entrada de 480x270 píxeles, y a partir de ellos retroproyectar sobre el plano superior de 115 mm y ajustar una pose rígida 2D (traslación y guiñada). Es, por tanto, un componente de percepción de un sistema mayor de manipulación robótica, no un modelo de propósito general.

La relevancia es acotada pero clara para quien trabaje en robótica de manipulación precisa: reporta una tasa de detección del 100 % sobre 930 muestras de validación con un error mediano de 0,19 mm en XY y 0,02° en guiñada, y cero casos de "confidentemente incorrecto" en ese conjunto. La licencia CC BY 4.0 permite uso comercial con atribución, aunque el modelo depende de pesos preentrenados de torchvision (BSD-3-Clause) y de activos de entrenamiento de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints y DSNT (soft-argmax) |
| Parametros totales | 49 (dato del repo safetensors; ver nota en limitaciones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 480x270 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Entrada | imagen 480x270 (imagen de muñeca, step-0) |
| Salida | 10 keypoints + pose rígida 2D (XY en mm, guiñada en grados) |
| Epoca de entrenamiento reportada | 28 |
| Tamaño del repo | 0,2 GB |
| Pipeline declarado | robotics |
| Etiquetas | robotics, keypoint-detection, reality-check |

## Arquitectura y entrenamiento

La arquitectura es una red convolucional de tipo ResNet-18 como backbone, con un cuello de botella FPN (Feature Pyramid Network) y una cabeza de regresión de keypoints basada en DSNT (Differentiable Spatial to Numerical Transform), que aplica soft-argmax sobre mapas de calor para obtener coordenadas subpíxel diferenciables. El backbone se inicializó con los pesos de ImageNet de torchvision (licencia BSD-3-Clause, según el fichero `ORIGIN.txt` y `perception/fixture/LICENSE`). La red predice diez puntos clave sobre la cara superior del fixture; después, el código de integración (`policy/perception/learned_fixture.py`) retroproyecta esos puntos sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

El entrenamiento se realizó sobre datos sintéticos renderizados por el motor `rc_engine` (pack de concursante `a4979fcf`), con la herramienta `record_gt` de la versión B35, cubriendo 31 tareas públicas más `tasks_extra`, cuatro salas, perfiles de evaluación públicos y ampliados, e incluyendo el perfil `real_cell`. La model card no detalla el número de imágenes, la composición exacta del dataset, ni si hubo aumentos de datos o regularización más allá de la época 28. Tampoco menciona RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de percepción puramente supervisado.

No se documentan innovaciones como decodificación especulativa, atención lineal o mecanismos híbridos; la contribución técnica es la combinación estándar ResNet-18 + FPN + DSNT aplicada a un problema de localización geométrica de precisión submilimétrica.

## Capacidades

- Detección de 10 keypoints sobre la cara superior de un fixture: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D del fixture: traslación en el plano (mm) y orientación (guiñada en grados).
- Regresión de coordenadas subpíxel mediante soft-argmax (DSNT), lo que permite precisiones por debajo del píxel.
- Funcionamiento sobre una única imagen de muñeca de 480x270 píxeles (step-0 del episodio).
- Integración con un pipeline de control robótico a través de la clase `LearnedFixtureEstimator("/weights")`, con pesos bajo `perception/fixture/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni generación de texto: es un estimador de pose especializado.

## Casos de uso

- Localización de fixtures en celdas de montaje: el modelo detecta la pose del útil sobre la mesa a partir de la imagen de muñeca y permite al robot corregir la aproximación antes de insertar una pieza, con error mediano reportado de 0,19 mm.
- Alineación de precisión para inserción de pasadores: los tres centros de taladro y los tres centros de bolsillo hexagonal permiten calcular la transformación rígida necesaria para alinear el efector con el útil antes de una operación de ensamblaje.
- Verificación de colocación de bloques: las cuatro esquinas de bloque permiten comprobar que la pieza está correctamente asentada y orientada, con una precisión de guiñada mediana de 0,02°.
- Recalibración en línea tras pequeños desplazamientos: al estimar la pose en cada episodio (step-0), el sistema puede absorber variaciones de posición del fixture sin reconfigurar la celda.
- Componente de percepción en pipelines de competición robótica: encaja en el stack `rc_engine` descrito en la model card, donde la política de control consume la pose estimada como observación.
- Generación de datos sintéticos y evaluación de percepción: los pesos y el pipeline asociado sirven para validar la cadena de renderizado (`record_gt`) frente a la estimación aprendida, comparando pose ground-truth y pose predicha en perfiles de evaluación públicos y ampliados.
- Docencia e investigación en visión para robótica: ejemplo reproducible de regresión de keypoints con DSNT y ajuste de pose rígida sobre un caso de precisión submilimétrica.

## Benchmarks y rendimiento

La model card reporta métricas de validación sobre semillas de entrenamiento reservadas (held-out), con n = 930:

| Metrica | Valor |
|---|---|
| Muestras evaluadas | 930 |
| Keypoints encontrados | 930 |
| Tasa de detección (found_rate) | 1,0 |
| Error XY mediano | 0,1884 mm |
| Error XY p95 | 0,5697 mm |
| Error XY máximo | 0,8947 mm |
| Error de guiñada mediano | 0,0217° |
| Error de guiñada p95 | 0,1582° |
| Error de guiñada máximo | 0,2082° |
| Casos "confidentemente incorrectos" | 0 |

No se han publicado comparaciones con otros modelos de keypoints ni resultados en benchmarks estándar de visión (COCO, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repo (0,2 GB) y la arquitectura (ResNet-18 + FPN), es compatible con GPUs de gama baja y con CPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 4090, A100 o H100 están sobradamente dimensionadas para este modelo.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (incluso integradas), aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: la model card solo documenta la carga mediante `LearnedFixtureEstimator("/weights")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-psettleprec | ResNet-18 + FPN + DSNT | 49 (según safetensors) | 480x270 | CC BY 4.0 | Hugging Face |
| Detectores de keypoints genéricos (p. ej. HRNet, SimpleBaseline) | CNN de keypoints | no disponible | variable | variable | pública |
| Pose estimation 6D (p. ej. FoundationPose, DenseFusion) | Pose 6D | no disponible | RGB/RGB-D | variable | pública |

No se dispone de comparaciones cuantitativas con alternativas en la información proporcionada; la comparativa anterior es cualitativa y basada en categorías de modelo, no en resultados medidos.

## Limitaciones y advertencias

- El dato "parámetros totales: 49" del repo safetensors es anómalo para una ResNet-18 (que ronda los 11 millones de parámetros). Probablemente el contador del repositorio refleja solo tensores de una parte del modelo o un artefacto de conteo; conviene verificar el contenido real de los ficheros antes de asumir esa cifra.
- El modelo está entrenado exclusivamente sobre datos sintéticos renderizados por `rc_engine`; el rendimiento en celdas reales no está cuantificado en la model card, aunque se menciona que el perfil `real_cell` se incluyó en el entrenamiento.
- La validación reportada usa semillas de entrenamiento reservadas, no un conjunto externo independiente; el 100 % de detección y los errores submilimétricos deben interpretarse en ese contexto.
- Depende de una geometría concreta (plano superior de 115 mm, 10 keypoints definidos); no es un detector de keypoints genérico ni transferible sin reentrenamiento.
- No soporta texto, diálogo, tool calling ni agentes; usarlo fuera de su pipeline de percepción no tiene sentido.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero hay que respetar también la atribución de los activos de entrenamiento (SimReady Hardware, CC BY 4.0) y de los pesos iniciales de torchvision (BSD-3-Clause).
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de modelo; el riesgo principal es el fallo silencioso en condiciones de iluminación, oclusión o geometría distintas a las del entrenamiento.
- No se especifican requisitos de hardware, latencias ni protocolos de despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-psettleprec
- Dataset de activos de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos iniciales de torchvision ResNet-18 (BSD-3-Clause): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible
- Repositorio de código (`rc_engine`, `policy/perception/learned_fixture.py`): no disponible como enlace público en la información proporcionada
