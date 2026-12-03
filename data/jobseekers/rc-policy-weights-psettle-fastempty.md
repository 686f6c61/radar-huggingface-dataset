# JobSeekers/rc-policy-weights-psettle-fastempty

## Resumen

rc-policy-weights-psettle-fastempty es un conjunto de pesos de percepción para robótica publicado por JobSeekers bajo el identificador `perception-fixture-v1`. No es un modelo de lenguaje: se trata de una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT con soft-argmax, entrenada para localizar la pose de una pieza (fixture) en imágenes de muñeca de un brazo robótico. El modelo detecta 10 keypoints en la cara superior de la pieza (3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque) y, mediante retroproyección sobre el plano superior de 115 mm, estima una pose rígida 2D.

El modelo resuelve un problema concreto de un pipeline de manipulación robótica: estimar de forma fiable la posición y orientación de una pieza antes de actuar sobre ella. La validación reportada por el autor sobre semillas de entrenamiento reservadas muestra una tasa de detección del 100 % (930 de 930) con un error mediano en XY de 0,188 mm, un p95 de 0,570 mm y un error máximo de 0,895 mm; el error de guiñada mediano es de 0,022 grados, con un máximo de 0,208 grados.

Es relevante por su carácter de componente especializado y ligero (0,2 GB de repositorio, 49 parámetros safetensors contabilizados) dentro de un sistema mayor de robótica, y porque documenta métricas de validación detalladas, incluida la ausencia de casos "confidently wrong" (0). Su utilidad está acotada al dominio visual y geométrico para el que fue entrenado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parámetros totales | 49 (según safetensors; no se detalla la unidad ni el desglose) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 480x270) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Pipeline | robotics |
| Tags | robotics, keypoint-detection, reality-check |
| Entrada | imagen de muñeca 480x270 |
| Keypoints | 10 (3 centros de taladro, 3 centros de alojamiento hexagonal, 4 esquinas de bloque) |
| Época de entrenamiento | 28 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

La arquitectura combina un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause) con un cuello FPN y una cabeza de detección de keypoints DSNT que emplea soft-argmax para producir coordenadas subpíxel diferenciables. El modelo opera sobre la imagen de muñeca en el paso 0 del episodio, con resolución de entrada 480x270, y localiza 10 keypoints en la cara superior de la pieza. Posteriormente, el módulo `policy/perception/learned_fixture.py` retroproyecta esos keypoints sobre el plano superior de 115 mm y ajusta una pose rígida 2D (traslación XY y guiñada).

Los datos de entrenamiento fueron generados por el motor `rc_engine` (pack de concursante a4979fcf) con `record_gt` de la versión B35, cubriendo 31 tareas públicas más tareas extra, por 4 salas, con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. El entrenamiento se detuvo en la época 28. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0. No se especifica en la información disponible el número de imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos más allá de la variación de salas y perfiles.

## Capacidades

- Detección de 10 keypoints en la cara superior de una pieza a partir de una imagen de muñeca de 480x270.
- Estimación de pose rígida 2D (posición XY en milímetros y guiñada en grados) mediante retroproyección sobre un plano de 115 mm.
- Localización subpíxel gracias a la cabeza DSNT con soft-argmax.
- Funcionamiento robusto en el dominio de entrenamiento: 100 % de tasa de detección en 930 muestras de validación.
- Integración con el pipeline de percepción del sistema robótico mediante la clase `LearnedFixtureEstimator("/weights")`, con archivos bajo `perception/fixture/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión general, audio ni modo de pensamiento; su alcance es exclusivamente la detección de keypoints de la pieza.

## Casos de uso

- Localización de piezas en una celda de montaje: el modelo estima la pose de la pieza antes de que el brazo la agarre, con un error mediano de 0,188 mm que permite planificar agarres precisos sobre los alojamientos hexagonales detectados.
- Alineación de herramientas sobre taladros: los 3 centros de taladro detectados y retroproyectados sirven para posicionar una herramienta de inserción o atornillado con tolerancias submilimétricas.
- Verificación de colocación en control de calidad: comparar la pose estimada con la pose nominal permite detectar piezas mal colocadas o desplazadas antes de continuar el ciclo.
- Calibración y validación de percepción: las métricas de validación publicadas (found_rate, error XY y de guiñada) permiten usar el modelo como referencia para comprobar la cadena de calibración cámara-brazo.
- Automatización de tareas de pick-and-place en entornos simulados: al haberse entrenado con renders de `rc_engine` y estar pensado para `real_cell`, encaja en pipelines de simulación a realidad para entrenar y evaluar políticas de manipulación.
- Sustitución de estimadores geométricos frágiles: en lugar de depender de detección de bordes o plantillas, el modelo aprende a localizar keypoints en imágenes de muñeca con variaciones de sala y perfil de evaluación.
- Componente de un sistema de robótica de competición: su tamaño reducido (0,2 GB) y su licencia CC BY 4.0 facilitan su integración y redistribución dentro de un pack de concursante.

## Benchmarks y rendimiento

El autor publica métricas de validación sobre semillas de entrenamiento reservadas (held-out train seeds), no benchmarks estándar de la literatura:

| Métrica | Valor |
|---|---|
| Muestras de validación (n) | 930 |
| Detecciones encontradas | 930 |
| Tasa de detección (found_rate) | 1,0 |
| Error XY mediano (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY máximo (mm) | 0,8947 |
| Error de guiñada mediano (grados) | 0,0217 |
| Error de guiñada p95 (grados) | 0,1582 |
| Error de guiñada máximo (grados) | 0,2082 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-18, la huella de memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Una ResNet-18 a 480x270 es viable en GPUs de gama media y en GPUs integradas para inferencia por lotes pequeños.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM; no se detalla el mínimo exacto.
- Opciones de despliegue: la model card indica la carga mediante `LearnedFixtureEstimator("/weights")` con archivos bajo `perception/fixture/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Se trata de un componente de percepción específico de un pipeline propietario, sin benchmarks públicos que permitan una comparación directa con alternativas de detección de keypoints o estimación de pose.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-psettle-fastempty | 49 (safetensors) | no aplica | Error XY mediano 0,188 mm en validación propia | CC BY 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: solo detecta los 10 keypoints de la pieza concreta para la que fue entrenado, sobre imágenes de muñeca de 480x270 en el paso 0; no generaliza a otras piezas, cámaras o configuraciones sin reentrenamiento.
- Métricas de validación sobre semillas de entrenamiento reservadas, no sobre un conjunto de test independiente ni sobre imágenes reales; el rendimiento en `real_cell` no se cuantifica en la información disponible.
- El dato de "49 parámetros totales" en safetensors es ambiguo y no permite estimar el tamaño real del modelo; conviene inspeccionar los tensores antes de planificar el despliegue.
- No se documentan sesgos, riesgos de alucinación ni comportamiento fuera de distribución; al ser un modelo de regresión de coordenadas, el fallo típico sería una pose errónea sin señal de confianza calibrada, aunque el autor reporta 0 casos "confidently wrong" en validación.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario conservar la atribución a projectsim ("SimReady Hardware") y a torchvision (BSD-3-Clause) según lo indicado en la model card.
- Dependencia de un pipeline concreto (`policy/perception/learned_fixture.py`, `rc_engine`, pack de concursante a4979fcf); la integración fuera de ese entorno requerirá adaptar la carga y el preprocesado.
- Sin soporte multilingüe, de tool calling ni de agentes; no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-psettle-fastempty
- Dataset de activos de entrenamiento (SimReady Hardware, projectsim): https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de ResNet-18 (torchvision, BSD-3-Clause): no disponible como enlace en la información proporcionada
