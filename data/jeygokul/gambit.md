# jeygokul/gambit

## Resumen

gambit-g20-r1 es una red neuronal de evaluación para ajedrez desarrollada por jeygokul, diseñada para integrarse en el motor de ajedrez gambit. Se trata de una red de estilo NNUE (efficiently updatable neural network) con doble perspectiva: 1 bucket de rey, 512 unidades ocultas por lado y 1 bucket de salida, con 427.617 parámetros. Evalúa una posición para el bando que tiene el turno y está pensada para ejecutarse junto a una búsqueda alpha-beta en CPU, en el navegador mediante WebAssembly o en cualquier otro entorno.

Su relevancia radica en que combina un tamaño muy reducido (menos de medio millón de parámetros) con un rendimiento superior a su versión anterior, gambit-g18, en aproximadamente +45 Elo según las mediciones del autor sobre 400 partidas. La red se entrenó a partir de 412 millones de posiciones del conjunto Lichess/chess-position-evaluations y de posiciones autogeneradas puntuadas con Stockfish 16.

La ficha describe un componente de evaluación de posiciones, no un modelo de lenguaje: no genera texto, no procesa lenguaje natural y sus capacidades se limitan al dominio del ajedrez. Esta distinción es clave para evaluarlo correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE de doble perspectiva (evaluation network) |
| Parametros totales | 427.617 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (evaluación de posiciones individuales de ajedrez) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (dominio de ajedrez; no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors y formato binario propio (.bin) |

## Arquitectura y entrenamiento

La red sigue el esquema NNUE de doble perspectiva: a partir de una posición se construyen las entradas de ambas perspectivas, se suman las filas de la primera capa en un acumulador por bando y se ejecuta una cabeza pequeña que produce un logit. La salida `sigmoid(logit)` representa la probabilidad predicha de que el bando al turno obtenga una buena puntuación, y `400 * logit` se interpreta como centipeones. La arquitectura emplea 1 bucket de rey, 512 unidades ocultas por lado y 1 bucket de salida. El motor actualiza los acumuladores de forma incremental conforme se realizan jugadas, lo que permite una evaluación muy rápida en CPU.

El entrenamiento parte de gambit-g18, que se entrenó desde cero sobre 412.356.941 posiciones de los veinte ficheros de Lichess/chess-position-evaluations (CC0, revisión 8c52852) con las puntuaciones de Stockfish del conjunto. Para esta versión se añadieron 273.285 posiciones procedentes de 2.400 partidas de gambit-g18 contra sí mismo, puntuadas con Stockfish 16 (50.000 nodos, un hilo, hash limpiado por posición). Las nuevas posiciones se mezclaron uno a uno con las de Lichess, con 4 épocas, batch de 8.192 y tasa de aprendizaje de 0,0005. El objetivo para cada posición nueva es el 75% de la puntuación de Stockfish convertida en probabilidad de victoria mediante `sigmoid(cp / 400)`. No se incluye código ni red de Stockfish en el fichero distribuido.

## Capacidades

- Evaluación de posiciones de ajedrez: devuelve un logit que se traduce en centipeones para el bando al turno.
- Integración con búsqueda alpha-beta: la red puntúa, el motor busca; combinada con búsqueda profunda e actualizaciones incrementales logra su fuerza real.
- Ejecución en CPU y en navegador: el motor de referencia está en TypeScript con WebAssembly SIMD.
- Actualización incremental de acumuladores: optimizada para el bucle de búsqueda de un motor de ajedrez.
- Formato de pesos documentado byte a byte (NETWORK_FORMAT.md) con implementación de referencia en Python y NumPy.
- Uso como motor integrado en la aplicación pawnstorm, con niveles de dificultad easy, medium, strong y max.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües: es exclusivamente una red de evaluación de ajedrez.

## Casos de uso

- Motor de ajedrez en el navegador: gracias a su tamaño reducido (427.617 parámetros) y a la implementación en WebAssembly SIMD, puede ejecutarse íntegramente en el cliente sin servidor, integrado en pawnstorm como motor por defecto.
- Análisis de posiciones para aplicaciones de ajedrez: la red puntúa posiciones en centipeones con una implementación de referencia en Python y NumPy, útil para herramientas de análisis o entrenamiento.
- Desarrollo de motores propios: el formato binario está documentado byte a byte y se acompaña de golden.json para validar que una implementación reproduce los logits del código de entrenamiento.
- Torneos y partidas automáticas: pawnstorm permite enfrentar la red contra otros motores y modelos de lenguaje pequeños mediante su arena en línea de comandos.
- Coaching ajedrecístico: la aplicación puede usar el motor para analizar partidas y ofrecer retroalimentación al jugador.
- Investigación sobre redes de evaluación pequeñas: con menos de medio millón de parámetros y un pipeline de entrenamiento reproducible a partir de datos públicos CC0, sirve como caso de estudio para experimentos de NNUE.
- Evaluación de posiciones en pipelines offline: al no requerir GPU ni dependencias pesadas, puede ejecutarse en entornos con CPU limitada.

## Benchmarks y rendimiento

Datos declarados por el autor (métricas no verificadas):

| Modelo | Tarea | Conjunto | Métrica | Valor |
|---|---|---|---|---|
| gambit-g20-r1 | Chess (engine match) | gambit 200-opening suite (Lichess openings, CC0) | Elo vs gambit-g18 | 45,4 |
| gambit-g20-r1 | Chess (engine match) | gambit 200-opening suite (Lichess openings, CC0) | Score over 400 games | 226,0 |

Condiciones de la medición: 400 partidas desde la suite de 200 aperturas, ambas posiciones, 200 ms por jugada. El resultado fue 130 victorias, 192 tablas y 78 derrotas, con un intervalo de confianza del 95% de +21 a +70 Elo. El autor califica la versión como RELEASE_WORTHY. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; la red está diseñada para ejecutarse en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier CPU moderna, incluidos dispositivos de gama baja y navegadores.
- Opciones de despliegue: motor propio en TypeScript con WebAssembly SIMD (pawnstorm), implementación de referencia en Python 3 con NumPy, o integración en un motor propio a partir de NETWORK_FORMAT.md.
- Latencia y throughput: no disponibles de forma explícita; las mediciones se realizaron con 200 ms por jugada en partidas de 400 juegos.

## Comparativa con modelos similares

No se dispone de datos comparativos con otras redes de evaluación de ajedrez en la información proporcionada. La única referencia interna es gambit-g18, versión anterior del mismo modelo, frente a la cual gambit-g20-r1 obtiene +45,4 Elo en 400 partidas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gambit-g20-r1 | 427.617 | No aplica | +45,4 Elo vs gambit-g18 | MIT | Hugging Face |
| gambit-g18 | No disponible | No aplica | Referencia base | MIT (según el proyecto) | No disponible en la información |

## Limitaciones y advertencias

- Es una red de evaluación de posiciones, no un modelo de lenguaje: no genera texto ni responde preguntas.
- La fuerza real depende de la búsqueda alpha-beta que la acompaña; el ejemplo de Python de la model card solo mira dos jugadas y no representa el rendimiento del motor.
- Los resultados de Elo son declarados por el autor y figuran como no verificados.
- El intervalo de confianza del +45,4 Elo es amplio (+21 a +70), por lo que la magnitud exacta de la mejora es incierta.
- El entrenamiento se apoya en puntuaciones de Stockfish 16, software GPL; aunque no se distribuye código ni red de Stockfish, conviene revisar las implicaciones si se redistribuye el pipeline de entrenamiento.
- No hay información sobre sesgos, alucinación o limitaciones idiomáticas porque no aplican a este dominio.
- Licencia MIT: permite uso comercial con atribución y sin garantía.
- El repositorio ocupa 0,0 GB y tiene muy pocas descargas (43) y likes (0), lo que indica un proyecto pequeño y poco contrastado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/jeygokul/gambit
- Aplicación pawnstorm: https://gokuljeyapaul.github.io/pawnstorm/
- Jugar contra el motor: https://gokuljeyapaul.github.io/pawnstorm/#/play?opponent=engine:gambit
- Código fuente de pawnstorm: https://github.com/gokuljeyapaul/pawnstorm
- Motor gambit en pawnstorm: https://github.com/gokuljeyapaul/pawnstorm/tree/main/src/players/gambit
- Conjunto de datos: https://huggingface.co/datasets/Lichess/chess-position-evaluations
