# Lahusa/lanzenbrecher-state-value-net

## Resumen

Lanzenbrecher State Value Net es una red neuronal de evaluación de estados para el juego de mesa CATAN, desarrollada por Lahusa como parte del proyecto Lanzenbrecher, un simulador y entorno de agentes de IA para las reglas del juego base a cuatro jugadores. Dado un estado del juego, el modelo predice la probabilidad de victoria de cada uno de los cuatro jugadores y, en sus versiones más recientes, también una política sobre los movimientos legales.

El modelo no es un modelo de lenguaje: es una red de valor y política específica de dominio que se distribuye en formato ONNX y se integra en el motor de búsqueda MCTS del simulador. Se utiliza para evaluar hojas del árbol de búsqueda, para guiar la exploración mediante PUCT con la política y para puntuar movimientos en el agente voraz. Su relevancia radica en que ejemplifica el patrón de entrenamiento de agentes para juegos de información imperfecta con redes compactas y despliegue ligero.

El repositorio contiene once ficheros ONNX correspondientes a distintas ejecuciones de entrenamiento, con dos cabeceras de salida (valor y política) y varios diseños de vector de características de entrada (1965, 1764, 1609 y 1608 dimensiones). El tamaño total del repositorio es de 0,5 GB y la licencia es de todos los derechos reservados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal específica de dominio (valor y política) exportada a ONNX; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de vector fijo de 1965, 1764, 1609 o 1608 características) |
| Tipos de cuantizacion | no disponible (pesos en el grafo ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | all-rights-reserved (otros términos, enlace a LICENSE) |
| Formato de pesos | ONNX (float32 en entradas; salida de política en float16 para consultas) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, dimensiones ocultas ni función de activación). Lo que sí se documenta es la interfaz: la entrada `state` es un vector float32 sin escalar de 1965, 1764, 1609 o 1608 características según la versión, generado por el componente `StateVectorizer` de Lanzenbrecher. Las versiones con 1764 y 1608 dimensiones corresponden a prefijos del diseño de 1965, de modo que los modelos antiguos consumen las primeras características del vector nuevo.

Las salidas incluyen `logits` de forma `[batch, 4]` con un logit por jugador (sin rotar al jugador activo), sobre los que se aplica softmax para obtener probabilidades de victoria. Las versiones más recientes añaden `placements` de forma `[batch, 4, 4]` con los logits de terminar en cada posición. Las cinco ejecuciones más nuevas incorporan además una cabecera de política: una consulta `policy_query` de forma `[batch, 19 * 64]` (una consulta de 64 números por tipo de movimiento) y `policy_embeddings` de forma `[213, 64]` con los embeddings de un vocabulario compartido de 213 tokens que codifica tipos de movimiento, intersecciones, aristas, losetas, el jugador robado y los recursos dados, recibidos y descartados. El logit de un movimiento se calcula como el producto de la consulta de su tipo por la suma ponderada de los embeddings de sus tokens.

El diseño de características incluye ajustes de partida, estado de turno, información del ladrón, las 49 losetas del mapa, 54 intersecciones, 72 aristas, el banco de recursos y cartas de desarrollo, y bloques por jugador con puntos de victoria, caballeros jugados, carretera más larga, cartas, existencias de edificios y privilegios de puerto. Las características derivadas añaden producción esperada por recurso, producción bloqueada por el ladrón, tasas de comercio por puerto y viabilidad de cada construcción. No se documentan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO; el uso de MCTS con PUCT sugiere un esquema de aprendizaje por refuerzo o imitación guiada por búsqueda, pero este extremo no se confirma.

## Capacidades

- Predicción de probabilidad de victoria de cada uno de los cuatro jugadores a partir de un estado del juego base de CATAN.
- Predicción de la distribución de posiciones finales (primero a cuarto) por jugador en las versiones que exponen la salida `placements`.
- Política sobre movimientos legales en las cinco ejecuciones más recientes, con codificación tokenizada de movimientos y puntuación mediante producto consulta-embedding.
- Evaluación de hojas de árbol de búsqueda en agentes MCTS y guía de exploración mediante PUCT.
- Puntuación de movimientos en agentes voraces.
- Tratamiento de movimientos con resultado aleatorio (tirada de dados, compra de carta de desarrollo, ladrón con su robo) como un único movimiento cada uno.
- Normalización de entrada integrada en el modelo para las versiones de 1965, 1764 y 1609 características que así lo indican.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.

## Casos de uso

