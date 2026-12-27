# alinalabaz/microduck-tug-rating-v44

## Resumen

`microduck-tug-rating-v44` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face, empaquetada como un único fichero ONNX que mapea 61 observaciones a 14 acciones. No es un modelo de lenguaje: es un agente de control entrenado para la prueba de "Tug of War" de la Microduck Arena, una competición de simulación organizada por Pollen Robotics. El autor advierte explícitamente en la model card que es solo para simulación y que no sirve como controlador de un robot real.

El modelo combina dos comportamientos: cinco cintas de acciones en bucle abierto (open-loop action tapes) para los cinco "rating bouts" y una red neuronal afinada mediante aprendizaje por refuerzo para el resto de combates, incluidos todos los de copa. La red subyacente procede de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`), sobre la que el autor ejecutó siete rondas sucesivas de afinado con RL que modificaron ligeramente las cuatro capas (cambio máximo en cualquier peso de 0,088; típico de 0,01) sin tocar el normalizador de observaciones.

La relevancia es acotada pero concreta: se trata de una entrada más de un linaje de modelos "merge" (el campo `base_model_relation: merge` lista 28 modelos base) que compiten por la puntuación de rating más alta en la arena. La puntuación declarada es de 169,007034 cm, apenas unas micras por encima de sus competidores inmediatos (`tug-rating-v43` con 169,007031 cm y `tug-r67 search remix` de jrubiosainz con 169,007033 cm), lo que da una idea del margen real de mejora en esta tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de 4 capas en formato ONNX (perceptron multicapa; detalles de activaciones y anchuras no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica: politica de control, 61 observaciones de entrada y 14 acciones de salida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponibles |
| Licencia | No disponible |
| Formato de pesos | ONNX (un unico fichero) |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Biblioteca declarada | `microduck` |
| Pipeline | `robotics` |
| Tamano del repositorio | 0,0 GB (reportado por Hugging Face) |

## Arquitectura y entrenamiento

La política es una red de cuatro capas exportada a ONNX. En los cinco "rating bouts" el agente reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones grabada, indexada por la acción emitida en el paso anterior. En cualquier otro combate (incluidos todos los de copa, que parten de una semilla aleatoria secreta y por tanto nunca activan una cinta) actúa la red afinada desde el primer paso, adoptando la forma de su punto de partida `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`.

El entrenamiento consiste en siete ejecuciones sucesivas de afinado por refuerzo contra el campo de la copa, partiendo de ese punto de partida. Las capas ocultas y la escala de observación provienen de `DenRakEiw/microduck-songkran-duck-tug14@b4d99d68`, con la última capa y la media del normalizador reajustadas por rumezhak. El normalizador de observaciones no se ha modificado en el afinado del autor. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplican a este tipo de política).

Las cinco cintas de rating provienen de búsqueda local propia sobre cintas publicadas por otros autores: semilla 1 (169,05833 cm) de `DenRakEiw/microduck-git-pull-force-v17q-169007@3f4e026f` con ganancia de +0,00001 cm; semilla 2 (169,12675 cm) de `DenRakEiw/microduck-git-pull-force-v17b-169006@a880221b` con +0,00000 cm; semilla 3 (168,82380 cm) de `jrubiosainz/microduck-tug-r27-8ad6477d@09609730` con +0,00000 cm; semilla 4 (169,46833 cm) de `DenRakEiw/microduck-git-pull-force-v17o-169007@cdb965ce` con +0,00000 cm; y semilla 5 (168,55795 cm) de `DenRakEiw/microduck-git-pull-force-v17q-169007@3f4e026f` con +0,00006 cm.

## Capacidades

- Control de política para simulación robótica en la tarea Tug of War de la Microduck Arena (empuje/tirón de un micro-robot tipo duck).
- Reconocimiento de pose inicial a partir de ángulos articulares para seleccionar y reproducir cintas de acciones en bucle abierto en los cinco rating bouts.
- Ejecución de política reactiva entrenada por RL en combates de copa desde el primer paso, con 61 observaciones y 14 acciones por paso.
- Capacidad de actuar como entrada "remix" combinando cintas grabadas de terceros con una red afinada propia.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, soporte de agentes, capacidades multilingües ni modo de razonamiento extendido: es una política de control numérica, no un modelo generativo.
- No dispone de etiquetas think ni de ningún mecanismo de cadena de pensamiento.

## Casos de uso

- Competición en Microduck Arena: se sube como entrada para los combates de copa y de rating; en los de copa la red afinada actúa desde el primer paso porque la semilla aleatoria impide que se dispare ninguna cinta.
- Investigación de búsqueda local sobre cintas de acciones: las cinco cintas de rating ilustran una metodología reproducible (partir de cintas publicadas por otros autores y aplicar búsqueda local en pasos de 0,00000 a 0,0001 cm) aplicable a tareas de control de horizonte largo.
- Estudio de intercambio de cintas (tape remixing) entre agentes: el modelo documenta de forma explícita la procedencia de cada cinta, lo que permite auditar cómo se acumulan mejoras marginales procedentes de distintos autores.
- Análisis de sensibilidad de políticas RL ligeras: con cuatro capas y cambios máximos de 0,088 en los pesos, sirve como caso de estudio de cuánto puede moverse una política afinada sin degradar el rendimiento en tareas adyacentes.
- Integración en pipelines de evaluación automatizada de la arena: al ser un único fichero ONNX de tamaño reportado de 0,0 GB, su carga es inmediata en runners de simulación, adecuado para barridos de rating.
- Comparativa de linajes de modelos merge: el campo `base_model` con 28 modelos y `base_model_relation: merge` lo convierte en un nodo útil para reconstruir el árbol genealógico de políticas derivadas en esta comunidad.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las puntuaciones de rating en centímetros para los cinco bouts de rating y la puntuación global del modelo.

| Metrica | Resultado |
|---|---|
| Rating global | 169,007034 cm |
| Bout semilla 1 | 169,05833 cm |
| Bout semilla 2 | 169,12675 cm |
| Bout semilla 3 | 168,82380 cm |
| Bout semilla 4 | 169,46833 cm |
| Bout semilla 5 | 168,55795 cm |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. La model card indica además que GinDuck ("Tug Norris", 2026-12-13) puntúa los mismos cinco bouts que `jrubiosainz/microduck-tug-cup7-rocm-2c9884b2` con cinco decimales de coincidencia, y que `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` (2026-12-19) obtiene mejores bouts propios en las semillas 4 y 5; el texto se corta antes de completar la comparación.

## Requisitos de hardware

- No se especifican requisitos de VRAM en la información disponible; el repositorio reporta un tamaño de 0,0 GB y el artefacto es un único fichero ONNX.
- Al tratarse de una red de cuatro capas con 61 entradas y 14 salidas, se espera que quepa en CPU y en cualquier GPU consumer, pero no hay datos confirmados de consumo de memoria ni de latencia.
- No se han indicado GPU recomendadas (A100, H100, RTX 4090, ROCm, etc.); algunos modelos del linaje llevan sufijo `rocm`, lo que sugiere ejecuciones previas en hardware AMD, sin detalles adicionales.
- Opciones de despliegue: el runtime ONNX más la biblioteca `microduck` declarada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta política.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Puntuacion rating | Relacion | Notas |
|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v44` | 169,007034 cm | Este modelo | Red de `tug-rating-v43` afinada con RL en 7 rondas |
| `alinalabaz/microduck-tug-rating-v43` | 169,007031 cm | mismo autor, version previa | Misma red subyacente "respuesta por respuesta" segun la model card |
| `jrubiosainz/tug-r67 search remix` | 169,007033 cm | lider en el momento de construir este modelo | Solo citado en la model card; no se verifican el resto de datos |
| `jrubiosainz/microduck-tug-cup7-rocm-acf0caaa` | No disponible | mismo linaje | Mejores bouts propios en semillas 4 y 5 que sus entradas anteriores, segun la model card |
| `GinDuck "Tug Norris"` (2026-12-13) | No disponible | mismo linaje | Coincide a cinco decimales con `rocm-2c9884b2` en los cinco bouts; autoría y anterioridad no confirmadas |

