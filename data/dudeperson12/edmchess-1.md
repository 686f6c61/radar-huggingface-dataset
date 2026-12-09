# DudePerson12/EDMChess-1

## Resumen

EDMChess-1 es un modelo experimental de ajedrez desarrollado por el usuario DudePerson12 y publicado en Hugging Face. Se trata de una política de ajedrez basada en energía condicional (conditional energy-based model) de tan solo 313.703 parámetros, implementada como una pequeña CNN residual que asigna una puntuación (energía negativa) a cada movimiento legal y selecciona en inferencia el de menor energía. No ejecuta Stockfish ni realiza búsqueda durante la inferencia; la comprobación de legalidad se delega a python-chess.

El modelo no es un transformer de lenguaje ni un motor de ajedrez clásico, sino un predictor de movimientos entrenado por imitación supervisada a partir de partidas y puzles de Lichess, con una fase posterior de policy gradient sobre posiciones clasificadas por Stockfish. Su relevancia es fundamentalmente académica y experimental: demuestra que una red de menos de 400.000 parámetros puede aprender una política de ajedrez razonable en pocos minutos de entrenamiento en dos GPUs Tesla T4.

El repositorio incluye tres checkpoints (inicial, imitación escalada y escalada con ranking de energía), siendo el de imitación escalada el recomendado por el autor. La model card reporta métricas de coincidencia con movimientos humanos, resolución del primer movimiento de puzles y comparación contra Stockfish 17.1 a nivel de habilidad 0 en un match reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN residual con cabeza de energía condicional (energy-based model) |
| Parámetros totales | 313.703 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual; opera sobre posiciones de tablero) |
| Tipos de cuantización | no disponible (pesos en safetensors sin pérdida; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors (con `model.safetensors.index.json` y `scaled-energy.safetensors.index.json`) |

## Arquitectura y entrenamiento

La arquitectura es una CNN residual pequeña que recibe una representación del tablero y produce una puntuación de energía para cada movimiento legal candidato; la inferencia selecciona el movimiento de menor energía. No hay búsqueda ni look-ahead en tiempo de inferencia: la legalidad se valida con python-chess. El modelo totaliza 313.703 parámetros, lo que lo sitúa en el rango de modelos extremadamente compactos.

El entrenamiento combina imitación supervisada sobre 663.762 posiciones y un pool de 63.932 posiciones clasificadas por motor (55.000 entradas de Lichess Cloud Evaluation y 8.932 posiciones frescas de Stockfish 17.1 a Skill Level 20 con 24.000 nodos por búsqueda). La fase de policy gradient usa recompensas precalculadas por candidato, no self-play completo. El escalado se ejecutó en dos GPUs Kaggle Tesla T4 con gradientes sincronizados y tardó aproximadamente 4 minutos y 30 segundos tras la preparación de datos. El checkpoint recomendado corresponde a 6.000 actualizaciones nuevas de imitación sobre un run previo de 2.200 actualizaciones; el checkpoint `scaled-energy` añade 2.340 actualizaciones de policy gradient con ranking de Stockfish y 260 de replay.

## Capacidades

- Predicción de movimientos legales de ajedrez a partir de una posición dada, sin búsqueda ni evaluación de árbol.
- Selección de movimiento por minimización de energía entre los candidatos legales.
- Coincidencia con movimientos humanos en posiciones retenidas (36,92% en el checkpoint recomendado).
- Resolución del primer movimiento de puzles de Lichess (56,08% en el checkpoint recomendado).
- Comparación con movimientos de Stockfish 17.1 en posiciones retenidas (67 de 144 coincidencias en el checkpoint recomendado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Investigación sobre modelos basados en energía aplicados a juegos: el modelo sirve como banco de pruebas de bajo coste para estudiar cómo una cabeza de energía condicional aprende una política discreta sobre un espacio de acciones variable (movimientos legales).
- Enseñanza de pipelines de imitación supervisada en ajedrez: permite reproducir en minutos un entrenamiento completo con datasets CC0 de Lichess y comparar checkpoints con métricas concretas.
- Generación de movimientos plausibles para análisis de aperturas: al entrenarse sobre partidas de Lichess, puede emplearse para explorar continuaciones humanas típicas en posiciones concretas, siempre con validación de legalidad vía python-chess.
- Prototipado de agentes de ajedrez en entornos con recursos mínimos: al ocupar menos de 1 MB de pesos y ejecutarse en CPU, encaja en demos educativas o notebooks sin GPU.
- Evaluación comparativa de checkpoints: el repositorio incluye tres variantes y scripts (`scale.py`, `train_edm.py`) que permiten reproducir el escalado y medir el efecto del policy gradient sobre la precisión de movimientos.
- Benchmark de referencia para modelos de ajedrez de muy baja escala: útil para contrastar arquitecturas compactas frente a motores clásicos en tareas de coincidencia de movimiento, no de fuerza de juego.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre posiciones retenidas (mismas para los tres checkpoints). En las tres primeras columnas, mayor es mejor; en la última, menor es mejor.

| Checkpoint | Coincidencia con movimiento humano (1.200) | Primer movimiento de puzle (1.200) | Coincidencia con Stockfish (144) | Pérdida media de score Stockfish (escala cp) |
|---|---:|---:|---:|---:|
| Checkpoint inicial | 34,25% | 38,25% | 54/144 | 606,67 |
| Imitación escalada (recomendado) | 36,92% | 56,08% | 67/144 | 433,56 |
| Imitación escalada + ranking de energía | 28,17% | 53,83% | 53/144 | 512,88 |

El autor reporta además un match del checkpoint recomendado contra Stockfish 17.1 a Skill Level 0, 16.000 nodos por movimiento, un hilo y 180 plies tras la apertura inicial: 3 victorias, 6 derrotas, 1 tablas y 2 partidas sin terminar. El propio autor advierte que es un match pequeño y no una estimación de Elo. La precisión en puzles mide solo el primer movimiento, no la solución completa. Las evaluaciones de motor usaron Stockfish 17.1 con 60.000 nodos por búsqueda.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB de pesos; cabe holgadamente en cualquier GPU e incluso en CPU.
- GPU recomendadas: no requiere GPU; el autor documenta inferencia en CPU con `torch`, `numpy`, `python-chess` y `safetensors`. Para reentrenar, se usaron dos Tesla T4.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) y en CPU sin problemas.
- Opciones de despliegue: script Python incluido (`edm_chess.py`) con `EDMChess` y `load_weights`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles de forma explícita; el entrenamiento completo tras preparación de datos tardó unos 4 minutos y 30 segundos en dos T4, lo que sugiere una inferencia por movimiento del orden de milisegundos en CPU.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Los motores de ajedrez clásicos (Stockfish, Leela Chess Zero) y las redes neuronales de ajedrez convencionales (por ejemplo, las de AlphaZero o Leela) no son directamente comparables en parámetros ni en metodología: EDMChess-1 es un modelo basado en energía de 313.703 parámetros sin búsqueda, mientras que los motores de referencia emplean búsqueda y redes de mayor tamaño. No se han publicado comparativas formales con alternativas de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El propio autor advierte que el modelo prioriza la predicción de un único movimiento y puede cometer errores materiales y repetir jugadas; no sustituye a un motor con búsqueda.
- El match contra Stockfish 17.1 es pequeño (12 partidas, 2 sin terminar) y no constituye una estimación de Elo ni una afirmación de paridad con Stockfish a plena fuerza.
- La precisión en puzles mide solo el primer movimiento, no la solución completa, por lo que no debe interpretarse como capacidad de resolución de puzles.
- La pérdida de score usa valores sintéticos de centipawns para posiciones de mate, lo que introduce aproximaciones.
- Posible solapamiento con aperturas históricas vistas por el checkpoint inicial; el autor reconoce que la exclusión exacta de tableros de test no garantiza ausencia de solapamiento con aperturas.
- La licencia no está disponible, lo que impide confirmar condiciones de uso comercial.
- No se documentan sesgos de idioma ni de contenido porque el modelo no procesa lenguaje natural; los sesgos relevantes serían los derivados de los datos de Lichess (nivel de juego, distribución de aperturas y estilos de los jugadores).
- Riesgo de alucinación no aplica en el sentido habitual; el riesgo equivalente es la selección de movimientos legales pero débiles o ilógicos.
- El checkpoint `scaled-energy` rinde peor que el recomendado en coincidencia con humanos y con Stockfish, según los datos del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DudePerson12/EDMChess-1
- Lichess Open Database: https://database.lichess.org/
- Lichess chess openings (GitHub): https://github.com/lichess-org/chess-openings
- Stockfish 17.1 (release): https://github.com/official-stockfish/Stockfish/releases/tag/sf_17.1
