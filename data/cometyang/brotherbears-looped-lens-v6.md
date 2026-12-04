# Cometyang/brotherbears-looped-lens-v6

## Resumen

brotherbears-looped-lens-v6 es un checkpoint de interpretabilidad (un "lente" o *lens*) construido sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo generativo independiente, sino un conjunto de cabezas lectoras que interceptan las activaciones internas del modelo base en cuatro puntos concretos (las "visitas" 43, 44, 45 y 46) y las proyectan al espacio de vocabulario para leer qué token predice el modelo en cada uno de esos puntos intermedios. Lo desarrolla el usuario Cometyang y se publica con licencia MIT.

La propuesta es relevante para investigación en interpretabilidad mecanicista: permite inspeccionar cómo evoluciona la predicción del siguiente token a lo largo de las capas del modelo base, sin necesidad de ejecutar el modelo completo hasta la salida final. Cada una de las cuatro visitas dispone de su propio MLP residual de anchura 512 con activación SiLU, y las cuatro leen el mismo token de entrada.

El repositorio tiene un tamaño declarado de 0,0 GB, cero descargas y cero likes en el momento de la consulta, y no incluye información sobre arquitectura del modelo base, número de parámetros, longitud de contexto ni idiomas soportados. Se trata, por tanto, de un artefacto de investigación muy reciente y de nicho, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lente de interpretabilidad sobre el modelo base; cuatro MLP residuales de anchura 512 con activacion SiLU, normalizacion RMS, recorte a ±3 y mezcla aprendida de 0,70 |
| Parametros totales | no disponible (el tamano del repo figura como 0,0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Inkling-2-Mini) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el repo no declara safetensors ni GGUF; incluye pesos, sesgos y el escalar de mezcla) |

## Arquitectura y entrenamiento

El checkpoint implementa un lector que opera sobre las activaciones que entran en las visitas efectivas 43, 44, 45 y 46 del modelo base. Para cada visita existe un MLP residual independiente de anchura 512 con activación SiLU. El lector normaliza la activación a RMS unitaria, la recorta al intervalo ±3 y suma la corrección aprendida con una mezcla de 0,70. A continuación aplica la normalización final de Inkling y la proyección al vocabulario. Las cuatro visitas leen el mismo token: el lector utiliza el último signo de interrogación en o antes de la posición suministrada si ambas posiciones distan al menos cuatro tokens; en caso contrario, lee la posición suministrada.

Los cuatro lectores se entrenaron sobre las activaciones en posición de cabecera de un corpus de 6.350 prompts, con una pérdida de destilación sobre el vocabulario completo y supervisión directa allí donde existía un objetivo de un solo token. El archivo liberado incluye los cuatro conjuntos de pesos y sesgos y el escalar de mezcla. Se proporciona el SHA-256 del checkpoint: `c7d3e092a83fc3c314ffeef20060cdd4edd1db46cfd963b00abfa6194c827b7d`. No se detalla la composición del corpus, el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica a un lente de este tipo).

## Capacidades

- Lectura de activaciones intermedias del modelo base en cuatro puntos (visitas 43 a 46) y proyección al espacio de vocabulario.
- Predicción del token en cada visita, útil para analizar la evolución de la representación capa a capa.
- Destilación de vocabulario completo: los lectores se entrenaron para aproximar la distribución completa del modelo, no solo el argmax.
- Supervisión directa en casos de objetivo de un solo token.
- Selección automática de posición basada en el último signo de interrogación (con umbral de cuatro tokens).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un artefacto de análisis, no un modelo de propósito general.
- Capacidades multilingües: no disponibles (dependen del modelo base, no declaradas).

## Casos de uso

- Investigación en interpretabilidad mecanicista: inspeccionar cómo se forma la predicción del siguiente token en las capas 43 a 46 del modelo base, sin ejecutar la proyección final completa.
- Análisis de circuitos internos: comparar las distribuciones de las cuatro visitas para localizar en qué punto emerge una decisión léxica concreta.
- Depuración de comportamientos del modelo base: detectar en qué visita se "decide" una respuesta incorrecta o un sesgo, facilitando el diagnóstico.
- Docencia y divulgación: mostrar de forma tangible cómo un transformer construye su salida interna, usando un corpus de prompts controlado.
- Evaluación de la dinámica de atención a preguntas: gracias a la heurística del último signo de interrogación, estudiar cómo el modelo integra la pregunta en la representación.
- Reproducción de experimentos: el SHA-256 publicado permite verificar la integridad del checkpoint en flujos de investigación reproducibles.
- Construcción de sondas aguas abajo: usar las activaciones leídas como features para clasificadores o análisis estadísticos sobre el comportamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base Inkling-2-Mini, cuyos parámetros no se declaran.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el tamaño del modelo base.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el checkpoint es un artefacto de investigación que requiere cargar el modelo base y enganchar los lectores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brotherbears-looped-lens-v6 | Lente de interpretabilidad sobre Inkling-2-Mini | no disponible | no disponible | MIT | Hugging Face (0 descargas) |
| Modelo base Inkling-2-Mini | Modelo generativo (thinkingmachines) | no disponible | no disponible | no disponible | Hugging Face |
| Otras lentes de interpretabilidad | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- No es un modelo generativo autónomo: requiere el modelo base Inkling-2-Mini y su pipeline de activaciones para funcionar.
- El repositorio figura con 0,0 GB, lo que puede indicar que los pesos no están efectivamente subidos o que el tamaño no se ha propagado; conviene verificar antes de usarlo.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- La heurística de selección de posición (último signo de interrogación con umbral de cuatro tokens) puede producir lecturas no deseadas en prompts sin interrogación o con signos múltiples.
- El recorte a ±3 y la mezcla fija de 0,70 son decisiones de diseño que pueden limitar la fidelidad de la lectura en activaciones extremas.
- Sesgos conocidos: no documentados; heredará los del modelo base, que tampoco se detallan.
- Riesgo de alucinación: aplica al modelo base, no al lente; el lente refleja lo que el modelo base representa, incluidos sus errores.
- Licencia MIT permite uso comercial del checkpoint, pero el uso del modelo base queda sujeto a su propia licencia, no declarada aquí.
- No hay información sobre idiomas, contexto ni cuantizaciones, lo que impide evaluar su idoneidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Cometyang/brotherbears-looped-lens-v6
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper, blog, repositorio o demo: no disponible
