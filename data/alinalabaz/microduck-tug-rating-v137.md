# alinalabaz/microduck-tug-rating-v137

## Resumen

`alinalabaz/microduck-tug-rating-v137` es una política de control entrenada para la competición Tug of War del Microduck Arena, un entorno de simulación de robótica publicado en Hugging Face Spaces. Lo desarrolla el usuario `alinalabaz` y se distribuye como un repositorio de pesos en formato ONNX bajo la librería `microduck`, con pipeline declarado `robotics`. El modelo no es un modelo de lenguaje: es una red neuronal de política que produce acciones de control para un robot simulado en una tarea de arrastre.

Su relevancia es acotada pero concreta: es la iteración 137 de una cadena de búsqueda y ajuste por refuerzo (RL) que compite en las eliminatorias diarias del arena. La model card indica que la red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v136`, y que la única diferencia es el punto de partida de los combates de rating (semilla 4), que ahora parte del "search remix" `jrubiosainz/microduck-tug-r882`. La puntuación de rating declarada es 169,639266 cm, frente a 169,639117 cm de la versión 136 y 169,639204 cm del líder `tug-r882` en el momento de compilarla.

El modelo está pensado exclusivamente para simulación y el autor advierte de forma explícita de que no sirve como controlador para un robot real. Su linaje proviene de un merge de más de cien repositorios base (principalmente de `jrubiosainz`, `DenRakEiw` y `rumezhak`), lo que conviene tener en cuenta a la hora de evaluar su procedencia y reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico simulado (detalle de capas no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara arquitectura MoE) |
| Longitud de contexto | no disponible (no es un modelo de secuencia de tokens) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de control, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Pipeline | robotics |
| Libreria | microduck |
| Tamano del repo | 0.0 GB |
| Relacion con modelos base | merge (mas de 100 entradas `base_model`) |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-28T11:00:31Z |
| Ultima actualizacion | 2026-12-28T11:00:36Z |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red: no indica número de capas, dimensión de las representaciones, función de activación ni tipo de encoder de observaciones. Lo que sí detalla es el proceso de construcción y el regimen de entrenamiento. La política se obtiene por ajuste con aprendizaje por refuerzo contra el conjunto de oponentes de la categoría cup del Microduck Arena, en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. El resultado es una cadena de ajustes sucesivos sobre un linaje ya de por sí derivado de un merge de más de un centenar de repositorios.

La contribución declarada de esta versión 137 es un "remix" parcial: los cinco combates de rating de la semilla 4 parten ahora de los combates publicados por `jrubiosainz` para su `tug-r882 search remix`, y el autor indica que su búsqueda local añade una ganancia sobre esa base de entre 0,00000 y 0,0004 cm. La model card afirma que la red es exactamente la de `tug-rating-v136` ("answer for answer"), de modo que en un combate de copa el comportamiento es indistinguible del de la versión anterior; las diferencias son de procedencia del punto de partida y de la tabla de rating, no de pesos de la política. No se documentan datos de entrenamiento, hiperparámetros, algoritmo de RL concreto ni número de pasos.

## Capacidades

- Política de control para la tarea Tug of War del Microduck Arena, publicada como ONNX y consumible con la librería `microduck`.
- Producción de acciones de control en un entorno de simulación de robótica, sin bucle de inferencia de lenguaje.
- Competición en combates de rating (semilla 4) y en combates de copa del arena, con comportamiento idéntico al de `tug-rating-v136`.
- Puntuación de rating declarada de 169,639266 cm en la tabla del autor.
- Integración prevista con el espacio `pollen-robotics/microduck-arena` de Hugging Face Spaces.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documentan capacidades multilingües ni de conversación multi-turno.

## Casos de uso

- Participación automática en combates del Microduck Arena: el modelo se carga como política ONNX y se instancia en cada combate de copa o de rating del espacio de `pollen-robotics`, donde compite contra el resto de políticas del repositorio.
- Evaluación comparativa de políticas de RL en simulación: sirve como línea base o contendiente en experimentos offline que reproducen las condiciones de la arena, dado que la model card documenta el linaje y el punto de partida de cada combate de rating.
- Investigación sobre cadenas de ajuste por refuerzo iterativo: el linaje de más de cien merges y siete pasos de fine-tuning de RL es un objeto de estudio en sí mismo para analizar deriva de políticas, sobreajuste al campo de oponentes y diferencias marginales de rating (del orden de 0,0001 a 0,0004 cm).
- Reproducción de resultados de búsqueda local: el autor publica la tabla de fuentes por combate y la ganancia de su búsqueda, lo que permite verificar si la ganancia se sostiene al reevaluar sobre el mismo campo de oponentes.
- Banco de pruebas de pipelines de evaluación de robótica simulada: al ser pesos ONNX en un repositorio de 0,0 GB, se puede usar para validar infraestructura de carga, ejecución y registro de combates sin coste de cómputo apreciable.
- Educación y demostración sobre merge de modelos y RL en políticas pequeñas: la combinación de `base_model_relation: merge` con un linaje de cien entradas constituye un caso práctico para explicar merge de políticas y reproducibilidad en el Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica documentada es el rating del arena, que se presenta en la model card como una tabla comparativa con las siguientes cifras declaradas por el autor:

| Version | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v137` | 169,639266 |
| `alinalabaz/microduck-tug-rating-v136` | 169,639117 |
| `jrubiosainz/microduck-tug-r882` (search remix) | 169,639204 |

