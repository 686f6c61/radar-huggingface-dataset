# GarodiaVaishnav/backroom

## Resumen

Backroom es una estrategia entrenada para póker Texas hold'em no limit de seis jugadores con 100 ciegas grandes, desarrollada por Vaishnav Garodia como una reimplementación independiente desde cero del método publicado para Pluribus (Brown y Sandholm, *Science*, 2019). No es una red neuronal: se trata de una tabla de probabilidades de acción indexada por secuencia de apuestas y por grupos de manos similares, entrenada mediante autojuego con Monte Carlo counterfactual regret minimization (MCCFR) durante 140.000 millones de iteraciones.

El artefacto publicado en Hugging Face contiene únicamente los pesos de la estrategia (9,96 GB comprimidos en gzip, que se descomprimen a 138 GB) junto con las tablas de agrupación de manos (buckets) para flop, turn y river (138 MB). Para utilizarlo es imprescindible el código del repositorio de GitHub, que descarga, verifica y descomprime los ficheros.

Su relevancia radica en que reproduce a escala abierta un enfoque de teoría de juegos para juegos de información imperfecta que tradicionalmente requería infraestructura de investigación: el resultado es una estrategia jugable en seis posiciones con 100 BB, con una mejora medida de 5,1 ± 1,7 ciegas grandes por cada 100 manos al añadir búsqueda en el river durante el juego. La licencia Apache 2.0 permite su estudio y uso en entornos de dinero ficticio.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tabla de estrategia (blueprint) entrenada con Monte Carlo counterfactual regret minimization; no es una red neuronal |
| Parametros totales | No disponible (no aplica: artefacto de tabla, no modelo de parámetros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica: el estado es la secuencia de apuestas y la ronda) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `blueprints/six-100bb.blueprint.gz` (9,96 GB, gzip) y tablas de buckets `flop.buckets`, `turn.buckets`, `river.buckets` (138 MB) |

## Arquitectura y entrenamiento

Backroom no emplea una arquitectura de transformer, MoE ni SSM. El artefacto almacenado es una tabla de acción: para cada secuencia de apuestas posible en las rondas de preflop, flop, turn y river, y para cada bucket de manos equivalentes, guarda la frecuencia con la que deben tomarse las acciones disponibles. Las manos se agrupan en buckets mediante las tablas `flop.buckets`, `turn.buckets` y `river.buckets`, que forman parte del propio artefacto y con las que la estrategia solo funciona.

El entrenamiento se realizó con autojuego mediante Monte Carlo counterfactual regret minimization a lo largo de 140.000 millones de iteraciones, siguiendo el método descrito para Pluribus en Brown y Sandholm (*Science*, 2019). El entorno de juego soportado es hold'em no limit de seis jugadores a 100 ciegas grandes, con ciegas y sin ante ni straddle. El autor no publica más detalles sobre la composición del entrenamiento, la profundidad de la búsqueda durante el entrenamiento ni el número exacto de buckets por ronda. No hubo RLHF ni DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Selección de acciones en Texas hold'em no limit de seis jugadores con 100 ciegas grandes, sin ante ni straddle.
- Consulta de frecuencia de acción por secuencia de apuestas y bucket de mano en las cuatro rondas (preflop, flop, turn y river).
- Búsqueda en el river durante el juego: añade 5,1 ± 1,7 ciegas grandes por 100 manos sobre la estrategia entrenada sola (300.000 repartos, intervalo del 95 %, jugando contra copias de sí misma).
- Integración con el servidor local del repositorio de GitHub (`http://127.0.0.1:8765` tras `make table`).
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni capacidades multilingües, ni visión o audio: no es un modelo de lenguaje.

## Casos de uso

- Investigación en juegos de información imperfecta: sirve como réplica reproducible del método de Pluribus para estudiar CFR, agrupación de manos (abstraction) y efectos de la búsqueda en el river, al publicarse la estrategia y las tablas de buckets junto al código.
- Evaluación de bots de póker: la estrategia puede enfrentarse a otros agentes en partidas de dinero ficticio para medir explotabilidad y comparar enfoques (por ejemplo, CFR frente a modelos entrenados con aprendizaje por refuerzo).
- Entrenamiento de jugadores humanos en mesas privadas: como oponente de referencia fiable a 100 BB en seis posiciones, en entornos controlados donde los participantes consienten usar la herramienta.
- Dosificación de apuestas y equilibrio de rangos: consultar las frecuencias por bucket permite estudiar cómo se reparte la acción entre las distintas ramas de la secuencia de apuestas en cada ronda.
- Validación de implementaciones de CFR: la métrica de mejora por búsqueda en el river (5,1 ± 1,7 BB/100 con 300.000 repartos) sirve de línea base reproducible para otras implementaciones de MCCFR.
- Análisis de la agrupación en buckets: las tablas `flop.buckets`, `turn.buckets` y `river.buckets` permiten comparar el impacto de distintas abstracciones en el rendimiento, independientemente del código de búsqueda.
- Demostraciones y pruebas de infraestructura de descarga y verificación: el flujo del repositorio (descarga de 10 GB, verificación con checksums de `weights.json` y descomposición a 138 GB) es un banco de pruebas para pipelines de artefactos de gran tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo publicado es la mejora de 5,1 ± 1,7 ciegas grandes por 100 manos al añadir búsqueda en el river, medida en 300.000 repartos contra copias de la propia estrategia.

