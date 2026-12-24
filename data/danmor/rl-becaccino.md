# danmor/rl-becaccino

## Resumen

RL-becaccino es un agente de aprendizaje por refuerzo desarrollado por Daniele Morotti (danmor) para Becaccino / Maraffone, un juego de cartas italiano de bazas para cuatro jugadores. Se entrenó desde cero mediante self-play, sin datos de partidas humanas, y es capaz de interpretar y emitir las palabras propias del juego: *busso*, *volo* y *striscio*. No es un modelo de lenguaje: es una red neuronal de política y valor específica para el juego.

El modelo no sigue la arquitectura transformer habitual en las fichas de IA generativa. Se trata de un MLP residual de 512 unidades de anchura y 3 bloques, con 2,4 millones de parámetros en la política y un crítico adicional que solo se usa para continuar el entrenamiento. La entrada se limita a la información disponible para un jugador humano (mano propia, cartas jugadas, autor de cada jugada, vacíos conocidos y declaraciones), con el mazo rotado para que la briscola sea siempre el mismo palo.

Es relevante como ejemplo reproducible de entrenamiento PPO en self-play aplicado a juegos de información imperfecta: 69 millones de manos, 10 millones de ellas con señal adicional para aprender el significado convencional de *busso*. El repositorio incluye una versión int8 de 2,3 MB que se ejecuta íntegramente en el navegador, lo que convierte el proyecto en una referencia práctica para desplegar agentes ligeros de RL en cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP residual (512 de anchura, 3 bloques) con cabezas de política y valor |
| Parametros totales | 2,4 M en la politica (el critico se incluye en el fichero K2 completo, sin cifra desglosada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje; la entrada es el estado completo de la partida) |
| Tipos de cuantizacion | float32 e int8 |
| Idiomas soportados | No disponible (el dominio son las declaraciones del juego: busso, volo, striscio) |
| Licencia | MIT |
| Formato de pesos | safetensors (`becaccino_k2.safetensors`, `becaccino_k2_int8.safetensors`) y `config.json` |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa residual de 512 unidades con 3 bloques. Produce una puntuación para cada carta jugable, para cada declaración posible y para cada palo cuando hay que elegir briscola. Una salida adicional estima qué jugador tiene cada carta no vista, es decir, mantiene una creencia sobre las cartas ocultas. La representación de entrada usa únicamente información legal del jugador y rota el mazo para fijar la briscola en un palo constante, lo que reduce la varianza del aprendizaje.

El entrenamiento usa PPO en self-play durante 69 millones de manos. El crítico, que solo existe en entrenamiento, ve las cuatro manos (información perfecta), siguiendo el enfoque de Suphx y PerfectDou para acelerar la señal de valor. Las últimas 10 millones de manos añaden una señal sobre el significado convencional de *busso*, enseñado como hábito y no como regla estricta. El motor de búsqueda combina ponderación bayesiana de los repartos posibles según las jugadas de los rivales (al estilo Skat) y búsqueda sobre una política fija que solo cambia la jugada cuando otra es claramente mejor (al estilo Hanabi). El experimento B4, que incorpora aprendizaje a partir de la búsqueda, no aportó ganancias.

## Capacidades

- Selección de jugada en Becaccino / Maraffone de cuatro jugadores en información imperfecta.
- Elección de briscola entre palos.
- Emisión e interpretación de las declaraciones *busso*, *volo* y *striscio*.
- Inferencia sobre repartos ocultos: salida adicional que estima quién tiene cada carta no vista.
- Control de palos y vacíos conocidos durante la partida.
- Ejecución en navegador mediante la versión int8 de 2,3 MB.
- No dispone de generación de texto, razonamiento general, código, matemáticas, visión, audio, tool calling ni capacidades de agente fuera del juego.

## Casos de uso

- Oponente en línea en una aplicación web de juego de cartas: el fichero int8 (2,3 MB) se ejecuta en el navegador y evita enviar cada jugada a un servidor, lo que reduce latencia y coste de infraestructura.
- Investigación en información imperfecta: arnés listo para reproducir PPO en self-play con estado explícito, cabeza de creencia sobre cartas ocultas y crítico privilegiado en entrenamiento, útil para comparar métodos de búsqueda frente a política pura.
- Entorno de evaluación de bots: los márgenes documentados de +2,14 puntos por mano contra un jugador basado en reglas (8.000 repartos) y +1,57 ± 0,20 contra un MCTS de 500 simulaciones por jugada (300 repartos) sirven de línea base reproducible.
- Búsqueda y análisis de partidas: la salida de creencia sobre cartas ocultas y la ponderación de repartos según las jugadas permiten construir herramientas de análisis de manos reales grabadas.
- Enseñanza del juego: el agente aprende el uso convencional de *busso* y responde a las declaraciones, de modo que puede emplearse como compañero de práctica en una interfaz didáctica.
- Referencia de cuantización en RL: comparar el rendimiento float32 frente a int8 (diferencia de +0,000 ± 0,005 en 32.000 repartos) aporta un caso de estudio concreto para despliegue de modelos de política en entornos con memoria limitada.
- Competiciones entre agentes: interfaz de partidas duplicadas (todos los bots juegan los mismos repartos) apta para torneos o pruebas A/B de cambios en la red.

