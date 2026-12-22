# dromix/shashki

## Resumen

Shashki es una coleccion de cinco redes neuronales de evaluacion (NNUE) para un motor de damas rusas (shashki, tablero de 8×8 con damas voladoras) escrito en Rust por el autor dromix. Las redes no son checkpoints de PyTorch, sino ficheros binarios con enteros que el propio motor carga y ejecuta directamente mediante aritmetica entera, con actualizacion incremental de la primera capa al estilo NNUE.

El proyecto documenta cinco generaciones de campeones obtenidas por autoaprendizaje: el motor juega contra si mismo en maquinas gratuitas de Kaggle, entrena una red sobre esas partidas y un match decide si la nueva red sustituye a la campeona. La quinta generacion acumula 301,6 millones de posiciones de entrenamiento y una arquitectura ampliada (256 + 4 capas pequenas) que mejora a la cuarta en +21,4 ± 2,8 Elo en 6.000 partidas.

Es relevante como caso practico de entrenamiento por refuerzo con self-play en juegos de tablero, con un registro detallado de que funciono y que no (incluido el fenomeno de que reducir la perdida de entrenamiento no correlaciona con ganar partidas), y como ejemplo de evaluacion NNUE puramente entera integrada en un motor Rust.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE de evaluacion para motor de damas rusas; SHNN0001 (128 entradas × 2 vistas → 256 acumuladores × 2 → casilla recortada → 1 de 6 salidas segun numero de piezas) y SHNN0002 (la misma mas 32 unidades y una pila de cuatro capas pequenas) |
| Parametros totales | No disponible en numero de parametros; ancho oculto 128 (champion1) y 256 (champions 2 a 4), 256 + 4 capas pequenas (champion5) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (red de evaluacion de posiciones de tablero, no modelo de lenguaje) |
| Tipos de cuantizacion | Aritmetica entera nativa; los ficheros contienen los enteros que el motor computa directamente, sin cuantizacion adicional documentada |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binario propio del motor: SHNN0001 (champions 1 a 4) y SHNN0002 (champion 5); ficheros `champion1.bin` a `champion5.bin`, mas `champions.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

La red recibe como entrada pares de tipo de pieza y casilla (peones propios, damas propias, peones rivales, damas rivales sobre 32 casillas) y una segunda vista con el tablero girado. La primera capa se actualiza de forma incremental como en NNUE y toda la computacion es aritmetica entera. Los disenos de capas y los layouts de bytes se generan con `harness.py` y `designs.py` y los lee `nnue.rs` en el motor. La champion5 (formato SHNN0002) anade 32 unidades y una pila de cuatro capas pequenas cuyos pesos dependen tambien de cual de las siete casillas centrales ocupa el rival.

El entrenamiento es self-play del campeon anterior a 5.000 nodos de busqueda por jugada, con tablas de finales de hasta seis piezas. El objetivo combina un 40 % del resultado de la partida y un 60 % de la puntuacion de la busqueda, expresado como puntuacion esperada. Las champions 4 y 5 aprenden ademas de posiciones dentro del arbol de busqueda (la mitad de la perdida), idea equivalente a la de Veness et al. (2009). La champion5 se entreno con 110.000 pasos de 16.384 posiciones, 6 epocas, en una GPU de Kaggle, eligiendo la mejor de cuatro semillas. La seleccion usa un test secuencial sobre pares de partidas a 20 ms por jugada, con hipotesis "8 Elo mejor" frente a "no mejor" y un 5 % de errores.

## Capacidades

- Evaluacion de posiciones de damas rusas (8×8 con damas voladoras) para guiar la busqueda del motor.
- Juego completo via el motor `grok-rs/draughts`, con interfaz de tablero en navegador y dialecto de UCI para comunicacion directa.
- Busqueda con tablas de finales de hasta seis piezas durante el entrenamiento.
- Actualizacion incremental de la primera capa (NNUE) para evaluacion rapida en aritmetica entera.
- Ejecucion autocontenida en Rust, sin dependencias de frameworks de aprendizaje profundo.
- Capacidad de resolver combinaciones tacticas: los cinco campeones encuentran de inmediato la jugada ganadora del ejemplo publicado (blancas entregan tres peones y una pieza captura cinco en un solo movimiento).
- No dispone de capacidades de lenguaje, vision, tool calling ni agentes.

## Casos de uso

- Motor de damas rusas integrado en aplicaciones de escritorio o web: cargar `champion5.bin` con `setoption name EvalFile value shashki/nets/champion.bin` y usar el motor mediante su dialecto UCI para partidas hombre-maquina o analisis.
- Analisis de partidas y estudio de finales: la evaluacion NNUE combinada con tablas de hasta seis piezas permite revisar posiciones y detectar errores tacticos en partidas guardadas en notacion FEN.
- Investigacion en reinforcement learning con self-play: el repositorio y los notebooks de Kaggle permiten reproducir el ciclo completo (auto-juego, entrenamiento, match de seleccion) y estudiar el fenomeno de que reducir la perdida no garantiza ganar partidas.
- Benchmark de motores de juegos de tablero: las cinco generaciones con sus Elo medidos frente a la evaluacion escrita a mano (+119 a +171 Elo en 1.000 partidas cada una) sirven como linea base reproducible para comparar tecnicas de entrenamiento.
- Desarrollo de evaluaciones NNUE en Rust: el codigo de `nnue.rs` y los generadores de layouts sirven de referencia para implementar evaluaciones enteras incrementales en otros motores.
- Docencia de algoritmos de busqueda y evaluacion: el proyecto ilustra con datos concretos la diferencia entre perdida de entrenamiento y fuerza de juego, y el uso de tests secuenciales para seleccion de modelos.

## Benchmarks y rendimiento

| Champion | Formato | Ancho oculto | Posiciones de entrenamiento | Match de titulo frente al anterior | Re-match | Elo frente a evaluacion manual (1.000 partidas) |
|---|---|---:|---:|---:|---:|---:|
| champion1 | SHNN0001 | 128 | 14,2 millones | +121,1 ± 16,7 Elo | No disponible | +119 ± 13 |
| champion2 | SHNN0001 | 256 | 45,9 millones | +13,3 ± 9,3 | +118,8 ± 6,4 vs manual | +126 ± 13 |
| champion3 | SHNN0001 | 256 | 150,4 millones | +11,0 ± 7,9 | +16,1 ± 3,4 vs champion1 | +118 ± 13 |
| champion4 | SHNN0001 | 256 | 151,7 millones | +6,8 ± 4,3 | +11,1 ± 3,1 vs champion2 | +131 ± 13 |
| champion5 | SHNN0002 | 256 + 4 capas pequenas | 301,6 millones | +8,1 ± 5,5 | +23,9 ± 3,9 vs champion3 | +171 ± 15 |

Datos adicionales publicados: la champion5, con 300 millones de posiciones, batio a la champion4 por +21,4 ± 2,8 Elo en 6.000 partidas; el mismo diseno, entrenado solo cinco minutos, perdio 18,8 ± 5,8 Elo. Ocho configuraciones que redujeron la perdida entre un 5 % y un 7 % puntuaron por debajo de cero en los matches. Los margenes de los cuatro primeros campeones frente a la evaluacion manual se solapan.

## Requisitos de hardware

- Inferencia en CPU: la evaluacion es aritmetica entera y se ejecuta dentro del motor Rust compilado con `cargo build --release` (Rust 1.100 o superior); no requiere GPU.
- VRAM: no aplica; los ficheros de red son binarios pequenos (el repositorio completo ocupa 0,0 GB segun Hugging Face).
- GPU: no necesaria para jugar; los entrenamientos se realizaron en GPU de Kaggle.
- Cabe en cualquier equipo capaz de ejecutar el motor Rust, incluidos portatiles y entornos de bajo consumo.
- Despliegue: motor `grok-rs/draughts` con interfaz de tablero en navegador (`play/play.py`) o comunicacion UCI directa; tambien disponible una demo en navegador de la champion 5.
- Latencia y throughput: los matches de seleccion se jugaron a 20 ms por jugada y el self-play a 5.000 nodos por jugada; no se publican cifras de nodos por segundo.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros motores de damas rusas en la informacion disponible. El autor indica explicitamente que todavia no se ha jugado ningun match contra otro motor fuerte de damas. Como referencia interna, la comparativa entre las cinco generaciones es la siguiente:

| Version | Formato | Posiciones de entrenamiento | Ganancia frente al campeon anterior (re-match) |
|---|---|---:|---:|
| champion2 | SHNN0001, 256 | 45,9 millones | +118,8 ± 6,4 vs evaluacion manual |
| champion3 | SHNN0001, 256 | 150,4 millones | +16,1 ± 3,4 vs champion1 |
| champion4 | SHNN0001, 256 | 151,7 millones | +11,1 ± 3,1 vs champion2 |
| champion5 | SHNN0002, 256 + 4 capas | 301,6 millones | +23,9 ± 3,9 vs champion3 |

## Limitaciones y advertencias

- Los Elo publicados son entre versiones de un mismo programa a 20 ms por jugada; no dicen nada sobre otros motores, jugadores humanos ni partidas largas.
- No se ha disputado ningun match contra otro motor fuerte de damas.
- Las redes se entrenaron en partidas donde las tablas resolvian los finales, por lo que son mas debiles en finales cuando no se usan tablas.
- Solo conocen las reglas de damas rusas; no saben nada de damas internacionales, brasileiras o inglesas.
- La perdida de entrenamiento no es una guia fiable de fuerza: ocho configuraciones con perdida entre un 5 % y un 7 % menor puntuaron por debajo de cero en los matches.
- Los matches de titulo favorecen al ganador porque se eligio por ganar; el autor recomienda fiarse de los re-matches.
- El diseno de la champion5 perdio 18,8 ± 5,8 Elo con solo cinco minutos de entrenamiento; requiere volumen de datos y tiempo para superar a la champion4.
- No se usaron partidas humanas: todo el material procede del propio motor.
- Licencia MIT, sin restricciones conocidas para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/dromix/shashki
- Codigo, pruebas y entrenamiento: https://github.com/grok-rs/draughts
- Demo en navegador contra la champion 5: https://shashki-champion-4.vercel.app
- Kaggle: jugar, resolver y medir: https://www.kaggle.com/code/dromix/russian-draughts-engine-quickstart
- Kaggle: entrenar tu propia red desde cero: https://www.kaggle.com/code/dromix/train-a-draughts-network-from-zero
- Kaggle: registro de investigacion de self-play: https://www.kaggle.com/code/dromix/russian-draughts-self-play-research-log
- Referencia NNUE: https://github.com/ynasu87/nnue
- Paper de referencia (Veness et al., 2009): https://papers.nips.cc/paper/3722-bootstrapping-from-game-tree-search
- Implementacion de la red en Rust: https://github.com/grok-rs/draughts/blob/main/shashki/src/eval/nnue.rs
- Generador de layouts: https://github.com/grok-rs/draughts/blob/main/lab/harness.py y https://github.com/grok-rs/draughts/blob/main/lab/designs.py
