# jrubiosainz/microduck-tug-cup7-d53m3-65195234

## Resumen

Microduck tug cup7-d53m3-65195234 es una entrada de competición para el entorno Microduck Arena, concretamente para la modalidad Tug of War (tira y afloja) del proyecto Microduck, un banco de pruebas de robótica simulado. Lo publica el usuario jrubiosainz en Hugging Face y no es un modelo de lenguaje: es una política de control (policy) empaquetada en formato ONNX que genera acciones a partir de observaciones del entorno, pensada exclusivamente para su ejecución en simulación.

La entrada se construye sobre la ronda anterior del mismo autor (r13, `microduck-tug-cup6-d53m3-8868d2f0`) y añade una capa de búsqueda exacta por observación con 34 filas (observación, acción) extraídas de cintas de reproducción (tapes) de las rondas de rating. Cuando ninguna fila de esa capa coincide, se ejecuta el grafo de r13 sin cambios, incluidas sus tablas y su red head-to-head d53m3_k11v2. El resultado declarado es una puntuación de replay de 168,99985313415527 en el evaluador oficial, con cinco `pit_won`.

El interés de esta ficha es limitado para quien busque un modelo generativo: se trata de un artefacto de competición de robótica con un SHA-256 de política concreto (`65195234...5d90`, 1.852.297 bytes), sin licencia declarada y sin datos de benchmarks convencionales. Su relevancia radica en documentar el estado del arte interno de la Arena Microduck y las prácticas de reutilización con crédito de cintas ajenas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control para robótica simulada; grafo ONNX heredado de r13 más capa de lookup exacto (34 filas observación-acción) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible (el autor declara explícitamente que no se afirma ninguna licencia global) |
| Formato de pesos | ONNX (política empaquetada; tamaño de política 1.852.297 bytes) |
| Pipeline | robotics |
| Libreria | microduck |
| SHA-256 de la política | 65195234a0a74fb9eeb89fd4b474187c0e4b11fa4dccdff37fe3b545cea75d90 |
| Modelos base (merge) | 10 modelos, entre ellos jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0, GinDuck/microduck-tug-norris-t12, alinalabaz/microduck-tug-tape-v2 |
| Region | us |

## Arquitectura y entrenamiento

La entrada no entrena una red desde cero. Su núcleo es el grafo ONNX de r13 (`jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0`), que conserva sus tablas y su red head-to-head d53m3_k11v2. Sobre ese grafo se antepone una capa de búsqueda exacta por observación con 34 filas (observación, acción) procedentes de las cintas de las rondas de rating. El comportamiento fuera de las cinco rondas de rating es idéntico al de r13, según las comprobaciones head-to-head recogidas en `x86-replay-receipt.json`.

Las cintas de replay son acciones en bucle abierto, una por semilla oficial. Las semillas 1, 3 y 5 provienen de r13 propio (run `01M9JSYN3TYXXQACAD7RW0`); la semilla 2 se grabó de `GinDuck/microduck-tug-norris-t12` y se refinó con búsqueda local estocástica sobre un réplica exacta x86-64 del bout de rating (runner versión 5), con una mejora de +0,00000596 cm y 232 valores modificados en las filas 46-69; la semilla 4 se tomó tal cual de `alinalabaz/microduck-tug-tape-v2`. No hay RLHF, DPO ni datos de texto: el "entrenamiento" es búsqueda local sobre trayectorias y reutilización de cintas públicas con crédito explícito.

## Capacidades

- Generación de acciones de control para el entorno Tug of War de Microduck Arena en simulación.
- Replay determinista: dos ejecuciones en procesos separados producen resultados idénticos bit a bit (168,99985313415527).
- Lookup exacto de observación a acción para las 34 filas de la capa añadida.
- Ejecución del grafo r13 completo cuando no hay coincidencia en la capa de lookup.
- Integración de red head-to-head d53m3_k11v2 heredada de r13.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye visión, audio ni modo thinking.

## Casos de uso

