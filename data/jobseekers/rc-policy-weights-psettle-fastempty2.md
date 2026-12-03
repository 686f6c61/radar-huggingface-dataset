# JobSeekers/rc-policy-weights-psettle-fastempty2

## Resumen

`rc-policy-weights-psettle-fastempty2` es un conjunto de pesos de percepción para robótica publicado por JobSeekers bajo el identificador interno `perception-fixture-v1`. No es un modelo de lenguaje ni un modelo generativo: es una red de detección de keypoints basada en ResNet-18 con un cuello FPN y una cabeza DSNT (soft-argmax) que localiza 10 puntos clave en la cara superior de una pieza de fijación (fixture) a partir de la imagen de muñeca en el paso 0 de una tarea de manipulación.

El modelo resuelve un problema muy concreto dentro de un pipeline de control robótico: estimar la pose rígida 2D del fixture tras reproyectar los keypoints sobre el plano superior de 115 mm. La salida alimenta el módulo `policy/perception/learned_fixture.py`, que encaja una transformación rígida a partir de los puntos detectados. Es, por tanto, un componente de percepción cerrado y específico de una celda de trabajo concreta, no un modelo de propósito general.

La relevancia es acotada pero clara para quien trabaje en robótica de manipulación con simulación: el modelo reporta una tasa de detección del 100 % sobre 930 muestras de validación, con error mediano de 0,19 mm en XY y 0,02 grados en yaw, y cero casos de "confidently wrong". El repositorio ocupa 0,2 GB y los pesos están en safetensors. La información disponible no incluye idiomas, benchmarks estándar de IA ni datos de entrenamiento en tokens, porque no aplican a este tipo de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 + FPN con cabeza de keypoints DSNT (soft-argmax) |
| Parametros totales | 49 (según metadatos de safetensors; el dato parece incompleto o mal agregado, ver advertencias) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; entrada de imagen 480x270) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La red parte de un backbone ResNet-18 inicializado con pesos ImageNet de torchvision (licencia BSD-3-Clause) y añade un cuello FPN para combinar características multiescala. La cabeza de keypoints usa DSNT con soft-argmax, lo que permite obtener coordenadas subpíxel diferenciables para los 10 puntos objetivo: 3 centros de taladros, 3 centros de alojamientos hexagonales y 4 esquinas de bloque. La entrada es una imagen de muñeca de 480x270 y el modelo reportado corresponde a la época 28 de entrenamiento.

Los datos de entrenamiento se generaron de forma sintética con el motor `rc_engine` (pack de concursante a4979fcf) usando `record_gt` de la variante B35, sobre 31 tareas públicas más tareas extra, con 4 salas por tarea y perfiles de evaluación públicos y ampliados, incluyendo la celda `real_cell`. Los renders incorporan activos "SimReady Hardware" de projectsim bajo CC BY 4.0. No se especifica el número de imágenes, la composición exacta del dataset ni si hubo aumentos de datos o ajuste fino posterior.

## Capacidades

- Detección de 10 keypoints en la cara superior de un fixture a partir de una imagen de muñeca de 480x270.
- Estimación de pose rígida 2D mediante reproyección sobre el plano superior de 115 mm y ajuste rígido.
- Salida con coordenadas subpíxel gracias a la soft-argmax de DSNT.
- Tasa de detección reportada del 100 % sobre el conjunto de validación (930 de 930 muestras).
- Precisión reportada: error mediano de 0,188 mm en XY y 0,022 grados en yaw; p95 de 0,570 mm y 0,158 grados; máximo de 0,895 mm y 0,208 grados.
- Cero casos "confidently wrong" en validación según la model card.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general, audio ni capacidades multilingües.

## Casos de uso

