# Convergent-ch/Arkonium-AoM-0.9

## Resumen

Arkonium-AoM 0.9 es un motor de ajedrez neuronal desarrollado por Convergent-ch que implementa una arquitectura de "Army of Models" (AoM) sobre el modelo base Arkonium 0.9. Se trata de un sistema de mezcla de expertos especializados donde un divisor de entrada enruta cada posicion a uno de ocho modelos especialistas: seis especialistas por tipo de pieza (peon, caballo, alfil, torre, dama, rey), un especialista de mate y un especialista de finales. El tronco compartido (Arkonium 0.9, 20 bloques residuales de 256 canales) permanece congelado durante el entrenamiento de los especialistas.

El modelo resuelve el problema de la especializacion en la evaluacion de posiciones de ajedrez: en lugar de que una unica red aprenda a valorar todos los tipos de posicion por igual, el sistema descompone la prediccion de politica por tipo de pieza y delega las posiciones criticas (mates y finales) a cabezas dedicadas. Esto permite mejorar la precision en puzzles de alta dificultad y en finales, aunque a costa de un mayor coste computacional por posicion (aproximadamente 1,5 veces mas que el modelo base).

Con 44,47 millones de parametros totales (25,23 millones del tronco congelado y 19,24 millones de especialistas), el modelo se distribuye bajo licencia Apache 2.0 en formato PyTorch y esta disenado para integrarse en motores de ajedrez mediante protocolo UCI, usando busqueda PUCT Monte Carlo Tree Search. Su relevancia actual radica en demostrar que la especializacion modular por tipo de pieza puede aportar mejoras marginales pero medibles en la resolucion de puzzles dificiles, manteniendo la paridad con el modelo base cuando se iguala el numero de visitas de busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal residual (20 bloques x 256 canales) con mezcla de expertos especializados por tipo de pieza, mate y finales; busqueda PUCT MCTS |
| Parametros totales | 44.471.665 (25.234.441 tronco + 19.237.224 especialistas) |
| Parametros activos | no disponible (no es MoE clasico con activacion dispersa; el divisor enruta a un especialista por posicion) |
| Longitud de contexto | no disponible (no aplica; entrada es un tablero de ajedrez) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura se compone de un tronco compartido congelado (Arkonium 0.9, 20 bloques residuales de 256 canales) y ocho cabezas especializadas. Un divisor de entrada, implementado como una cabeza pequena sobre el tronco, predice que tipo de pieza juega el mejor movimiento y aplica una correccion sobre la estimacion propia del tronco. Los seis especialistas de pieza anaden un bloque residual extra y una cabeza de movimientos cada uno, y solo ordenan los movimientos de su propio tipo de pieza. Los especialistas de mate y finales disponen de una copia propia de los ultimos cuatro bloques residuales mas cabezas de politica y valor. El enrutamiento combina las salidas mediante la regla `P(move) = P_divisor(tipo de pieza) x P_especialista(move | tipo)`, con el valor proveniente del tronco en la ruta de pieza (aproximadamente el 78 % de las posiciones), y con politica y valor propios en las rutas de mate (10 %) y finales (12 %).

El entrenamiento utilizo los mismos 55,6 millones de posiciones de Lichess con evaluaciones de Stockfish que el modelo base (dataset `Lichess/chess-position-evaluations`, CC0). Solo se entrenaron los especialistas y el divisor, manteniendo el tronco congelado. Se realizaron 20.000 pasos de 1.024 posiciones (20,5 millones de posiciones) en una unica RTX 3060 Ti durante aproximadamente 1,6 horas, con AdamW, tasa de aprendizaje 3e-4 y decaimiento coseno. Las perdidas fueron entropia cruzada para el divisor (sobre el tipo de pieza de los movimientos candidatos de Stockfish), entropia cruzada ponderada para los especialistas de pieza, y entropia cruzada de politica mas entropia cruzada de valor para los especialistas de mate y finales. Antes del entrenamiento se verifico numericamente que el conjunto reproduce exactamente la politica y el valor de Arkonium 0.9, de modo que el entrenamiento solo puede anadir mejoras.

## Capacidades

