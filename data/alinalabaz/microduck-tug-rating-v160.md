# alinalabaz/microduck-tug-rating-v160

## Resumen

`alinalabaz/microduck-tug-rating-v160` es una política neuronal para el juego de simulación Tug of War de la Microduck Arena, un espacio de competición alojado en Hugging Face Spaces por Pollen Robotics. El modelo lo publica el usuario `alinalabaz` y se distribuye con el library_name `microduck`, sous etiquetas de política (`microduck-policy`) y robótica. No es un modelo de lenguaje: es un controlador entrenado para la simulación, y la propia model card advierte explícitamente de que no sirve como controlador para un robot real.

Técnicamente, el artefacto deriva de una técnica de *remix* sobre una cadena muy larga de modelos base: combina una red base (`tug-rating-v159`, sin cambios en sus créditos de red) con un ajuste de las cinco "rating bouts" obtenido mediante búsqueda local, tomando como semilla de partida los modelos publicados por `jrubiosainz` y `DenRakEiw`. El resultado se evalúa con la métrica del torneo, una calificación expresada en centímetros, y alcanza 169,721497 cm, una mejora marginal (del orden de 0,00001–0,0004 cm) respecto a la puntuación previa `tug-rating-v159` (169,721385 cm) y ligeramente por encima del líder de búsqueda de `jrubiosainz` (169,721494 cm).

