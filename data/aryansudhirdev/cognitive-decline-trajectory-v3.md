# AryanSudhirDev/Cognitive-Decline-Trajectory-V3

## Resumen

Cognitive-Decline-Trajectory-V3 es un artefacto de investigación publicado en Hugging Face por el autor AryanSudhirDev bajo el pipeline de regresión tabular. No se trata de un modelo de lenguaje ni de una red neuronal profunda: el proyecto explora si las evaluaciones cognitivas longitudinales permiten pronosticar puntuaciones futuras del Mini-Mental State Examination (MMSE), una prueba de cribado cognitivo con rango de 0 a 30. El estudio V3 evaluó un procedimiento de selección de modelos sobre 694 adultos de 65 años o más, con un horizonte de predicción de uno a tres años.

El resultado principal es una reducción del error absoluto medio (MAE) de aproximadamente el 27% frente a una línea base de "sin cambio" (mantener la última puntuación observada), bajo dos convenciones de puntuación de la atención. Sin embargo, el propio autor advierte que los modelos finales, tras el reajuste, predicen en la práctica una puntuación típica alta para todos los participantes y no conservan contribuciones individualizadas útiles de edad, educación, historial o dominios cognitivos. Por tanto, no demuestran capacidad para distinguir quién experimentará un deterioro cognitivo.

La relevancia del artefacto es metodológica y de transparencia en investigación: documenta un registro prespecificado de 28 configuraciones, compara modelos estadísticos simples frente a alternativas más complejas y publica intervalos de confianza aproximados. No obstante, el repositorio no incluye artefactos del modelo ajustado ni datos de participantes, y no existe endpoint de inferencia ni pesos descargables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión tabular estadística (selección entre ridge, medianas parcialmente agrupadas y controles); no es una red neuronal |
| Parametros totales | no disponible (no aplicable; el modelo final es una regla de predicción constante) |
| Parametros activos | no aplicable |
| Longitud de contexto | no aplicable |
| Tipos de cuantizacion | no disponible (no aplica a modelos tabulares) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | no disponible (los artefactos del modelo no se publican en el repositorio) |

## Arquitectura y entrenamiento

El proyecto no emplea una arquitectura de transformer ni de aprendizaje profundo. Según la model card, el registro prespecificado contenía 28 configuraciones repartidas en siete familias: controles de no-cambio y cambio-mediana, regresión ridge, tablas de medianas parcialmente agrupadas y otras variantes estadísticas. El procedimiento V3 selecciona entre estas configuraciones mediante validación cruzada con cinco repeticiones externas, agrupando todas las filas de un participante de validación fuera del conjunto de entrenamiento de su pliegue y aplicando ponderación a nivel de sujeto cuando un participante aportaba múltiples episodios.

Los datos de desarrollo provienen del Virginia Cognitive Aging Project (VCAP), distribuido a través del Dataverse de la Universidad de Virginia. La población de evaluación son 694 participantes de 65 años o más, con un par fijo de línea base y seguimiento por participante y un horizonte de uno a tres años. El conjunto de entrenamiento incluyó hasta 1.533 episodios de 969 sujetos, con episodios auxiliares que comienzan a los 60 años. Las medidas específicas del estudio francés PAQUID no estaban disponibles en VCAP y no se usaron como predictores. No se menciona RLHF, DPO ni ningún proceso de ajuste por preferencias, dado que no es un modelo generativo.

## Capacidades

- Predicción de puntuaciones MMSE futuras a uno a tres años mediante regresión tabular sobre datos longitudinales.
- Comparación controlada de procedimientos de selección de modelos frente a líneas base de no-cambio y cambio-mediana.
- Evaluación bajo dos convenciones de puntuación de la atención: resta serial de sietes y atención-máximo (el mayor entre resta serial y deletrear WORLD al revés).
- Publicación de intervalos de confianza aproximados y análisis de sensibilidad entre poblaciones (VCAP frente a PAQUID).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multimodales, de visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés en la documentación; los datos subyacentes son de población estadounidense.

## Casos de uso

- Investigación metodológica en ciencia cognitiva: el artefacto sirve como ejemplo documentado de cómo prespecificar un registro de configuraciones y reportar intervalos de confianza en estudios longitudinales de cribado cognitivo.
- Revisión por pares y replicación de procedimientos: permite a otros grupos examinar la lógica de selección de modelos y las convenciones de puntuación aplicadas, aunque sin acceso a los artefactos ajustados.
- Docencia sobre líneas base en aprendizaje automático: ilustra por qué una línea base de no-cambio es difícil de superar en muestras de voluntarios con puntuaciones altas y por qué un modelo que predice la media puede parecer competitivo.
- Análisis de sesgo de selección en cohortes: el caso VCAP muestra cómo una muestra de voluntarios con puntuaciones elevadas limita la capacidad de detectar deterioro individualizado, útil para diseñar futuros estudios.
- Evaluación de convenciones de puntuación: comparar resta serial frente a atención-máximo aporta evidencia sobre la sensibilidad de las métricas a la definición operativa del constructo.
- Auditoría de afirmaciones en model cards: el repositorio ejemplifica cómo declarar explícitamente que un resultado de desarrollo no equivale a utilidad clínica ni a detección de Alzheimer.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a validación cruzada de desarrollo sobre 694 participantes, con MAE promediado en cinco repeticiones externas. Menor MAE es mejor.

