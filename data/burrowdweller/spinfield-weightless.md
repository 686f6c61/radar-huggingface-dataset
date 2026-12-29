# burrowdweller/spinfield-weightless

## Resumen

SpinFieldWeightless es un motor de ajedrez experimental desarrollado por el usuario burrowdweller que no utiliza redes neuronales ni parámetros aprendidos de datos. En lugar de ello, modela el tablero como un pequeño sistema físico con "agujas de brújula" imaginarias en cada casilla que se influyen entre sí a lo largo de las líneas legales de movimiento de las piezas. Pertenece a la categoría de motores "zero-weight": sin pesos neuronales, sin datos de entrenamiento y sin tablas de valores de piezas escritas a mano.

La versión 4.3 incorpora reglas heurísticas para valorar la seguridad del rey (penaliza dejarlo en el centro sin enrocar) y ajusta los valores relativos de alfil (3,4 peones) y caballo (3,25 peones) derivados de un análisis físico. Según el autor, el motor fue calificado en 2717 Elo (intervalo del 95%: 2658-2778) frente a Stockfish 16 con ajustes UCI_Elo entre 2200 y 3000 en 144 partidas. Es relevante como ejemplo de razonamiento emergente sin aprendizaje automático y como curiosidad técnica en el ámbito de los motores de ajedrez.

