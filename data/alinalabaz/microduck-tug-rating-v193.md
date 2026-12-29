# alinalabaz/microduck-tug-rating-v193

## Resumen

`microduck-tug-rating-v193` es una política neuronal de simulación publicada por el usuario de Hugging Face `alinalabaz` como entrada para la competición Tug of War de la Microduck Arena (un space de Pollen Robotics). No es un modelo de lenguaje ni un controlador para un robot real: el propio autor lo declara explícitamente ("Simulation only. Not a controller for a real robot."). Su pipeline declarado es `robotics` y la librería asociada es `microduck`, con artefactos en formato ONNX.

Se trata de un "rating refresh" fechado el 29 de diciembre de 2026: la política se obtiene mediante un proceso de *merging* y búsqueda local sobre un linaje muy extenso de políticas previas (decenas de repositorios `microduck-tug-r*` de `jrubiosainz`, además de `DenRakEiw/microduck-songkran-duck-tug14` y `rumezhak/microduck-tug-cup7-tug14-search-own`). El modelo reporta una puntuación de 169,727024 cm en los *bouts* de rating, ligeramente por encima de sus predecesores inmediatos (`tug-rating-v192` con 169,726923 cm y el `tug-r1265 search remix` de `jrubiosainz` con 169,726995 cm), lo que da una idea de la escala de mejora: del orden de 10⁻⁴ cm.

Es relevante ahora porque documenta un patrón de trabajo característico de la comunidad de robótica ligera y simulación: cadenas de refinamiento colaborativo con *reinforcement learning*, *merging* de políticas y búsqueda local iterativa en las que cada autor parte de los pesos publicados por otro. El tamaño del repositorio es 0,0 GB (probablemente por debajo de la resolución de redondeo del Hub) y el número de descargas registrado es 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política neuronal para simulación; el tag principal es `microduck-policy`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (según tag de la model card) |
| Librería / pipeline | `microduck` / `robotics` |
| Relación con modelos base | `merge` sobre más de 110 repositorios base |
| Puntuación de rating reportada | 169,727024 cm |
| Tamaño del repositorio | 0,0 GB |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (capas, dimensiones, tipo de observaciones de entrada ni de acciones de salida). Lo que sí se describe es el procedimiento de construcción. La política es un *remix* con una parte propia: sus cinco *rating bouts* parten de los *bouts* publicados por `jrubiosainz` y se han ido mejorando por turnos mediante búsqueda local del propio autor y de `DenRakEiw`, cada uno partiendo de las cintas publicadas por el otro. El autor cuantifica la ganancia de su búsqueda en un rango de 0,00000 a 0,0006 cm.

El componente propio del autor se entrena por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por `rumezhak`. La red subyacente es, "respuesta por respuesta", la de `tug-rating-v192`, de modo que en un *bout* de copa este fichero se comporta exactamente igual que aquel.

Un detalle técnico relevante del empaquetado: el Hub limita a 100 entradas `base_model`, por lo que la lista de la cabecera conserva el linaje de la red, los repositorios nombrados en el texto y los pasos más recientes de la cadena de *bouts*; los pasos más antiguos están en las fichas de las entradas anteriores del autor.

## Capacidades

- Generación de comandos de control en el entorno de simulación Tug of War de la Microduck Arena.
- Participación en *bouts* de rating dentro del entorno simulado, con la puntuación reportada de 169,727024 cm.
- Ejecución de *bouts* de copa (*cup bouts*) con comportamiento idéntico a `tug-rating-v192`, ya que comparte su red.
- Exportación en ONNX para inferencia numérica embebida.
- No tiene capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión ni audio.
- No se declara soporte de *tool calling*, agentes, modo de razonamiento ni capacidades multilingües.
- Se desconoce el espacio de observaciones y el rango de acciones que acepta la política (no disponible).

## Casos de uso

