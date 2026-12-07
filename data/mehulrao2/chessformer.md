# mehulrao2/chessformer

## Resumen

ChessFormer es una familia de transformadores de ajedrez recurrentes y con conciencia geométrica, desarrollada por Mehul Rao, cuyo objetivo es ampliar la frontera de eficiencia en parámetros del ajedrez "searchless" (ajedrez sin búsqueda, en un único pase forward). El modelo resuelve el problema de jugar al ajedrez con calidad razonable sin recurrir a árboles de búsqueda tipo MCTS o Stockfish, prediciendo directamente la política de movimientos y una probabilidad de victoria a partir de la posición del tablero. Es relevante porque demuestra que arquitecturas muy pequeñas (898K y 8,93M parámetros) pueden alcanzar niveles de aficionado sólido en benchmarks estandarizados, abriendo la puerta a inferencia en CPU y navegador.

La arquitectura combina un núcleo recurrente con supervisión por bucle ("deep loop supervision"), codificación exacta de 64 tokens por tablero, una capa geométrica sin parámetros aprendidos (RayGeometry) y convoluciones depthwise adaptadas al tablero 8×8. Se distribuyen dos checkpoints: ChessFormer-898K (898.102 parámetros, 1,81 MB en bf16) y ChessFormer-8.93M (8.929.998 parámetros, 17,88 MB en bf16). Ambos se entrenaron con pools de posiciones libres de fuga de los puzzles de evaluación.

La licencia es MIT, lo que permite uso comercial sin restricciones prácticas. El modelo no es un LLM ni procesa lenguaje natural: es un modelo específico de ajedrez que consume una codificación del tablero y produce logits de política sobre casillas legales más un logit de valor. Por tanto, sus "idiomas soportados" no aplican en el sentido habitual y se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer recurrente con núcleo en bucle, RayGeometry sin parámetros, conv depthwise 5×5 knight+king, atención GAB con sesgo relativo 2D |
| Parametros totales | 898.102 (variante 898K) / 8.929.998 (variante 8.93M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 64 tokens (un tablero codificado como 64 casillas) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 y safetensors) |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

ChessFormer emplea una codificación exacta de 64 tokens, donde los derechos de enroque y el estado de captura al paso se fusionan por broadcast en los 64 embeddings de casilla. La capa RayGeometry no tiene parámetros aprendidos ni ocupa bytes en disco: un único matmul estático `[own_occ, opp_occ] @ BETWEEN[64, 4096]` calcula rayos ortogonales y diagonales libres, rayos X con un bloqueador propio o del rival, clavadas, ataques directos de pieza y seis contadores tácticos por casilla. El núcleo recurrente se itera con supervisión por paso: la variante 898K usa 4 bloques × 4 bucles (16 capas efectivas, `d=128`, 8 cabezas) con FiLM por paso, embeddings de paso, una compuerta residual ancla `x0` y una `W_ray[r]` por paso; la variante 8.93M usa 6 bloques × 2 bucles (12 capas efectivas, `d=320`, 16 cabezas). Se aplica una convolución depthwise 5×5 de caballo y rey dentro del MLP SwiGLU sobre el tablero reestructurado 8×8, cubriendo los 8 saltos de caballo y vecindades de rey/peón. La atención incorpora un sesgo condicionado al tablero (GAB) sobre un banco de plantillas compartido, tabla de desplazamiento relativo 15×15, residuales de valor ResFormer y compuerta sigmoide post-SDPA (estilo Qwen3 G1). Las cabezas son una política FP32 bilineal enriquecida (`Q·K^T` + urgencia from/to + `RayPolicyBias`) y una cabeza de valor categórica HL-Gauss de 32 bins (898K) o 64 bins (8.93M).

En cuanto a datos, la variante 898K se entrenó con 180M posiciones y la 8.93M con 80M posiciones. Todos los pools de entrenamiento fueron depurados de posiciones solapadas con los 10.000 puzzles de DeepMind y con la muestra de evaluación, mediante coincidencia exacta del tablero codificado en 66 bytes, para evitar fugas. No se detalla en la información disponible la composición exacta del dataset, el uso de RLHF/DPO ni el algoritmo de refuerzo concreto, más allá de la etiqueta `reinforcement-learning` y del pipeline declarado.

## Capacidades

- Predicción de política de movimientos legales directamente desde la posición del tablero, en un único pase forward.
- Estimación de probabilidad de victoria mediante cabeza de valor categórica HL-Gauss.
- Juego sin búsqueda (searchless) con calidad de aficionado en los benchmarks publicados.
- Integración con búsqueda externa: el repositorio incluye un MCTS en Rust (v2, 800 nodos) que eleva el rendimiento hasta ~3208-3256 Elo en el protocolo indicado.
- Juego en navegador en CPU con latencia de ~7-10 ms por movimiento.
- Soporte de self-play modelo contra modelo y de partidas humano contra modelo a través del servidor de reproducción incluido.
- Capacidades multilingües: no aplica (modelo sin procesamiento de lenguaje).
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible en el sentido de LLM; el bucle recurrente interno no equivale a razonamiento agéntico.

## Casos de uso