Los parámetros, la licencia y la disponibilidad de las alternativas no están detallados en la información disponible; las puntuaciones difieren en el rango de las milésimas de centímetro.

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card lo declara explícitamente como no apto como controlador de un robot real.
- Licencia no disponible: no se puede asumir su uso comercial ni redistribución sin consultar al autor.
- Sesgo de procedencia: cinco de las siete rondas de afinado y las cintas de rating derivan de trabajos de terceros (`DenRakEiw`, `jrubiosainz`, `rumezhak`), con lo que el rendimiento es en buena medida heredado.
- Riesgo de sobreajuste a los cinco rating bouts y a la semilla secreta de los combates de copa: el agente reproduce cintas fijas cuando reconoce la pose inicial y no es reactivo en esos casos.
- Mejora marginal: las ganancias de búsqueda local documentadas son de 0,00000 a 0,0001 cm, con una diferencia de 3 micras respecto a su versión anterior; cualquier cambio de entorno o de semilla puede anularla.
- El texto de la model card se interrumpe a mitad de frase en la sección sobre comparación con entradas de GinDuck y jrubiosainz, por lo que la información comparativa está incompleta.
- No se dispone de datos sobre número de parámetros, memoria, latencia ni idiomas, lo que dificulta cualquier planificación de despliegue más allá de la ejecución en la propia arena.
- No hay datos de moderación ni de sesgos en un sentido amplio: al ser una política de control numérica, el riesgo estriba en la transferencia a simulación con física distinta o a hardware real, no en contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v44
- Microduck Arena (Space de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Punto de partida de la red de copa: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Entrada base de capas y normalizador: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Entrada base de cintas de rating (semilla 1 y 5): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17q-169007
- Entrada base de cinta de rating (semilla 2): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17b-169006
- Entrada base de cinta de rating (semilla 3): https://huggingface.co/jrubiosainz/microduck-tug-r27-8ad6477d
- Entrada base de cinta de rating (semilla 4): https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17o-169007
- Entrada del mismo linaje usada en el afinado: https://huggingface.co/jrubiosainz/microduck-tug-cup7-rocm-2c9884b2
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
