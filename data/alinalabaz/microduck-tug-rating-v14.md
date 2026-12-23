# alinalabaz/microduck-tug-rating-v14

## Resumen

`microduck-tug-rating-v14` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, diseñada específicamente como entrada para la competición Microduck Arena de Pollen Robotics, en la modalidad Tug of War. No es un modelo de lenguaje ni un controlador para un robot real: es un fichero ONNX que mapea 61 observaciones a 14 acciones de control conjunto, pensado para ejecutarse dentro del simulador de la arena.

El modelo combina dos componentes: cinco "tapes" de acción en lazo abierto para los cinco combates de rating (cada uno reconocido por la pose inicial de articulaciones) y una red neuronal afinada mediante aprendizaje por refuerzo (PPO) que actúa en el resto de combates, incluidos los de tipo copa. La red subyacente es la de `rumezhak/microduck-tug-cup7-tug14-search-own`, a su vez derivada de `DenRakEiw/microduck-songkran-duck-tug14`, y fue reentrenada por alinalabaz contra un conjunto de entradas publicadas de la competición.

Su relevancia es acotada pero concreta: documenta de forma muy transparente la trazabilidad de cada componente (qué tape proviene de qué modelo base, qué pesos se modificaron y cuánto), y muestra una mejora medible en combates de copa frente a su punto de partida. La versión v14 es una actualización menor de rating respecto a v13 (169.001843 cm frente a 169.001839 cm), con la red sin cambios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña de 4 capas (perceptrón multicapa) exportada a ONNX; política de control robótico |
| Parametros totales | No disponible (red de 4 capas; el autor indica que ningún peso cambió más de 0.015 durante el fine-tuning) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de 61 observaciones, salida de 14 acciones |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repo | 0.0 GB (según metadatos de Hugging Face) |
| Modelos base | `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`, `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd`, `rumezhak/microduck-tug-cup7-tug14-search-own`, `DenRakEiw/microduck-songkran-duck-tug14` |
| Relacion con modelos base | merge |

## Arquitectura y entrenamiento

La política es una red de cuatro capas con 61 entradas (observaciones del estado del robot y del entorno) y 14 salidas (acciones de control). El autor indica que la red es idéntica, respuesta por respuesta, a la de sus entradas anteriores `tug-rating-v7` y `tug-rating-v8`, y que procede de `rumezhak/microduck-tug-cup7-tug14-search-own` (revisión `916771bd`), el cual a su vez parte de `DenRakEiw/microduck-songkran-duck-tug14` (revisión `b4d99d68`) con la última capa y la media del normalizador reajustadas por rumezhak. El fine-tuning de alinalabaz modificó las cuatro capas ligeramente (ningún peso cambió más de 0.015) y dejó intacto el normalizador de observaciones.

El entrenamiento se realizó con PPO en el entorno `microduck_challenges.tug_of_war` de los organizadores, con una modificación: en lugar de combatir contra el pato de referencia, cada uno de los 4096 combates simulados en paralelo se enfrentaba a una entrada de copa publicada y congelada, redibujada en cada reinicio. La mezcla de oponentes incluía pesos 3 para `rumezhak/tug-cup7-tug14-search-own`, `jrubiosainz/tug-c7-lastre008-14745683` y `DenRakEiw/songkran-duck-tug14`; peso 1 para otras siete entradas (incluida "Tug Norris" de GinDuck); y peso 0.5 para `greecree/tug-of-war-tug-super-v11` y el pato de referencia. El aprendiz partió de la red de rumezhak y durante las primeras 40 iteraciones solo aprendió el crítico. La recompensa se basó principalmente en ganar o perder el combate, con los términos de estilo del entorno al 0.3 de su peso, sin penalización por caída y sin aleatorización del robot. El fichero corresponde a la iteración 575 (56 millones de pasos de control, 26 minutos en una GPU), seleccionada entre 25 checkpoints evaluados en combates reales de la arena.

Los cinco tapes de rating se obtuvieron a partir de grabaciones de `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2@214749ed` y `jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd@a3b5dcff`, mejorados con una búsqueda local estocástica que modifica unas pocas acciones cerca del final del combate y conserva los cambios que puntúan más alto en el evaluador de la arena. Las mejoras por seed oscilan entre 0.00004 cm y 0.00549 cm.

## Capacidades

- Control robótico simulado en la modalidad Tug of War de Microduck Arena: tira de un marcador contra un pato oponente en un entorno físico simulado.
- Ejecución de cinco tapes de acción en lazo abierto para los combates de rating, identificados por la pose inicial de articulaciones y reproducidos en función de la acción del paso anterior.
- Política reactiva en lazo cerrado (red de 4 capas) para el resto de combates, incluidos los de copa con semilla aleatoria secreta.
- Entrada de 61 observaciones y salida de 14 acciones de control.
- Exportación en ONNX para integración en el simulador de la arena.
- No dispone de capacidades de lenguaje, visión, audio ni razonamiento simbólico.