- Replay de validación en la Arena Microduck: ejecutar la política con el evaluador oficial (runner 5) para reproducir la puntuación de 168,99985313415527 y verificar el SHA-256 de la política antes de aceptar el resultado.
- Competición Tug of War: presentar la entrada a las rondas de rating oficiales sobre las cinco semillas documentadas, con la garantía de que el comportamiento fuera de ellas equivale a r13.
- Auditoría de procedencia: usar `R16-overlay-provenance.json` para rastrear cada fila de la capa añadida por semilla y verificar el crédito a GinDuck y alinalabaz.
- Estudio de reutilización con crédito: analizar cómo se combinan cintas de terceros (semilla 2 de GinDuck, semilla 4 de alinalabaz) con búsqueda local propia sin relicenciar material ajeno.
- Comparación de rondas: contrastar los resultados por semilla de esta entrada con r14 (`bd1c0e87`) y r13 (`8868d2f0`) para medir la ganancia marginal de la capa de lookup.
- Reproducibilidad en x86-64: desplegar la réplica exacta del runner 5 en x86-64 para validar que la política produce resultados idénticos bit a bit en procesos separados.

## Benchmarks y rendimiento

Los datos disponibles son resultados de replay del evaluador oficial por semilla, no benchmarks de modelos de lenguaje.

| Semilla | Esta entrada | GinDuck tug-norris-t12 | r14 (bd1c0e87) | r13 (8868d2f0) |
|---|---|---|---|---|
| 1 | 169,04528737068176 | 169,04528737068176 | 169,04528737068176 | 169,04528737068176 |
| 2 | 169,12528276443481 | 169,12527680397034 | 169,1247284412384 | 169,12463903427124 |
| 3 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 | 168,81340742111206 |
| 4 | 169,46210861206055 | 169,46210861206055 | 169,46210861206055 | 169,4619357585907 |
| 5 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 | 168,55317950248718 |

Resultado agregado declarado: 168,99985313415527 (`0x1.51ffecc000000p+7`), cinco `pit_won`, reproducible bit a bit en dos procesos separados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño de la política es de 1.852.297 bytes, por lo que la huella de memoria es mínima.
- GPU recomendadas: no disponible; el autor documenta ejecución en x86-64 (runner 5), no en GPU.
- ¿Cabe en GPU de consumo? No hay datos que lo confirmen; por el tamaño de la política es plausible, pero no está documentado.
- Opciones de despliegue: evaluador oficial de Microduck Arena (runner versión 5) sobre réplica x86-64; formato ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Puntuación agregada | Semilla 2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta entrada (65195234) | Política ONNX + lookup | 168,99985313415527 | 169,12528276443481 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87 (r14) | Política ONNX + lookup | no disponible en la información | 169,1247284412384 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0 (r13) | Política ONNX | no disponible en la información | 169,12463903427124 | no disponible | Hugging Face |
| GinDuck/microduck-tug-norris-t12 | Política de competición | no disponible en la información | 169,12527680397034 | sin licencia declarada | Hugging Face |

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only"; no está validada para uso en robots físicos.
- Sin licencia declarada: el autor no afirma ninguna licencia, ni Apache-2.0 ni otra, sobre las cintas de terceros reutilizadas (GinDuck, alinalabaz); el uso comercial queda sin marco legal claro.
- Dependencia de cintas ajenas: las semillas 2 y 4 incorporan material de otros autores sin licencia, lo que limita su redistribución.
- Comportamiento fuera de las rondas de rating: idéntico a r13; la capa de lookup solo cubre 34 filas y no generaliza.
- Riesgo de sobreajuste al evaluador: la búsqueda local se hizo sobre una réplica exacta del runner 5, por lo que la puntuación puede no transferirse a variantes del entorno.
- Sin datos de sesgo, alucinación ni idioma: no aplica al no ser un modelo de lenguaje, pero tampoco hay evaluación de robustez más allá de los replays documentados.
- Reproducibilidad ligada a la versión del runner (5) y a la arquitectura x86-64; otras plataformas no están verificadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jrubiosainz/microduck-tug-cup7-d53m3-65195234
- Modelo base r13: https://huggingface.co/jrubiosainz/microduck-tug-cup6-d53m3-8868d2f0
- Modelo base r14: https://huggingface.co/jrubiosainz/microduck-tug-cup7-d53m3-bd1c0e87
- Cinta semilla 2 (GinDuck): https://huggingface.co/GinDuck/microduck-tug-norris-t12
- Cinta semilla 4 (alinalabaz): https://huggingface.co/alinalabaz/microduck-tug-tape-v2
- Cinta origen de alinalabaz (GinDuck): https://huggingface.co/GinDuck/microduck-tug-norris-t07
- Otros modelos base citados: https://huggingface.co/suraj-phanindra/microduck-tug-hc10-aifund, https://huggingface.co/SSH111111/microduck-tug-p10, https://huggingface.co/jrubiosainz/microduck-tug-cup3-p10g-3a94031b, https://huggingface.co/jrubiosainz/microduck-tug-cup3-h9-29a9ef4a
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.
