# Convergent-ch/Arkonium-1.6-Max

## Resumen

Arkonium 1.6-Max es una red neuronal de ajedrez desarrollada por Convergent, el modelo de mayor tamano de la familia Arkonium 1.6. No es un modelo de lenguaje: es un motor de ajedrez neuronal que combina una ResNet con atencion en la cabeza de politica y una busqueda PUCT Monte Carlo tree search. Cuenta con 58,3 millones de parametros y fue entrenado desde cero (inicializacion aleatoria) sobre 437 millones de posiciones de Lichess anotadas con evaluaciones de Stockfish.

El modelo resuelve el problema de la evaluacion y seleccion de jugadas en ajedrez: dado un tablero, predice una distribucion sobre 4.168 movimientos legales (incluidas las subpromociones) y un valor escalar que representa la puntuacion esperada. Es relevante porque se publica bajo licencia Apache 2.0 con pesos en safetensors, codigo de entrenamiento incluido y un motor UCI que permite integrarlo en cualquier interfaz de ajedrez, ademas de superar a su predecesor Arkonium 0.9 en precision de jugada y error de valor.

La arquitectura es una ResNet con bloques squeeze-and-excitation de 30 bloques por 320 canales, 18 planos de entrada de 8x8 desde la perspectiva del lado que mueve, y una cabeza de valor cuyo logit se transforma como `tanh(logit / 2)`. El modelo esta pensado para inferencia en GPU y se distribuye con un motor de busqueda que solapa la evaluacion en GPU con la seleccion de lotes en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con squeeze-and-excitation, 30 bloques x 320 canales; cabeza de politica con atencion from-to; cabeza de valor |
| Parametros totales | 58.311.785 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 18 planos de 8x8) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors sin cuantizar) |
| Idiomas soportados | no aplica (modelo de ajedrez, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (233 MB) |

## Arquitectura y entrenamiento

La red es una ResNet con modulos squeeze-and-excitation sobre 18 planos de entrada de 8x8 codificados desde la perspectiva del lado que mueve. La cabeza de politica emplea atencion from-to y produce 4.168 logits de movimiento, incluyendo las subpromociones. La cabeza de valor emite un logit que se interpreta como puntuacion esperada mediante `tanh(logit / 2)`. El motor asociado realiza una busqueda PUCT Monte Carlo tree search.

El entrenamiento se realizo desde inicializacion aleatoria sobre la base de datos de evaluaciones de Lichess (`Lichess/chess-position-evaluations`, CC0), excluyendo los shards 0, 6 y 13 para preservar el conjunto de test de Arkonium 0.9. Se usaron los 17 shards restantes. El objetivo de politica son los movimientos candidatos de Stockfish ponderados por sus diferencias de evaluacion; el objetivo de valor es la puntuacion esperada de la mejor linea. La ejecucion consto de 213.293 pasos de 2.048 posiciones (436,8 millones de posiciones, aproximadamente 1,2 pasadas sobre los 17 shards) en una NVIDIA B200 en 231 minutos, con AdamW (weight decay 0,01), tasa de aprendizaje 2e-3 con 1.500 pasos de calentamiento, decaimiento lineal en el ultimo 25 % de los pasos, autocast bf16 y `torch.compile`. El codigo de entrenamiento se incluye en `training/` (`max_core.py`, `modal_max.py`, `prep.py`).

## Capacidades

- Evaluacion de posiciones de ajedrez: predice la puntuacion esperada de una posicion dada.
- Seleccion de jugadas: genera una distribucion sobre 4.168 movimientos legales, incluidas subpromociones.
- Busqueda con PUCT Monte Carlo tree search integrada en el motor UCI.
- Protocolo UCI: compatible con interfaces de ajedrez estandar.
- Entrenamiento reproducible: incluye codigo de entrenamiento y preparacion de datos.
- Sin capacidades de generacion de texto, codigo, vision, audio ni tool calling.
- Sin capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Analisis de partidas con motor local: el modelo puede integrarse en interfaces UCI para analizar posiciones y sugerir jugadas, con 2.090 visitas por segundo en una RTX 3060 Ti.
- Entrenamiento de jugadores: permite revisar partidas propias y comparar la jugada elegida por el modelo con la jugada humana, usando la cabeza de politica para obtener alternativas ponderadas.
- Investigacion en ajedrez neuronal: el codigo de entrenamiento y los pesos permiten reproducir el pipeline sobre Lichess y experimentar con arquitecturas derivadas.
- Desarrollo de motores de ajedrez: sirve como red de referencia para probar mejoras de busqueda o de representacion de tablero.
- Benchmarking de hardware para inferencia de ajedrez: el modelo es un caso de prueba concreto para medir latencia y throughput de GPU en cargas de evaluacion por lotes.
- Generacion de puzzles y material didactico: con 906/1050 puzzles resueltos con 400 visitas y 679/1050 con la red sola, puede usarse para validar y clasificar problemas de ajedrez.
- Motores embebidos en aplicaciones de escritorio: con 52 visitas por segundo en CPU de 8 hilos, es viable en entornos sin GPU para analisis no critico.

## Benchmarks y rendimiento

| Metrica | Arkonium 1.6-Max | Arkonium 0.9 | Arkonium 1.6-Lite |
|---|---:|---:|---:|
| Top-1 movimiento (coincide con la mejor jugada de Stockfish) | 56,69 % | 51,82 % | 48,96 % |
| Error de valor (MSE) | 0,0268 | 0,0387 | 0,0477 |
| Entropia cruzada de politica | 1,4136 | 1,5635 | 1,6598 |
| Puzzles resueltos (400 visitas) | 906/1050 | 874/1050 | no disponible |
| Puzzles resueltos (red sola) | 679/1050 | 583/1050 | no disponible |

Resultados contra Stockfish 18 (1,5 s por jugada, una partida a la vez):

| Stockfish `UCI_Elo` | Victorias | Tablas | Derrotas | Sin terminar (limite de plies) |
|---:|---:|---:|---:|---:|
| 2800 | 7 | 1 | 1 | 3 |
| 3000 | 4 | 5 | 2 | 1 |
| 3190 | 0 | 10 | 2 | 0 |

Rating estimado: 3096 en la escala `UCI_Elo` de Stockfish 18 (intervalo del 95 %: 3034 a 3163), medido en 36 partidas. No es un rating FIDE.

Enfrentamiento directo contra Arkonium 0.9 (mismo numero de visitas): 43 a 17 (27 victorias, 32 tablas, 1 derrota), aproximadamente +161 Elo.

Progreso en posiciones reservadas (200.000 posiciones):

| Paso | Posiciones | Top-1 movimiento | Error de valor (MSE) |
|---:|---:|---:|---:|
| 26.496 | 54 M | 50,34 % | 0,0468 |
| 82.517 | 169 M | 52,58 % | 0,0393 |
| 138.244 | 283 M | 53,27 % | 0,0365 |
| 194.423 | 398 M | 55,15 % | 0,0316 |
| 213.293 (final) | 437 M | 56,69 % | 0,0268 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 233 MB en safetensors; el consumo real depende del tamano de lote del motor, no disponible con precision.
- GPU recomendadas: NVIDIA B200 para entrenamiento; RTX 3060 Ti para inferencia medida (2.090 visitas por segundo).
- Cabe en GPU de consumo: si, la RTX 3060 Ti es la referencia de las mediciones.
- Opciones de despliegue: motor UCI incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de ajedrez).
- Latencia y throughput: 2.090 visitas por segundo en RTX 3060 Ti (una partida a la vez, media de tres posiciones tras 3 s de busqueda); 52 visitas por segundo en CPU de 8 hilos; aproximadamente 1.700 visitas por segundo en las partidas de rating; 826 visitas por segundo con tres partidas compartiendo la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Top-1 movimiento | Error de valor | Licencia |
|---|---:|---|---:|---:|---|
| Arkonium 1.6-Max | 58.311.785 | ResNet SE 30x320 + PUCT MCTS | 56,69 % | 0,0268 | Apache 2.0 |
| Arkonium 0.9 | 25.234.441 | ResNet SE 20x256 + PUCT MCTS | 51,82 % | 0,0387 | Apache 2.0 |
| Arkonium 1.6-Lite | 3.655.753 | ResNet SE 10x128 + PUCT MCTS | 48,96 % | 0,0477 | Apache 2.0 |