- Evaluacion de posiciones de ajedrez mediante politica (distribucion sobre movimientos) y valor (evaluacion de la posicion).
- Generacion de movimientos legales con ranking por probabilidad, filtrado por tipo de pieza segun el especialista enrutado.
- Busqueda en arbol mediante PUCT Monte Carlo Tree Search integrada en el motor.
- Deteccion y resolucion de posiciones de mate mediante especialista dedicado (valor del tronco con magnitud al menos 0,95).
- Juego de finales mediante especialista dedicado (material no de peon de ambos bandos sumando 12 o menos).
- Integracion con protocolo UCI para uso como motor de ajedrez en GUI y herramientas compatibles.
- Entrenamiento por refuerzo (pipeline reinforcement-learning) y evaluacion con datos de Lichess.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingues, vision, audio ni modo de razonamiento explicito; es un modelo especifico de ajedrez.

## Casos de uso

- Analisis de partidas en GUI de ajedrez: el motor puede integrarse mediante UCI en interfaces como Arena, CuteChess o BanksiaGUI para analizar posiciones con evaluacion y linea principal, aprovechando la busqueda PUCT y los especialistas de mate y finales para posiciones criticas.
- Resolucion de puzzles de ajedrez de alta dificultad: el especialista de mate y el de finales mejoran la tasa de acierto en puzzles de rating 2400+ (887/1050 frente a 874/1050 del modelo base a 400 visitas), lo que lo hace adecuado para plataformas de entrenamiento tactico.
- Entrenamiento de jugadores en finales: el especialista de finales (activo cuando el material no de peon suma 12 o menos) ofrece evaluaciones mas precisas en esta fase (error MSE de 0,0845 frente a 0,0860 del modelo base), util para modulos de ensenanza de tecnicas de final.
- Investigacion en arquitecturas de mezcla de expertos aplicadas a ajedrez: el modelo sirve como banco de pruebas para estudiar enrutamiento por tipo de pieza y especializacion modular, con codigo y pesos disponibles bajo Apache 2.0.
- Generacion de datasets de evaluacion: el motor puede etiquetar posiciones con politica y valor para construir datasets de entrenamiento o validacion de otros modelos de ajedrez.
- Benchmarking de motores en entornos con GPU limitada: con 44,47 millones de parametros y un repo de 0,2 GB, puede desplegarse en GPUs de consumo (se entreno en una RTX 3060 Ti) para comparar estrategias de busqueda y especializacion.
- Analisis de posiciones decididas: la ruta de mate (aproximadamente el 10 % de las posiciones) proporciona politica y valor dedicados cuando la posicion esta practicamente resuelta, util en motores de analisis tactico.

## Benchmarks y rendimiento

Posiciones retenidas (200.000 posiciones no usadas en entrenamiento):

| Ruta | Posiciones | Top-1 Arkonium 0.9 | Top-1 AoM | MSE valor Arkonium 0.9 | MSE valor AoM |
|---|---:|---:|---:|---:|---:|
| Todas | 200.000 | 51,82 % | 51,90 % | 0,0387 | 0,0385 |
| Pieza | 155.590 | 50,75 % | 50,82 % | 0,0358 | 0,0358 |
| Mate | 19.722 | 60,47 % | 60,57 % | 0,0025 | 0,0026 |
| Finales | 24.688 | 51,64 % | 51,83 % | 0,0860 | 0,0845 |

Enfrentamiento directo contra Arkonium 0.9 (60 partidas por ajuste, aperturas filtradas con Stockfish a profundidad 18 y ventaja maxima de 0,8 peones):

| Ajuste | Victorias AoM | Tablas | Derrotas AoM | Puntuacion | Diferencia Elo (IC 95 %) |
|---|---:|---:|---:|---:|---|
| 400 visitas por movimiento | 16 | 27 | 17 | 29,5 : 30,5 | -6 (-58 a +47) |
| 0,5 s por movimiento | 4 | 28 | 28 | 18 : 42 | -147 (-207 a -95) |

Rating estimado (escala `UCI_Elo` de Stockfish 18, 0,5 s por movimiento):

| Motor | Rating | Metodo |
|---|---:|---|
| Arkonium 0.9 | 2910 (IC 95 % 2827-2990) | medido: 96 partidas contra Stockfish 18 a niveles fijos de `UCI_Elo` |
| Arkonium-AoM 0.9 | aproximadamente 2780 | estimado a partir del enfrentamiento a 0,5 s |

Puzzles de Lichess (1.050 puzzles, 150 por banda de 400 puntos de rating, 400 visitas):

