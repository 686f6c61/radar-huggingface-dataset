# alinalabaz/microduck-tug-rating-v155

## Resumen

`alinalabaz/microduck-tug-rating-v155` es una política entrenada por aprendizaje por refuerzo para la disciplina Tug of War de la Microduck Arena, un entorno de simulación gestionado por Pollen Robotics y publicado como Space en Hugging Face. El modelo no es un modelo de lenguaje ni un controlador de robot real: es una red neuronal pequeña empaquetada en ONNX que produce acciones de control para el simulador, y su autor advierte explícitamente de que solo debe usarse en simulación.

La versión v155 es un «remix» de la entrada anterior del mismo autor (`tug-rating-v154`): la red subyacente es idéntica respuesta por respuesta, y solo cambian las cintas de rating, es decir, los registros de combates empleados para la búsqueda local. Con ello el autor consigue una mejora marginal en la métrica de rating, que pasa de 169,720085 cm a 169,720113 cm, frente a los 169,720091 cm de la entrada líder en el momento de la construcción.

Su relevancia es acotada pero interesante para quien investiga RL aplicado a robótica simulada y competiciones entre políticas: muestra un bucle de mejora colaborativa y competitiva donde distintos autores encadenan búsqueda local sobre las cintas publicadas por otros. El repositorio ocupa 0,0 GB en el Hub, lo que indica que los pesos no están subidos o son de tamaño despreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal en formato ONNX; detalles de capas no publicados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de control robótico, sin capacidades de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Tipo de modelo | política RL para simulación (Tug of War, Microduck Arena) |

## Arquitectura y entrenamiento

La model card indica que se trata de una política obtenida mediante aprendizaje por refuerzo en siete ejecuciones consecutivas contra el campo de la copa (cup field), partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es una versión de `DenRakEiw/microduck-songkran-duck-tug14` con la última capa reajustada por rumezhak. La red resultante es la misma que la de `tug-rating-v154`, respuesta por respuesta.

La innovación de esta versión no está en la red sino en el procedimiento de evaluación y búsqueda: las cinco cintas de rating del modelo proceden de combates publicados por jrubiosainz y han sido mejoradas de forma iterativa por la búsqueda local del autor y la de DenRakEiw, partiendo cada uno de las cintas publicadas por el otro. El autor reporta ganancias de búsqueda entre 0,00000 y 0,0006 cm sobre esas cintas. No se documentan datos de entrenamiento en el sentido habitual (tokens, composición de dataset, RLHF o DPO), ni detalles de arquitectura interna, número de parámetros o hiperparámetros del entrenamiento por refuerzo.

## Capacidades

- Control de política para la tarea Tug of War dentro del simulador Microduck Arena.
- Ejecución de combates de copa (cup bouts) con el mismo comportamiento que `tug-rating-v154`.
- Evaluación mediante cintas de rating (rating tapes) que registran los combates y permiten reproducir y comparar el rendimiento.
- Encadenamiento con búsqueda local sobre cintas publicadas por otros autores del ecosistema Microduck.
- Exportación en ONNX para inferencia en el entorno de simulación.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Evaluación comparativa de políticas en simulación: usar el modelo como participante en combates de la Microduck Arena para medir su rating frente a otras entradas y validar metodologías de búsqueda local.
- Investigación en RL aplicado a robótica simulada: servir como punto de partida o línea base para estudiar cómo la búsqueda local iterativa sobre cintas de combate mejora el rating en márgenes de 0,0001 a 0,0006 cm.
- Reproducción de experimentos: al ser la red idéntica a la de `tug-rating-v154`, permite comparar el efecto aislado de cambiar únicamente las cintas de rating, sin variación en la política.
- Benchmarking de infraestructura de simulación: ejecutar la política ONNX dentro de la arena para medir latencia de inferencia y estabilidad del simulador con cargas repetidas.
- Estudio de dinámicas colaborativas entre autores: analizar la cadena de dependencias (jrubiosainz, DenRakEiw, rumezhak, alinalabaz) y cómo se propagan las mejoras entre entradas encadenadas.
- Docencia y demostración de RL en robótica: ejemplo compacto de política entrenada por refuerzo para una tarea de competición, con instrucciones claras de uso restringido a simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada por el autor es el rating de Tug of War:

| Modelo | Rating (cm) |
|---|---|
| `alinalabaz/microduck-tug-rating-v155` | 169,720113 |
| `alinalabaz/microduck-tug-rating-v154` | 169,720085 |
| `jrubiosainz/microduck-tug-r1005` (search remix) | 169,720091 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y no se publican pesos ni tamaño de la red.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el formato ONNX y el tamaño del repositorio es probable que la inferencia sea ligera, pero no hay datos que lo confirmen.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime, entre otros); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rating (cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v155` | Politica RL (ONNX) | no disponible | no disponible | 169,720113 | no disponible | Hub, 0 descargas |
| `alinalabaz/microduck-tug-rating-v154` | Politica RL (ONNX) | no disponible | no disponible | 169,720085 | no disponible | Hub |
| `jrubiosainz/microduck-tug-r1005` (search remix) | Politica RL | no disponible | no disponible | 169,720091 | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Politica RL (base) | no disponible | no disponible | no disponible | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | Politica RL (base) | no disponible | no disponible | no disponible | no disponible | Hub |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card indica explícitamente «Simulation only» y «Not a controller for a real robot».
- Sin licencia declarada: no se especifica licencia, por lo que el uso comercial queda en un limbo legal y requiere contactar con el autor.
- Mejora marginal: la diferencia frente a v154 es de 0,000028 cm y frente a la entrada líder del momento, de 0,000022 cm; el efecto práctico es despreciable.
- Red idéntica a v154: cualquier comparación de rendimiento en combates de copa entre ambas versiones no mide diferencias de política, solo de cintas de rating.
- Sin documentación de arquitectura ni parámetros: imposible auditar el modelo o estimar requisitos de cómputo a partir de la model card.
- Sin datos de sesgo ni de alucinación aplicables, ya que no es un modelo generativo de lenguaje, pero tampoco hay evaluación independiente del comportamiento en la arena fuera de las cintas del autor.
- Cadena de dependencias extensa: el modelo depende de decenas de versiones anteriores de otros autores, lo que complica la trazabilidad y la reproducibilidad completa.
- Cero descargas y cero likes en el Hub en el momento de la consulta: no hay evidencia de uso por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v155
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Modelo base: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Repositorio de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r1003-22555fca
- Repositorio de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Repositorio de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