- Motor de ajedrez ligero en navegador: la variante 898K (1,81 MB) puede cargarse en el cliente y responder en ~7-10 ms por movimiento en CPU, lo que permite ofrecer un oponente integrado en una web sin backend ni GPU.
- Análisis de posiciones en tiempo real: la cabeza de valor y la política permiten mostrar evaluación y movimiento sugerido al instante, útil en interfaces de entrenamiento o visores de partidas.
- Entrenamiento de jugadores principiantes: un modelo de nivel aficionado con evaluación de victoria permite generar ejercicios y retroalimentación inmediata sin depender de Stockfish.
- Componente de política en pipelines de RL: al ser un modelo pequeño con safetensors y licencia MIT, puede servir como red de política inicial en experimentos de aprendizaje por refuerzo sobre ajedrez.
- Benchmark de investigación en eficiencia de parámetros: sirve como referencia reproducible para comparar arquitecturas searchless con presupuestos de parámetros muy reducidos.
- Self-play masivo para generación de datos: la variante 8.93M puede ejecutar partidas modelo contra modelo en CPU para producir datasets de posiciones etiquetadas.
- Despliegue embebido o en dispositivos de bajos recursos: el tamaño reducido en bf16 permite incluirlo en aplicaciones móviles o sistemas con memoria muy limitada.

## Benchmarks y rendimiento

| Modelo | Parametros | DeepMind 10k Puzzles | SF19 Pawn Protocol (600g) | SF19 Std Raw (100k nodos) | vs. SF 2500 (100g, 0 search) | + Rust MCTS v2 (800n) |
|---|---:|---:|---:|---:|---:|---:|
| ChessFormer-898K | 898.102 | 78,90% | 2179 ± 37 | 2293 ± 65 | 47,5% (+26 =43 -31) | 3208 ± 57 |
| ChessFormer-8.93M | 8.929.998 | 83,30% | 2284 ± 41 | 2474 ± 66 | 58,0% (+32 =52 -16) | 3256 ± 58 |

El autor advierte que las valoraciones Elo de Stockfish con `UCI_LimitStrength` están infladas por tablas en comparación con pools humanos FIDE/Lichess. Las cifras de 2179 y 2284 usan el protocolo exacto de 600 partidas a 50 ms de `d3xvn/pawn` con Stockfish 19 para comparación directa; las de 2293 y 2474 corresponden a la escalera estándar con 100k nodos. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible, ya que no aplican a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos casos; los pesos en bf16 ocupan 1,81 MB (898K) y 17,88 MB (8.93M), por lo que la memoria dominante es la del runtime y el tablero.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas e incluso CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales, y también en CPU.
- Opciones de despliegue: paquete Python `chessformer` (instalación vía `pip install -e .` desde el repositorio), servidor de reproducción en navegador (`scripts/play.py`) y MCTS en Rust para búsqueda. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: ~7-10 ms por movimiento en CPU en el navegador según la model card; no se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ChessFormer-898K | 898.102 | 64 tokens (tablero) | Searchless, recurrente, geometría exacta | MIT | Hugging Face + GitHub |
| ChessFormer-8.93M | 8.929.998 | 64 tokens (tablero) | Searchless, recurrente, geometría exacta | MIT | Hugging Face + GitHub |
| d3xvn/pawn | no disponible en la información | no disponible | Motor de ajedrez de referencia usado en la evaluación | no disponible | Referenciado en la model card |
| Stockfish 19 (con `UCI_LimitStrength`) | no aplica (motor clásico) | no aplica | Búsqueda alfa-beta | GPL | Uso extendido como referencia |

La comparación se limita a los modelos citados en la propia model card. No se dispone de datos de otros transformadores de ajedrez searchless comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de ajedrez: no procesa lenguaje natural ni admite instrucciones en texto; cualquier uso fuera del dominio del tablero no es válido.
- Nivel de juego limitado: las valoraciones de ~2179-2474 Elo en los protocolos indicados corresponden a un nivel de aficionado, no a un motor de élite; para análisis profundo sigue siendo necesario Stockfish u otros motores con búsqueda.
- Elo potencialmente inflado: el propio autor advierte que las cifras con `UCI_LimitStrength` están infladas por tablas frente a pools humanos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la política puede proponer movimientos subóptimos o perder posiciones tácticas en situaciones fuera de la distribución de entrenamiento.
- Dependencia de la codificación exacta del tablero: el uso incorrecto de `encode_board` o de las ranuras legales puede producir predicciones inválidas.
- Datos de entrenamiento no detallados: no se especifica la composición completa del dataset ni el algoritmo de refuerzo, lo que dificulta la reproducibilidad exacta.
- Sin datos de sesgo: no se han publicado análisis de sesgos, aunque el dominio acotado reduce el riesgo en comparación con LLM.
- Licencia MIT: permite uso comercial y modificación sin restricciones prácticas, pero conviene conservar el aviso de copyright.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y validación externa muy limitados; conviene verificar resultados de forma independiente antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/mehulrao2/chessformer
- Repositorio GitHub (código, scripts de entrenamiento, suite de evaluación y servidor de juego): https://github.com/mehulrao/chessformer
- Modelo de referencia en la evaluación: https://huggingface.co/d3xvn/pawn
