# gsg77/LudosMagnus

## Resumen
LudosMagnus es un transformer encoder-only de 10.306.081 parámetros desarrollado por gsg77 para jugar al ajedrez sin búsqueda arbórea (searchless chess). Entrenado localmente en Apple Silicon con MLX, predice valores de victoria derivados de Stockfish y distancias de mate con signo para cada movimiento legal, seleccionando la jugada con mayor puntuación en una sola evaluación del modelo.

El modelo emplea atención bidireccional sobre 71 tokens de entrada (64 casillas, turno, 4 derechos de enroque, captura al paso y reloj de medio movimiento) y produce una distribución sobre 32 bins de valor más 33 clases de distancia de mate por cada movimiento legal. La versión recomendada, V5 Epoch 2, alcanzó un Elo estimado de 1882 en un torneo local de 100 partidas contra Stockfish 19 con distintos niveles UCI_Elo.

Su relevancia radica en ser un caso práctico de motor de ajedrez sin búsqueda que cabe en hardware de consumo y se ejecuta íntegramente en local sin dependencias externas durante la predicción. No obstante, el repositorio es reciente (creado el 2027-01-01), no tiene descargas ni likes, y la información pública disponible es limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only con atención bidireccional |
| Parámetros totales | 10.306.081 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 71 tokens (64 casillas, turno, 4 derechos de enroque, captura al paso, reloj de medio movimiento) |
| Tipos de cuantización | Float32 (checkpoint en SafeTensors); no se documentan otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de ajedrez; idiomas no disponibles) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | SafeTensors (Float32) |

## Arquitectura y entrenamiento
LudosMagnus V5 es un transformer encoder-only de 12 bloques, 8 cabezas de atención por bloque, anchura de embedding de 256 y FFN de 1.024 con activación GELU. La representación del tablero se construye con embeddings absolutos aprendidos y sesgos relativos de posición 2D aprendidos. Los movimientos se representan mediante embeddings de casilla origen y destino más una geometría de movimiento aprendida de 73 planos. La salida de valor es una distribución sobre 32 bins por movimiento legal y la salida de mate, una distribución sobre 33 clases (sin mate detectado y distancias con signo entre ±1 y ±16+).

El entrenamiento se realizó desde pesos aleatorios con aprendizaje supervisado sobre valores de movimientos legales de ChessBench y anotaciones de distancia de mate del dataset agrupado relacionado. La función de pérdida combina entropía cruzada distribucional de valor, un término de ranking por pares y clasificación de distancia de mate; se optimizó con AdamW, batch de 32 y un learning rate inicial de 3e-4. El curriculum final de 10M de posiciones (9M de entrenamiento, 1M de validación) procesó aproximadamente 23,445M de presentaciones en total. No se documenta uso de RLHF ni DPO.

