# alinalabaz/microduck-tug-rating-v213

## Resumen
`alinalabaz/microduck-tug-rating-v213` es una política neuronal para la competición Tug of War del simulador Microduck Arena, desarrollada por el usuario alinalabaz y publicada en Hugging Face dentro de la librería `microduck` con pipeline `robotics`. No es un modelo de lenguaje: es una red de control entrenada por refuerzo que convierte observaciones del entorno simulado en acciones, orientada a jugar el duelo de fuerza entre dos microduck simulados. El modelo se declara explícitamente como "simulation only" y el autor advierte de que no es un controlador válido para un robot físico.

La versión v213 es un "remix" publicado el 29 de diciembre de 2026. Sus cinco bouts de rating parten de bouts publicados por jrubiosainz y han sido refinados mediante búsqueda local del propio autor y de DenRakEiw, encadenando las cintas publicadas de uno y otro. La red subyacente es idéntica a la de `tug-rating-v212` (mismo comportamiento en un bout de copa), pero la puntuación de rating mejora hasta 169.841285 cm, frente a los 169.841280 cm de v212 y los 169.841282 cm del líder previo, `tug-r1516 search remix` de jrubiosainz.

Su relevancia está en el ámbito concreto de la evaluación y el benchmarking de políticas ligeras con ONNX en entornos de robótica simulada: sirve como referencia reproducible en el leaderboard de Microduck Arena y como caso de estudio de coalescencia de linajes de checkpoints mediante merges masivos, dado que la ficha declara más de 100 modelos base con relación `merge`.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control en robótica simulada (no disponible el detalle de capas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX (tag `onnx` en la model card) |

## Arquitectura y entrenamiento
La model card no describe la topología interna de la red (número de capas, dimensiones, tipo de activación ni esquema de observación/acción). Sí documenta el proceso: la política subyacente se ajustó por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa re-entrenada por rumezhak.

Sobre ese linaje, v213 aplica una búsqueda local sobre cinco bouts de rating, cada uno iniciado desde un bout publicado por jrubiosainz y mejorado alternativamente por los buscadores de alinalabaz y DenRakEiw. Las ganancias declaradas por esa búsqueda están en el rango de 0.00000 a 0.0001 cm, es decir, diferencias de milésimas de centímetro sobre el rating. No se especifican el número de tokens, la composición del dataset ni técnicas de alineación como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades
- Política de control para el entorno Microduck Arena (tag `microduck-policy`).
- Participación en bouts de rating y de copa del simulador Tug of War.
- Inferencia en formato ONNX, consumible desde la librería `microduck`.
- Empaquetado como entrada del leaderboard de Microduck Arena.
- Reemplazo directo de `tug-rating-v212` en bouts de copa: la red es idéntica, solo cambia el punto de partida de los bouts de rating.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades multilingües ni modo de pensamiento, al no ser un modelo de lenguaje.

## Casos de uso
- Benchmark reproducible en Microduck Arena: la política puede inscribirse en el leaderboard como entrada de rating y compararse con las demás con una métrica fija (cm), lo que permite seguir la evolución de las políticas de la comunidad con precisión de micrómetros.
- Validación de pipelines ONNX para robótica simulada: el archivo sirve para probar cargadores, runners y controladores de bucle cerrado en un entorno de simulación sin necesidad de hardware.
- Estudio de merges de checkpoints: al declarar más de 100 modelos base con relación `merge`, es un caso práctico para analizar trazabilidad de linajes, resolución de merges múltiples y comportamiento de la unión de pesos.
- Evaluación de estrategias de búsqueda local: los autores documentan ganancias de entre 0.00000 y 0.0001 cm por bout, lo que permite estudiar el coste/beneficio de la búsqueda aleatoria fina frente a mejoras de entrenamiento.
- Referencia de línea base en competiciones sintéticas: cualquier participante puede medir si su política supera o iguala el rating de 169.841285 cm de v213.
- Reproducción de experimentos de RL: al partir de `tug-cup7-tug14-search-own` y especificar el número de ejecuciones (siete), se puede documentar un protocolo de entrenamiento con RL para políticas de control de baja dimensión.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica documentada es el rating de la competición Tug of War, expresado en centímetros:

| Modelo | Rating (cm) |
|---|---|
| microduck-tug-rating-v213 | 169.841285 |
| microduck-tug-rating-v212 | 169.841280 |
| jrubiosainz/microduck-tug-r1516 search remix | 169.841282 |

## Requisitos de hardware
- VRAM estimada: no disponible; el repo reporta tamaño 0.0 GB, coherente con un archivo ONNX pequeño, pero la ficha no publica el número de parámetros ni el peso en disco.
- GPU recomendadas: no disponible; por el formato ONNX y el pipeline de simulación, puede ejecutarse en CPU o en GPU de consumo, aunque no hay cifras oficiales.
- Cabe en GPU de consumo: no se especifica; el tamaño del repo (0.0 GB) sugiere que sí, pero no se puede afirmar de forma cuantificada.
- Opciones de despliegue: librería `microduck` (declarada en la model card) y runtime ONNX; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no se aplican a este tipo de política.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Tipo | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v213 | Política RL para Tug of War | 169.841285 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r1516 search remix | Política RL para Tug of War | 169.841282 | no disponible | Hugging Face |
| alinalabaz/microduck-tug-rating-v212 | Política RL para Tug of War | 169.841280 | no disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Política base de la que parte v213 | no disponible | no disponible | Hugging Face |

Las diferencias entre los tres primeros son de milésimas de centímetro, por debajo de la resolución práctica de la mayoría de evaluaciones. El valor diferencial de v213 no es solo el rating, sino el punto de partida de sus bouts de rating (el remix de jrubiosainz) frente a los de v212.

## Limitaciones y advertencias
- Solo simulación: la model card indica explícitamente que es "simulation only" y que no es un controlador para un robot real. Usarla en hardware puede provocar daños.
- Licencia no disponible: no se indica licencia en la ficha, por lo que el uso comercial y la redistribución no están claramente autorizados.
- Idiomas no disponibles: no aplica, al no ser un modelo de texto.
- Ganancia marginal: las mejoras documentadas oscilan entre 0.00000 y 0.0001 cm, dentro del rango de ruido; el ranking entre prácticas puede cambiar con el protocolo de evaluación.
- Comportamiento idéntico a v212 en bouts de copa: la red subyacente es la misma, así que no debe esperarse mejora de rendimiento en ese modo de juego.
- Linaje de más de 100 modelos base con relación `merge`: facilita la trazabilidad pero complica la reproducibilidad exacta de los pesos resultantes y la atribución.
- Sin benchmarks generales: no hay MMLU, HumanEval ni GSM8K, ni tienen sentido para esta política; cualquier comparación debe realizarse exclusivamente sobre el rating de Tug of War.
- Descargas y "likes" a cero en el momento de la ficha: la validación por terceros es inexistente hasta la fecha.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v213
- Space de Microduck Arena (Tug of War): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado en el texto: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo de rating previo del autor: https://huggingface.co/alinalabaz/microduck-tug-rating-v212
- Modelo base `DenRakEiw/microduck-songkran-duck-tug14` (referenciado en el texto): https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelos base de jrubiosainz (lista completa en la ficha): https://huggingface.co/jrubiosainz/microduck-tug-r1516-800729d1
