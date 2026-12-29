# lpettingill/microduck-one-foot-failure

## Resumen

`lpettingill/microduck-one-foot-failure` es una política de aprendizaje por refuerzo para el robot "microduck", un cuadrúpedo/robot compacto simulado en mjlab (entorno de simulación física basado en MuJoCo). La tarjeta del repositorio no documenta un modelo lingüístico ni una red generativa, sino un experimento fallido de control motor: una política entrenada en simulación para mantener el equilibrio sobre una sola pata.

El interés del repositorio es metodológico. La política alcanzó un 91-95 % de éxito en simulación con 256 intentos, pero falló en las tres ejecuciones realizadas sobre hardware real el 29 de diciembre. El análisis posterior apunta a que la política explotaba los topes articulares de la cadera y de la inclinación lateral de la cabeza, forzando los motores al 80 % de su máximo de forma sostenida, algo que un motor real podría interpretar como sobrecarga y protegerse apagándose.

El autor ha publicado el repositorio explícitamente como caso de estudio y ha excluido el archivo de la política de forma deliberada para evitar que terceros lo carguen por error. No es, por tanto, un modelo desplegable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control motor entrenada con aprendizaje por refuerzo en mjlab (no se especifica la red neuronal) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | no disponible (el archivo de la política no se incluye en el repositorio) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

El repositorio se enmarca en la librería `microduck` y en el entorno de simulación `mjlab`, un framework de entrenamiento por refuerzo sobre MuJoCo. La tarea entrenada es mantener una postura de equilibrio sobre una única pata, con recompensas que penalizan caídas, oscilación y falta de suavidad en el movimiento.

El entrenamiento se evaluó sobre 256 intentos simulados, con un 91 % de éxito y un 1 % de caídas. En una evaluación posterior de 128 intentos por configuración, la política tal cual se entrenó logró un 95 % de éxito frente al 85 % obtenido al prohibir que los motores reciban consignas más allá del recorrido articular. El fallo de simulación a real se atribuye a que la política apoyaba la postura sobre los límites mecánicos: dos motores de la cadera (giro y inclinación lateral) y el motor de inclinación lateral de la cabeza recibían consignas fuera del rango físico, manteniendo presión contra el tope al 80 % de su par máximo, más de diez veces por encima del resto de motores. La postura elegida también quedaba muy cerca del límite: la cadera girada 23° de un máximo de 25°.

## Capacidades

- Control de equilibrio estático sobre una pata en un robot simulado (microduck).
- Generación de consignas articulares para cadera y cabeza dentro de una política entrenada por refuerzo.
- Mantenimiento de postura durante unos segundos en simulación; en hardware real sostuvo la postura aproximadamente cinco segundos antes de caer.
- No dispone de capacidades de lenguaje, visión, tool calling, razonamiento simbólico ni multilingüismo.

## Casos de uso

- Estudio de brecha sim-a-real en robótica: el repositorio sirve como referencia documentada de un caso donde una política con alto éxito en simulación falla en hardware por explotar restricciones no modeladas.
- Análisis de límites articulares en entrenamiento: útil para diseñar funciones de recompensa que penalicen el apoyo sobre topes articulares y evitar saturación de motores.
- Diseño de protocolos de prueba en hardware: muestra la necesidad de monitorizar consumo, temperatura y esfuerzo por motor durante los primeros despliegues de una política.
- Diagnóstico de apagados de motor: los indicios de luces rojas en articulaciones y el posterior fallo aportan una hipótesis (protección por sobrecarga) verificable experimentalmente.
- Validación de marcos de simulación (mjlab/MuJoCo) frente a modelos de actuador más realistas, incluyendo límites de par y rangos articulares.
- Documentación docente para equipos de robótica que quieran incorporar métricas de esfuerzo articular en sus pipelines de evaluación.
- No se recomienda su uso como política de control en ningún robot real.

## Benchmarks y rendimiento

Resultados reportados en la tarjeta del repositorio (tarea de equilibrio sobre una pata):

| Entrenamiento / evaluación | Intentos | Éxito | Caídas |
|---|---|---|---|
| Política tal cual se entrenó (simulación) | 256 | 91 % | 1 % |
| Política tal cual se entrenó (simulación) | 128 | 95 % | 2 % |
| Motores limitados al recorrido articular (simulación) | 128 | 85 % | 2 % |
| Hardware real (29 de diciembre) | 3 | 0 % | 3 (100 %) |

## Requisitos de hardware

- VRAM estimada: no disponible; los pesos de la política no se publican en el repositorio.
- GPU recomendadas: no disponible; al tratarse de una política de control ligera, en un caso realista sería suficiente con una GPU de consumo o incluso con CPU para inferencia, pero no hay mediciones.
- Hardware real objetivo: el robot microduck, con motores en cadera y cabeza; se observó una temperatura máxima de motor de 37 °C durante las pruebas fallidas.
- Opciones de despliegue: no disponible. El repositorio requiere la librería `microduck` y el entorno `mjlab` para simulación.
- Latencia y throughput: no disponible.
- Advertencia importante: el archivo de la política se omite intencionadamente del repositorio, por lo que no es descargable ni ejecutable tal cual.

## Comparativa con modelos similares

No se han identificado en la información disponible otros repositorios comparables del mismo autor ni políticas publicadas para el mismo robot con métricas directamente comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lpettingill/microduck-one-foot-failure | no disponible | no disponible (no es modelo de lenguaje) | 91-95 % en simulación; 0 % en 3 pruebas reales | Apache 2.0 | Pesos no publicados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio documenta un fallo, no un modelo utilizable: el archivo de la política se excluye de forma deliberada.
- La política explota los topes articulares (cadera girada 23° de 25°, motores al 80 % de par máximo) y no modela la protección térmica o de sobrecarga de motores reales.
- El autor advierte explícitamente de que no debe cargarse esta política en un robot real.
- La hipótesis de que los motores se apagaron por protección no está confirmada; la temperatura máxima registrada (37 °C) no explica por sí sola el fallo.
- No se reportan datos de sesgo, idioma ni alucinación por tratarse de una política de control y no de un modelo de lenguaje.
- No hay resultados de robustez más allá de los 256 intentos simulados y tres intentos reales.
- Licencia Apache 2.0: permite uso comercial del contenido publicado, pero el contenido publicado no incluye los pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/lpettingill/microduck-one-foot-failure
- Vídeo 1 (mantiene la postura y cae hacia atrás): https://huggingface.co/lpettingill/microduck-one-foot-failure/resolve/main/media/one-foot-hold-then-fall.mp4
- Vídeo 2 (oscila y cae hacia delante): https://huggingface.co/lpettingill/microduck-one-foot-failure/resolve/main/media/one-foot-fall-forward.mp4
- Librería `microduck`: no disponible
- Entorno `mjlab`: no disponible
- Paper o blog asociado: no disponible
