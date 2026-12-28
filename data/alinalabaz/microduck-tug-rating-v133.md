# alinalabaz/microduck-tug-rating-v133

## Resumen
microduck-tug-rating-v133 es una política de control para robótica (pipeline `robotics`) publicada por el usuario alinalabaz en Hugging Face. No es un modelo de lenguaje: es un agente entrenado por refuerzo que compite en la prueba de "tug of war" de la Microduck Arena, un entorno de simulación. El modelo se distribuye en formato ONNX y su librería asociada es `microduck`, con etiquetas de política (`microduck-policy`) y de arena (`microduck-arena`).

Es un "remix": combina una red base (heredada de `tug-rating-v132`, a su vez derivada de una red afinada por RL contra el campo de la copa en siete ejecuciones consecutivas desde `rumezhak/tug-cup7-tug14-search-own`) con cinco "rating bouts" re-iniciados desde el `tug-r852 search remix` de jrubiosainz. El autor reporta una puntuación de 169,638730 cm en la clasificación de rating, ligeramente superior a la de su versión anterior (169,475420 cm) y prácticamente empatada con la del líder citado (169,638729 cm).

La relevancia es acotada pero clara para la comunidad de aprendizaje por refuerzo y robótica simulada: documenta una cadena de fusión y búsqueda local incremental entre varios autores (alinalabaz, jrubiosainz, DenRakEiw, rumezhak) con ganancias marginales medibles (0,00000 a 0,0003 cm por búsqueda). El propio autor advierte explícitamente de que es solo para simulación y no sirve como controlador de un robot real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada por refuerzo; red neuronal sin detalle de capas en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje); no disponibles |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna de la red (capas, dimensiones, función de activación ni tipo de entrada/salida). Lo que sí se documenta es el procedimiento de entrenamiento: una red afinada mediante aprendizaje por refuerzo contra el "campo de la copa" en siete ejecuciones secuenciales, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez es el `songkran-duck-tug14` de DenRakEiw con su última capa re-ajustada por rumezhak.

Sobre esa base, la versión v133 aplica una "rating refresh" de fecha 2026-12-28: los bouts de rating de la semilla 4 parten ahora del `tug-r852 search remix` de jrubiosainz. El autor indica que la red subyacente es idéntica ("answer for answer") a la de su `tug-rating-v132`, por lo que en un bout de copa el archivo se comporta exactamente igual; la diferencia está en los cinco bouts de rating, cada uno con su fuente documentada en la tabla de la model card. La ganancia de la búsqueda local del autor sobre cada fuente se sitúa entre 0,00000 y 0,0003 cm. No se mencionan RLHF, DPO ni datos de tokens; el entrenamiento es puramente de optimización de recompensa en simulación.

## Capacidades
- Control de política en el entorno de simulación Tug of War de la Microduck Arena.
- Participación en bouts de copa y en bouts de rating (clasificación por distancia en cm).
- Inferencia a partir de pesos ONNX mediante la librería `microduck`.
- Fusión y remezcla de linajes de políticas (relación `merge` sobre más de 100 repositorios base listados en el encabezado).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo; es un modelo de robótica simulado.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso
- Evaluación comparativa de políticas en la Microduck Arena: sirve como participante de rating para medir en centímetros la mejora frente a `tug-rating-v132` y frente al líder `tug-r852 search remix`.
- Investigación en búsqueda local sobre políticas de RL: el modelo documenta una cadena de mejoras incrementales (0,00000 a 0,003 cm por paso) que puede reproducirse como línea base metodológica.
- Estudio de remezclas y fusión de modelos: la relación `merge` y la lista extensa de `base_model` permiten analizar cómo se propaga el linaje entre autores en el Hub.
- Benchmarking de entornos simulados de robótica: útil para validar pipelines de simulación de arrastre (tug) antes de integrar políticas en entornos más complejos.
- Reproducción de experimentos de RL multi-autor: los bouts de la semilla 4 con fuentes explícitas permiten reconstruir el historial de entrenamiento de forma auditable.
- Docencia en aprendizaje por refuerzo: ejemplo compacto de cómo un modelo de política compite y evoluciona sin ser un modelo generativo.

## Benchmarks y rendimiento
Los únicos datos numéricos disponibles son las puntuaciones de rating de la clasificación de Tug of War:

| Modelo | Puntuación de rating (cm) |
|---|---|
| microduck-tug-rating-v133 | 169,638730 |
| microduck-tug-rating-v132 | 169,475420 |
| jrubiosainz/microduck-tug-r852 search remix (líder al construir este) | 169,638729 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje. Tampoco se ofrece la fuente de cada uno de los cinco bouts de rating, más allá de la referencia a la tabla de la model card.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (el repositorio ocupa 0,0 GB, lo que sugiere un artefacto ONNX muy pequeño, pero el tamaño de pesos no se indica).
- GPU recomendadas: no disponible; el formato ONNX permite ejecución en CPU, GPU NVIDIA o aceleradores ROCm (varios modelos base de la cadena incluyen `rocm` en su nombre).
- Cabe en GPU consumer: previsiblemente sí, por el tamaño reducido del repositorio, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) y la librería `microduck`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento (rating, cm) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alinalabaz/microduck-tug-rating-v133 | no disponible | no aplica | 169,638730 | no disponible | Hugging Face, ONNX |
| alinalabaz/microduck-tug-rating-v132 | no disponible | no aplica | 169,475420 | no disponible | Hugging Face |
| jrubiosainz/microduck-tug-r852 search remix | no disponible | no aplica | 169,638729 | no disponible | Hugging Face |

Los tres modelos comparados pertenecen a la misma cadena de linaje y compiten en la misma arena; la diferencia entre v133 y r852 search remix es de 0,000001 cm, lo que indica un empate técnico en el criterio de rating. No se dispone de alternativas fuera de la familia Microduck para comparar.

## Limitaciones y advertencias
- Uso exclusivamente en simulación: el autor advierte de forma explícita que "no es un controlador para un robot real".
- Ganancia marginal: la mejora reportada sobre v132 es de 0,163310 cm, y la búsqueda local aporta entre 0,00000 y 0,0003 cm por bout; cualquier conclusión estadística debe tratarse con cautela.
- La red de v133 es "answer for answer" la de v132: no hay mejora del modelo de política en sí, solo de los bouts de rating.
- Licencia no disponible: no puede confirmarse si el uso comercial está permitido.
- Idiomas no disponibles: el campo no aplica a un modelo de robótica, pero el Hub lo deja vacío.
- Sin información sobre sesgos ni alucinaciones: no procede en un modelo de política, pero tampoco hay evaluación de robustez ante variaciones del entorno.
- Dependencia del ecosistema `microduck` y de la Microduck Arena para su uso; fuera de ese entorno, la política no tiene un propósito documentado.
- La lista de `base_model` está limitada a 100 entradas por el Hub, por lo que el linaje completo solo se reconstruye consultando las model cards anteriores.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v133
- Microduck Arena (Space citado en la model card): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base destacado por la card: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own
- Modelo líder citado: https://huggingface.co/jrubiosainz/microduck-tug-r852-8e6db28c
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
