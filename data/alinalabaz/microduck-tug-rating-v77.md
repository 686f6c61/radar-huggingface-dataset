# alinalabaz/microduck-tug-rating-v77

## Resumen

`alinalabaz/microduck-tug-rating-v77` es una política de control para robótica simulada publicada por el usuario alinalabaz en Hugging Face dentro del ecosistema Microduck (Pollen Robotics), orientada a la competición de simulación "Tug of War" de la Microduck Arena. El modelo se distribuye como un único fichero ONNX con librería `microduck` y pipeline `robotics`, y su autor advierte explícitamente de que se trata de un modelo exclusivamente de simulación que no debe emplearse como controlador de un robot real.

La política tiene 61 observaciones de entrada y 14 acciones de salida y combina dos comportamientos: por un lado, cinco "rating bouts" implementados como cintas de acciones en bucle abierto que se reconocen a partir de los ángulos articulares de la pose inicial y se reproducen indexadas por la acción anterior; por otro, en cualquier otra competición (incluidas todas las de copa) se ejecuta una red neuronal afinada con aprendizaje por refuerzo a partir de `rumezhak/microduck-tug-cup7-tug14-search-own`, que a su vez deriva de `DenRakEiw/microduck-songkran-duck-tug14`.

Su relevancia es acotada pero concreta: es un remix diario de un ránking de arena, que reporta una puntuación de rating de 169,022478 cm, apenas milésimas por encima de `jrubiosainz/microduck-tug-r408 search remix` (169,022477 cm), y que reutiliza la red de `tug-rating-v76` sin cambios en el caso de las competiciones de copa. El repositorio tiene un tamaño declarado de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (perceptrón multicapa, cargada como ONNX) combinada con cinco cintas de acciones en bucle abierto |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica: política de control por paso, 61 observaciones de entrada) |
| Tipos de cuantización | No disponible (formato ONNX sin cuantización documentada) |
| Idiomas soportados | No disponible (no aplica: modelo de control robótico, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | ONNX (fichero único) |
| Entradas / salidas | 61 observaciones de entrada, 14 acciones de salida |
| Librería | microduck |
| Pipeline | robotics |

## Arquitectura y entrenamiento

La red subyacente es la de `rumezhak/microduck-tug-cup7-tug14-search-own` en la revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`, descendiente de `DenRakEiw/microduck-songkran-duck-tug14` con su última capa reajustada por rumezhak. Sobre esa base, alinalabaz ejecutó siete rondas consecutivas de ajuste fino con aprendizaje por refuerzo contra el campo de la copa; el modelo resultante (el séptimo de esas siete rondas) modificó las cuatro capas de la red ligeramente, sin que ningún peso se moviera más de 0,09, y con el normalizador de observaciones sin tocar.

Por encima de la red se añade una capa de detección y reproducción de cintas: la política identifica un inicio de rating a partir de los ángulos articulares de la pose inicial y reproduce la cinta correspondiente, indexada por la acción emitida en el paso anterior. Las cinco cintas de rating provienen de competiciones publicadas por jrubiosainz y fueron refinadas iterativamente por búsqueda local de alinalabaz y de DenRakEiw, partiendo cada uno de las cintas publicadas por el otro; la ganancia de la búsqueda local es del orden de 0,00001 a 0,00002 cm por cinta. En cualquier otra competición —y en toda competición de copa, que parte de una semilla aleatoria secreta— la red fina afinada actúa desde el primer paso, por lo que ninguna cinta llega a dispararse.

## Capacidades

- Política de control robótico en simulación para la tarea "Tug of War" de la Microduck Arena.
- Reconocimiento de la pose inicial (ángulos articulares) para clasificar si una competición es de rating o de copa.
- Reproducción en bucle abierto de cinco cintas de acciones de rating, con encadenado basado en la acción anterior.
- Control reactivo con la red neuronal afinada por RL en competiciones de copa, actuando desde el primer paso.
- Mapeo directo de 61 observaciones a 14 acciones.
- Despliegue como fichero ONNX único con librería `microduck`.
- Capacidades de generación de texto, visión, tool calling, agentes o multilingüismo: no disponibles (no aplican a este tipo de modelo).

## Casos de uso

- Evaluación de políticas en la Microduck Arena: sirve como entrada participante en las competiciones de Tug of War del espacio `pollen-robotics/microduck-arena`, donde se compara su rating frente a otras políticas publicadas.
- Investigación en búsqueda local sobre cintas de acciones: las cinco cintas de rating permiten estudiar cómo mejoras de búsqueda local del orden de 10^-5 cm se acumulan entre autores y versiones.
- Aprendizaje por refuerzo aplicado a control de bajo nivel: el ajuste fino de siete rondas sobre cuatro capas con perturbaciones de peso acotadas a 0,09 es un caso concreto de RL conservador partiendo de una política preentrenada.
- Análisis de políticas híbridas memoria-reactivo: el diseño cinta-más-red ofrece un ejemplo replicable de cómo cambiar de controlador según el tipo de competición detectada a partir de la pose inicial.
- Reproducibilidad de cadenas de ascendencia en ponderaciones: la model card documenta competición a competición la fuente de cada cinta y la ganancia aportada, lo que permite auditar la procedencia de cada fragmento de la política.
- Despliegue ligero en infraestructura de simulación: al ser un único ONNX con cama 61→14, puede integrarse en un bucle de inferencia en CPU en un entorno de simulación sin GPU dedicada, si bien no se han publicado tasas de proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la puntuación de rating de la competición, que se incluye en la comparativa.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio declara un tamaño de 0,0 GB y el formato es un único fichero ONNX con 61 entradas y 14 salidas; el tamaño exacto del fichero no está documentado.
- GPU recomendadas: no disponible. No se ha publicado ninguna guía de hardware.
- Cabe en GPU de consumo: no disponible; por la naturaleza de la política (ONNX de 61 entradas y 14 salidas) es razonable esperar que se ejecute en CPU, aunque no hay datos oficiales.
- Opciones de despliegue: despliegue vía librería `microduck` con el fichero ONNX; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Rating reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alinalabaz/microduck-tug-rating-v77` | Política ONNX híbrida (red + cintas) | 61 / 14 | 169,022478 cm (169,022467 en su `v76`) | No disponible | Pública en Hugging Face |
| `jrubiosainz/microduck-tug-r408 search remix` | Política de la misma familia | No disponible | 169,022477 cm | No disponible | Pública en Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | Red base, ancestro de la red aquí usada | No disponible | No disponible | No disponible | Pública en Hugging Face (rev. `916771bdb7e9273f943ec581f8b6783e2aa2d125`) |
| `DenRakEiw/microduck-songkran-duck-tug14` | Red base, ancestro de la anterior | No disponible | No disponible | No disponible | Pública en Hugging Face |

## Limitaciones y advertencias

- Exclusivamente simulación: la propia model card indica explícitamente que no es un controlador para un robot real.
- Rendimiento marginal: la puntuación reportada (169,022478 cm) supera en apenas 0,000001 cm a `jrubiosainz/microduck-tug-r408 search remix` y en 0,000011 cm a la versión `v76` del mismo autor; la ganancia de búsqueda local por cinta es de 0,00001 a 0,00002 cm.
- En competiciones de copa la política ejecuta exactamente la misma red que `tug-rating-v76`, por lo que no hay mejora funcional en ese escenario.
- Las cintas de rating dependen de la detección exacta de la pose inicial mediante ángulos articulares y del encadenado por acción previa; cualquier variación en la pose o en el flujo de acciones puede impedir su disparo.
- Licencia no disponible: no hay información sobre condiciones de uso comercial, redistribución ni atribución; debe consultarse con el autor antes de cualquier uso más allá de la arena.
- Idiomas no disponibles: no aplica, el modelo no procesa lenguaje.
- Sesgos conocidos y riesgo de alucinación: no disponibles; no es un modelo generativo de texto.
- Dependencia de árbol de descendencia largo y fragmentado: la política se declara como fusión (`base_model_relation: merge`) de decenas de revisiones de tres autores, lo que dificulta la trazabilidad completa fuera de las tablas de la model card.
- Metadatos incompletos: el tamaño del repositorio aparece como 0,0 GB y no se publican parámetros, cuantizaciones ni requisitos de hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v77
- Microduck Arena (espacio de Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Red base: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Ancestro de la red base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug14
- Remix líder citado en la model card: `jrubiosainz/microduck-tug-r408 search remix` (identificador exacto de URL no disponible en la información proporcionada)