- Agentes de búsqueda para CATAN: integrado en el MCTS de Lanzenbrecher, el modelo evalúa estados hoja y, con la cabecera de política, guía la selección de nodos mediante PUCT, reduciendo el número de simulaciones necesarias para alcanzar una decisión de calidad.
- Agente voraz de referencia: la red de valor puntúa directamente los estados resultantes de cada movimiento legal, lo que permite construir un agente rápido sin búsqueda para pruebas de regresión del simulador.
- Evaluación automática de estrategias: al predecir la probabilidad de victoria por jugador, permite comparar políticas o heurísticas midiendo cómo evoluciona la ventaja estimada a lo largo de una partida simulada.
- Generación de datos de entrenamiento: las salidas de valor y política pueden emplearse para etiquetar estados y alimentar ciclos de aprendizaje por refuerzo o imitación dentro del propio proyecto Lanzenbrecher.
- Análisis de partidas y detección de errores: comparar la probabilidad de victoria antes y después de un movimiento permite identificar jugadas de alto impacto y revisar partidas registradas.
- Investigación en juegos de información imperfecta: el modelo sirve como banco de pruebas reproducible para estudiar el efecto de la función de valor en la eficiencia de MCTS, dado que el formato ONNX facilita la integración en otros entornos.
- Docencia y divulgación: un modelo compacto y de dominio específico que ilustra el pipeline completo de vectorización de estado, entrenamiento de valor y política, y despliegue con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,5 GB y cada fichero ONNX individual es una fracción de ese tamaño, por lo que la inferencia cabe holgadamente en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no se especifican; al tratarse de una red pequeña de inferencia por lotes, una RTX 3060 o superior es más que suficiente, y también es viable en CPU.
- Cabe en GPU consumer: sí, con margen amplio; el cuello de botella previsible es el coste de vectorizar el estado y de ejecutar el MCTS, no la red.
- Opciones de despliegue: ONNX Runtime (uso documentado en la model card), integración nativa en Lanzenbrecher mediante `Agents.Inference.StateValueNet`, y cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime con proveedor CUDA o TensorRT).
- Latencia y throughput estimados: no disponibles; dependen del lote, del hardware y de la frecuencia de evaluación dentro de la búsqueda.

## Comparativa con modelos similares

| Modelo | Dominio | Parametros | Contexto | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lanzenbrecher State Value Net | CATAN (juego base, 4 jugadores) | no disponible | vector de 1965/1764/1609/1608 características | valor, posiciones y política | all-rights-reserved | Hugging Face (ONNX) |
| Modelos de valor para ajedrez tipo Leela Chess Zero | Ajedrez | no disponible | tablero codificado | valor y política | código abierto (proyecto distinto) | repositorios públicos del proyecto |
| Redes de valor para Go tipo AlphaGo/AlphaZero | Go | no disponible | tablero codificado | valor y política | según implementación | publicaciones y reimplementaciones |

No se dispone de datos de rendimiento comparables entre estos modelos, ya que operan sobre juegos distintos y no comparten métricas. La comparación se limita a la categoría funcional (redes de valor y política para juegos de tablero con búsqueda MCTS).

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se concede permiso de uso comercial ni de redistribución salvo lo que indique el fichero LICENSE del repositorio; es imprescindible revisarlo antes de cualquier uso en producción.
- El modelo está acoplado a una versión concreta del vectorizador de Lanzenbrecher: cada fichero solo funciona con el diseño de características con el que fue entrenado, y los cambios de commit en `StateVectorizer.cs` o `state_to_vector.py` pueden invalidarlo.
- No es un modelo de lenguaje: no procesa texto libre ni mantiene conversaciones, y no admite instrucciones en lenguaje natural.
- Dominio restringido al juego base de CATAN a cuatro jugadores; no cubre expansiones, variantes ni otros números de jugadores.
- No se documentan sesgos, tasas de alucinación ni evaluación de calibración de las probabilidades de victoria; la fiabilidad de las estimaciones fuera de la distribución de estados visitados durante el entrenamiento es desconocida.
- Las probabilidades de victoria dependen de la calidad y cobertura del entrenamiento; en estados atípicos o poco representados la estimación puede ser poco fiable.
- La salida de política solo está disponible en cinco de las once ejecuciones; las demás ofrecen únicamente valor (y posiciones en algunos casos).
- No se documentan requisitos de versión de ONNX Runtime ni compatibilidad con operadores específicos; conviene validar la carga del grafo en el runtime objetivo.
- El repositorio no incluye métricas de rendimiento ni comparaciones publicadas, lo que dificulta evaluar su calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lahusa/lanzenbrecher-state-value-net
- Repositorio Lanzenbrecher: https://github.com/OfficialLahusa/Lanzenbrecher
- Ficheros de referencia citados en la model card: `Agents/Inference/StateValueNet`, `Agents/Inference/ActionEncoding.cs` (desde el commit `3f0b807`), `Agents/StateVectorizer.cs`, `DatasetProcessing/state_to_vector.py`
- Commits de referencia del diseño de características: `049bf0e` (1965), `677a9db` (1764), `486ecc6` (1608), `2671919` (1609)