No se dispone de comparacion con otras redes de ajedrez externas (Leela Chess Zero, Stockfish NNUE) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es mas lento que Arkonium 0.9: con el mismo tiempo de pensamiento contra Stockfish en una RTX 3060 Ti, ambos rinden de forma similar (3090 frente a 3126 en las mismas 31 partidas, diferencia no significativa). La mejora esta en la red, no en la velocidad.
- El rating de 3096 corresponde a la escala `UCI_Elo` de Stockfish 18 con un solo hilo y no es un rating FIDE; no debe compararse con ratings de jugadores humanos.
- El conjunto de test excluye los shards 0, 6 y 13 de Lichess; el rendimiento en posiciones fuera de esa distribucion no esta caracterizado.
- No se documentan sesgos ni riesgos de alucinacion en el sentido de modelos de lenguaje, pero la red puede fallar en posiciones tacticas fuera de su distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de evaluaciones de Stockfish en los datos de entrenamiento; conviene revisar las condiciones de la base de datos Lichess (CC0) y de Stockfish (GPL) si se redistribuye.
- No se especifican requisitos minimos de hardware ni soporte para cuantizacion; el rendimiento en CPU es limitado (52 visitas por segundo).
- El modelo no procesa lenguaje natural ni otros dominios: cualquier uso fuera del ajedrez no esta soportado.

## Enlaces

- Hugging Face: https://huggingface.co/Convergent-ch/Arkonium-1.6-Max
- Dataset de entrenamiento: https://huggingface.co/datasets/Lichess/chess-position-evaluations
- Codigo de entrenamiento: incluido en el repositorio, carpeta `training/` (`max_core.py`, `modal_max.py`, `prep.py`)
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
