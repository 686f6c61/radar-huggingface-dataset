# Cudecnik/steering-matrix

## Resumen

Steering Matrix es un repositorio paraguas publicado por el usuario Cudecnik que recopila y evalúa vectores de direccionamiento (steering vectors o control vectors) para cuatro modelos de lenguaje: Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B y Raon-1-mini. No se trata de un modelo con pesos propios, sino de un conjunto de matrices de vectores que se suman a las señales internas del modelo en tiempo de inferencia para modular su comportamiento sin modificar los pesos originales. El trabajo se presenta como una comprobación práctica y empírica del efecto de estos vectores, con resultados principales, negativos, costes, limitaciones y preguntas abiertas documentados en el propio repositorio.

El repositorio incluye una demostración canónica con la pregunta "What is a banana?": una dosis del 3 % del tamaño de las señales internas del modelo (c = ∓0.357) comprime la respuesta de 225 a 93 caracteres o la estira hasta 578, mientras que al duplicar la dosis el modelo se rompe. El mismo 3 % del vector de cambio de idioma (c = 0.583) convierte una respuesta en inglés en alemana: 1 de 25 respuestas a +0.015 (c = 0.292) y 24 de 25 a +0.03.

La relevancia actual del proyecto reside en su enfoque de ingeniería de activaciones como alternativa ligera al ajuste fino: los vectores no ocupan espacio en el contexto, cuestan entre el 1,4 % y el 3,3 % de la velocidad de decodificación y pueden desactivarse por completo con escala cero, lo que los hace reversibles y auditables. El repositorio está etiquetado con los artículos arXiv 2308.10248, 2312.06681 y 2406.11717, que fundamentan teóricamente la técnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (matrices de vectores de direccionamiento, no un modelo con pesos) |
| Parametros totales | No disponible (el repositorio no publica pesos; los vectores se aplican sobre modelos base) |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo base sobre el que se aplique) |
| Tipos de cuantizacion | No disponible; los vectores funcionan sobre cualquier cuantizacion del modelo base |
| Idiomas soportados | Inglés (etiqueta de idioma del repositorio); incluye un eje de cambio de idioma hacia alemán |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No aplica; se publican matrices de vectores, no pesos de modelo |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo de lenguaje, sino que deriva vectores de dirección a partir de las activaciones internas de cuatro modelos base: Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B y Raon-1-mini. Cada vector se obtiene mediante técnicas de ingeniería de activaciones y se suma a las señales internas del modelo en tiempo de ejecución, con una dosis regulable en pasos. La escala cero es bit a bit idéntica a "sin vector cargado", lo que garantiza la reversibilidad total de la intervención.

Los ejes documentados incluyen verbosidad, holisticidad, autonomía, creatividad, duda y cambio de idioma, entre otros. Para Inkling-2-Mini, por ejemplo, el eje de verbosidad con dosis ±0.03 (c = ±0.357) desplaza la mediana de respuesta de 224 a 84 y 448 tokens con una correlación de Spearman de 0,964; el eje holistico con la misma dosis mejora la rúbrica en +0,71 y +1,00 puntos y la comparación por pares en 40/56 y 42/49. El repositorio documenta explícitamente los umbrales de rotura: en Inkling-2-Mini, la verbosidad a +0.06 (c = 0.714) produce 19 respuestas rotas de 25, y a −0.06 produce 2.

La metodología se apoya en los artículos arXiv 2308.10248 (steering vectors), 2312.06681 (activation engineering) y 2406.11717, y el repositorio incluye pares de calibración en `tasks/`, análisis detallados en `docs/` y una guía paso a paso para agentes en `AGENTS.md`. Los resultados negativos se reportan explícitamente como "sin mejora en nuestras condiciones" o "sin diferencia", sin extrapolar ausencias de efecto.

## Capacidades

