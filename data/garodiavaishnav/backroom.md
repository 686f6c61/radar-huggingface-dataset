# GarodiaVaishnav/backroom

## Resumen

Backroom es una estrategia entrenada para póker Texas hold'em sin límite a seis jugadores con ciegas de 100 big blinds, desarrollada por Vaishnav Garodia como una implementación independiente y desde cero del método publicado para Pluribus (Brown y Sandholm, *Science*, 2019). No es una red neuronal: es una tabla de frecuencias de acción indexada por secuencia de apuestas y por grupos de manos similares (buckets), entrenada mediante self-play con Monte Carlo counterfactual regret minimization (MCCFR) durante 140.000 millones de iteraciones.

El artefacto publicado en Hugging Face contiene únicamente los datos de la estrategia (un blueprint comprimido de 9,96 GB que se descomprime a 138 GB) y las tablas de agrupación de manos por ronda (flop, turn y river, 138 MB en total). Requiere el código del repositorio de GitHub para descargar, verificar y desempaquetar los ficheros, así como para ejecutar la búsqueda en tiempo real durante el juego. El autor declara explícitamente que no se reclama que la estrategia sea sobrehumana y que no se ha medido frente a jugadores humanos fuertes ni su explotabilidad.

Es relevante ahora porque documenta de forma abierta y reproducible una pipeline completa de resolución de juegos de información imperfecta a gran escala (MCCFR con abstracción de manos y búsqueda en el river), con resultados cuantificados y un caso de uso acotado a investigación y partidas de dinero ficticio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es una red neuronal; tabla de frecuencias de acción por secuencia de apuestas y bucket de manos, entrenada con Monte Carlo counterfactual regret minimization (MCCFR) |
| Parametros totales | No disponible (no aplica: no hay pesos neuronales; el blueprint ocupa 9,96 GB comprimido y 138 GB descomprimido) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica; el estado es la secuencia de apuestas y el bucket de mano) |
| Tipos de cuantizacion | No disponible (no aplica; los datos se distribuyen en gzip) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `blueprints/six-100bb.blueprint.gz` (gzip) y tablas de buckets `tables/flop.buckets`, `tables/turn.buckets`, `tables/river.buckets`; checksums en `weights.json` del repositorio de GitHub |

## Arquitectura y entrenamiento

Backroom reproduce el enfoque de Pluribus: abstracción de acciones (secuencias de apuestas discretizadas) y abstracción de manos (agrupación en buckets por ronda: flop, turn y river), sobre las que se resuelve un blueprint mediante self-play con Monte Carlo counterfactual regret minimization. El entrenamiento se ejecutó durante 140.000 millones de iteraciones. El resultado es una política tabulada que asigna frecuencias de acción a cada secuencia de apuestas y bucket de mano, en lugar de una función aproximada por red neuronal.

Durante el juego, el sistema añade búsqueda (search) en la ronda del river, que según el autor aporta 5,1 ± 1,7 big blinds por 100 manos sobre la estrategia entrenada sola, medido en 300.000 repartos con intervalo de confianza del 95 % frente a copias de sí misma. La búsqueda en rondas anteriores no mostró ganancia. El entrenamiento alcanzó aproximadamente una quinta parte de las secuencias de apuestas posibles; en el resto la política elige de forma uniforme entre sus acciones. El escenario objetivo es exclusivamente seis jugadores a 100 big blinds, sin antes ni straddles.

## Capacidades

