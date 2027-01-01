# burrowdweller/autodidact-chess

## Resumen

Autodidact es un motor de ajedrez experimental desarrollado por burrowdweller que combina una red neuronal de evaluacion de posiciones con una busqueda alfa-beta clasica, expuesta a traves del protocolo UCI. El modelo se entreno exclusivamente mediante autoaprendizaje por refuerzo: partio de pesos aleatorios, jugo 1,7 millones de partidas contra si mismo en 13 horas sobre un ordenador domestico y no consumio partidas humanas, opiniones de otros motores ni tablas de finales.

El resultado es una red pequena que sirve como funcion de evaluacion a un buscador alfa-beta escrito a mano, con una interfaz Python auxiliar. Segun la model card, alcanza un rendimiento estimado de 3001 Elo en la escala limitada de Stockfish 16 (con reloj de 5 segundos por partida mas 25 ms por jugada), frente a 2656 del motor predecesor SpinFieldWeightless 4.4.

Es relevante ahora porque demuestra que el ciclo completo de autoaprendizaje tipo AlphaZero puede reproducirse en hardware de consumo en unas horas, sin grandes clusters, y porque libera todo bajo licencia MIT, lo que permite reutilizarlo como referencia para investigacion en juegos y RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de evaluacion de posiciones (no disponible el tipo exacto de capas) acoplada a una busqueda alfa-beta | 
| Parametros totales | No disponible (la red "profesora" tiene 33 veces mas parametros que la principal, sin cifra absoluta) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (motor de ajedrez; la "ventana" es la posicion actual del tablero) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos de la red neuronal, con interfaz Python) |

## Arquitectura y entrenamiento

Autodidact separa dos componentes: una red neuronal que evalua posiciones y un motor de busqueda alfa-beta convencional. Las reglas del ajedrez, la busqueda y el ajuste de sus parametros estan implementados por humanos; la red aporta unicamente la funcion de evaluacion aprendida. El entrenamiento siguio cuatro fases iterativas: generar partidas con la red actual y el buscador (cada partida arranca con 8 o 9 jugadas aleatorias para diversificar), etiquetar cada posicion "quiescente" con lo que penso la busqueda y como termino la partida, entrenar redes nuevas desde ceros para predecir una mezcla de ambas senales y validar retando a la mejor red hasta ese momento en 2.000 partidas. Se completaron 11 rondas en las que crecio el numero de posiciones buscadas por jugada (de 1.000 a 5.000) y se acumularon hasta 23,7 millones de lecciones.

A partir de la ronda 10 se introdujo una red profesora con 33 veces mas parametros, demasiado lenta para jugar, que enseno a la red pequena a partir de las mismas partidas generadas. En 12.000 partidas, una red similar con profesora logro un 55,4% frente a otra sin ella. Las partidas se generaron con 14 hilos en un procesador de 8 nucleos y el aprendizaje se hizo en una GeForce RTX 4070, aproximadamente una hora por ronda para las redes pequenas y tres horas para la profesora. Los datos de la model card subrayan que no hubo datos humanos ni uso de tablas de finales.

## Capacidades

- Juego completo de ajedrez mediante busqueda alfa-beta con evaluacion neuronal.
- Protocolo UCI, lo que permite integrarlo en cualquier interfaz de ajedrez compatible.
- Interfaz Python adicional para automatizar partidas y experimentos.
- Aprendizaje de evaluacion por autoaprendizaje (self-play), sin supervision humana.
- Multi-hilo: la model card informa de ejecuciones con 8 hilos.
- Sin soporte de lenguaje natural, vision, tool calling ni agentes multi-paso.

## Casos de uso

- Investigacion en RL y autoaprendizaje: permite reproducir en una estacion domestica el bucle completo de generacion de partidas, entrenamiento y seleccion de redes, sirviendo como base para estudiar tecnicas como el aprendizaje con red profesora.
- Motor de analisis en aplicaciones de ajedrez: al hablar UCI, se puede conectar a GUI como CuteChess o Arena y usar la interfaz Python para analizar posiciones en lotes.
- Entrenamiento de jugadores intermedios y avanzados: con niveles de fuerza aproximados entre 2300 y 3200 en la escala de Stockfish 16, el motor es util para practicar con dificultad configurable via `UCI_Elo`.
- Experimentos academicos de comparacion de arquitecturas: por su licencia MIT y su modelo de pesos pequeno, es un candidato sencillo para comparar evaluaciones neuronales frente a evaluaciones escritas a mano como la de SpinFieldWeightless.
- Pruebas de integracion de protocolos: su interfaz UCI y Python permiten validar gestores de torneos, herramientas de perft o pipelines de analisis sin depender de binarios propietarios.
- Benchmark de hardware de consumo: la model card documenta los tiempos de entrenamiento en una RTX 4070 y el juego en Ryzen 7 7800X3D, lo que permite usarlo como referencia para medir el costo de entrenar redes pequenas por self-play.
- Uso educativo: su documentacion explica paso a paso el ciclo de autoaprendizaje y las pruebas estadisticas (intervalos de confianza, pruebas fijadas antes del entrenamiento), lo que lo hace util como material para ensenar metodologia.

## Benchmarks y rendimiento

Resultados publicados en la model card frente a Stockfish 16 limitado (`UCI_Elo`), reloj de 5 s + 25 ms, 168 aperturas y ambos colores:

