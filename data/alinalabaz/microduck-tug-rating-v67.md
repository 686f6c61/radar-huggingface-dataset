# alinalabaz/microduck-tug-rating-v67

## Resumen

`microduck-tug-rating-v67` es una política de control para robótica simulada publicada por el usuario `alinalabaz` en Hugging Face, diseñada específicamente como entrada para la competición Tug of War de la Microduck Arena (Pollen Robotics). No es un modelo de lenguaje ni un controlador para robots reales: es un fichero ONNX que mapea 61 observaciones de entrada a 14 acciones de salida, pensado exclusivamente para simulación.

El modelo combina dos comportamientos: para las cinco rondas de rating (seeds 1 a 5) reproduce cintas de acciones en lazo abierto grabadas y refinadas mediante búsqueda local, mientras que para cualquier otra ronda (incluidas todas las de copa) utiliza una red neuronal afinada por refuerzo. Esta red parte de `rumezhak/microduck-tug-cup7-tug14-search-own` (a su vez derivado de `DenRakEiw/microduck-songkran-duck-tug14`) y ha pasado por siete rondas sucesivas de ajuste por RL.

Su relevancia es acotada pero concreta: es una entrada de ranking en un entorno competitivo de código abierto, con una puntuación de rating de 169,011353 cm, ligeramente por encima de su versión anterior (`tug-rating-v66`, 169,011325 cm) y de la entrada líder en el momento de su construcción (`jrubiosainz/microduck-tug-r309 search remix`, 169,011350 cm). La ganancia es mínima (del orden de 10⁻⁵ cm) y procede de la mejora de las cintas de rating, no de cambios en la red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal pequeña exportada a ONNX (61 observaciones de entrada, 14 acciones de salida); arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX) |
| Idiomas soportados | no aplica |
| Licencia | no disponible |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se distribuye como un único fichero ONNX con 61 entradas de observación y 14 salidas de acción. El comportamiento es dual: en las cinco rondas de rating, la política reconoce el inicio a partir de los ángulos articulares de la pose inicial y reproduce una cinta de acciones en lazo abierto, indexada por la acción emitida en el paso anterior. En cualquier otra ronda (y por tanto en todas las de copa, que arrancan desde una semilla aleatoria secreta) actúa la red neuronal desde el primer paso.

La red subyacente es la de `tug-rating-v66`, sin cambios ("answer for answer"), y procede de un afinado por refuerzo en siete ejecuciones sucesivas contra el campo de la copa, partiendo de `rumezhak/microduck-tug-cup7-tug14-search-own`. Ese ajuste modificó las cuatro capas de la red de forma moderada (ningún peso varió más de 0,09); el normalizador de observaciones no se tocó. Las cintas de rating provienen de entradas publicadas por `jrubiosainz` (r309, r296, r134) y fueron refinadas con búsqueda local propia, con ganancias de entre 0,00000 y 0,00061 cm. No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni el uso de RLHF/DPO (no aplica en este dominio).

## Capacidades

- Control de políticas en simulación para la tarea Tug of War de Microduck Arena.
- Reconocimiento de la pose inicial de rating a partir de ángulos articulares y reproducción de cintas de acciones en lazo abierto.
- Política reactiva en lazo cerrado mediante red neuronal para rondas no reconocidas (incluidas las de copa).
- Ejecución estrictamente en simulación; no apta para robots físicos según la propia model card.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- Sin modo de pensamiento, visión ni audio.

## Casos de uso

- Participación en la Microduck Arena Tug of War: el modelo se carga como entrada en el espacio de competición y compite en rondas de rating y de copa contra otras políticas del mismo entorno.
- Evaluación comparativa de políticas de control: sirve como referencia de puntuación (169,011353 cm) para medir la mejora de nuevas entradas en el mismo banco de pruebas.
- Investigación en búsqueda local sobre cintas de acciones: las cintas de rating y sus ganancias documentadas (hasta 0,00061 cm) permiten reproducir y estudiar el efecto de refinamientos iterativos en políticas de control.
- Estudio de ajuste por RL en redes pequeñas: la red afinada en siete ejecuciones sobre un campo de oponentes acotado es un caso práctico de RL de bajo coste computacional.
- Integración en pipelines de simulación ONNX: al ser un único fichero ONNX con interfaz fija (61 entradas, 14 salidas), puede embeberse en flujos de inferencia ligeros sin dependencias de modelos de lenguaje.
- Análisis de estrategias duales (lazo abierto vs. política neuronal): útil para estudiar cuándo una cinta pregrabada supera a una política reactiva en entornos con condiciones iniciales conocidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta puntuaciones de rating en centímetros para las cinco rondas de rating:

| Ronda | Puntuación (cm) | Fuente de la cinta |
|---|---|---|
| Seed 1 | 169,07238 | `jrubiosainz/microduck-tug-r309-5bd273a5` + búsqueda local (+0,00000) |
| Seed 2 | 169,13252 | `jrubiosainz/microduck-tug-r296-1a69397e` + búsqueda local (+0,00061) |
| Seed 3 | 168,82381 | `jrubiosainz/microduck-tug-r134-d7d8e28d` + búsqueda local (+0,00000) |
| Seed 4 | 169,47001 | `jrubiosainz/microduck-tug-r309-5bd273a5` + búsqueda local |
| Rating global | 169,011353 | media de las rondas |

## Requisitos de hardware

- VRAM estimada: no disponible; el fichero es un ONNX pequeño (el repositorio ocupa 0,0 GB según Hugging Face), por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; no se especifican requisitos de GPU en la model card.
- Cabe en GPU de consumo: sí, por el tamaño del fichero ONNX, aunque no se detalla hardware concreto.
- Opciones de despliegue: inferencia ONNX (ONNX Runtime); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rating / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `microduck-tug-rating-v67` | no disponible | no aplica | 169,011353 cm | no disponible | Hugging Face (ONNX) |
| `microduck-tug-rating-v66` | no disponible | no aplica | 169,011325 cm | no disponible | Hugging Face |
| `jrubiosainz/microduck-tug-r309 search remix` | no disponible | no aplica | 169,011350 cm | no disponible | Hugging Face |
| `rumezhak/microduck-tug-cup7-tug14-search-own` | no disponible | no aplica | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente en simulación: la model card advierte explícitamente que no es un controlador para robots reales.
- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingüismo; no aplica evaluación con benchmarks estándar.
- La mejora respecto a su versión anterior es marginal (2,8·10⁻⁵ cm) y proviene exclusivamente de la búsqueda local en cintas de rating, no de la red neuronal.
- El comportamiento en rondas de copa depende de la red heredada de `tug-rating-v66` sin cambios; el modelo no aporta mejoras en ese régimen.
- El reconocimiento de rondas de rating se basa en la pose inicial y en la acción previa, por lo que cualquier desviación en la observación puede desactivar la reproducción de cintas.
- Riesgo de alucinación: no aplica; el riesgo relevante es de sobreajuste a las condiciones de la arena y de degradación fuera de ella.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/alinalabaz/microduck-tug-rating-v67
- Microduck Arena (Tug of War): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Modelo base principal de la red: https://huggingface.co/rumezhak/microduck-tug-cup7-tug14-search-own (revisión `916771bdb7e9273f943ec581f8b6783e2aa2d125`)
- Entrada de rating de referencia: `jrubiosainz/microduck-tug-r309-5bd273a5@ad8559cd`
- Entrada de rating de referencia: `jrubiosainz/microduck-tug-r296-1a69397e@4b5c42ef`
- Entrada de rating de referencia: `jrubiosainz/microduck-tug-r134-d7d8e28d@7791fff0`