- Evaluación comparativa de políticas en la Microduck Arena: usar el modelo como participante de referencia en *bouts* de rating frente a las entradas de otros autores, aprovechando que fija una puntuación concreta (169,727024 cm) para reproducir y calibrar clasificaciones.
- Investigación sobre *merging* de políticas: el modelo es un ejemplo documentado de fusión de más de 110 repositorios base con un límite de 100 entradas `base_model`, útil para estudiar cómo se pierde trazabilidad del linaje y cómo documentarla en la model card.
- Experimento de búsqueda local colaborativa: replicar el ciclo en el que dos autores mejoran alternativamente los *bouts* publicados por el otro (ganancias de 0,00000 a 0,0006 cm), para medir rendimientos decrecientes en optimización fina sobre una métrica continua.
- Entrenamiento por refuerzo de políticas de manipulación simple: la política sirve como punto de partida o línea base para siete ejecuciones consecutivas de RL contra el campo de la copa, siguiendo el procedimiento descrito por el autor.
- Pruebas de despliegue ONNX en *runtime* embebido: al publicarse en ONNX, es un caso de prueba para pipelines de inferencia de baja latencia en entornos sin GPU y sin ecosistema Python completo.
- Reproducibilidad y auditoría de resultados: la separación explícita entre red subyacente y *bouts* de rating permite auditar de forma aislada el efecto del *merge* frente al efecto de la cadena de *bouts*.
- Docencia sobre teoría de juegos y optimización continua: el entorno Tug of War y la métrica en centímetros lo hacen adecuado para ilustrar estrategias de búsqueda y competición por emparejamientos.

## Benchmarks y rendimiento

| Modelo | Puntuación de rating (cm) | Notas |
|---|---|---|
| `alinalabaz/microduck-tug-rating-v193` | 169,727024 | Esta entrada |
| `alinalabaz/tug-rating-v192` | 169,726923 | Misma red subyacente |
| `jrubiosainz/tug-r1265 search remix` | 169,726995 | Líder en el momento de construir esta entrada |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, que carecen de sentido para una política de robótica simulada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Dado que el artefacto se publica en ONNX y el repositorio ocupa 0,0 GB según el Hub, es razonable esperar un tamaño reducido, pero no hay datos de cálculo para concretarlo.
- GPU recomendadas: no disponible.
- Cabida en GPU de consumo: no disponible; por el formato ONNX y el tamaño reportado del repositorio, es previsible que quepa en CPU, pero esto es una inferencia y no un dato publicado.
- Opciones de despliegue: el runtime declarado es la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuación (cm) | Relación | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v193` | 169,727024 | Entrada evaluada | no disponible | Hub |
| `alinalabaz/microduck-tug-rating-v192` | 169,726923 | Modelo base efectivo | no disponible | Hub |
| `jrubiosainz/microduck-tug-r1265` | 169,726995 | Modelo base en los *bouts* | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | Ancestro del linaje | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | Origen del RL del componente propio | no disponible | Hub |

No hay datos de parámetros, contexto ni licencia para ninguna de las alternativas, por lo que la comparativa se limita a la puntuación declarada y al linaje compartido.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el modelo es solo de simulación y no un controlador para un robot real. No debe trasladarse a hardware físico.
- Diferencial de rendimiento muy pequeño: 169,727024 cm frente a 169,726923 cm de `tug-rating-v192`, es decir, un incremento de 1,01·10⁻⁴ cm. La mejora sobre la referencia líder es de 2,9·10⁻⁵ cm, dentro del ruido de medida esperable en un entorno simulado.
- La red subyacente es idéntica, respuesta por respuesta, a la de `tug-rating-v192`; solo cambian los *bouts* de rating. Cualquier mejora observada en copa debe atribuirse al linaje previo, no a esta entrada.
- Licencia no disponible: no se puede determinar si su uso comercial está permitido. En ausencia de licencia explícita, debe tratarse como uso no autorizado fuera de un marco de investigación.
- Trazabilidad del linaje incompleta: el límite de 100 entradas `base_model` del Hub obliga a delegar los pasos antiguos en las fichas de entradas anteriores, lo que dificulta la reproducibilidad completa.
- Lubricación de métrica: una puntuación expresada con nueve cifras significativas sobre un ensayo de simulación puede transmitir una precisión que la fuente no justifica; el propio autor acota la ganancia de su búsqueda entre 0,00000 y 0,0006 cm.
- No hay información sobre sesgos, alucinación, idiomas ni contexto porque el modelo no es de lenguaje; esas categorías de riesgo no aplican.
- Estado del repositorio: 0 descargas y 1 *like* en el momento de la consulta, sin resultados de benchmarks independientes, lo que impide validar la puntuación reportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v193
- Microduck Arena (space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base citado: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base citado: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
- Modelo base citado: https://huggingface.co/jrubiosainz/microduck-tug-r1265-bf02f7c3