## Casos de uso

- Competición en Microduck Arena (modalidad Tug of War): el modelo se sube como entrada a la arena de Pollen Robotics y compite en combates de rating y de copa contra otras entradas publicadas, aprovechando los tapes optimizados para rating y la red afinada para copa.
- Evaluación comparativa de políticas de control: sirve como referencia reproducible para medir el efecto del fine-tuning con PPO contra un campo de oponentes congelados, ya que el autor documenta el punto de partida y las diferencias de pesos.
- Investigación en aprendizaje por refuerzo multiagente: el método de entrenamiento (4096 combates paralelos contra oponentes publicados con pesos ponderados) es un caso práctico de entrenamiento competitivo con currículo de oponentes.
- Estudio de búsqueda local sobre políticas en lazo abierto: los tapes de rating ilustran cómo una búsqueda estocástica sobre unas pocas acciones finales mejora una puntuación continua con precisión de 0.000006 cm.
- Banco de pruebas para el simulador `microduck_challenges.tug_of_war`: el modelo y su historial de versiones permiten validar cambios en el evaluador de la arena comparando puntuaciones de rating entre versiones.
- Análisis de trazabilidad de modelos derivados: la tabla de autoría del model card documenta qué proviene de cada modelo base, útil para estudiar cadenas de merges y fine-tunings en un ecosistema de modelos pequeños.

## Benchmarks y rendimiento

El autor publica resultados de combates de copa medidos con `arena.tug.run_bout`, con semillas aleatorias nuevas no usadas en entrenamiento ni en la selección de checkpoint, 40 combates por emparejamiento con lados intercambiados (victorias-derrotas; el resto terminó en reinicio del solver y no cuenta para ninguno):

| Oponente | Pato de copa de esta entrada | Punto de partida (rumezhak) |
|---|---|---|
| `rumezhak/tug-cup7-tug14-search-own` | 22-8 | no disponible |
| `jrubiosainz/tug-c7-lastre008` | 32-4 | 19-12 |
| `DenRakEiw/songkran-duck-tug14` | 31-4 | 14-12 |
| Nueve entradas de copa juntas (360 combates) | 318-12 | 301-26 |

Puntuaciones de rating por seed (en cm): seed 1 = 169.04801, seed 2 = 169.12532, seed 3 = 168.81890, seed 4 = 169.46285, seed 5 = 168.55413. La puntuación global de rating es 169.001843 cm (frente a 169.001839 cm en v13). El autor señala que la entrada "Tug Norris" de GinDuck (2026-12-13) puntúa igual que `rocm-2c9884b2` de jrubiosainz en los cinco combates de rating hasta cinco decimales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB según Hugging Face y la red tiene solo 4 capas, por lo que la huella de memoria es mínima (compatible con CPU).
- GPU recomendadas: no se especifican; el entrenamiento se completó en 26 minutos en una sola GPU (modelo no indicado).
- Cabe en cualquier GPU de consumo e incluso en CPU, dado el tamaño del fichero ONNX y la arquitectura de 4 capas.
- Opciones de despliegue: el modelo se ejecuta dentro del simulador Microduck Arena (`arena.tug.run_bout`) y del entorno `microduck_challenges.tug_of_war`; no se documentan otros runners.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / E-S | Rendimiento en copa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v14` | Política ONNX 4 capas | 61 obs / 14 acciones | 318-12 vs 9 entradas (360 combates) | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Política ONNX (punto de partida) | 61 obs / 14 acciones | 301-26 vs 9 entradas (360 combates) | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | Política ONNX (fuente de 4 tapes de rating) | 61 obs / 14 acciones | no disponible en la información | no disponible | Hugging Face |
| `DenRakEiw/microduck-songkran-duck-tug14` | Política ONNX (base de la red) | 61 obs / 14 acciones | 14-12 como punto de partida frente a `tug-c7-lastre008` | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: el autor advierte explícitamente de que no es un controlador para un robot real.
- La red de la política de copa es idéntica a la de `tug-rating-v7` y `tug-rating-v8`; la única diferencia de v14 respecto a v13 son los tapes de rating, con una mejora de 0.000004 cm en la puntuación global.
- Los tapes de rating solo se activan en los cinco combates de rating, reconocidos por la pose inicial; en combates de copa con semilla aleatoria nunca se ejecutan.
- El autor no sabe si los tapes grabados de jrubiosainz proceden de su entrada o de "Tug Norris" de GinDuck, ya que ambas puntúan igual en los cinco combates de rating hasta cinco decimales.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- El rendimiento se ha medido únicamente en el simulador de la arena; no hay datos de generalización a otras configuraciones físicas ni a oponentes no incluidos en el campo de entrenamiento.
- La selección de checkpoint (25 candidatos) y la evaluación final usan semillas distintas, pero el campo de oponentes de entrenamiento está sesgado hacia las entradas publicadas en la competición en la fecha del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v14
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Base de la red: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Fuente de los tapes de rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Fuente de los tapes de rating: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
