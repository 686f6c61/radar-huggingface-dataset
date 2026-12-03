# JobSeekers/rc-policy-weights-fastA

## Resumen

rc-policy-weights-fastA es un modelo de visión para robótica publicado por el usuario JobSeekers en Hugging Face bajo el identificador `JobSeekers/rc-policy-weights-fastA`. Se trata de un estimador de pose de tipo "fixture" (perception-fixture-v1) que combina una red troncal ResNet-18 inicializada con pesos de ImageNet con un cuello FPN y una cabeza de detección de puntos clave basada en DSNT (soft-argmax). Su función es localizar 10 puntos clave en la parte superior de una pieza de hardware (3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque) a partir de una imagen de muñeca de 480x270 píxeles.

El modelo está diseñado para integrarse en un pipeline de control robótico: los puntos clave detectados se reproyectan sobre un plano superior de 115 mm y se ajusta una pose rígida 2D. La model card reporta una validación sobre 930 muestras con una tasa de detección del 100 %, un error mediano en el plano XY de 0,188 mm y un error de guiñada mediano de 0,022 grados. Es relevante para desarrolladores de robótica de manipulación que necesiten estimación de pose de precisión sub-milimétrica en entornos simulados.

El repositorio es pequeño (0,2 GB) y el recuento de parámetros en safetensors es de 49, un dato que no es coherente con una arquitectura ResNet-18 + FPN y que probablemente refleje un recuento incorrecto o metadatos incompletos del repositorio. No se dispone de información sobre idiomas soportados ni sobre benchmarks comparativos con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN + cabeza de keypoints con DSNT (soft-argmax) |
| Parametros totales | 49 (según safetensors; dato no coherente con la arquitectura descrita) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura descrita en la model card es una red de detección de puntos clave compuesta por una troncal ResNet-18 preentrenada en ImageNet (pesos de torchvision, licencia BSD-3-Clause), un cuello FPN para agregación multi-escala y una cabeza DSNT que emplea soft-argmax para producir coordenadas continuas de los puntos clave. El modelo detecta 10 puntos clave en la imagen de muñeca del paso 0: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque. Posteriormente, un módulo externo (`policy/perception/learned_fixture.py`) reproyecta esos puntos sobre el plano superior de 115 mm y ajusta una pose rígida 2D.

Los datos de entrenamiento fueron renderizados por el motor rc_engine (pack de concursante a4979fcf) con `record_gt` de B35 sobre 31 tareas públicas más tareas extra, por 4 habitaciones, con perfiles de evaluación públicos y ampliados, incluyendo `real_cell`. La entrada es de 480x270 píxeles y el modelo se entrenó hasta la época 28. No se especifica el número total de tokens ni la composición exacta del dataset, ni si se empleó RLHF o DPO (no aplicable en un modelo de visión). La innovación técnica destacable es el uso de DSNT soft-argmax para obtener coordenadas sub-píxel de forma diferenciable.

## Capacidades

- Detección de 10 puntos clave en imágenes de muñeca de 480x270 píxeles: 3 centros de taladro, 3 centros de bolsillo hexagonal y 4 esquinas de bloque.
- Estimación de pose rígida 2D mediante reproyección sobre un plano de 115 mm y ajuste posterior.
- Precisión reportada en validación: error XY mediano de 0,188 mm, p95 de 0,570 mm y máximo de 0,895 mm; error de guiñada mediano de 0,022 grados, p95 de 0,158 grados y máximo de 0,208 grados.
- Tasa de detección del 100 % sobre 930 muestras de validación (held-out train seeds), con 0 casos "confidently wrong".
- Integración con el pipeline de control robótico mediante la clase `LearnedFixtureEstimator("/weights")` y archivos bajo `perception/fixture/`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades especiales más allá de la detección de keypoints descrita.

## Casos de uso

