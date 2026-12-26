# alinalabaz/microduck-tug-rating-v34

## Resumen

`alinalabaz/microduck-tug-rating-v34` es una política de control para robótica simulada publicada el 26 de diciembre de 2026 en el ecosistema Microduck, orientado a la competición Tug of War de la Microduck Arena. El modelo se distribuye como un único fichero ONNX que recibe 61 observaciones y emite 14 acciones, y combina dos comportamiento distintos según el tipo de combate: cintas de acción en bucle abierto para los cinco combates de clasificación (rating) y una red neuronal afinada para cualquier otro combate, incluidos los de copa.

La relevancia del modelo es acotada pero concreta: es un remix que incorpora su propia búsqueda local sobre cintas de rating procedentes de entradas de DenRakEiw y de jrubiosainz, y que reutiliza la red de `rumezhak/microduck-tug-cup7-tug14-search-own` como punto de partida para siete rondas de ajuste por refuerzo. Con una puntuación de rating de 169,006932 cm, se sitúa ligeramente por encima de su versión anterior (`tug-rating-v33`, 169,006906 cm) y de la entrada líder en el momento de su construcción (`jrubiosainz` `tug-r38 search remix`, 169,006909 cm). No es un controlador para un robot real: es exclusivamente una entrada de simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas exportada a ONNX (sin arquitectura declarada explícitamente en la model card; librería `microduck`, pipeline `robotics`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (política de control: 61 observaciones de entrada, 14 acciones de salida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Dimension del fichero | no disponible; el repositorio ocupa 0.0 GB |

## Arquitectura y entrenamiento

La política se compone de dos mecanismos. Para los cinco combates de rating, el modelo reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en bucle abierto, indexada por la acción emitida en el paso anterior. Para cualquier otro combate (incluidos todos los de copa), actúa la red neuronal desde el primer paso, con la forma de su punto de partida `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`. Como los combates de copa arrancan de una semilla aleatoria secreta, ninguna cinta llega a activarse en ellos.

El entrenamiento de la red consistió en siete rondas consecutivas de ajuste por refuerzo frente al campo de la copa, partiendo de `tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con su última capa y la media del normalizador reajustadas por rumezhak. Las siete ejecuciones movieron las cuatro capas ligeramente (cambio máximo en cualquier peso: 0,088; cambio típico: 0,01) y dejaron intacto el normalizador de observaciones. Las cintas de rating se grabaron a partir de ficheros publicados de DenRakEiw y jrubiosainz y después se mejoraron con búsqueda local propia, con ganancias entre 0,00000 y 0,00118 cm por combate.

## Capacidades

- Control robótico en simulación para la tarea Tug of War de la Microduck Arena: mapea 61 observaciones a 14 acciones continuas.
- Reproducción de cintas de acción en bucle abierto en los cinco combates de rating, con detección de inicio por ángulos articulares.
- Control reactivo desde el primer paso en cualquier combate no clasificado, incluidos los de copa.
- Política genérica de tiro/pull en un entorno simulado concreto; no es un modelo de lenguaje, ni de visión, ni de razonamiento.
- Sin soporte de tool calling, function calling, agentes ni capacidades multilingües: no aplica a su naturaleza.
- Sin modo de razonamiento ni etiquetas think.

## Casos de uso

- Evaluación comparativa en la Microduck Arena (combates de copa): enfrenta la política contra el campo de la copa en simulaciones con semilla aleatoria, donde la red afinada actúa desde el primer paso y permite comparar estrategias de tiro.
- Optimización de cintas de rating en búsqueda local: el modelo sirve como punto de partida para que otros participantes graben sus combates y apliquen mejoras incrementales del orden de milésimas de centímetro, replicando el método de búsqueda local descrito en la model card.
- Reproducción exacta de combates de rating: en los cinco combates clasificados el modelo reproduce cintas deterministas, lo que permite verificar resultados de puntuación sin variabilidad estocástica.
- Referencia de remix y linaje de modelos: útil para equipos que documentan procedencia de pesos y cintas en competencias colaborativas, dado que la model card detalla fuente por fuente cada combate y cada componente de la red.
- Bastidor de pruebas para algoritmos de búsqueda: con su estructura fija de cuatro capas y normalizador congelado, permite aislar el efecto de perturbaciones de pesos (máximo 0,088) sobre el rendimiento medido en centímetros.
- Integración como entrada de simulación en pipelines de evaluación de la librería `microduck`: al ser un único ONNX de 61 entradas y 14 salidas, se carga y ejecuta con poca sobrecarga en el harness de la arena.

## Benchmarks y rendimiento

La model card no publica cifras de MMLU, HumanEval, GSM8K ni equivalentes. Los únicos datos de rendimiento disponibles son las puntuaciones de los combates de rating, expresadas en centímetros de posición del marcador:

| Combate | Semilla | Fuente de la cinta | Puntuacion informada | Ganancia de busqueda local |
|---|---|---|---|---|
| Rating seed 1 | 1 | `DenRakEiw/microduck-git-pull-force-v17g-169006@f40493f7` | 169,05813 cm | +0,00118 cm |
| Rating seed 2 | 2 | `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` | 169,12675 cm | +0,00000 cm |
| Rating seed 3 | 3 | `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` | 168,82380 cm | +0,00000 cm |
| Rating seed 4 | 4 | `jrubiosainz/microduck-tug-r36-3bc3b22a@ebc3a288` | 169,46824 cm | +0,00000 cm |
| Rating seed 5 | 5 | `DenRakEiw/microduck-git-pull-force-v17f-169006@27a21a7f` | 168,55773 cm | +0,00006 cm |

Rating agregado: 169,006932 cm, frente a 169,006906 cm de `tug-rating-v33` y 169,006909 cm del líder en construcción (`jrubiosainz` `tug-r38 search remix`). No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y las entradas/salidas son 61/14, pero el número de parámetros no se indica.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecución de un único fichero ONNX mediante la librería `microduck`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Sensorial/entrada | Rating o rol | Origen | Licencia |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v34` (este) | 61 obs / 14 acciones (ONNX) | Rating 169,006932 cm; 5 cintas propias + red afinada | Remix de `tug-cup7-tug14-search-own` y cintas de DenRakEiw/jrubiosainz | no disponible |
| `alinalabaz/microduck-tug-r33` | misma red que v34 | Rating 169,006906 cm | Versión anterior del autor | no disponible |
| `jrubiosainz/microduck-tug-r38 search remix` | política ONNX | 169,006909 cm (líder al construirse) | `jrubiosainz` | no disponible |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | política ONNX | Punto de partida del ajuste | `rumezhak` | no disponible |
| GinDuck "Tug Norris" (2026-12-13) | cintas de rating equivalentes a `rocm-2c9884b2` | Coincide a 5 decimales con `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` | GinDuck | no disponible |

No hay comparación disponible con modelos externos a la Microduck Arena.

## Limitaciones y advertencias

- Solo simulación: la model card declara explícitamente que no es un controlador para un robot real.
- Sin licencia declarada: no se especifican condiciones para uso comercial ni redistribución.
- Desempeño dominado por cintas: en los combates de rating, el resultado depende casi por completo de cintas heredadas de terceros; las mejoras propias de búsqueda local son de hasta 0,00118 cm.
- No hay datos de arquitectura más allá de "cuatro capas" y normalizador congelado; los parámetros totales, cuantizaciones y latencias no están disponibles.
- El estado de la red en la copa coincide "respuesta por respuesta" con `tug-rating-v33`, por lo que no aporta mejora alguna en combates de copa respecto a esa versión.
- Ambigüedad de procedencia: la model card señala que no sabe si GinDuck "Tug Norris" o `jrubiosainz/rocm-2c9884b2` grabó primero las cintas; la atribución puede ser discutible.
- Riesgo de sobreajuste al campo de la copa concreto frente al que se afinó; no hay evaluación en escenarios fuera de la Microduck Arena.
- Sin información sobre idiomas, sesgos o riesgos de alucinación: no aplican en sentido literal, pero tampoco se documentan sesgos de política en el simulador.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v34
- Espacio de la Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal (red de copa): https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Repositorio base de DenRakEiw (cintas): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17g-169006, https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17f-169006
- Repositorios base de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d, https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
- Modelos base adicionales listados: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2, https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd, https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