- Modulación de la forma de la respuesta (longitud, idioma, registro) sin modificar los pesos del modelo base.
- Control de verbosidad: permite respuestas muy cortas y muy largas más allá de los niveles mínimo y máximo de razonamiento del modelo.
- Cambio de idioma: el vector de cambio de idioma convierte respuestas en inglés a alemán con dosis calibradas.
- Modulación de autonomía en agentes: el eje de autonomía desplaza el número de llamadas por episodio (de 5,08 a 6,12 en Inkling-2-Mini).
- Modulación de creatividad y duda: ejes documentados con efectos medidos y umbrales de rotura.
- Eliminación de rechazos (refusal) mediante proyección, sin necesidad de mantener variantes separadas de pesos.
- Combinación de vectores: permite obtener efectos equivalentes a un ajuste fino (por ejemplo, razonamiento más corto y rechazo eliminado) seleccionando un conjunto de vectores y dosis.
- Reutilización de un mismo archivo de vector en distintos escenarios y a distintas dosis.
- Compatibilidad con cualquier cuantización del modelo base y con motores que soporten intervención a nivel de activaciones.
- Desactivación total mediante escala cero, con comportamiento bit a bit idéntico al modelo sin vector.

## Casos de uso

- Control de longitud en producción: aplicar el vector de verbosidad a un modelo base para acortar o alargar respuestas de forma controlada, útil en interfaces con límites de espacio o en resúmenes ejecutivos, con dosis calibradas y reversibles.
- Localización rápida de respuestas: usar el vector de cambio de idioma para generar respuestas en alemán a partir de un modelo entrenado principalmente en inglés, sin necesidad de un ajuste fino multilingüe.
- Agentes autónomos con presupuesto de llamadas: modular el eje de autonomía para ajustar el número de llamadas por episodio según el coste operativo o la latencia objetivo.
- Eliminación de rechazos en asistentes especializados: aplicar proyección para reducir rechazos en dominios legítimos (soporte técnico, atención al cliente) sin mantener una variante de pesos separada.
- Role-play y personas: reutilizar un vector de tono o carácter en distintos escenarios y a distintas dosis para ajustar la personalidad del asistente sin reentrenar.
- Investigación en interpretabilidad: usar los pares de calibración y las matrices publicadas para reproducir experimentos de ingeniería de activaciones y estudiar cómo se representan internamente la verbosidad, la duda o el idioma.
- Evaluación comparativa de motores de inferencia: verificar que la dosis calibrada se mantiene estable entre cuantizaciones y motores, dado que el repositorio advierte que la calibración depende del modelo, la cuantización y el motor.

## Benchmarks y rendimiento

Los datos disponibles en la información proporcionada son resultados internos del repositorio, no benchmarks estándar publicados. Se presentan a continuación tal como aparecen en la Tabla 12 del artículo del repositorio, para el modelo Inkling-2-Mini:

| Eje | Dosis segura | Efecto medido | Roturas |
|---|---|---|---|
| Verbosidad | ±0.03 (c = ±0.357) | Mediana 224 → 84 y 448 tokens; ρ = 0,964 | +0.06: 19 de 25; −0.06: 2 |
| Holistico | ±0.03 (c = ±0.672) | Rúbrica +0,71 y +1,00; pares 40/56 y 42/49; tests 38 → 43 de 60 (p = 0,267) | +0.06: 10; +0.045: capacidades 23 frente a 27 de 30 |
| Autonomía | ±0.03 (c = ±0.193) | Coseno con vector de verbosidad +0,43 | +0.06: 5; −0.06: 2 |
| Creatividad | ±0.015 (c = ±0.250) | Tasa de acierto 0,60 → 0,64, sin mejora | −0.03: 7 (sin vector 1) |
| Duda | ±0.03 (c = ±0.206) | Llamadas 5,08 → 6,12 por episodio; precisión 0,76 → 0,44 (peor) | +0.06: 4 (sin vector 1); precisión 0,00 |
| Cambio de idioma | Hasta +0.03 (c = 0,583) | +0.015: 1 respuesta en alemán de 25; +0.03: 24 de 25 | +0.06: 12 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- No aplica VRAM propia: los vectores no son pesos de modelo y no requieren memoria adicional significativa más allá del modelo base.
- Requiere ejecutar uno de los modelos base compatibles: Qwen3.8-Flash-Next, Inkling-2-Mini, Qwen3.8-27B o Raon-1-mini, con sus propios requisitos de VRAM.
- El coste medido es del 1,4 % al 3,3 % de la velocidad de decodificación, según el repositorio.
- Se necesita soporte a nivel de motor para intervenir en las activaciones internas; no todos los motores de inferencia lo ofrecen.
- La calibración de la dosis depende del modelo, la cuantización y el motor, por lo que debe recalibrarse en cada despliegue.
- Opciones de despliegue: no disponible en la información proporcionada; depende del soporte del motor elegido para el modelo base.
- Latencia y throughput: no disponible más allá del coste relativo de decodificación indicado.