| Modelo o procedimiento | MAE resta serial | MAE atención-máximo |
|---|---:|---:|
| Línea base sin cambio | 1,598 | 1,215 |
| Cambio mediana de entrenamiento | 1,598 | 1,215 |
| Ridge entrenado en VCAP | 1,252 | 0,893 |
| Modelo V2 congelado entrenado en PAQUID | 1,582 | 1,364 |
| Procedimiento de selección V3 | 1,163 | 0,882 |

Reducción del error frente a la línea base sin cambio:

| Convención | Reducción MAE | Reducción relativa | Intervalo aproximado 95% |
|---|---:|---:|---:|
| Resta serial | 0,435 puntos | 27,2% | 20,8%-33,2% |
| Atención-máximo | 0,333 puntos | 27,4% | 21,7%-32,8% |

Comparaciones adicionales: frente al ridge entrenado en VCAP, la diferencia V3 es de -0,089 (-0,132 a -0,046) en resta serial y de -0,011 (-0,048 a +0,025) en atención-máximo, lo que resulta inconcluyente en la segunda convención. Frente al V2 congelado, la diferencia es de -0,420 (-0,527 a -0,312) y -0,482 (-0,573 a -0,394), respectivamente, aunque esta comparación mezcla un cambio de población (PAQUID francés frente a VCAP estadounidense) y no aísla una mejora algorítmica. Los intervalos son aproximados y pueden ser demasiado estrechos porque los errores de validación cruzada comparten datos de entrenamiento.

## Requisitos de hardware

- No aplica VRAM para inferencia: el modelo final es una regla de predicción constante (predecir 29, o el mayor entre la línea base y 29), ejecutable en cualquier CPU.
- No requiere GPU dedicada; un portátil convencional basta para reproducir la lógica de predicción descrita.
- No hay artefactos de pesos publicados, por lo que no procede despliegue con vLLM, llama.cpp, Ollama ni TGI.
- No se dispone de endpoint de inferencia alojado en Hugging Face.
- Latencia y throughput no disponibles; al tratarse de una regla constante, el coste computacional por predicción es despreciable.
- El cuello de botella real es el acceso a los datos VCAP y la revisión de derechos de datos del proyecto, no el cómputo.

## Comparativa con modelos similares

| Modelo | Tipo | Población | Contexto u horizonte | MAE resta serial | MAE atención-máximo | Licencia | Disponibilidad |
|---|---|---|---:|---:|---:|---|---|
| Cognitive-Decline-Trajectory-V3 | Selección estadística tabular | VCAP, 694 adultos ≥65 | 1-3 años | 1,163 | 0,882 | no disponible | Solo model card; sin pesos |
| Ridge sobre VCAP | Regresión ridge | VCAP, 694 adultos ≥65 | 1-3 años | 1,252 | 0,893 | no disponible | No publicado como artefacto |
| Cognitive-Decline-Trajectory-V2 | Modelo congelado | PAQUID (Francia) | 1-3 años | 1,582 | 1,364 | no disponible | Congelado; sin artefactos en este repositorio |
| Línea base sin cambio | Control | VCAP, 694 adultos ≥65 | 1-3 años | 1,598 | 1,215 | no aplica | Trivial de reproducir |

No se dispone de información sobre otros modelos comparables de pronóstico MMSE en la documentación proporcionada.

## Limitaciones y advertencias

- Los modelos finales reajustados predicen una puntuación típica alta (29, o el mayor entre la línea base y 29) y no retienen contribuciones individualizadas de edad, educación, historial ni dominios cognitivos; no distinguen quién experimentará deterioro.
- Los resultados son de desarrollo sobre datos previamente evaluados (VCAP ya se usó en la evaluación externa del V2 congelado); la cohorte se retiró explícitamente a desarrollo y no constituye un conjunto de prueba fresco.
- Los intervalos de confianza son aproximados y probablemente demasiado estrechos, porque los errores de validación cruzada comparten datos de entrenamiento.
- La comparación con el V2 congelado mezcla poblaciones (PAQUID francés frente a VCAP estadounidense) y no aísla una mejora algorítmica.
- La muestra es de voluntarios con puntuaciones altas, lo que sesga los resultados hacia la predicción de puntuaciones típicas y limita la generalización a poblaciones clínicas.
- Los artefactos ajustados y los datos de participantes no se publican; la redistribución de pesos está pendiente de revisión de derechos de datos.
- No hay evaluación imparcial separada de los artefactos finales reajustados.
- El proyecto no establece detección de Alzheimer ni utilidad clínica; cualquier uso clínico sería inapropiado con la evidencia actual.
- Licencia no disponible: no puede asumirse permiso para uso comercial ni para redistribución.
- Idioma limitado al inglés y a población estadounidense; no hay validación en castellano ni en otras cohortes.
- Riesgo de interpretación errónea: una reducción del 27% del MAE no equivale a 27 puntos porcentuales más de precisión diagnóstica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AryanSudhirDev/Cognitive-Decline-Trajectory-V3
- Virginia Cognitive Aging Project (VCAP), University of Virginia Dataverse: no disponible en la información proporcionada
- Estudio PAQUID (cohorte francesa citada como origen del V2): no disponible en la información proporcionada
- Figura de resultados de desarrollo V3 (v3-development-result.png): referenciada en la model card del repositorio de Hugging Face
- Paper, blog o demo adicionales: no disponible en la información proporcionada
