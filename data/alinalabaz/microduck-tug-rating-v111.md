# alinalabaz/microduck-tug-rating-v111

## Resumen

`alinalabaz/microduck-tug-rating-v111` es una política de control para el escenario Tug of War de la Microduck Arena, un entorno de simulación de robótica publicado por Pollen Robotics. Lo desarrolla el usuario alinalabaz y se distribuye en formato ONNX con la librería `microduck`, etiquetado con el pipeline `robotics`. Su propósito es exclusivamente de simulación: la propia model card advierte de que no es un controlador para un robot real.

El modelo es un remix de fusión (relación `merge`) construido a partir de más de 100 modelos base de los usuarios jrubiosainz, DenRakEiw, rumezhak y el propio alinalabaz, encadenando búsquedas locales sucesivas sobre versiones publicadas por otros participantes. La refresh de rating del 28 de diciembre de 2026 obtiene 169,190369 cm, frente a los 169,188155 cm de `tug-rating-v110` y los 169,190136 cm del `tug-r662 search remix` de jrubiosainz, que lideraba la tabla en el momento de la construcción.

La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v110`, por lo que en un enfrentamiento de copa este archivo se comporta exactamente igual que aquel. El interés técnico está en el método: mejora iterativa de una política mediante RL y búsqueda local sobre un campo de oponentes, con ganancias marginales del orden de 0,00000 a 0,0012 cm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red de política para robótica; la model card menciona cuatro capas y un normalizador de observaciones) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en ONNX |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura completa de la red, pero sí indica que dispone de cuatro capas y un normalizador de observaciones que permanece intacto tras el ajuste. El entrenamiento se describe como un afinado por refuerzo (RL) en siete ejecuciones sucesivas contra el campo de oponentes de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada.

El ajuste movió las cuatro capas de forma moderada: ningún peso varió en más de 0,09. A esto se suma una fase de búsqueda local sobre los bouts de rating publicados por otros autores, con ganancias documentadas entre 0,00000 y 0,0012 cm por bout. No se especifican el número de tokens, el dataset ni el uso de RLHF o DPO, porque el dominio es de control robótico simulado y no de generación de texto.

## Capacidades

- Control de política para el escenario Tug of War de la Microduck Arena en simulación.
- Participación en bouts de copa contra el campo de oponentes de la arena.
- Participación en bouts de rating frente a políticas de referencia.
- Mejora iterativa mediante búsqueda local sobre trays publicados por otros participantes.
- Comportamiento idéntico a `tug-rating-v110` en enfrentamientos de copa, al compartir la misma red subyacente.
- No soporta generación de texto, visión, audio, código, matemáticas ni tool calling: el pipeline es exclusivamente `robotics`.
- No dispone de modo de razonamiento ni de capacidades multilingües.

## Casos de uso

- Evaluación de políticas en la Microduck Arena: el archivo se puede cargar como participante en el space de la arena para comparar su rendimiento frente a otras políticas del tablero de rating.
- Investigación sobre métodos de búsqueda local en RL: sirve como caso de estudio de cómo encadenar búsquedas sobre bouts ya publicados para ganar décimas de milímetro.
- Estudio de remixes y fusiones de modelos: ilustra el patrón de merge con relación `merge` sobre más de cien modelos base de varios autores.
- Reproducción de resultados de rating: la model card documenta la fuente de cada bout y la ganancia de la búsqueda local, lo que permite replicar la evaluación.
- Benchmarking interno de políticas de arrastre: puede usarse como referencia de 169,190369 cm para medir nuevas políticas.
- Docencia sobre técnicas de RL aplicado a robótica simulada: el linaje completo desde `songkran-duck-tug14` hasta esta versión ofrece un recorrido didáctico de refinamiento iterativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo reporta el resultado específico del rating de la arena:

| Metrica | Valor | Referencia |
|---|---|---|
| Rating (cm) | 169,190369 | `tug-rating-v110`: 169,188155 cm |
| Rating (cm) | 169,190369 | `jrubiosainz/tug-r662 search remix`: 169,190136 cm |
| Ganancia de búsqueda local por bout (cm) | 0,00000 a 0,0012 | No disponible |
| Variación máxima de pesos tras RL | 0,09 | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB en la interfaz de Hugging Face, lo que sugiere un archivo ONNX muy pequeño, pero no se publica el tamaño exacto.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable dado el tamaño reducido del repositorio, pero no está confirmado en la información disponible.
- Opciones de despliegue: carga mediante la librería `microduck` y ejecución en ONNX; el despliegue en la Microduck Arena se realiza vía el space de Hugging Face de Pollen Robotics.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Rating (cm) | Relación con este modelo | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v111` | Política ONNX, remix | 169,190369 | Este modelo | No disponible |
| `alinalabaz/microduck-tug-rating-v110` | Política ONNX | 169,188155 | Red subyacente idéntica | No disponible |
| `jrubiosainz/tug-r662 search remix` | Política ONNX, remix | 169,190136 | Modelo base del remix | No disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX | No disponible | Punto de partida del RL | No disponible |

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo es solo para simulación y no es un controlador para un robot real.
- La ganancia frente a `tug-rating-v110` es de 0,002214 cm y frente a `tug-r662 search remix` de 0,000233 cm, es decir, del orden de micrómetros; cualquier variación del entorno de simulación puede anular estas diferencias.
- La red subyacente es idéntica a la de `tug-rating-v110`, por lo que su comportamiento en copa no aporta novedad frente a ese archivo.
- No se publica licencia, lo que impide determinar las condiciones de uso comercial o de redistribución.
- No se dispone de información sobre sesgos, alucinación o limitaciones de contexto porque el modelo no es de lenguaje.
- La evaluación se limita al escenario Tug of War de Microduck Arena; no hay evidencia de generalización a otros entornos o tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v111
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
