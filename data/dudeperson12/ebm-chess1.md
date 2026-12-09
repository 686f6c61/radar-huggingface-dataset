# DudePerson12/EBM-Chess1

## Resumen

EBM-Chess1 es un modelo experimental de ajedrez basado en energía condicional (conditional energy-based model) desarrollado por el usuario DudePerson12. Se trata de una red neuronal convolucional residual de tan solo 313.703 parámetros que asigna una puntuación (energía negativa) a cada movimiento legal de una posición dada, seleccionando en inferencia el movimiento de menor energía. No ejecuta Stockfish ni realiza búsqueda anticipada durante la inferencia; la legalidad de los movimientos se valida con la librería python-chess.

El modelo resuelve el problema de predicción de movimientos de ajedrez mediante imitación supervisada sobre partidas de Lichess y un posterior ajuste con preferencias clasificadas por motor. Es relevante como ejemplo de modelo extremadamente compacto (menos de 0,32 millones de parámetros) que puede ejecutarse íntegramente en CPU y que demuestra un pipeline de entrenamiento reproducible en hardware consumer (dos GPU Tesla T4 de Kaggle en unos 4 minutos y 30 segundos tras la preparación de datos).

El repositorio incluye dos checkpoints: `model.safetensors.index.json`, que es la imitación escalada recomendada (6.000 actualizaciones nuevas), y `scaled-energy.safetensors.index.json`, resultado de 2.340 actualizaciones adicionales de policy-gradient con preferencias contextuales clasificadas por Stockfish y 260 actualizaciones de replay. La model card indica que el primero es el más sólido en la evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual condicional con cabeza de energía por movimiento (energy-based model) |
| Parametros totales | 313.703 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada: representación de tablero y movimiento candidato) |
| Tipos de cuantizacion | No disponible (pesos en safetensors sin pérdida; no se documentan cuantizaciones) |
| Idiomas soportados | No aplica (dominio ajedrez) |
| Licencia | No disponible |
| Formato de pesos | safetensors con shards e index.json |
| Libreria | PyTorch |
| Tamano del repo | 0,0 GB (aproximado) |

## Arquitectura y entrenamiento

La arquitectura consiste en una CNN residual pequeña que recibe como entrada una representación del tablero junto con cada movimiento legal candidato y devuelve una puntuación de energía. La inferencia selecciona el movimiento con menor energía entre los legales, sin búsqueda ni look-ahead. La validación de legalidad se delega a python-chess.

El entrenamiento combina varias fases. La fase de imitación escalada utilizó 663.762 posiciones supervisadas y continuó desde una ejecución previa de 2.200 actualizaciones. Además, se empleó un pool de 63.932 posiciones clasificadas por motor (55.000 entradas de Lichess Cloud Evaluation y 8.932 posiciones frescas generadas con Stockfish 17.1 a Skill Level 20 y 24.000 nodos por búsqueda). El objetivo de ranking por energía solo usa candidatos con puntuación de motor. Las actualizaciones de policy-gradient utilizan recompensas precalculadas por candidato y no son self-play de partidas completas. Los datos de partidas y puzzles provienen de Lichess Open Database (CC0) y los libros de aperturas de Lichess (CC0); se ingirieron 2.486 posiciones antes de errores de cierre de stream en las cinco fuentes.

## Capacidades

- Predicción de movimientos legales de ajedrez a partir de una posición dada, eligiendo el de menor energía.
- Imitación de movimientos humanos: 36,92 % de coincidencia con movimientos humanos en 1.200 posiciones retenidas (checkpoint recomendado).
- Resolución del primer movimiento de puzzles: 56,08 % de acierto en 1.200 puzzles (solo primer movimiento, no solución completa).
- Coincidencia con movimientos de Stockfish: 67 de 144 posiciones en la evaluación publicada.
- Inferencia en CPU sin dependencia de motores externos ni búsqueda.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.
- No dispone de modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- Análisis de partidas y estudio de patrones humanos: el modelo predice el movimiento más probable de un jugador humano en una posición, útil para comparar la elección real con la predicción y detectar desviaciones de estilo.
- Generación de movimientos en entornos de bajo recursos: al ejecutarse en CPU con 313.703 parámetros, puede integrarse en aplicaciones móviles o embebidas para sugerir jugadas sin motor de búsqueda.
- Filtrado previo de candidatos en pipelines de ajedrez: puede usarse como generador de un subconjunto de movimientos plausibles que luego un motor de búsqueda evalúe con más profundidad.
- Docencia y divulgación de IA: su tamaño reducido y su pipeline reproducible (dos T4, ~4 min 30 s) lo hacen adecuado para talleres sobre modelos basados en energía y entrenamiento supervisado.
- Investigación en modelos de energía: sirve como banco de pruebas para estudiar objetivos de ranking, policy-gradient con recompensas precalculadas y comparación entre imitación y preferencia.
- Evaluación comparativa de checkpoints: permite reproducir la tabla de evaluación de la model card (coincidencia humana, puzzles, coincidencia con Stockfish, pérdida de puntuación) sobre posiciones retenidas.
- Prototipado de agentes de ajedrez sin Stockfish: para demos donde no se permite empaquetar un motor, el modelo ofrece una política puramente neuronal.