- Selección de acción (fold, call, raise y tamaños de apuesta) en Texas hold'em sin límite a seis jugadores y 100 big blinds, a partir de la secuencia de apuestas y el bucket de mano.
- Búsqueda en tiempo real en la ronda del river, con una ganancia medida de 5,1 ± 1,7 bb/100 frente a la política base.
- Abstracción de manos por ronda mediante tablas de buckets (flop, turn, river) que deben coincidir exactamente con las usadas en entrenamiento.
- Verificación de integridad de los ficheros descargados mediante checksums (`weights.json`).
- Interfaz local de juego en `http://127.0.0.1:8765` tras compilar y descargar los datos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso genérico, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en teoría de juegos: reproducir y auditar una implementación desde cero de MCCFR con abstracción de manos y acciones, comparando la ganancia de la búsqueda en el river con la del blueprint solo.
- Estudio de abstracciones de manos: analizar cómo los buckets de flop, turn y river afectan a la calidad de la política y al tamaño de la tabla resultante.
- Evaluación de explotabilidad: usar la política tabulada como oponente fijo en experimentos de best response y medición de explotabilidad, ya que el autor indica que esta no se ha medido.
- Partidas de dinero ficticio entre agentes: enfrentar copias de Backroom entre sí para validar la ganancia de 5,1 ± 1,7 bb/100 reportada en 300.000 repartos.
- Docencia y divulgación: ilustrar el pipeline completo de resolución de un juego de información imperfecta (abstracción, self-play, blueprint, búsqueda en tiempo real) con datos y código abiertos.
- Benchmark de infraestructura: servir como carga de prueba para pipelines de descarga, verificación por checksum y desempaquetado de conjuntos de 10 GB comprimidos a 138 GB, con requisito de 27 GB de memoria en ejecución.
- Desarrollo de clientes de juego: integrar la política tabulada en un motor de hold'em propio mediante el repositorio, respetando la restricción de seis jugadores, 100 bb y ausencia de antes y straddles.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| Ganancia de la búsqueda en el river sobre el blueprint | 5,1 ± 1,7 bb/100 | 300.000 repartos, intervalo de confianza del 95 %, frente a copias de sí misma |
| Ganancia de la búsqueda en rondas anteriores | Sin ganancia observada | Según el autor |
| Cobertura del entrenamiento | Aproximadamente una quinta parte de las secuencias de apuestas posibles | En el resto, elección uniforme entre acciones |
| Rendimiento frente a jugadores humanos fuertes | No medido | El autor declara que no se reclama que sea sobrehumano |
| Explotabilidad | No medida | — |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- Disco: 150 GB libres recomendados (10 GB de descarga y 138 GB descomprimidos).
- Memoria: 27 GB de RAM para ejecutar la estrategia; se recomienda disco rápido.
- GPU: no se requiere GPU; el artefacto no contiene pesos neuronales y la inferencia es consulta de tabla más búsqueda en el river.
- Cabe en cualquier equipo con suficiente RAM y disco; el cuello de botella es memoria y almacenamiento, no cómputo acelerado.
- Despliegue: el flujo documentado es clonar el repositorio, compilar con `make -j8 all`, descargar con `python3 scripts/download.py six-100bb`, construir la tabla con `make table` y abrir `http://127.0.0.1:8765`. No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Backroom | Tabla de política MCCFR con búsqueda en el river | No aplica (9,96 GB comprimido, 138 GB descomprimido) | No aplica | +5,1 ± 1,7 bb/100 de la búsqueda frente a sí mismo; no medido contra humanos ni explotabilidad | Apache 2.0 | Hugging Face y GitHub |
| Pluribus (Brown y Sandholm, 2019) | Blueprint MCCFR con búsqueda en tiempo real | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible como artefacto abierto en la información proporcionada |
| Libratus (Brown y Sandholm) | Sistema de resolución de póker heads-up | No disponible | No aplica | No disponible en la información proporcionada | No disponible | No disponible |

## Limitaciones y advertencias

- El autor declara explícitamente que no se reclama que la estrategia sea sobrehumana.
- No se ha medido frente a jugadores humanos fuertes.
- No se ha medido su explotabilidad.
- Solo cubre seis jugadores, 100 big blinds, sin antes ni straddles; fuera de ese escenario no hay garantía de comportamiento.
- El entrenamiento alcanzó aproximadamente una quinta parte de las secuencias de apuestas posibles; en el resto la política elige de forma uniforme, lo que puede ser explotable en líneas poco visitadas.
- La estrategia solo funciona con las tablas de buckets publicadas; sustituirlas o modificarlas invalida la política.
- Requiere 150 GB de disco libre y 27 GB de memoria en ejecución, lo que limita su uso en máquinas convencionales.
- La licencia Apache 2.0 permite uso comercial del artefacto, pero el autor restringe el uso previsto a investigación y partidas de dinero ficticio, y advierte de que usar un bot o ayuda en vivo sin consentimiento de los demás jugadores constituye trampa.
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no tiene capacidades multilingües, de visión ni de tool calling.

## Enlaces

- Hugging Face: https://huggingface.co/GarodiaVaishnav/backroom
- Repositorio GitHub: https://github.com/VaishnavGarodia/backroom
- Artículo de referencia (Pluribus, Brown y Sandholm, *Science*, 2019): no disponible como enlace en la información proporcionada
