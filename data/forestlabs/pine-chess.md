# ForestLabs/Pine-Chess

## Resumen

Pine-Chess es un motor de ajedrez basado en aprendizaje supervisado que sustituye las redes neuronales habituales (MLP, RNN, transformers) por bosques aleatorios de árboles de decisión. Lo desarrolla ForestLabs y se distribuye en Hugging Face bajo licencia Apache 2.0, con la librería `scikit-learn` como dependencia principal. El modelo consta de dos bosques: un Policy Forest de 160 árboles que puntúa cada movimiento legal y un Value Forest de 80 árboles que evalúa la posición resultante.

La propuesta es relevante por su enfoque poco convencional: en lugar de entrenar redes profundas sobre millones de partidas, utiliza árboles de decisión entrenados de forma supervisada sobre pares `(estado, acción)` extraídos de 1.500 partidas de Lichess con jugadores de 2000+ Elo. El sistema combina los bosques con búsqueda MiniMax de 2 capas y quiescencia de profundidad 4, alcanzando un Elo estimado de 1.448 (IC 95%: 1.353–1.536) frente a Stockfish 19 calibrado.

El repositorio ocupa 0,7 GB e incluye los pesos en formato pickle comprimido, representaciones textuales de los árboles y scripts de inferencia y juego. No es un modelo de lenguaje: no procesa texto ni tiene ventana de contexto en el sentido habitual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForestClassifier (scikit-learn) con búsqueda MiniMax 2-ply y quiescencia depth-4 |
| Parametros totales | No aplica en el sentido de redes neuronales; ~2,1M nodos en el Policy Forest y 481k nodos en el Value Forest |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen como pickle comprimido y como texto plano de reglas if/else |
| Idiomas soportados | No disponible (no procesa lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | `chess_forest.pkl` y `chess_value_forest.pkl` (pickle comprimido), más `policy_forest_ifelse.txt` y `value_forest_ifelse.txt` (árboles en texto), y `py_shards/` en Python ejecutable |

## Arquitectura y entrenamiento

Pine-Chess se compone de dos bosques aleatorios de clasificación. El Policy Forest tiene profundidad máxima 20, mínimo de 4 muestras por hoja, ~2,1M nodos totales y 50 características de entrada; su salida es la probabilidad de que el movimiento forme parte de una partida ganada por jugadores de 2000+ Elo. El Value Forest tiene profundidad máxima 16, mínimo de 5 muestras por hoja, 481k nodos y 28 características; su salida es la probabilidad de que el bando propio gane. La política se refuerza con búsqueda MiniMax de 2 capas y una búsqueda de quiescencia de profundidad 4 con penalización por piezas colgadas.

El entrenamiento es puramente supervisado sobre 1.500 partidas de Lichess con jugadores de 2000+ Elo. No se menciona RLHF, DPO ni ajuste por refuerzo. Las ablaciones publicadas muestran que los bosques aportan +382 Elo frente a la misma búsqueda sin árboles (solo ordenación MVV-LVA) en 20 partidas: 18 victorias, 0 tablas y 2 derrotas (90,0%). La progresión de componentes frente a Stockfish 19 va de ~938 Elo (0-ply) a ~1.266 (2-ply con Value Forest) y ~1.448 tras añadir quiescencia de capturas y penalización por piezas colgadas.

## Capacidades

- Juego de ajedrez completo: genera movimientos legales y evalúa posiciones.
- Búsqueda MiniMax de 2 capas con quiescencia de profundidad 4.
- Ordenación de movimientos mediante el Policy Forest y evaluación posicional mediante el Value Forest.
- Interfaz de juego interactivo con tablero HTML (`board.html` y `play_a_game.py`).
- Inferencia programática mediante `infer.py` y extracción de características en `features.py`.
- Representación interpretable: los árboles pueden inspeccionarse como reglas if/else en texto plano.
- Sin soporte de tool calling, agentes, visión, audio ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Motor de ajedrez educativo: al estar los árboles en texto plano (`policy_forest_ifelse.txt`), se puede inspeccionar cómo decide cada movimiento, lo que resulta útil para enseñar sistemas expertos y aprendizaje supervisado.
- Benchmark de métodos no neuronales en ajedrez: sirve como línea base reproducible para comparar bosques aleatorios frente a redes neuronales o transformers en tareas de decisión secuencial.
- Análisis de partidas amateur: el Value Forest puede puntuar posiciones intermedias y señalar momentos críticos en partidas de jugadores de nivel intermedio.
- Prototipado rápido sin GPU: al ejecutarse con scikit-learn sobre CPU, permite desplegar un oponente de ~1.450 Elo en entornos sin aceleración hardware.
- Investigación en interpretabilidad: la estructura de árboles permite analizar qué características (50 en política, 28 en valor) dominan las decisiones en aperturas, medio juego y finales.
- Integración en pipelines de datos de ajedrez: el script de inferencia puede procesar posiciones en lote para etiquetar o filtrar partidas en bases de datos.
- Desarrollo de variantes y experimentos: el código de extracción de características (`features.py`) facilita añadir nuevas features y reentrenar los bosques.

## Benchmarks y rendimiento

Evaluación sobre 60 partidas contra Stockfish 19 calibrado (`UCI_LimitStrength = true`, alternando blancas y negras):

| Stockfish UCI_Elo | Partidas | Victorias | Tablas | Derrotas | Puntuación | Elo estimado |
|---|---:|---:|---:|---:|---:|---:|
| 1320 | 20 | 16 | 1 | 3 | 82,5% | 1.589 |
| 1500 | 20 | 5 | 1 | 14 | 27,5% | 1.332 |
| 1700 | 20 | 0 | 6 | 14 | 15,0% | 1.399 |
| Pooled | 60 | 21 | 8 | 31 | 41,7% | 1.448 (IC 95%: 1.353–1.536) |

Ablación frente a la misma búsqueda sin árboles (20 partidas, 10 aperturas estándar desde ambos colores):

| Enfrentamiento | Partidas | V | D | L | Puntuación | Ganancia Elo |
|---|---:|---:|---:|---:|---:|---:|
| Pine-Chess vs. No-Trees (2-ply + quiescencia) | 20 | 18 | 0 | 2 | 90,0% | +382 |

Progresión de componentes frente a Stockfish 19:

| Versión | SF 1320 | SF 1500 | SF 1700 | Elo estimado |
|---|---:|---:|---:|---:|
| 0-ply Policy Forest | 1-0-9 (10%) | — | — | ~938 |
| 2-ply Policy Forest | 2-2-6 (30%) | 0-1-9 (5%) | — | ~1.100–1.173 |
| 2-ply Policy + Value Forests | 1-2-7 (20%) | 3-1-6 (35%) | 0-1-9 (5%) | ~1.266 |
| + Quiescencia de capturas y penalización por piezas colgadas (60 partidas) | 16-1-3 (82,5%) | 5-1-14 (27,5%) | 0-6-14 (15,0%) | ~1.448 |

## Requisitos de hardware

- Inferencia sobre CPU: el modelo usa scikit-learn y no requiere GPU. El repositorio ocupa 0,7 GB en disco, principalmente por los árboles comprimidos y las representaciones en texto.
- Memoria RAM: no se especifica en la documentación; el tamaño del repositorio sugiere que unos pocos GB de RAM son suficientes para cargar ambos bosques.
- GPU recomendadas: no aplica; no hay dependencia de CUDA.
- Cabe en cualquier equipo consumer: portátiles y equipos de escritorio sin GPU dedicada pueden ejecutarlo.
- Opciones de despliegue: ejecución directa con Python (`play_a_game.py`, `infer.py`) o uso de `py_shards/` sin dependencias (con arranque más lento).
- Latencia y throughput: no disponibles en la documentación. La búsqueda 2-ply con quiescencia depth-4 implica recorrer el árbol de movimientos, por lo que la latencia por jugada será mayor que la de una evaluación puramente estática.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros motores de ajedrez basados en árboles de decisión en la documentación del modelo. Como referencia indirecta, la model card compara frente a Stockfish 19 calibrado en distintos niveles (1320, 1500 y 1700 UCI_Elo), con el resultado agregado de ~1.448 Elo estimado.

| Modelo | Enfoque | Elo estimado | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Pine-Chess | RandomForest + MiniMax 2-ply + quiescencia | ~1.448 | Apache 2.0 | Hugging Face |
| Stockfish 19 (UCI_Elo 1500) | Motor clásico con búsqueda alfa-beta | 1.500 (calibrado) | GPL-3.0 | Oficial |
| Stockfish 19 (UCI_Elo 1700) | Motor clásico con búsqueda alfa-beta | 1.700 (calibrado) | GPL-3.0 | Oficial |

No se dispone de datos de otros motores basados en bosques aleatorios o métodos no neuronales para una comparativa más amplia.

## Limitaciones y advertencias

- Fuerza limitada: ~1.448 Elo estimado con un intervalo de confianza amplio (1.353–1.536) y solo 60 partidas evaluadas, lo que implica alta incertidumbre estadística.
- Entrenado solo con 1.500 partidas de Lichess de 2000+ Elo; la diversidad de estilos y aperturas es reducida y puede provocar sesgos hacia patrones concretos de esa muestra.
- Sin capacidades de lenguaje natural, visión, audio ni tool calling; no es un modelo generalista.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de la licencia en productos derivados.
- El formato principal de pesos es pickle (`chess_forest.pkl`), lo que introduce riesgos de seguridad al cargar archivos de terceros; se recomienda verificar integridad antes de deserializar.
- La documentación no reporta sesgos específicos ni tasas de alucinación (no aplica al no ser un modelo generativo de texto).
- La evaluación se realizó únicamente contra Stockfish 19 calibrado; no hay datos frente a otros motores ni en condiciones de torneo.
- No se especifican requisitos de RAM ni latencia por jugada, lo que dificulta planificar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ForestLabs/Pine-Chess
- Repositorio clonable: https://huggingface.co/ForestLabs/Pine-Chess (git clone)
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