## Capacidades
- Predicción de movimientos de ajedrez legales en formato UCI sin búsqueda arbórea.
- Evaluación de posición y selección de la mejor jugada mediante una única evaluación del modelo.
- Predicción de valor de victoria en 32 bins y detección de mate con distancia con signo (33 clases).
- Uso de reglas de ajedrez mediante una librería externa para generar movimientos legales y comprobar resultados.
- Ejecución completamente local sin llamadas a servicios externos durante la predicción.
- Interfaz web local incluida en el repositorio complementario (http://127.0.0.1:8765/).
- No se documentan capacidades multilingües, tool calling, agentes, visión ni audio por ser un modelo específico de ajedrez.

## Casos de uso
- Análisis de posiciones en local: cargar un FEN y obtener el movimiento recomendado con la puntuación de valor y la detección de mate, útil para estudiar posiciones sin servicio en la nube.
- Motor de ajedrez en hardware Apple Silicon: su tamaño de 10,3M de parámetros y formato MLX permiten ejecutarlo en un Mac sin GPU dedicada para partidas de entrenamiento o práctica.
- Investigación en ajedrez sin búsqueda: reproducción y estudio de técnicas de searchless chess con un checkpoint y un pipeline de evaluación públicos en el repositorio de GitHub.
- Generación de datos de evaluación: enfrentar el modelo a Stockfish con niveles configurables para obtener estadísticas de rendimiento y comparar variantes de entrenamiento.
- Bot de ajedrez para aplicaciones locales: integrar la inferencia del modelo en una aplicación de escritorio o entorno de experimentación al no requerir conexión externa.
- Evaluación educativa de modelos transformer: analizar cómo una arquitectura encoder-only pequeña resuelve una tarea de selección de acciones sobre un espacio de movimientos legales.

## Benchmarks y rendimiento

Epoch 2 frente a Stockfish 19 en 100 partidas locales (20 por nivel UCI_Elo, colores equilibrados, aperturas emparejadas, 50 ms por movimiento de Stockfish):

| Nivel Stockfish | Victorias | Tablas | Derrotas |
|---:|---:|---:|---:|
| 1320 | 20 | 0 | 0 |
| 1500 | 13 | 6 | 1 |
| 1600 | 17 | 3 | 0 |
| 1800 | 6 | 9 | 5 |
| 2000 | 4 | 8 | 8 |
| **Total** | **60** | **26** | **14** |

Elo estimado: 1882 (IC aproximado al 95%: 1793–1972). Una repetición anterior con límite de jugadas estimó 1819 con tres partidas sin terminar.

Epoch 1 frente a Epoch 2: 200 partidas directas desde 100 aperturas emparejadas, colores equilibrados y sin búsqueda. Resultado: 58 victorias, 30 derrotas y 112 tablas (57% de puntuación); diferencia estimada de Elo de +49 (intervalo por bootstrap emparejado de +19 a +78).

Evaluación en 1M de tableros reservados: la métrica de coincidencia con el mejor movimiento (contando empates) fue del 49,83% en Epoch 1 y del 49,83% en Epoch 2 según la información disponible, donde el dato de Epoch 2 está truncado en la model card.

## Requisitos de hardware
- VRAM estimada: el checkpoint pesa aproximadamente 39 MiB en Float32, por lo que el modelo cabe en memoria unificada de cualquier Apple Silicon moderno; no se documenta consumo de memoria durante inferencia.
- GPU recomendadas: diseñado y probado en Apple Silicon con MLX; no se documentan pruebas en GPU NVIDIA como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: sí, al ser un modelo de 10,3M de parámetros cabe en cualquier GPU de consumo y en Apple Silicon.
- Opciones de despliegue: MLX (Python 3.15.3, mlx==0.32.5, python-chess==1.999), descarga de pesos vía huggingface_hub, script ludosmagnus.py y servidor web local play.py. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares
No se dispone de modelos comparables documentados en la información proporcionada, ya que los referentes habituales de ajedrez sin búsqueda (como redes transformadoras de ajedrez de mayor escala) no aparecen con specs verificables en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LudosMagnus V5 Epoch 2 | 10.306.081 | 71 tokens (tablero) | Elo estimado 1882 (partidas locales) | CC-BY-4.0 | Hugging Face + GitHub |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un modelo específico de ajedrez sin capacidades generales de texto, código, visión ni diálogo.
- No incorpora búsqueda arbórea ni historial de partida; la calidad depende exclusivamente de una única evaluación del tablero y de las reglas externas.
- El Elo de 1882 es una estimación interna de partidas contra Stockfish y no constituye una calificación humana formal.
- Los datos de entrenamiento carecen de IDs de partida, por lo que posiciones relacionadas pueden permanecer correlacionadas en los splits de evaluación.
- Algunas métricas de la model card se presentan como métricas de desarrollo y no como envíos oficiales a benchmarks; el dato de coincidencia con el mejor movimiento en 1M de tableros aparece truncado para Epoch 2.
- Riesgo de errores tácticos y alucinación de movimientos no legales mitigado parcialmente por la validación con una librería de reglas, pero no se detalla el mecanismo ante fallos.
- No se han documentado sesgos de idioma porque el modelo no trabaja con texto natural; el sesgo relevante es el estilístico de ajedrez derivado de ChessBench y de las anotaciones de mate.
- Uso comercial permitido con atribución (CC-BY-4.0), pero sin garantías ni pruebas de robustez en producción; el repositorio no tiene descargas ni validaciones externas.

## Enlaces
- Hugging Face: https://huggingface.co/gsg77/LudosMagnus
- Repositorio GitHub complementario: https://github.com/Gill87/LudosMagnus
- Dataset citado: https://huggingface.co/datasets/Ramora0/chess-av-mates
- Paper arXiv citado: https://arxiv.org/abs/2402.04494
- Paper arXiv citado: https://arxiv.org/abs/2409.12272