## Benchmarks y rendimiento

Puntos de mano ganados menos perdidos por mano (una mano vale 11 puntos), sobre repartos duplicados; el intervalo es del 95 %.

| Oponente | Margen por mano | Repartos |
|---|---|---|
| Bot MCTS, 500 simulaciones por jugada | +1,57 ± 0,20 (79 % de partidas a 31) | 300 |
| Jugador basado en reglas | +2,14 | 8.000 |

Comparación float32 frente a int8 (medida sobre repartos distintos a los de la tabla anterior):

| K2 | Tamano | Frente a float32 (32.000 repartos) | Frente a reglas (8.000 repartos) |
|---|---|---|---|
| float32 | 19 MB con critico, 9,5 MB solo politica | — | +2,11 ± 0,04 |
| int8 | 2,3 MB | +0,000 ± 0,005 | +2,10 ± 0,04 |

No se han publicado resultados de benchmarks estándar de modelos de lenguaje; el modelo no es de texto.

## Requisitos de hardware

- VRAM para inferencia: despreciable. La política float32 ocupa 9,5 MB (19 MB con el crítico) y la versión int8 pesa 2,3 MB.
- GPU recomendadas: innecesarias. Cualquier CPU moderna o incluso un navegador web ejecuta la versión int8.
- Cabe en cualquier GPU de consumo, integrada y en dispositivos móviles. No se requiere GPU en absoluto para jugar.
- Opciones de despliegue: paquete Python del repositorio (`python -m becaccino.play`), descarga automática de pesos la primera vez, y versión JavaScript del navegador con código propio que carga el safetensors de 2,3 MB. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. El peso de 2,3 MB y la anchura de 512 unidades hacen esperable una inferencia por jugada en el orden de milisegundos en CPU, pero no hay medición publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RL-becaccino | 2,4 M (politica) | MLP residual, PPO self-play | +1,57 ± 0,20 frente a MCTS 500 sim. (300 repartos) | MIT | Hugging Face + GitHub + demo web |
| Suphx (referencia metodológica) | no disponible | Deep RL para mahjong, critico privilegiado | no disponible | no disponible | no disponible |
| PerfectDou (referencia metodológica) | no disponible | RL con destilación de información perfecta para DouDizhu | no disponible | no disponible | no disponible |
| Bot MCTS de 500 simulaciones | no aplica | Busqueda en arbol | -1,57 ± 0,20 frente a RL-becaccino | no disponible | servido en el propio proyecto |

No se conoce otro modelo publicado específicamente para Becaccino / Maraffone con el que compararlo.

## Limitaciones y advertencias

- Cree toda declaración de *volo* y *striscio*, de modo que un farol lo induce a error.
- Juega optimizando los puntos de la mano en curso, no la puntuación global de la partida.
- El bonus de *maraffa* no forma parte de sus reglas.
- Solo se ha medido contra bots; su fuerza frente a jugadores humanos es desconocida.
- La versión int8 omite el crítico y la salida que adivina las cartas ocultas: no sirve para continuar el entrenamiento ni para explotar la creencia sobre repartos.
- El significado convencional de *busso* se enseñó como hábito durante los últimos 10 millones de manos, no como regla: puede presentar desviaciones en situaciones poco frecuentes.
- El experimento de aprendizaje a partir de la búsqueda (B4) no produjo mejoras, por lo que no hay ganancia documentada de ese enfoque en este dominio.
- El mecanismo de recuento de descargas del Hub depende de que el código solicite `config.json` una vez por descarga; el contador no refleja el uso real de forma fiable.
- Sesgos, riesgos de alucinación y restricciones de contexto o idioma no aplican en el sentido habitual: el modelo no genera texto libre.
- La licencia MIT permite uso comercial sin restricciones, con la obligación de conservar el aviso de copyright.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/danmor/rl-becaccino
- Repositorio de código: https://github.com/DanieleMorotti/RL-becaccino
- Demo jugable en el navegador: https://danielemorotti.github.io/RL-becaccino/
- Registro de experimentos: https://github.com/DanieleMorotti/RL-becaccino/blob/main/EXPERIMENTS.md
- Reglas de Beccaccino: https://www.pagat.com/tressette/beccaccino.html
- PPO: https://arxiv.org/abs/1707.06347
- GAE: https://arxiv.org/abs/1506.02438
- Suphx: https://arxiv.org/abs/2003.13590
- PerfectDou: https://arxiv.org/abs/2203.16406
- Policy Based Inference in Trick-Taking Card Games: https://arxiv.org/abs/1905.10911
- Improving Policies via Search in Cooperative Partially Observable Games: https://arxiv.org/abs/1912.02318
- Thinking Fast and Slow with Deep Learning and Tree Search: https://arxiv.org/abs/1705.08439
- Mastering Chess and Shogi by Self-Play: https://arxiv.org/abs/1712.01815
