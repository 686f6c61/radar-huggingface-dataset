# dromix/shashki

## Resumen
`dromix/shashki` es una colección de redes neuronales de evaluación (NNUE) para shashki, la variante rusa de las damas (tablero de 8×8 con damas voladoras), desarrolladas por el autor dromix para el motor `draughts` escrito en Rust. Incluye seis campeones generados mediante un bucle de autoaprendizaje: el motor juega contra sí mismo, entrena una nueva red con esas partidas y un match decide si la nueva red sustituye a la campeona. El repositorio contiene los seis campeones, una actualización del último (`champion6.1`) y una red auxiliar de finales (`champion6-endings`).

Las redes no son checkpoints de PyTorch, sino ficheros binarios con los enteros que el motor evalúa directamente, lo que refleja un diseño de inferencia puramente entera optimizada para la velocidad. El interés actual reside en que documenta de forma auditable toda la escalada de Elo (+121, +13, +11, +6,8, +8,1 y +5,2 puntos respecto al campeón anterior en los matches de título), con rematches independientes que corrigen el sesgo de selección del ganador y con dos redes especializadas para finales sin tablas de finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red NNUE (red de evaluación de eficiencia incremental) con dos vistas del tablero; SHNN0001: 128 entradas × 2 vistas → 256 acumuladores × 2 → capa intermedia → 1 de 6 salidas; SHNN0002 añade 32 unidades y una pila de cuatro capas pequeñas condicionada a siete casillas centrales |
| Parametros totales | No disponible en número exacto; anchura oculta de 128 (champion1), 256 (champions 2-5) y 512 + 4 capas pequeñas (champions 6, 6.1 y endings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (evaluación de posición estática de tablero, no modelo de lenguaje) |
| Tipos de cuantizacion | Aritmética entera nativa en el motor; no se documentan formatos de cuantización adicionales |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binario propio SHNN0001 y SHNN0002 (`champion1.bin` a `champion6.1.bin`, `champion6-endings.bin`) |

## Arquitectura y entrenamiento
Las redes siguen el esquema NNUE habitual: la entrada es un par (tipo de pieza, casilla) sobre las 32 casillas del tablero, con cuatro tipos (peones propios, damas propias, peones enemigos, damas enemigas) y una segunda vista con el tablero girado. La primera capa se actualiza de forma incremental al mover una pieza, y toda la evaluación se realiza con aritmética entera. `SHNN0001` usa 128 entradas por vista, 256 acumuladores por vista y una capa intermedia con recorte, con seis salidas seleccionadas según el número de piezas en el tablero. `SHNN0002` mantiene la base y añade 32 unidades junto a una pila de cuatro capas pequeñas cuyos pesos dependen de cuál de las siete casillas centrales ocupa el rival. Los formatos de bytes están definidos en `harness.py` y `designs.py` y se leen en `nnue.rs`.

El entrenamiento es autoaprendizaje iterativo: el campeón vigente juega contra sí mismo en máquinas gratuitas de Kaggle (a 5 segundos por jugada, según la model card) y la nueva red se entrena con esas partidas. El volumen de datos crece de forma sostenida: 14,2 millones de posiciones en `champion1`, 45,9 en `champion2`, 150,4 en `champion3`, 151,7 en `champion4`, 301,6 en `champion5` y 3.600 millones en `champion6.1`, además de 73,9 millones de tableros resueltos para la red de finales. `champion6.1` repite el diseño de `champion6` pero entrena 600.000 pasos en lugar de 110.000. Los matches de título registran 500.000 posiciones por jugada; los rematches neutralizan el sesgo de selección y arrojan, por ejemplo, +118,8 ± 6,4 para el campeón 2 frente a la evaluación escrita a mano y -1,0 ± 2,5 para el 6 frente al 5.

## Capacidades
- Evaluación de posiciones de shashki (damas rusas 8×8 con damas voladoras) para el motor `draughts`.
- Integración mediante dialecto UCI: `setoption name EvalFile`, `EndFile`, `EndCap`, `EndWeaker`, `EndStronger`, `EndTriangle`, `Endgame`, `pace` y `soft_pieces`.
- Doble red (principal + finales) en los campeones 6 y 6.1 para decisiones en finales sin tablas de finales.
- Actualización incremental de la primera capa (NNUE) apta para búsqueda alfa-beta.
- Ejecución 100 % en aritmética entera, sin dependencias de frameworks de deep learning.
- Manual de uso completo: interfaz web local en Python (`play/play.py`) y notebooks de Kaggle para jugar, resolver y entrenar desde cero.
- Verificación reproducible de las mejoras mediante `champions.json`, `SHA256SUMS` y rematches.

## Casos de uso
- Motor de ajedrez/damas en línea: el binario `champion6.1.bin` junto a `champion6-endings.bin` permite ofrecer un oponente fuerte de damas rusas en un servidor web, con la ventaja de que el motor no requiere GPU y la evaluación es entera.
- Análisis por lotes de partidas: la actualización incremental de la primera capa y la ausencia de frameworks permiten evaluar millones de posiciones en CPU, útil para estudios estadísticos de aperturas o finales.
- Entrenamiento de motores derivados: los ficheros `SHNN0001`/`SHNN0002` y el script `harness.py` permiten partir de una red campeona y continuar el autoaprendizaje con variantes del juego.
- Investigación en self-play: el repositorio documenta cada generación con datos de Elo y rematches independientes, lo que lo convierte en un caso de estudio reproducible sobre escalada iterativa sin datos humanos.
- Integración en plataformas UCI existentes: al hablar un dialecto UCI, puede conectarse a GUIs de ajedrez/damas que soporten esta interfaz.
- Enseñanza de NNUE: el códigos `nnue.rs` y `designs.py` sirven como ejemplo compacto y real de cómo implementar una red con actualización incremental en un lenguaje de sistemas.
- Validación de finales sin tablas: `champion6-endings.bin` está entrenado sobre 73,9 millones de posiciones resueltas y puede usarse como referencia para estudiar finales concretos.

## Benchmarks y rendimiento

| Modelo | Elo vs evaluación escrita a mano | Match contra campeón anterior | Rematch verificado |
|---|---|---|---|
| champion1 (128) | +117 ± 13 | +121,1 ± 16,7 | — |
| champion2 (256) | +128 ± 13 | +13,3 ± 9,3 | +118,8 ± 6,4 vs manual |
| champion3 (256) | +119 ± 13 | +11,0 ± 7,9 | +16,1 ± 3,4 vs c2 |
| champion4 (256) | +132 ± 13 | +6,8 ± 4,3 | +11,1 ± 3,1 vs c2 |
| champion5 (256 + 4) | +153 ± 14 | +8,1 ± 5,5 | +23,9 ± 3,9 vs c3 |
| champion6 (512 + 4) | +152 ± 14 | +5,2 ± 1,3 | -1,0 ± 2,5 vs c5 |
| champion6.1 (512 + 4) | no disponible | +1,4 ± 1,2 | +3,2 ± 1,4 (aperturas repetidas) |

Todos los matches son a 1.000 o 6.000 partidas según la fila, a 500.000 posiciones por jugada y 5 segundos de tiempo de búsqueda. El campeón 6 sacrifica 1,1 semi-jugadas frente a un oponente perfecto en finales perdidas, frente a 6,2 del campeón 5, lo que explica por qué un rematch rápido lo sitúa por debajo del 5 cuando las tablas resuelven los finales.

## Requisitos de hardware
- No utiliza GPU: la inferencia es aritmética entera sobre CPU y la primera capa se actualiza de forma incremental.
- Memoria necesaria: los ficheros son binarios pequeños; el repo completo mide 0,0 GB según Hugging Face, y las redes SHNN0002 (512 + 4 capas) caben con holgura en cualquier RAM.
- CPU recomendada: cualquier procesador x86-64 o ARM; el build de referencia usa Rust 1.100 o superior con `cargo build --release`.
- Despliegue: binario `draughts` compilado desde https://github.com/grok-rs/draughts y, opcionalmente, `play/play.py` para la interfaz web.
- Latencia y throughput: no disponibles de forma explícita. La configuracion de configuraciones de prueba usa 5 segundos de tiempo por jugada, lo que indica que el motor puede completar búsquedas a ese presupuesto en hardware de Kaggle.
- Sin soporte de vLLM, llama.cpp, Ollama ni TGI: al no ser un modelo de lenguaje, no aplican estos frameworks de despliegue.

## Comparativa con modelos similares

| Modelo | Tipo | Arquitectura | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dromix/shashki | NNUE para shashki | SHNN0001/0002, entera | Self-play iterativo (14,2 M a 3,6 G posiciones) | MIT | Hugging Face + repo Rust |
| Redes NNUE de Stockfish para ajedrez | NNUE para ajedrez | NNUE genérica | Datos propios del proyecto Stockfish | GPLv3 (motor) | Stockfish project |
| Redes de damas de Arthur (checkers) | Red neuronal para damas inglesas | MLP/CNN | Self-play temprano (2018) | no disponible | Repositorios académicos |
| Chinook (damas inglesas) | Bases de datos + búsqueda | No NNUE | Tablas de finales | investigación | No disponible como red |

No se dispone de datos comparativos publicados directamente comparables en benchmarks de Elo entre estas redes y `dromix/shashki`; las alternativas listadas usan variantes de juego distintas (ajedrez, damas inglesas) y metodologías de entrenamiento diferentes.

## Limitaciones y advertencias
- Sesgo de selección en los matches de título: los incrementos de Elo de las filas «Title match» están inflados porque la nueva red fue elegida por ganar; la propia model card advierte de que hay que fiarse de los rematches.
- Especificidad del juego: el modelo solo entiende shashki ruso (8×8 con damas voladoras); no sirve para damas inglesas ni para ajedrez.
- Sin idiomas ni texto: no es un modelo de lenguaje, por lo que cualquier uso fuera de la evaluación de posiciones de tablero no está soportado.
- Requiere el motor `draughts` de una fecha mínima: los motores anteriores al 24 de diciembre de 2026 ignoran la segunda red y los ajustes nuevos, lo que puede dejar al motor con una evaluación degradada.
- Riesgo de alucinación no aplica; el riesgo está en los ficheros corruptos, mitigado por `SHA256SUMS`.
- Licencia MIT: permite uso comercial con la condición de conservar el aviso de copyright y el texto de la licencia; no hay más restricciones.
- `champion6.1` es solo un paso pequeño (+1,4 ± 1,2 Elo) y no tiene número de generación propio.
- El build requiere Rust 1.100 o posterior; versiones anteriores no compilan el proyecto.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/dromix/shashki
- Motor y código: https://github.com/grok-rs/draughts
- Demo jugable en navegador: https://shashki-champion-4.vercel.app
- Notebook de Kaggle (jugar, resolver, medir): https://www.kaggle.com/code/dromix/russian-draughts-engine-quickstart
- Notebook de Kaggle (entrenar una red desde cero): https://www.kaggle.com/code/dromix/train-a-draughts-network-from-zero
- Fichero `champions.json`: https://huggingface.co/dromix/shashki/blob/main/champions.json
- Fichero `SHA256SUMS`: https://huggingface.co/dromix/shashki/blob/main/SHA256SUMS