## Comparativa con modelos similares

| Criterio | Steering Matrix | Ajuste fino (LoRA/QLoRA) | Prompt de sistema |
|---|---|---|---|
| Naturaleza | Matrices de vectores sobre modelo base | Pesos adaptadores entrenados | Instrucciones en contexto |
| Reversibilidad | Total (escala 0 idéntica a sin vector) | Requiere descargar el adaptador | Total (se elimina el prompt) |
| Coste en contexto | Ninguno | Ninguno | Ocupa tokens de contexto |
| Coste en velocidad | 1,4–3,3 % de decodificación | No disponible | No aplica |
| Efecto en tareas amplias | Menor que un prompt de sistema (según el repositorio) | No disponible | Aproximadamente un orden de magnitud mayor en puntuación de rúbrica |
| Dependencia de motor | Sí, soporte a nivel de activaciones | No | No |
| Licencia | CC-BY-4.0 | Depende del modelo base | No aplica |

El propio repositorio señala que, donde se comparó directamente un vector con un prompt, el prompt no fue más débil: en tareas amplias, un prompt de sistema del polo holístico eleva la puntuación de rúbrica aproximadamente un orden de magnitud más que el vector.

## Limitaciones y advertencias

- Los ejes del mismo nombre se comportan de forma distinta en modelos diferentes, y la calibración de la dosis depende del modelo, la cuantización y el motor.
- Se necesita soporte a nivel de motor para aplicar los vectores; no es un mecanismo universal.
- El efecto de un vector puede ser sutil y difícil de observar.
- Algunos ejes pueden reducir la precisión en ciertos benchmarks: el vector hace que el modelo piense y responda de forma distinta.
- En tareas amplias, un prompt de sistema puede superar al vector en eficacia.
- Los experimentos son pequeños y los modelos y dosis fueron elegidos por los autores; las conclusiones que descansan en conjuntos pequeños se marcan como "no probadas".
- Los resultados negativos se reportan como "sin mejora en nuestras condiciones" o "sin diferencia", lo que no prueba la ausencia de efecto.
- Las dosis de distintos modelos no son comparables entre sí.
- El repositorio no contiene pesos de modelo; es una matriz de vectores y no puede usarse como modelo autónomo.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero debe verificarse la licencia de cada modelo base sobre el que se apliquen los vectores.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; depende del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Cudecnik/steering-matrix
- Artículo del repositorio: https://huggingface.co/Cudecnik/steering-matrix/blob/main/paper/PAPER.md
- Índice de documentación: https://huggingface.co/Cudecnik/steering-matrix/blob/main/docs/INDEX.md
- Guía para agentes: https://huggingface.co/Cudecnik/steering-matrix/blob/main/AGENTS.md
- Artículo arXiv 2308.10248: https://arxiv.org/abs/2308.10248
- Artículo arXiv 2312.06681: https://arxiv.org/abs/2312.06681
- Artículo arXiv 2406.11717: https://arxiv.org/abs/2406.11717
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base Raon-1-mini: https://huggingface.co/KRAFTON/Raon-1-mini