## Benchmarks y rendimiento

Datos publicados en la model card sobre posiciones retenidas (mismas para los tres checkpoints; mayor es mejor en las tres primeras columnas, menor es mejor en pérdida de puntuación):

| Checkpoint | Coincidencia movimiento humano (1.200) | Primer movimiento de puzzle (1.200) | Coincidencia con Stockfish (144) | Pérdida media de puntuación Stockfish (escala cp) |
|---|---:|---:|---:|---:|
| Checkpoint inicial | 34,25 % | 38,25 % | 54/144 | 606,67 |
| Imitación escalada (recomendado) | 36,92 % | 56,08 % | 67/144 | 433,56 |
| Imitación escalada + ranking por energía | 28,17 % | 53,83 % | 53/144 | 512,88 |

Enfrentamiento directo del checkpoint recomendado contra Stockfish 17.1 a Skill Level 0, 16.000 nodos por movimiento, un hilo de motor y 180 ply tras la apertura inicial: 3 victorias, 6 derrotas, 1 tablas y 2 partidas sin terminar. Las partidas sin terminar no cuentan como tablas. La model card advierte que es un enfrentamiento pequeño y no una estimación de Elo ni una afirmación de paridad con Stockfish a plena fuerza. Las comprobaciones de motor usaron Stockfish 17.1 con 60.000 nodos por búsqueda y la pérdida de puntuación emplea valores centipeón sintéticos para posiciones de mate.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente despreciable; el modelo tiene 313.703 parámetros (del orden de 1,2 MB en fp32), por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Para reentrenamiento se usaron dos Tesla T4 de Kaggle con gradientes sincronizados.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos MB libres (GTX 1050, RTX 3060, RTX 4090, etc.), aunque no es necesario.
- Opciones de despliegue: módulo Python incluido (`ebm_chess`) con PyTorch, numpy, python-chess y safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numérica; la model card indica que entrenamiento y evaluación tras la preparación de datos tardaron unos 4 min 30 s en dos T4, y advierte que las evaluaciones de motor y los cálculos en GPU pueden variar entre ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EBM-Chess1 | 313.703 | No aplica | Energy-based CNN, sin búsqueda | No disponible | Hugging Face (DudePerson12/EBM-Chess1) |
| Stockfish 17.1 | No disponible (motor clásico) | No aplica | Búsqueda alfa-beta con evaluación clásica/red | GPLv3 (tipica de Stockfish) | GitHub oficial |
| Leela Chess Zero | No disponible en esta informacion | No aplica | Red neuronal + MCTS | GPLv3 (tipica) | Sitio oficial de Lc0 |

No se dispone de datos comparativos de benchmarks entre EBM-Chess1 y estos motores en la información proporcionada; la única comparación publicada es el enfrentamiento directo descrito en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo prioriza la predicción de un único movimiento y puede cometer errores materiales y repetir posiciones.
- No es un sustituto de un motor basado en búsqueda; no realiza look-ahead durante la inferencia.
- La precisión en puzzles mide solo el primer movimiento, no la solución completa.
- El enfrentamiento contra Stockfish es pequeño (3-6-1 con 2 sin terminar) y no constituye una estimación de Elo.
- Posible solapamiento con aperturas históricas vistas por el checkpoint inicial; las tablas de test exactas se excluyeron de los pools de entrenamiento, pero la model card reconoce que el solapamiento con aperturas históricas es posible.
- Las evaluaciones de motor y los cálculos en GPU pueden variar entre ejecuciones.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No se documentan sesgos específicos, pero al entrenar sobre partidas de Lichess puede heredar sesgos de estilo y nivel de los jugadores de esa plataforma.
- Riesgo de alucinación en el sentido de movimientos legales pero estratégicamente malos; la legalidad se garantiza vía python-chess, no la calidad.

## Enlaces

- Hugging Face: https://huggingface.co/DudePerson12/EBM-Chess1
- Lichess Open Database: https://database.lichess.org/
- Lichess chess openings (GitHub): https://github.com/lichess-org/chess-openings
- Stockfish 17.1 (release): https://github.com/official-stockfish/Stockfish/releases/tag/sf_17.1
- Resultados del enfrentamiento: match-results.json (en el repositorio del modelo)
- Repeticiones PGN: EBM-Chess1-vs-Stockfish-0.pgn (en el repositorio del modelo)