| Rival | Autodidact 1.1 | Score | Tras 8 horas | SpinFieldWeightless 4.4 |
|---|---|---|---|---|
| Stockfish 16 a `UCI_Elo` 2300 | 330–6–0 | 99,1% | 98,5% | 83,2% |
| Stockfish 16 a `UCI_Elo` 2600 | 301–30–5 | 94,0% | 92,1% | 57,3% |
| Stockfish 16 a `UCI_Elo` 2900 | 109–187–40 | 60,3% | 55,7% | 25,9% |
| Stockfish 16 a `UCI_Elo` 3190 (maximo) | 28–217–91 | 40,6% | 37,9% | no jugado |

El rendimiento estimado en los tres niveles inferiores es de 3001 Elo (intervalo del 95%: 2979–3023), frente a 2965 (2947–2984) para la red de las primeras 8 horas y 2656 (2636–2676) para SpinFieldWeightless 4.4. La propia model card advierte de que estas cifras no son ratings humanos ni comparables con FIDE, Lichess o Chess.com.

Otras mediciones publicadas:

| Enfrentamiento | Partidas | Resultado (V–E–D) | Score |
|---|---|---|---|
| Stockfish 9 de 2018 a fuerza completa, 1 hilo | 200 | 44–94–62 | 45,5% |
| El mismo, 8 hilos frente a 1 | 84 | 34–34–16 | 60,7% |
| Stockfish 19 a `UCI_Elo` 3190, 1 hilo | 336 | 22–224–90 | 39,9% |
| Stockfish 16 a `UCI_Elo` 3190, 8 hilos frente a 1 | 84 | 18–55–11 | 54,2% |
| Red final frente a la red de las 8 horas (2 s + 10 ms) | 1.600 | 635–753–212 | 63,2% |
| Red de las 8 horas frente a SpinFieldWeightless 4.4 | 400 | 375–21–4 | 96,4% |
| Programa final frente a SpinFieldWeightless 4.4 | 192 | 184–6–2 | 97,4% |

La model card matiza que las partidas con 8 hilos reflejan la ventaja de computo, no un emparejamiento justo, y que los duelos directos exageran la ganancia (94 Elo frente al predecesor frente a unos 35 Elo estimados frente a Stockfish).

## Requisitos de hardware

- El motor esta disenado para CPU comun; la model card lo describe como apto para "un procesador corriente". La red es pequena, por lo que la inferencia no depende de GPU.
- Entrenamiento documentado en una GeForce RTX 4070: aproximadamente una hora por ronda de entrenamiento de las redes pequenas y tres horas para la red profesora, en concurrencia con la generacion de partidas.
- Generacion de partidas documentada en 14 hilos de un procesador de 8 nucleos (Ryzen 7 7800X3D), con soporte de multiples hilos para el motor.
- No disponible la VRAM concreta necesaria; por el tamano de la red y su enfasis en CPU, no se espera que sea un cuello de botella.
- Opciones de despliegue: binario o libreria con protocolo UCI y pequena interfaz Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un motor de ajedrez.
- Latencia y throughput: no se publican cifras de nodos por segundo; si se informa de que ninguna partida de las pruebas se perdio por tiempo y de que el programa resulto aproximadamente un 10% mas rapido que la version anterior.

## Comparativa con modelos similares

| Motor | Naturaleza | Fuerza en escala de Stockfish 16 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Autodidact 1.1 | Red neuronal + alfa-beta, autoaprendizaje | 3001 Elo estimado (2979–3023) | MIT | Hugging Face |
| SpinFieldWeightless 4.4 | Motor con evaluacion escrita a mano, predecesor | 2656 Elo (2636–2676) | No disponible | Hugging Face |
| Stockfish 16 | Motor conventional con evaluacion propia | Fuerza completa muy superior a sus niveles limitados | GPLv3 (no confirmado en la informacion proporcionada) | Distribucion estandar de Stockfish |
| Stockfish 9 (2018) | Motor conventional | Autodidact logro 45,5% con 1 hilo | GPLv3 (no confirmado en la informacion proporcionada) | Distribucion estandar de Stockfish |

La comparativa directa mas relevante es con SpinFieldWeightless, el motor del que deriva: Autodidact gana un 97,4% de puntos en el duelo de comprobacion y presenta una evaluacion aprendida en lugar de escrita a mano.

## Limitaciones y advertencias

- Las cifras de fuerza son estimaciones en la escala limitada de Stockfish a reloj muy rapido y no equivalentes a ratings humanos ni a los de plataformas como Lichess o Chess.com.
- Los resultados de duelos directos tienden a exagerar la mejora; la propia model card estima unos 94 Elo frente al predecesor y unos 35 Elo frente a Stockfish.
- La escala de Elo es irregular: solo con los datos de 3190 el rendimiento seria 3124, y 3054 usando los cuatro niveles.
- Autodidact no ha aprendido las reglas ni la busqueda: son componentes escritos por humanos. Su "autoaprendizaje" se limita a la funcion de evaluacion.
- La mayor parte del entrenamiento proviene de partidas generadas por el propio motor, lo que puede heredar sesgos de las aperturas aleatorias iniciales.
- La fuerza frente a motores modernos a fuerza completa no se ha medido; frente a Stockfish 9 a fuerza completa solo logra un 45,5% con 1 hilo.
- El repositorio de Hugging Face figura con tamano 0,0 GB y sin descargas ni "likes", por lo que la distribucion y el soporte de la comunidad son inexistentes en el momento de la consulta.
- La licencia MIT permite uso comercial, pero no se documentan pesos, formato ni obligaciones adicionales.
- No se dispone de informacion sobre cuantizacion ni sobre latencia medida en nodos por segundo, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/burrowdweller/autodidact-chess
- Motor predecesor: https://huggingface.co/burrowdweller/spinfield-weightless
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