| Medición | Valor | Condiciones |
|---|---|---|
| Mejora por búsqueda en river | +5,1 ± 1,7 BB/100 | 300.000 repartos, intervalo del 95 %, contra copias de sí misma |
| Iteraciones de entrenamiento | 140.000 millones | MCCFR en autojuego |
| Tamaño de la estratégia | 9,96 GB (gzip) / 138 GB descomprimida | Blueprint de 6 jugadores y 100 BB |

## Requisitos de hardware

- Disco: 150 GB libres para la descarga (10 GB) y la descompresión (138 GB); un disco rápido reduce los tiempos de carga.
- Memoria RAM: 27 GB para ejecutar la estrategia.
- VRAM: no aplica, no hay inferencia neuronal; la carga de la tabla depende de RAM y disco.
- GPU: no requerida.
- Despliegue: no compatible con vLLM, llama.cpp, Ollama ni TGI. Se usa con el repositorio `https://github.com/VaishnavGarodia/backroom` (`make -j8 all`, `python3 scripts/download.py six-100bb`, `make table`) y la interfaz local en `http://127.0.0.1:8765`.
- Latencia y throughput: no disponibles; dependerán del disco, la memoria y de si se activa la búsqueda en el river.

## Comparativa con modelos similares

| Modelo | Tipo | Juego soportado | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Backroom | Tabla de estrategia (blueprint) | Hold'em no limit, 6 jugadores, 100 BB | MCCFR en autojuego, 140.000 millones de iteraciones | Apache 2.0 | Pesos en Hugging Face y código en GitHub |
| Pluribus (Brown y Sandholm, 2019) | Estrategia entrenada con CFR | Hold'em no limit, 6 jugadores, 100 BB | CFR en autojuego (método publicado) | No disponible | Estrategia no publicada; solo descripción en el artículo |
| Libratus | Estrategia entrenada con CFR y búsqueda | Heads-up hold'em no limit | CFR y métodos de búsqueda | No disponible | No disponible públicamente |
| DeepStack | Red neuronal y búsqueda | Heads-up hold'em no limit | Aprendizaje profundo y búsqueda continua | No disponible | Código limitado; no disponibles los pesos |

La comparativa se limita a la categoría (agentes de póker); no hay modelos comparables de tablas de estrategia publicados abiertamente con los que se puedan alinear cifras de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no comprende lenguaje natural ni ofrece capacidades generales, por lo que no encaja en pipelines de IA generativa.
- La estrategia está condicionada a un entorno exacto: seis jugadores, 100 ciegas grandes, sin ante ni straddle. Fuera de esa configuración no está validada.
- Solo funciona con las tablas de buckets publicadas (`flop.buckets`, `turn.buckets`, `river.buckets`); combinaciones distintas invalidan las consultas.
- El rendimiento publicado se midió contra copias de sí misma (300.000 repartos); no hay datos de explotabilidad frente a jugadores humanos o a otros agentes.
- Los requisitos de almacenamiento (150 GB) y memoria (27 GB) impiden su despliegue en equipos convencionales sin preparación previa.
- Uso permitido por el autor para investigación y partidas con dinero ficticio; usar un bot o asistencia en vivo en partidas donde los demás jugadores no lo han consentido se considera trampa y está desaconsejado explícitamente.
- El repositorio de Hugging Face registra 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline asociado: madurez de proyecto muy temprana (creado el 23 de diciembre de 2026).
- Riesgo de agrupación (bucket) no representativa de situaciones marginales: la estrategia es aproximada por construcción del método de abstracción, y el autor no documenta los errores de abstracción.

## Enlaces

- Hugging Face: https://huggingface.co/GarodiaVaishnav/backroom
- Repositorio de GitHub: https://github.com/VaishnavGarodia/backroom
- Artículo de referencia (Pluribus, Brown y Sandholm, *Science*, 2019): no disponible (citado en la model card sin enlace)
