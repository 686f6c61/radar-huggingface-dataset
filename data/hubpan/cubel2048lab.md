# hubpan/cubel2048lab

## Resumen

Cubel2048lab es un repositorio de modelos de refuerzo (reinforcement learning) entrenados mediante autoaprendizaje (self-play) para jugar al juego 2048 en un tablero estándar de 4x4. Lo publica el usuario `hubpan` en Hugging Face bajo licencia MIT, con fecha de creación el 28 de diciembre de 2026. El pipeline declarado es `reinforcement-learning` y el repositorio ocupa 0,2 GB.

La model card indica que la red es un Transformer pequeño, con un token por celda, y que aprende 2048 a partir de partidas contra sí mismo. El repositorio incluye varios checkpoints organizados en carpetas por fecha y configuración: `2026-12/c120` (descrito como el mejor hasta la fecha, con 850 millones de movimientos de entrenamiento), y `2026-12/c128` y `2026-12/c129`, que corresponden a una submission a ACG 2027 con y sin las tres partes (enumeración de spawns, dual V y window Q) y checkpoints intermedios a 50, 100, 150, 450 y 600 millones de movimientos.

Es relevante ahora porque es un ejemplo reciente (diciembre de 2026) de entrenamiento por self-play de un juego de tablero con Transformer mínimo, con checkpoints intermedios que permiten estudiar la evolución del entrenamiento. La información pública es muy escasa: no hay descripción de datos de entrenamiento, benchmarks, requisitos de hardware ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer pequeño, un token por celda |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card describe una red neuronal pequeña basada en Transformer en la que cada celda del tablero 4x4 se representa como un token. No se especifica el número de capas, la dimensión oculta, el número de cabezas de atención ni el vocabulario, por lo que el detalle arquitectónico es no disponible. La tarea es jugar 2048, un juego determinista con estado discreto y recompensa de episodio.

El entrenamiento se realiza por self-play, es decir, el agente genera sus propias partidas para actualizar la política. El repositorio enumera tres carpetas con checkpoints:

- `2026-12/c120/`: descrito como el mejor hasta la fecha, con 850 millones de movimientos de entrenamiento.
- `2026-12/c128/`: destinado a una submission a ACG 2027, con checkpoints a 50, 100, 150, 450 y 600 millones de movimientos e incluyendo las tres partes enumeradas: enumeración de spawns, dual V y window Q.
- `2026-12/c129/`: también para ACG 2027, con los mismos hitos de movimientos (50, 100, 150, 450, 600 millones) pero como baseline sin esas tres partes.

No se detallan la composición del dataset, si hubo RLHF/DPO (no aplica a un juego), el algoritmo de RL empleado (por ejemplo PPO, AlphaZero-like, MCTS) ni innovaciones técnicas adicionales.

## Capacidades

- Jugar 2048 en tablero estándar 4x4 mediante política aprendida por self-play.
- Representación del tablero como secuencia de tokens (un token por celda).
- En la variante `c128` se incluyen componentes específicos: enumeración de spawns, dual V y window Q.
- No se documentan capacidades de generación de texto, código, matemáticas, visión, audio, tool calling ni agentes.
- No se documenta soporte multilingüe ni capacidades especiales más allá del juego.

## Casos de uso

- Investigación en RL mediante self-play: el repositorio permite reproducir curvas de aprendizaje usando los checkpoints intermedios de 50M a 850M de movimientos y comparar `c128` frente a `c129`.
- Estudio de representación tipo Transformer sobre estados discretos de tablero: la idea de «un token por celda» permite analizar cómo una red pequeña atiende a celdas del tablero 4x4.
- Línea base para competición ACG 2027: los checkpoints `c128` y `c129` están etiquetados como submission y baseline respectivamente, útiles como referencia de partida.
- Experimentos de ablation: comparar `c128` (con enumeración de spawns, dual V y window Q) frente a `c129` (sin ellas) a igual número de movimientos permite aislar la contribución de cada componente.
- Benchmark de algoritmos de RL: usar los hitos 50/100/150/450/600M para medir muestras de entrenamiento frente a puntuación obtenida en 2048.
- Demo de juego: integrar el checkpoint `c120` (850M de movimientos) en un entorno de 2048 para inspección cualitativa de la política.
- Reutilización en enseñanza: proyecto pequeño y con licencia MIT para prácticas de self-play y Transformer minimal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente proporciona el número de movimientos de entrenamiento (850M para `c120`; 50M, 100M, 150M, 450M y 600M para `c128` y `c129`), sin puntuaciones de 2048, tasas de victoria ni comparaciones numéricas con otros agentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 0,2 GB, pero no se especifica el tamaño por checkpoint ni el formato de pesos.
- GPU recomendadas: no disponible. Al ser una red Transformer «pequeña» en la model card, es razonable esperar que quepa en GPU consumer, pero no hay datos oficiales de VRAM ni de latencia.
- Opciones de despliegue: no disponibles (la model card no menciona vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables en la información proporcionada. No se conocen agentes públicos de 2048 con Transformer por celda dentro de los datos disponibles; alternativas clásicas (búsqueda con MCTS o heurísticas como expectimax) no son comparables en formato ni licencia.

## Limitaciones y advertencias

- La documentación pública es mínima: faltan arquitectura desglosada (capas, dimensión, cabezas), formato de pesos y datos de entrenamiento.
- No se indica el rendimiento real del agente (puntuaciones, porcentaje de partidas ganadas): no se puede validar la calidad de los checkpoints a partir de la información disponible.
- El tamaño del repositorio (0,2 GB) incluye varios checkpoints; el tamaño individual por checkpoint no está especificado.
- La licencia MIT permite uso comercial, pero no se detallan condiciones ni atribución exigida más allá de la propia licencia.
- No hay detalles sobre sesgos, alucinación o multiidioma porque el modelo está orientado exclusivamente al juego 2048 y no procesa lenguaje natural.
- No se especifican sesgos derivados del entorno de entrenamiento (por ejemplo, política de spawn del juego original), lo que puede afectar a la transferencia a variantes de 2048.

## Enlaces

- Hugging Face: https://huggingface.co/hubpan/cubel2048lab