Su relevancia es práctica dentro de la competición: es un enchufable (drop-in) para la Microduck Arena, con pesos en formato ONNX y un tamaño de repositorio de 0,0 GB, lo que lo hace trivial de descargar y ejecutar en un entorno de simulación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para simulación) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponibles (no es un modelo lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal subyacente (capas, número de parámetros o función de observación). Lo que sí documenta es el proceso de entrenamiento: el modelo es un *remix* de una cadena de políticas publicadas por `alinalabaz`, `jrubiosainz`, `DenRakEiw` y `rumezhak`. Las cinco rating bouts de este repositorio parten de las bouts publicadas por `jrubiosainz` y han sido refinadas alternativamente mediante búsqueda local (*local search*) del propio autor y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro.

La red de fondo es idéntica, "respuesta por respuesta", a la de `tug-rating-v159`; el aporte nuevo es el ajuste de las bouts de rating. Paralelamente, la model card menciona que la parte correspondiente a la "cup" proviene de un ajuste con aprendizaje por refuerzo (RL) de siete ejecuciones secuenciales sobre el campo de la copa, partiendo del modelo `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa re-ajustada). La ganancia de la búsqueda local se cifra en un rango de 0,00000 a 0,0004 cm. No se indican datos sobre tokens, composición de datasets ni técnicas de alineación (RLHF, DPO), que no aplican a esta categoría de modelo.

## Capacidades

- Ejecución de la tarea de Tug of War dentro de la Microduck Arena (simulación).
- Calificación de rating en centímetros (expresada por el autor: 169,721497 cm).
- Comportamiento intercambiable con `tug-rating-v159` en las bouts de copa (misma red base).
- Peso ligero para despliegue: artefacto ONNX de 0,0 GB de repositorio, sin dependencias de GPU.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de capacidades multilingües, tool calling, agentes, ni modos think.
- Restringido a simulación: la model card prohíbe explícitamente su uso como controlador de un robot real.
- Documentación de linaje: el header de la especificación incluye hasta 100 entradas de `base_model` que trazan los pasos recientes de la cadena de bouts; los pasos más antiguos quedan en las cards de las entradas previas del autor.

## Casos de uso

- Competición en la Microduck Arena: el modelo está pensado para inscribirse como entry en el Tug of War del espacio de Pollen Robotics, donde se mide su rating en cm contra los rivales de la arena.
- Investigación sobre búsqueda local en políticas ligeras: la publicación expone cadenas de bouts con ganancias cuantificadas (0,00000–0,0004 cm), útil para estudiar cuánto mejora la búsqueda local cuando se parte de las cintas publicadas por otros autores.
- Reproducibilidad y linaje de modelos: el repositorio traza 100 entradas de `base_model` con `merge` como relación, lo que puede utilizarse como caso de estudio de trazabilidad en Hugging Face Hub.
- Remezcla de políticas: el enfoque de "remix" (red compartida + bouts re-ajustadas) sirve como plantilla metodológica para combinar los mejores artefactos de varios participantes sin reentrenar desde cero.
- Iteración rápida en entornos de simulación con ONNX: al caber en un repositorio vacío (0,0 GB) y no requerir cuantización, permite ciclos de prueba y despliegue en entornos sin GPU.
- Benchmarking cualitativo de la cadena de modelos `microduck-tug-*`: la tabla de la model card asocia cada bout con su fuente y su ganancia, lo que facilita comparar la progresión del ranking (r187 … r1044) frente a `tug-rating-v159` y `tug-r1044 search remix`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

| Métrica | Valor |
|---|---|
| Rating (cm) | 169,721497 |
| Rating de `tug-rating-v159` | 169,721385 |
| Rating del líder `jrubiosainz/tug-r1044 search remix` | 169,721494 |
| Ganancia de búsqueda declarada | 0,00000–0,0004 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un modelo ONNX de 0,0 GB de repositorio y no hay parámetros declarados.
- GPU recomendadas: no disponible; al no haber parámetros ni VRAM documentados no puede recomendarse hardware.
- Compatibilidad con GPU de consumo: no disponible (no se especifica).
- Opciones de despliegue: no se indican en la información disponible; el modelo se distribuye vía el library_name `microduck`, asociado al ecosistema de la Microduck Arena.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Rating (cm) | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v160` | 169,721497 | no disponible | no disponible | ONNX | Remix con búsqueda local; red base igual a v159 |
| `alinalabaz/microduck-tug-rating-v159` | 169,721385 | no disponible | no disponible | no disponible | Red base compartida con v160 |
| `jrubiosainz/microduck-tug-r1044 search remix` | 169,721494 | no disponible | no disponible | no disponible | Líder de búsqueda en el momento de la construcción |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no disponible | no disponible | no disponible | Base del ajuste RL en copa |

Los modelos comparables son las distintas iteraciones de la cadena `microduck-tug-*` (r187 a r1044, más cup7 y search-own) que aparecen listadas en los `base_model`; no se dispone de sus fichas, licencias, tamaños ni contextos.

## Limitaciones y advertencias

- Uso limitado a simulación: la card lo declara "Simulation only" y "Not a controller for a real robot".
- Licencia no disponible: no consta permiso para uso comercial ni para redistribución; conviene contactar con el autor antes de integrarlo en producción.
- Idiomas no disponibles: no es un modelo de lenguaje y no tiene capacidades lingüísticas.
- Sesgos: no disponibles; no se documentan ni la distribución de entrenamiento ni los datos de simulación.
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de sobreajuste al entorno de simulación de la Microduck Arena.
- Variabilidad del rating: la medida depende de la arena y del campo de rivales; las diferencias publicadas (del orden de 10⁻⁵ a 10⁻⁴ cm) son muy pequeñas y pueden no ser estadísticamente significativas, aunque la card no lo aclara.
- Trazabilidad: la lista de `base_model` se trunca a 100 entradas por límite del Hub; los pasos más antiguos deben consultarse en las cards de entradas previas del autor.
- Fecha de actualización: 2026-12-28; sin versionado semántico explícito de cambios más allá de los sufijos del nombre del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v160
- Espacio Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base leader: https://huggingface.co/jrubiosainz/microduck-tug-r1044-884c65c2
- Modelo base cup7 (rumezhak): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base songkran (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base git pull force (DenRakEiw): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Modelo base cup7 ROCm: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2 y https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base r1003: https://huggingface.co/jrubiosainz/microduck-tug-r1003-22555fca
- Modelo base r1020: https://huggingface.co/jrubiosainz/microduck-tug-r1020-edaf9eaf
- Modelo base r1031: https://huggingface.co/jrubiosainz/microduck-tug-r1031-8e95a0f4
- Modelo base r1044: https://huggingface.co/jrubiosainz/microduck-tug-r1044-884c65c2