La diferencia entre la versión 137 y la 136 es de 0,000149 cm, y frente al `tug-r882` es de 0,000062 cm. No se documentan métricas de tarea independientes (éxito, fuerza aplicada, tasa de arrastre) ni desviación entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio declara un tamaño de 0,0 GB, lo que sugiere pesos muy pequeños en ONNX, pero la model card no publica recuento de parámetros ni huella de memoria.
- GPU recomendadas: no disponible. No se especifica hardware de referencia ni si el autor ejecuta en CPU o GPU.
- Cabe en GPU de consumo: no se puede confirmar sin datos de tamaño de parámetros, aunque el tamaño de repositorio reportado (0,0 GB) apunta a que la inferencia en CPU es viable.
- Opciones de despliegue: la librería declarada es `microduck` para la carga del ONNX; no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política de control).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relacion | Rating declarado (cm) | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v137` | Version actual | 169,639266 | ONNX | no disponible | Hub, 0 descargas |
| `alinalabaz/microduck-tug-rating-v136` | Version anterior, red identica | 169,639117 | ONNX | no disponible | Hub |
| `jrubiosainz/microduck-tug-r882` (search remix) | Lider citado como fuente de los combates | 169,639204 | no disponible | no disponible | Hub, referenciado como `base_model` |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Punto de partida de los siete ajustes de RL | no disponible | no disponible | no disponible | Hub, referenciado como `base_model` |

No se dispone de comparativas frente a políticas de control externas al Microduck Arena (por ejemplo, controladores clásicos de robótica o políticas de otros simuladores), porque la model card solo documenta el campo de oponentes del propio arena.

## Limitaciones y advertencias

- Uso restringido a simulación: el autor advierte de forma explícita de que el modelo es "simulation only" y de que no es un controlador para un robot real. Aplicarlo a hardware físico no está respaldado.
- Diferencia funcional nula frente a la versión anterior: la red es la de `tug-rating-v136` "answer for answer"; el cambio es de procedencia del punto de partida de los combates de rating y de la tabla publicada.
- Licencia no disponible: no se declara licencia, por lo que no se puede confirmar el régimen de uso comercial, redistribución ni atribución. En producción conviene tratar el uso comercial como no autorizado hasta que el autor publique términos.
- Procedencia compleja: el linaje incluye más de cien entradas `base_model` con relación `merge`, y la model card reconoce que la lista del encabezado solo conserva el linaje de la red, los repositorios nombrados en el texto y los pasos más recientes de la cadena, quedando los pasos antiguos en las cards de entradas anteriores. La trazabilidad completa exige reconstruir la cadena manualmente.
- Sobreajuste al campo de oponentes: el entrenamiento es RL contra el conjunto cup del arena, de modo que el rendimiento fuera de ese campo no está documentado y es presumible que decaiga.
- Magnitud de la ganancia marginal: las mejoras declaradas (0,00000 a 0,0004 cm, y 0,000149 cm frente a la v136) están próximas al ruido de medición; no hay análisis de varianza publicado que las respalde como significativas.
- Sesgos conocidos: no disponible; no se documenta ningún análisis de sesgo, robustez ni comportamiento fuera de distribución.
- Riesgo de alucinación: no aplica en el sentido habitual, al no ser un modelo generativo de texto; no se documenta ningún comportamiento de salida no acotado.
- Limitaciones de contexto e idioma: no aplicables; es una política de control, no un modelo de lenguaje.
- Ausencia de benchmarks independientes: no hay métricas de tarea publicadas más allá del rating del arena, calculado por el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v137
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado como punto de partida de los combates: https://huggingface.co/jrubiosainz/microduck-tug-r882
- Punto de partida de los siete ajustes de RL: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Linaje de partida de `rumezhak`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base de la familia: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17o-169007
- Repositorio de `jrubiosainz` con la cadena de iteraciones: https://huggingface.co/jrubiosainz