- Localización de fixtures en celdas de ensamblaje simulado: el modelo detecta los 10 keypoints de la cara superior y permite calcular la pose rígida antes de que el brazo robótico planifique la aproximación.
- Inicialización de pipelines de manipulación en el paso 0: al ejecutarse sobre la imagen de muñeca inicial, proporciona una pose de referencia estable para el resto de la política de control.
- Validación de percepción en entornos simulados: sirve como oráculo de percepción con ground truth sintético para comparar otros estimadores de pose.
- Reproyección sobre plano de trabajo conocido: dado que el plano superior mide 115 mm, el modelo es adecuado para tareas donde la altura del fixture es fija y conocida.
- Detección de alojamientos hexagonales y taladros: útil en tareas de inserción de pasadores o tornillos donde la orientación del alojamiento importa.
- Benchmarking interno de robustez: al reportar métricas de validación detalladas (mediana, p95, máximo, tasa de acierto), permite evaluar regresiones entre versiones del pipeline.
- Componente de percepción en un lazo cerrado de control: la latencia de una ResNet-18 con entrada 480x270 es compatible con bucles de control en tiempo real sobre GPU de gama media.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar de IA (MMLU, HumanEval, GSM8K, etc.), que no aplican a este tipo de modelo. Los únicos datos de rendimiento publicados son las métricas de validación sobre semillas de entrenamiento retenidas:

| Metrica | Valor |
|---|---|
| Muestras de validacion (n) | 930 |
| Detecciones encontradas | 930 |
| Tasa de deteccion | 1,0 |
| Error XY mediano (mm) | 0,1884 |
| Error XY p95 (mm) | 0,5697 |
| Error XY maximo (mm) | 0,8947 |
| Error yaw mediano (grados) | 0,0217 |
| Error yaw p95 (grados) | 0,1582 |
| Error yaw maximo (grados) | 0,2082 |
| Casos "confidently wrong" | 0 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estas métricas de validación interna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0,2 GB) y la arquitectura ResNet-18, la huella en memoria es del orden de cientos de MB en FP32, muy inferior a 1 GB.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; una RTX 3060 o superior es holgada para inferencia en tiempo real.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna, e incluso en CPU para inferencia de baja frecuencia.
- Opciones de despliegue: al ser un modelo de robótica con código de carga específico (`LearnedFixtureEstimator("/weights")`), el despliegue se realiza a través del pipeline del autor; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de red.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un componente de percepción específico de una celda robótica concreta, por lo que las alternativas habituales serían otros estimadores de pose de fixture (basados en keypoints o en pose 6D) que no se detallan en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rc-policy-weights-psettle-fastempty2 | 49 (dato de safetensors, posiblemente incompleto) | no aplica | error XY mediano 0,188 mm, yaw 0,022 grados | CC BY 4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El dato de "parámetros totales = 49" procede de los metadatos de safetensors y es incoherente con una ResNet-18 (que tiene del orden de 11 millones de parámetros); probablemente refleja solo un tensor o un agregado incorrecto. No debe interpretarse como el tamaño real del modelo.
- El modelo está entrenado exclusivamente sobre renders sintéticos del motor `rc_engine`; no se documenta su comportamiento en imágenes reales ni en dominios visuales distintos.
- La pose se estima sobre un plano superior de 115 mm asumido como conocido; cambios en la geometría del fixture o en la altura del plano invalidan la reproyección.
- La validación se realiza sobre semillas de entrenamiento retenidas, no sobre un conjunto externo independiente; la tasa de detección del 100 % puede no generalizar a configuraciones no vistas.
- No se especifican sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de modelo.
- La licencia CC BY 4.0 permite uso comercial con atribución; sin embargo, los activos "SimReady Hardware" de projectsim y los pesos ImageNet de torchvision (BSD-3-Clause) imponen sus propias condiciones de atribución que deben respetarse.
- No se documentan requisitos de latencia, versiones de dependencias ni compatibilidad con frameworks de despliegue estándar, lo que complica la integración en producción fuera del pipeline del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JobSeekers/rc-policy-weights-psettle-fastempty2
- Dataset de activos SimReady Hardware: https://huggingface.co/datasets/projectsim/simready-hardware
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Pesos ImageNet de torchvision (BSD-3-Clause): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible
- Repositorio de código: no disponible
- Demo: no disponible