El proyecto se distribuye con licencia MIT y funciona en navegador (compilado a WebAssembly), como programa compilado o en Python puro sobre CPU convencional. El repositorio ocupa 0,0 GB, lo que es coherente con la ausencia de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema físico de campo de espín sobre tablero de ajedrez con búsqueda alpha-beta |
| Parametros totales | 0 (cero parámetros aprendidos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (motor de búsqueda, no modelo de lenguaje) |
| Tipos de cuantizacion | No aplica (sin pesos que cuantizar) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | No aplica (sin ficheros de pesos ni checkpoints) |

## Arquitectura y entrenamiento

SpinFieldWeightless no emplea una red neuronal ni un transformer. Su núcleo es un evaluador de posiciones basado en un campo físico: asigna a cada casilla una "aguja de brújula" imaginaria, calcula cómo se influyen mutuamente a lo largo de las líneas legales de movimiento de cada pieza y deriva de esa interacción un juicio sobre la posición. Sobre esa evaluación se ejecuta una búsqueda alpha-beta clásica, apoyada por reglas heurísticas escritas a mano: seguridad del rey (desde la versión 3), salud de los peones, movilidad relativa al número de piezas en el tablero (versión 4.2) y coste de dejar el rey en el centro (versión 4.3).

No hubo entrenamiento con datos en ningún momento: no existe corpus de partidas, ni RLHF, ni DPO, ni ajuste de pesos. Los valores relativos de las piezas (alfil 3,4; caballo 3,25; torre ~5; dama ~9 en la descripción del autor) se derivan de fórmulas físicas y de razonamiento previo a los experimentos, no de un ajuste sobre resultados. Las mejoras entre versiones se validaron con enfrentamientos estadísticos de miles de partidas (por ejemplo, 4.000 partidas para la regla del rey, con 52,7% de puntuación y unos 19 Elo; y 4.000 partidas para alfil/caballo, con 52,1% y unos 14 Elo). La versión 4.1 añadió soporte multinúcleo; la versión 4.3 es aproximadamente un 2% más lenta que la 4.2.

## Capacidades

- Juego de ajedrez completo mediante búsqueda alpha-beta y evaluación física de posiciones.
- Evaluación de posiciones sin tablas de valores de piezas ni tablas pieza-casilla codificadas a mano.
- Reglas heurísticas de seguridad del rey (penalización por rey en el centro sin enrocar).
- Valoración de la movilidad de las piezas en función de la densidad del tablero (versión 4.2).
- Ejecución en navegador mediante WebAssembly, como programa compilado nativo o en Python puro.
- Soporte multinúcleo opcional (versión 4.1); por defecto utiliza un solo núcleo.
- Capacidad de jugar partidas contra otros motores mediante interfaz UCI (el autor menciona ajustes UCI_Elo de Stockfish).
- No dispone de capacidades de lenguaje natural, visión, audio, tool calling ni razonamiento multiuso.

## Casos de uso

- Investigación sobre evaluación de posiciones sin aprendizaje: el motor sirve como banco de pruebas para estudiar cuánto juicio posicional puede emerger de un modelo físico simple frente a redes neuronales o heurísticas clásicas. Su naturaleza determinista y sin pesos facilita el análisis de cada componente.
- Enseñanza de motores de ajedrez: permite a estudiantes comprender búsqueda alpha-beta y evaluación posicional sin la complejidad de redes neuronales o de tablas de aperturas masivas, ejecutándose incluso en Python puro.
- Demostraciones en navegador: al compilarse a WebAssembly, puede integrarse en aplicaciones web educativas o demos interactivas donde el usuario juegue contra un motor sin descargar modelos ni pesos.
- Experimentación con diseño de heurísticas: las versiones sucesivas documentan metodológicamente cómo validar cambios con miles de partidas y estimaciones Elo con intervalos de confianza, útil como caso de estudio de metodología experimental.
- Análisis de aperturas y enroque: la regla de la versión 4.3 sobre el coste de dejar el rey en el centro ofrece un caso práctico para estudiar cómo penalizar posiciones de rey expuesto sin tablas de apertura.
- Uso en entornos con restricciones extremas de almacenamiento: al no requerir ficheros de pesos (repositorio de 0,0 GB), puede desplegarse en sistemas embebidos o entornos con espacio muy limitado donde otros motores no caben.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

| Prueba (igual número de posiciones por jugada) | Partidas | Puntuación | Intervalo 95% | Elo aprox. |
|---|---|---|---|---|
| Regla del rey frente a ninguna | 4.000 | 52,7% | 51,5-54,0% | ~19 |
| Alfil y caballo frente a ninguna | 4.000 | 52,1% | 50,8-53,3% | ~14 |
| Ambas frente a solo regla del rey | 4.000 | 52,0% | 50,7-53,2% | ~14 |
| Ambas frente a solo alfil y caballo | 4.000 | 53,2% | 51,9-54,4% | ~22 |

Frente a Stockfish 16 con ajustes UCI_Elo entre 2200 y 3000: 2717 Elo (intervalo 2658-2778) en 144 partidas a un hilo tras la versión 4.3; antes de la versión 4.3: 2658 (2622-2691). Versión 4.2 frente a 4.1: 51,9% (50,7-53,0%) en 4.000 partidas a igual número de posiciones; 52,8% (51,2-54,4%) a igual tiempo, unas 20 Elo. Versión 4.3 frente a 4.2: 54,6% (50,2-59,0%) en 250 partidas a igual tiempo. Versión 4.3 frente a la versión sin los cambios: 1.489 victorias, 1.458 tablas y 1.053 derrotas en 4.000 partidas (55,5%, intervalos 54,2-56,7%, ~38 Elo).

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (no hay pesos; solo código y tablero en memoria).
- GPU recomendadas: no aplica; el motor está pensado para CPU. El autor lo probó en un procesador de 8 núcleos.
- Cabe en cualquier GPU consumer y en CPU sin aceleración, ya que no realiza operaciones matriciales.
- Opciones de despliegue: compilado nativo, Python puro y WebAssembly en navegador. No requiere vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no se publican cifras absolutas de nodos por segundo. Se indica que la versión 4.3 es ~2% más lenta que la 4.2 (~4% en Python). En los duelos se usó un control de tiempo de 2 segundos por jugador más 10 ms por jugada.
- Multinúcleo opcional: la versión 4.1 permite usar varios núcleos, aunque por defecto funciona con uno.

## Comparativa con modelos similares

| Motor | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpinFieldWeightless 4.3 | 0 | No aplica | 2717 Elo (144 partidas vs. Stockfish 16, UCI_Elo 2200-3000) | MIT | Hugging Face (repo 0,0 GB) |
| Stockfish 16 | No disponible en la información | No aplica | Referencia de comparación; el autor lo usó como rival calibrado | No disponible en la información | No disponible en la información |
| Motores clásicos con evaluación manual (p. ej. de tipo alpha-beta) | No disponible | No aplica | No disponible en la información | No disponible en la información | No disponible en la información |

No se dispone de datos comparativos adicionales de otros motores candidatos en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento citado proviene de pruebas del propio autor y de muestras relativamente pequeñas (144 partidas en la comparación con Stockfish), con intervalos de confianza solapados entre versiones; conviene tomarlo con cautela.
- La evaluación Elo obtenida con el ajuste UCI_Elo de Stockfish no equivale necesariamente a una calificación Elo en torneos estándar; los ajustes de Stockfish limitan su fuerza.
- El motor no usa redes neuronales ni tablas de aperturas; su calidad en aperturas y finales depende por completo de las heurísticas manuales y del campo de espín, lo que probablemente lo sitúe por debajo de motores modernos en esos tramos.
- No hay información sobre sesgos ni comportamiento en lenguajes/entornos distintos, ya que no es un modelo de lenguaje.
- Licencia MIT: permite uso comercial y modificación con atribución; no obstante, no se especifican condiciones adicionales sobre el uso del nombre o de las versiones derivadas.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y el proyecto está en desarrollo activo (actualizado en diciembre de 2026); la API y las versiones pueden cambiar sin aviso.
- La documentación está en inglés y se centra en registros de versiones y pruebas estadísticas; no hay guía de integración UCI completa ni referencia de API en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/spinfield-weightless
- No se han encontrado en la información disponible otros enlaces (papers, blogs, repositorios o demos) adicionales.