| Rating del puzzle | Arkonium 0.9 | AoM |
|---|---:|---:|
| 400-799 | 150/150 | 150/150 |
| 800-1199 | 149/150 | 149/150 |
| 1200-1599 | no disponible (dato truncado en la model card) | no disponible (dato truncado en la model card) |
| Total | 874/1050 | 887/1050 |

Rendimiento en RTX 3060 Ti: aproximadamente 1.400 visitas por segundo para el AoM frente a aproximadamente 2.100 para Arkonium 0.9.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 44,47 millones de parametros en precision completa (FP32) el modelo ocupa aproximadamente 178 MB de pesos, mas overhead de activaciones y busqueda MCTS.
- GPU de entrenamiento documentada: una RTX 3060 Ti (entrenamiento de especialistas en aproximadamente 1,6 horas).
- GPU recomendadas: cualquier GPU con suficiente VRAM para los pesos y el arbol de busqueda; se documento funcionamiento en RTX 3060 Ti. Para mayor throughput, GPUs de gama alta (A100, H100, RTX 4090) escalarian el numero de visitas por segundo.
- Cabe en GPU de consumo: si, se entreno y evaluo en una RTX 3060 Ti.
- Opciones de despliegue: el modelo se distribuye como pesos PyTorch y se integra como motor UCI; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de ajedrez).
- Latencia y throughput: aproximadamente 1.400 visitas por segundo en RTX 3060 Ti con tres partidas compartiendo GPU; el modelo base alcanza aproximadamente 2.100 visitas por segundo en el mismo hardware. El AoM requiere aproximadamente 1,5 veces el computo por posicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rating estimado (UCI_Elo, 0,5 s) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arkonium-AoM 0.9 | 44,47 M (25,23 M tronco + 19,24 M especialistas) | no aplica | aprox. 2780 (estimado) | Apache 2.0 | Hugging Face (Convergent-ch/Arkonium-AoM-0.9) |
| Arkonium 0.9 | no disponible (tronco de 20 bloques x 256 canales) | no aplica | 2910 (medido) | no disponible en la informacion | Hugging Face (Convergent-ch/Arkonium-0.9) |
| Stockfish 18 | no disponible (motor clasico, no neuronal) | no aplica | escala de referencia `UCI_Elo` | no disponible en la informacion | Referencia de medida en la model card |

No se dispone de datos de otros motores neuronales comparables (por ejemplo, Leela Chess Zero o variantes de AlphaZero) en la informacion proporcionada.

## Limitaciones y advertencias

- El rating de aproximadamente 2780 es una estimacion derivada del enfrentamiento a 0,5 s contra Arkonium 0.9, no una medida directa contra Stockfish; la escala es `UCI_Elo` de Stockfish en un hilo y no es un rating FIDE.
- A igualdad de tiempo de pensamiento, el modelo es claramente mas debil que Arkonium 0.9 (18:42 a 0,5 s por movimiento) porque necesita aproximadamente 1,5 veces mas computo por posicion.
- A igualdad de numero de visitas de busqueda, el rendimiento es practicamente identico al modelo base (29,5:30,5 en 60 partidas), con diferencias dentro del intervalo de confianza.
- Las mejoras en posiciones retenidas son marginales (Top-1 de 51,90 % frente a 51,82 %; MSE de 0,0385 frente a 0,0387); los especialistas aprenden de los mismos datos que el tronco ya vio.
- El dato de puzzles para la banda 1200-1599 esta truncado en la model card; no se dispone del desglose completo por banda.
- En el enfrentamiento a 0,5 s, tres partidas compartian GPU, lo que penaliza mas al AoM que al modelo base; la diferencia real en una GPU dedicada a una sola partida seria probablemente menor.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no es un modelo de lenguaje; su ambito es exclusivamente el ajedrez.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantias ni soporte; el modelo se distribuye "tal cual".
- No se documentan formatos de cuantizacion ni integraciones con runtimes de inferencia estandar, lo que puede limitar el despliegue fuera de PyTorch.
- El dataset de entrenamiento es CC0 (Lichess), pero las evaluaciones de Stockfish pueden introducir sesgos propios del motor de referencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-AoM-0.9
- Modelo base Arkonium 0.9: https://huggingface.co/Convergent-ch/Arkonium-0.9
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