- Estimación de pose de piezas en células de manipulación robótica: el modelo localiza los 10 puntos clave de la pieza en la imagen de muñeca y permite calcular la pose rígida 2D para que el brazo robótico agarre o monte la pieza con precisión sub-milimétrica, gracias a su error XY mediano de 0,188 mm.
- Verificación de colocación en ensamblaje: tras colocar una pieza, el modelo comprueba la pose estimada contra la esperada y detecta desviaciones de guiñada superiores a 0,2 grados, lo que permite rechazar piezas mal posicionadas en un pipeline de control de calidad.
- Calibración y validación de simulación a realidad: al haberse entrenado con renders de rc_engine incluyendo `real_cell`, el modelo puede emplearse para validar que la percepción simulada se transfiere a la célula real antes de desplegar la política de control.
- Detección de puntos de referencia en tareas de atornillado o inserción: los 3 centros de taladro y los 3 centros de bolsillo hexagonal detectados permiten guiar herramientas hacia los orificios correspondientes en operaciones de montaje automatizado.
- Generación de datos de entrenamiento y evaluación: el modelo puede usarse como oráculo de percepción para etiquetar nuevas imágenes de muñeca en el simulador, dado su 100 % de tasa de detección sobre las 930 muestras de validación.
- Integración en pipelines de investigación en robótica: al ser un repositorio pequeño (0,2 GB) con pesos safetensors y licencia CC BY 4.0, puede incorporarse fácilmente en prototipos de laboratorio para experimentar con estimación de pose basada en keypoints.
- Módulo de percepción en competiciones de robótica: el modelo está empaquetado como parte de un "contestant pack" (a4979fcf), por lo que encaja en flujos de trabajo de competición donde se requiere percepción rápida y precisa de piezas de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. La model card únicamente reporta métricas de validación internas:

| Metrica | Valor |
|---|---|
| Muestras de validación (n) | 930 |
| Tasa de detección (found_rate) | 1,0 |
| Error XY mediano (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY máximo (mm) | 0,8947 |
| Error de guiñada mediano (grados) | 0,0217 |
| Error de guiñada p95 (grados) | 0,1582 |
| Error de guiñada máximo (grados) | 0,2082 |
| Casos "confidently wrong" | 0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-18 + FPN, la inferencia cabe holgadamente en GPUs de consumo, probablemente por debajo de 1-2 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 4090, A100 o H100 son sobredimensionadas para este modelo, pero funcionarán sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo reciente (GTX 1650, RTX 3060, RTX 4090, etc.), dado el reducido tamaño del modelo.
- Opciones de despliegue: la model card indica la carga mediante `LearnedFixtureEstimator("/weights")` con archivos bajo `perception/fixture/`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión de este tipo). El despliegue esperado es mediante PyTorch y el código del pipeline de robótica del autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (detección de keypoints para robótica con ResNet-18 + FPN + DSNT) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El recuento de parámetros reportado en safetensors (49) no es coherente con la arquitectura descrita (ResNet-18 + FPN), lo que sugiere metadatos incompletos o erróneos en el repositorio; conviene verificar los pesos antes de usarlos en producción.
- El modelo está entrenado exclusivamente con renders del motor rc_engine y tareas concretas (31 tareas públicas más tareas extra, 4 habitaciones); su generalización a otras piezas, iluminaciones o cámaras no está garantizada.
- La validación se realizó sobre "held-out train seeds", es decir, semillas retenidas del mismo entorno de entrenamiento; no se reportan resultados en entornos reales fuera de la simulación, salvo la inclusión de `real_cell` en los datos de entrenamiento.
- No se dispone de información sobre sesgos, riesgo de alucinación en el sentido de detecciones falsas positivas más allá del dato de 0 casos "confidently wrong" en validación, ni sobre limitaciones de idioma (no aplica).
- La licencia CC BY 4.0 permite uso comercial con atribución; es obligatorio atribuir tanto el modelo como los datos "SimReady Hardware" de projectsim y los pesos ImageNet de torchvision (BSD-3-Clause).
- Al ser un modelo de percepción específico, no debe esperarse que realice tareas de lenguaje, razonamiento o generación de texto; su uso en producción requiere integrarlo con el pipeline de control correspondiente.
- No se especifican requisitos de calibración de cámara ni tolerancias de reproyección; el error reportado asume el plano superior de 115 mm y la configuración de la célula descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-fastA
- Dataset de atribución "SimReady Hardware" de projectsim: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (BSD-3-Clause): no disponible como enlace directo en la información proporcionada
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada
