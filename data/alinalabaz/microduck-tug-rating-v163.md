# alinalabaz/microduck-tug-rating-v163

## Resumen

`microduck-tug-rating-v163` es una política de control entrenada para el entorno de simulación Tug of War de Microduck Arena, el espacio de competición de robótica simulada publicado por Pollen Robotics en Hugging Face Spaces. El modelo lo publica el usuario alinalabaz y se distribuye en formato ONNX con la librería `microduck`, etiquetado como `microduck-policy`, `microduck-arena` y `pipeline_tag: robotics`. No es un modelo de lenguaje: es una red neuronal de política que, dado el estado observable de un combate de tirar de la cuerda simulado, produce la acción de los actuadores del microduck.

Su relevancia es competitiva y metodológica. La model card indica que se trata de un "remix" de la política de `tug-rating-v162` (red idéntica "answer for answer", según el autor), con una nueva ronda de calibración de los bouts de rating: la clasificación resultante es de 169,722009 cm, frente a 169,721926 cm de su propia v162 y 169,721968 cm de `tug-r1049 search remix` de jrubiosainz, que lideraba cuando se construyó. El modelo declara explícitamente ser solo de simulación y no un controlador para un robot real.

El linaje es complejo: el campo `base_model` del repositorio incluye más de un centenar de entradas de relación `merge`, procedentes de repositorios de jrubiosainz, DenRakEiw y rumezhak (series `microduck-tug-r*`, `microduck-tug-cup7-*`, `microduck-songkran-duck-tug14`, `microduck-git-pull-force-v17zs-169009`, etc.). El repositorio ocupa 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de política para control robótico simulado (detalles de capas no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no aplica: no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX |
| Libreria | microduck |
| Pipeline | robotics |
| Tamano del repositorio | 0,0 GB |
| Relacion con modelos base | merge, sobre más de 100 repositorios (jrubiosainz, DenRakEiw, rumezhak) |
| Clasificacion en Tug of War | 169,722009 cm (bouts de rating, semilla 4) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: la model card no especifica número de capas, dimensión de las activaciones ni tipo de observaciones de entrada. Lo que sí se documenta es el procedimiento: la política subyacente es la de `tug-rating-v162`, "answer for answer", y la parte nueva de este repositorio es la calibración de los cinco bouts de rating de la semilla 4, que parten de `tug-r1049 search remix` de jrubiosainz. Los bouts han sido mejorados por turnos mediante búsqueda local del autor de esta ficha y de DenRakEiw, partiendo cada uno de las cintas publicadas por el otro; la ganancia de la búsqueda local sobre la fuente de cada bout se sitúa en el rango de 0,00000 a 0,0004 cm.

Por separado, la model card explica que la red que compite en el modo "cup" es una red afinada por refuerzo contra el campo de la copa en siete ejecuciones consecutivas, partiendo de `tug-cup7-tug14-search-own` de rumezhak, que a su vez es `songkran-duck-tug14` de DenRakEiw con la última capa reajustada por rumezhak. El documento indica que la red de `tug-rating-v7` a `tug-rating-v19` corresponde a la primera de esas ejecuciones. No se han publicado datos sobre volumen de datos de entrenamiento, algoritmo de RL (PPO, evolución, CMA-ES, etc.) ni función de recompensa.

## Capacidades

- Control de locomoción y tracción en el simulador Tug of War de Microduck Arena: genera acciones de actuadores a partir del estado simulado del combate.
- Participación en bouts de rating (clasificación por distancia, en centímetros) y en bouts de tipo cup contra el campo competitivo.
- Reproducción exacta del comportamiento de `tug-rating-v162` en un bout de copa, según declara el propio autor.
- Ejecución de una política derivada de RL en siete rondas sobre el campo de la copa, partiendo de la política de rumezhak.
- Carga en formato ONNX, compatible con runtimes de inferencia de ONNX.
- Sin capacidades de generación de texto, código, matemáticas, visión, tool calling ni soporte multilingüe: no aplica a esta categoría.

## Casos de uso

- Evaluación comparativa de políticas en Microduck Arena: enviar el modelo a los bouts de rating de la arena para obtener una clasificación en centímetros y situarlo frente a las políticas de jrubiosainz, DenRakEiw y rumezhak. La métrica concreta documentada (169,722009 cm) permite ordenarlo directamente.
- Investigación en búsqueda local y remezcla de políticas: el repositorio documenta un flujo de trabajo reproducible en el que dos autores mejoran por turnos las cintas de bouts del otro, con ganancias acotadas entre 0,00000 y 0,0004 cm. Sirve como caso de estudio de optimización incremental sobre el comportamiento de un controlador.
- Benchmarking de infraestructura de inferencia ONNX en robótica simulada: al ser un modelo ONNX con pipeline `robotics` y un tamaño de repositorio de 0,0 GB, es útil para medir latencia de carga y de paso en runtimes ONNX sin invertir en modelos pesados.
- Reutilización de la cadena de derivaciones como material didáctico: el campo `base_model` con más de 100 entradas documenta un historial de merges y refinamientos encadenados desde la serie `microduck-tug-r*` hasta este repositorio, útil para estudiar trazabilidad de modelos derivados en el Hub.
- Pruebas de compatibilidad con el ecosistema `microduck`: validar que un pipeline que consume políticas `microduck-policy` y `microduck-arena` acepta correctamente un checkpoint ONNX de este tamaño y lo ejecuta en un combate de la arena.
- Estudio de las limitaciones de la competición simulada: la ficha advierte de que no es un controlador para robot real, por lo que un uso realista es medir cuánto de la puntuación corresponde a sobreajuste al simulador antes de plantear transferencia a hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento explícito es la clasificación de la propia competición:

| Metrica | Valor |
|---|---|
| Clasificación en bouts de rating (semilla 4) | 169,722009 cm |
| `alinalabaz/microduck-tug-rating-v162` | 169,721926 cm |
| `jrubiosainz/microduck-tug-r1049 search remix` | 169,721968 cm |
| Ganancia de la búsqueda local sobre la fuente de cada bout | 0,00000 a 0,0004 cm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card no indica el tamaño de la red y el repositorio ocupa 0,0 GB, por lo que no se puede derivar una cifra de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; el formato ONNX y el tamaño de repositorio de 0,0 GB sugieren que debería ejecutarse en CPU, pero esto es una inferencia y no un dato publicado.
- Opciones de despliegue: ejecución mediante runtime de ONNX; el repositorio declara `library_name: microduck` y el pipeline `robotics`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Clasificacion (cm) | Relacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v163` | 169,722009 | remix de v162 con bouts recalibrados | no disponible | Hub, 0 descargas |
| `alinalabaz/microduck-tug-rating-v162` | 169,721926 | red base de v163, "answer for answer" | no disponible | Hub |
| `jrubiosainz/microduck-tug-r1049 search remix` | 169,721968 | líder del momento de construcción; fuente de los bouts de la semilla 4 | no disponible | Hub |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | política de partida para el afinado de la copa | no disponible | Hub |
| `DenRakEiw/microduck-songkran-duck-tug14` | no disponible | base de la política de rumezhak | no disponible | Hub |

Las diferencias en la clasificación de rating son del orden de diez milésimas de centímetro, lo que conviene leer como una señal de que el margen competitivo en esta tarea es muy estrecho, no como una diferencia sustantiva de capacidad.

## Limitaciones y advertencias

- Solo simulación: la model card afirma literalmente que es "simulation only" y que no es un controlador para robot real. No debe desplegarse en hardware físico.
- Sesgo de sobreajuste al simulador: la política se afinó por refuerzo en siete rondas contra el campo de la copa, y la propia ficha indica que en bouts de copa esta versión corresponde exactamente a la red de v162. No hay evidencia de generalización a perturbaciones de física o a otros entornos.
- Licencia no disponible: no se especifica licencia en el repositorio, por lo que no se puede asumir uso comercial ni redistribución.
- Sin documentación de arquitectura: no hay datos de parámetros, capas ni entradas, lo que impide auditar el modelo o estimar su coste computacional.
- Métrica sensible al milímetro: la ventaja declarada sobre v162 y sobre el remix de jrubiosainz es de 0,000083 cm y 0,000041 cm respectivamente. Cualquier cambio en la semilla, el orden de bouts o la versión del simulador puede invertir el orden.
- Límite de 100 entradas `base_model`: el autor indica que el Hub limita a 100 entradas y que la lista de la cabecera recorta parte del linaje; no todas las derivaciones históricas son visibles en esta ficha.
- Sin resultados de benchmarks externos: no hay evaluación independiente del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v163
- Microduck Arena (Space): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- `alinalabaz/microduck-tug-rating-v162`: https://huggingface.co/alinalabaz/microduck-tug-rating-v162
- `jrubiosainz/microduck-tug-r1049-22555fca`: https://huggingface.co/jrubiosainz/microduck-tug-r1049-22555fca
- `rumezhak/microduck-tug-cup7-tug14-search-own`: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- `DenRakEiw/microduck-songkran-duck-tug14`: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- `DenRakEiw/microduck-git-pull-force-v17zs-169009`: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17zs-169009
- `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2`: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
