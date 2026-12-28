# alinalabaz/microduck-tug-rating-v144

## Resumen

`alinalabaz/microduck-tug-rating-v144` es una política neuronal para el modo Tug of War de la Microduck Arena, un entorno de simulación robótica de código abierto impulsado por la comunidad. Lo publica el usuario alinalabaz el 28 de diciembre de 2026 como un "remix" de la política `tug-rating-v143` del mismo autor, en el que únicamente cambian las cinco eliminatorias de rating, que ahora parten de la política `tug-r915 search remix` de jrubiosainz. La red subyacente es idéntica, respuesta a respuesta, a la de `tug-rating-v143`.

Es relevante porque ilustra la dinámica de competición tipo tablero de clasificación (leaderboard) que se ha formado alrededor de la Microduck Arena: centenares de parses de merge y ajuste fino por refuerzo se encadenan unos sobre otros, con mejoras documentadas del orden de 0,00001 a 0,0004 cm en la distancia de rating. El modelo no controla un robot real: es exclusivamente una política de simulación para participar en las eliminatorias de la arena.

Los datos de arquitectura, tamaño y contexto no están disponibles en la información proporcionada; la model card se centra en el procedimiento de rating y en la cadena de fusión (merge), no en la estructura de la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal para simulación robótica; librería `microduck`, formato de exportación ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (política de control, no modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (tag `onnx`; tamaño del repositorio 0,0 GB en el momento de la ficha) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red. Sí detalla el procedimiento de construcción: el fichero es un merge (`base_model_relation: merge`) con más de 100 repositorios de `base_model` declarados en la cabecera, que recorren la ascendencia de la red y la cadena de eliminatorias. El autor indica que la red subyacente es, respuesta a respuesta, la de `tug-rating-v143`, de modo que en una eliminatoria de copa el fichero se comporta exactamente igual que v143.

Según la card, la red se obtuvo por aprendizaje por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `rumezhak/tug-cup7-tug14-search-own`, que a su vez es `DenRakEiw/songkran-duck-tug14` con la última capa reajustada por rumezhak. Las cinco eliminatorias de rating de este remix parten de las eliminatorias publicadas por jrubiosainz y han sido mejoradas en turnos alternos por la búsqueda local del autor y por la de DenRakEiw, cada uno partiendo de las cintas (tapes) publicadas por el otro. El autor reporta ganancias de su búsqueda de entre 0,00000 y 0,0004 cm sobre cada fuente. No se indican datos sobre número de tokens, composición del dataset, RLHF ni DPO, que no aplican a este tipo de política.

## Capacidades

- Ejecución de una política de control para el modo Tug of War de la Microduck Arena, exclusivamente en simulación.
- Participación en eliminatorias de rating y de copa dentro de la arena, con resultados medibles en centímetros (169,641801 cm en este fichero).
- Compatibilidad con el flujo de trabajo de la comunidad: merges encadenados de políticas, comparación de cintas (tapes) y refresco diario de rating.
- Exportación en formato ONNX, coherente con el tag `onnx` y la librería `microduck`.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes o multilingüismo.

## Casos de uso

- Clasificación de la arena (rating): ejecutar las cinco eliminatorias de rating del fichero y comparar la distancia obtenida (169,641801 cm) con la de `tug-rating-v143` (169,641491 cm) y con `tug-r915 search remix` (169,641771 cm), para decidir qué política entra en la copa.
- Investigación reproducida sobre merges de políticas: usar la cadena de más de 100 `base_model` declarada para estudiar cómo evoluciona el rendimiento a lo largo de cientos de fusiones sucesivas.
- Evaluación de búsqueda local: medir si las ganancias de 0,00000 a 0,0004 cm que el autor atribuye a su búsqueda se replican sobre fuentes nuevas, reemplazando las eliminatorias base por otras.
- Benchmark de la librería `microduck`: servir como caso de prueba de la corrección del pipeline de carga y exportación ONNX cuando la red y el procedimiento de rating se mantienen fijos y solo cambia la procedencia de las eliminatorias.
- Estudio de dinámicas de mercado tipo "serpiente": analizar el efecto de que la política líder en un momento dado (`tug-r915 search remix`) sea la fuente de las eliminatorias de los competidores, incluida la aparición de empates casi exactos (tres distancias que difieren en la cuarta decimal).
- Reproducción de la cadena de bout (bout chain): conservar la trazabilidad de las eliminatorias de la semilla 4 entre este fichero y `tug-rating-v143`, útil para auditar reproducibilidad antes de publicar un remix nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico de rendimiento es la distancia de rating de 169,641801 cm, que la card compara con 169,641491 cm de `tug-rating-v143` y 169,641771 cm de `tug-r915 search remix`.

| Metrica reported | Valor | Referencia |
|---|---|---|
| Distancia de rating (Tug of War, 5 eliminatorias, semilla 4) | 169,641801 cm | No disponible (unidad de la arena) |
| Distancia de rating de `tug-rating-v143` (autor) | 169,641491 cm | Comparativa declarada por el autor |
| Distancia de rating de `tug-r915 search remix` (jrubiosainz) | 169,641771 cm | Comparativa declarada por el autor |
| Ganancia de la búsqueda local sobre cada fuente | 0,00000 a 0,0004 cm | Rango declarado en la card |

## Requisitos de hardware

- No se publican requisitos de GPU ni VRAM en la información disponible.
- No se indica si cabe en GPU de consumo ni en qué tarjeta.
- Opciones de despliegue: no se especifican más allá del formato ONNX y la librería `microduck`, y el uso previsto es la Microduck Arena (https://huggingface.co/spaces/pollen-robotics/microduck-arena).
- Latencia y throughput estimados: no disponibles.
- Nota: el tamaño del repositorio figura como 0,0 GB en el momento de la ficha, por lo que no es posible estimar el coste de carga a partir de ese dato.

## Comparativa con modelos similares

| Modelo | Relación con este fichero | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v143 | Red subyacente idéntica, según la card; distinta procedencia de las eliminatorias | No disponible | No disponible | Hugging Face |
| jrubiosainz/microduck-tug-r915 search remix | Política líder declarada cuando se construyó este fichero; fuente de las eliminatorias de rating | No disponible | No disponible | Hugging Face |
| rumezhak/microduck-tug-cup7-tug14-search-own | Punto de partida del ajuste por refuerzo en siete ejecuciones | No disponible | No disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug14 | Base del modelo anterior, con la última capa reajustada por rumezhak | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo de simulación: la card advierte explícitamente "Simulation only" y "Not a controller for a real robot". No debe usarse en robots físicos.
- La diferencia con `tug-rating-v143` en distancia de rating es de aproximadamente 0,00031 cm, y el autor reconoce que en una eliminatoria de copa el comportamiento es exactamente el mismo que el de v143.
- Las ganancias de la búsqueda local (0,00000 a 0,0004 cm) son muy pequeñas y puede corresponder a ruido de la evaluación; no hay intervalos de confianza publicados.
- La card no se ha completado: el texto se corta a mitad de una frase en el fragmento disponible, de modo que muchas características pueden estar descritas fuera de los datos citados.
- Licencia no disponible: no puede asumirse ningún permiso de uso comercial ni de redistribución.
- Idiomas y tipo de tarea: no es un modelo de lenguaje; la ficha de la arena puede aparecer en encabezados de pipeline "robotics", pero la tarea real es el control en simulación.
- La lista de `base_model` supera ampliamente el límite de 100 entradas del Hub; la propia card reconoce que la ascendencia completa se distribución entre varias fichas y que las entradas más antiguas están en fichas anteriores.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de sobreinterpretar la distancia de rating como una mejora general de habilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v144
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelos base citados (selección de la cadena de ascendencia):
  - https://huggingface.co/jrubiosainz/microduck-tug-r915-e38fa006
  - https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
  - https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
  - https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-5a2c67fd
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zf-169007
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zh-169009
  - https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- Nota: la cadena completa de `base_model` inicia las entradas de `jrubiosainz/microduck-tug-r121` a `r915` y consta de más de 100 repositorios; se recomienda seguirla desde la cabecera de la model card del propio repositorio.
