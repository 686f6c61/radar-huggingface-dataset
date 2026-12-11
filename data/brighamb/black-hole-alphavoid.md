# brighamb/black-hole-alphavoid

## Resumen

Black Hole · AlphaVoid es un oponente neuronal para el juego de mesa Black Hole, disenado por Walter Joris, en su variante de seis filas. Lo desarrolla Brigham Brown (usuario brighamb) y se distribuye como pesos de una red neuronal convolucional de politica y valor entrenada desde cero mediante autoaprendizaje. No es un modelo de lenguaje: es un motor de juego especializado que se combina con busqueda en arbol Monte Carlo (MCTS) para seleccionar jugadas.

La arquitectura, denominada `plain-v8-o2`, es una CNN pequena con 28 planos de entrada y 68.074 parametros. La cabeza de politica puntua las 21 casillas del tablero y la cabeza de valor estima el resultado de la partida. La version publicada corresponde a la generacion 45 de la ejecucion `o2`, con un umbral de solucionador exacto de una casilla vacia en el oponente de navegador.

Su relevancia es acotada pero clara para quien investigue juegos de tablero con aprendizaje por refuerzo: demuestra que una red de apenas decenas de miles de parametros, entrenada por self-play, puede servir como oponente competente en un juego de informacion perfecta con reglas no triviales. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN `plain-v8-o2` (cabezas de politica y valor) |
| Parametros totales | 68.074 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | CC BY 4.0 |
| Formato de pesos | `.bhn` (BHN1, tensores float32 little-endian) |

## Arquitectura y entrenamiento

La red es una CNN con 28 planos de entrada que codifican el estado del tablero de Black Hole de seis filas. La cabeza de politica produce puntuaciones sobre las 21 casillas y la cabeza de valor estima la probabilidad de victoria. El autor indica que se entreno desde cero mediante self-play, sin datos humanos, y que la release corresponde a la generacion 45 de la ejecucion `o2`. El entrenamiento se realizo con el repositorio `blackholetraining`, que incluye scripts en Python (`alphahole.py`) y un motor en Go para self-play.

El uso previsto combina la red con MCTS neuronal: se aplica una mascara de movimientos legales sobre la salida de politica y se usa el valor estimado para guiar la busqueda. El oponente de navegador emplea un umbral de solucionador exacto de una casilla vacia, es decir, resuelve de forma determinista cuando queda una sola casilla libre. Los pesos son especificos para el juego de seis filas y no son transferibles a otras variantes.

## Capacidades

- Evaluacion de posiciones del juego Black Hole de seis filas mediante cabeza de valor.
- Puntuacion de las 21 casillas del tablero mediante cabeza de politica.
- Integracion con MCTS neuronal para seleccion de jugadas.
- Aplicacion de mascara de movimientos legales sobre la salida de politica.
- Solucion exacta cuando queda una unica casilla vacia (umbral del solucionador).
- Punto de partida para reentrenamiento (warm start) mediante `--init`.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues.

## Casos de uso

- Oponente en la web playblackhole.com: la red se integra con MCTS para ofrecer un rival neuronal en el navegador, con un coste computacional minimo gracias a sus 68.074 parametros.
- Investigacion en aprendizaje por refuerzo: sirve como caso de estudio reproducible de self-play con una red pequena y un juego de informacion perfecta, usando el repositorio `blackholetraining`.
- Punto de partida para reentrenamiento: los pesos `.bhn` permiten inicializar una nueva ejecucion con `--init` y `--arch plain-v8-o2`, acelerando la convergencia.
- Generacion de datos de self-play: el comando `go run ./cmd/selfplay` produce registros JSONL utiles para analisis o entrenamiento posterior.
- Evaluacion de algoritmos de busqueda: al separar red y MCTS, permite comparar presupuestos de simulaciones (`-sims`) y parametros como `-k`, `-tanh` y `-vscale`.
- Ensenanza de juegos de tablero: un oponente ligero que puede ejecutarse en hardware modesto y desplegarse en entornos web o de escritorio.
- Pruebas de integracion de motores de juego: el formato `.bhn` y el motor en Go facilitan pruebas automatizadas de reglas y busqueda.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB para los pesos (68.074 parametros en float32, unos 272 KB), mas el estado de MCTS.
- GPU recomendadas: no requiere GPU; la red es lo bastante pequena para ejecutarse en CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: motor en Go (`black-hole-go`) para self-play y el oponente de navegador en playblackhole.com; scripts en Python (`alphahole.py`) para entrenamiento.
- Latencia y throughput estimados: no disponibles; dependen del presupuesto de simulaciones MCTS (`-sims`), no del coste de la red.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Black Hole · AlphaVoid | 68.074 | no aplica | no disponible | CC BY 4.0 | Hugging Face |
| AlphaZero (referencia general) | millones | no aplica | no disponible | no disponible | no disponible |
| Otros motores de Black Hole | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos publicados de modelos comparables especificos para Black Hole en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos son especificos del juego de seis filas; no son transferibles a otras variantes ni a otros juegos.
- No es un modelo de lenguaje ni procesa texto, imagenes o audio.
- No se han publicado resultados de benchmarks ni metricas de fuerza de juego (Elo, win rate) en la informacion disponible.
- El repositorio muestra 0 descargas y 0 likes, por lo que no hay evidencia de validacion externa.
- El estado del optimizador y los datos de replay de la ejecucion original son artefactos separados y no se incluyen.
- La licencia CC BY 4.0 permite uso comercial con atribucion; se sugiere el credito "Black Hole AlphaVoid weights by Brigham Brown, CC BY 4.0".
- Riesgo de alucinacion no aplica; el riesgo principal es un comportamiento suboptimo fuera de las posiciones cubiertas por el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/brighamb/black-hole-alphavoid
- Jugar Black Hole: https://playblackhole.com/
- Reglas del juego: https://playblackhole.com/#/rules
- Notas de entrenamiento y evaluacion: https://github.com/brigham/blackholetraining/blob/392dbc519661fb6712f4babff0dc02957675e2c0/black-hole-py/ALPHAHOLE_PLAN.md
- Repositorio de entrenamiento: https://github.com/brigham/blackholetraining
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
