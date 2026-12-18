# d3xvn/pawn

## Resumen

Pawn es un transformer de ajedrez de 0,94 millones de parámetros desarrollado por d3xvn que juega sin búsqueda: un único forward pass por movimiento, sin árbol de búsqueda ni lookahead. Resuelve el 74,6% del conjunto de 10.000 puzles de DeepMind, frente al 85,5% del modelo searchless de DeepMind de 9M de parámetros, y juega a una fuerza estimada de unos 2000 Elo. Fue entrenado desde cero en un único MacBook (M4 Pro) en unas 10 horas, usando evaluaciones de Stockfish procedentes de la base de datos pública de evaluaciones de Lichess.

El interés del modelo reside en su relación capacidad/tamaño: con menos de un millón de parámetros y sin búsqueda, supera a redes Lc0 de hasta 7,3M de parámetros en partidas cara a cara (57% de puntuación contra Lc0 11258-128x10-se) y a Maia-1900 (91%). Es un caso de estudio sobre cuánta fuerza de ajedrez puede comprimirse en un transformer diminuto cuando la tarea se formula como predicción directa de movimiento sobre la posición actual.

El modelo se distribuye en formato MLX para ejecución local en dispositivos Apple y dispone de una demo jugable en navegador. Incluye un modo opcional de búsqueda PUCT estilo AlphaZero/Lc0 que eleva la tasa de resolución de puzles hasta el 95,0% con 256 nodos por movimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (searchless chess, predicción directa de movimiento) |
| Parametros totales | 0,94M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada = posición actual, sin historial de partida) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (dominio ajedrecístico, no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | MLX (librería `mlx`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Pawn es un transformer "searchless" en la línea del trabajo de DeepMind (arXiv:2402.04494): recibe una representación de la posición actual de ajedrez y produce directamente una distribución sobre movimientos (cabeza de política) y una evaluación de la posición (cabeza de valor), sin realizar búsqueda en árbol. La cabeza de movimiento puntúa pares casilla-origen/casilla-destino, lo que implica que las promociones siempre se resuelven como promoción a dama (las subpromociones comparten ranura con la promoción a dama). El modelo no dispone de historial de partida: solo ve la posición actual, por lo que no puede detectar repeticiones ni la regla de las cincuenta jugadas.

El entrenamiento se realizó desde cero en un MacBook M4 Pro durante aproximadamente 10 horas, utilizando evaluaciones de Stockfish extraídas de la base de datos pública de evaluaciones de Lichess. Todas las posiciones del conjunto de puzles de DeepMind fueron eliminadas de los datos de entrenamiento, y la evaluación sigue exactamente el protocolo de DeepMind (reproducir la línea de solución completa, contando también cualquier movimiento de jaque mate como válido). El modelo incluye además un modo opcional de búsqueda PUCT estilo AlphaZero/Lc0 (`pawn/search.py`) en el que la cabeza de política propone movimientos y la cabeza de valor puntúa las posiciones alcanzadas.

## Capacidades

- Predicción directa de movimiento en ajedrez sin búsqueda (1 nodo por movimiento).
- Evaluación de posición mediante cabeza de valor.
- Resolución de puzles tácticos: 74,6% en el conjunto DeepMind de 10.000 puzles en modo searchless.
- Modo opcional de búsqueda PUCT con número de nodos configurable (16, 64, 256 nodos por movimiento).
- Filtro opcional `--avoid-repetition` que evita movimientos que repiten posición cuando la cabeza de valor considera que la posición es ganadora.
- Ejecución local en dispositivo mediante MLX y demo jugable en navegador.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües: es un modelo específico de ajedrez.

## Casos de uso

- Motor de ajedrez embebido en aplicaciones locales: al ocupar menos de 1M de parámetros y ejecutarse con MLX, puede integrarse en apps de escritorio o móviles Apple para ofrecer un oponente de nivel club (~2000 Elo estimado) sin dependencia de servidor.
- Demo interactiva en navegador: el modelo corre localmente en el dispositivo del usuario, lo que permite partidas contra la IA sin enviar datos a la nube ni incurrir en costes de inferencia.
- Análisis táctico de puzles: con el modo de búsqueda a 64 o 256 nodos por movimiento alcanza el 90,0% y el 95,0% de resolución en el conjunto DeepMind, útil para generar pistas o soluciones en plataformas de entrenamiento.
- Investigación sobre modelos searchless: sirve como referencia reproducible y de bajo coste (entrenamiento en 10 horas en un portátil) para estudiar cuánta fuerza se obtiene sin búsqueda y cómo escala con el tamaño.
- Benchmarking de motores pequeños: sus partidas cara a cara contra Maia y redes Lc0 (con protocolo documentado en `results/`) permiten comparar métodos de entrenamiento a igualdad de condiciones.
- Generación de movimientos en pipelines de análisis por lotes: al requerir un único forward pass por movimiento, es adecuado para procesar grandes volúmenes de posiciones (por ejemplo, bases de datos de partidas) con latencia mínima.
- Componente de política para búsqueda externa: la cabeza de política y la de valor pueden integrarse en un motor PUCT propio, como demuestra el modo de búsqueda incluido.

## Benchmarks y rendimiento

| Metrica | Pawn (0,94M) |
|---|---|
| Puzles DeepMind (10.000 puzles Lichess, coincidencia exacta de secuencia) | 74,6% |
| Coincidencia con el mejor movimiento de Stockfish en posiciones held-out | 53,9% |
| Elo contra Stockfish 19 a fuerza fija (600 partidas, ver caveats) | ~2109 |

Resolución de puzles por rating del puzle:

| Rating | 400–799 | 800–1199 | 1200–1599 | 1600–1999 | 2000–2399 | 2400–2799 |
|---|---|---|---|---|---|---|
| Resueltos | 98,1% | 94,1% | 84,5% | 64,6% | 37,0% | 12,7% |

Partidas cara a cara sin búsqueda en ninguno de los bandos (100 partidas por oponente, 50 aperturas distintas, ambos colores):

| Oponente | Parametros | Puntuacion de Pawn | V / T / D | Diferencia Elo |
|---|---|---|---|---|
| Maia-1900 | 0,87M | 91% | 86 / 10 / 4 | +402 |
| Lc0 11258-64x6-se | 4,6M | 87% | 78 / 18 / 4 | +330 |
| Lc0 11258-96x8-se | 5,6M | 75% | 59 / 32 / 9 | +191 |
| Lc0 11258-128x10-se | 7,3M | 57% | 37 / 40 / 23 | +49 |

Modo con búsqueda (nodos por movimiento):

| Nodos por movimiento | Puzles DeepMind |
|---|---|
| 1 (sin búsqueda) | 74,6% |
| 16 | 82,9% |
| 64 | 90,0% |
| 256 | 95,0% |

A igual búsqueda (256 nodos por movimiento en ambos bandos):

| Oponente | Parametros | Puntuacion de Pawn | V / T / D | Diferencia Elo |
|---|---|---|---|---|
| Maia-1900 | 0,87M | 92,5% | 87 / 11 / 2 | +436 |
| Lc0 11258-64x6-se | 4,6M | 78,5% | 67 / 23 / 10 | +225 |
| Lc0 11258-96x8-se | 5,6M | 72% | 56 / 32 / 12 | +164 |
| Lc0 11258-128x10-se | 7,3M | 56,5% | 40 / 33 / 27 | +45 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,94M de parámetros el peso en memoria es de unos pocos megabytes en precisión completa, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: el modelo se distribuye en formato MLX, orientado a Apple Silicon (entrenado en un M4 Pro); para otros entornos sería necesario convertir los pesos.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño sub-1M de parámetros.
- Opciones de despliegue: MLX (librería nativa del repo) y demo en navegador; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no son aplicables a un modelo de ajedrez sin pipeline de texto.
- Latencia y throughput: no disponibles; al ser un único forward pass por movimiento en un modelo de 0,94M, la latencia esperada es muy baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Resultado reportado | Comparable |
|---|---|---|---|
| Pawn | 0,94M | 74,6% puzles DeepMind; ~2109 vs Stockfish a fuerza fija | — |
| DeepMind searchless chess | 9M | 85,5% puzles DeepMind; 2054 Lichess blitz (mayormente vs bots) | Puzles: sí |
| searchless-chess ViT-Small | 2,64M | ~1817 estimado a partir de puzles | Mismo método, puzles distintos |
| searchless-chess ViT-Medium | 9,5M | ~1960 estimado a partir de puzles | Mismo método, puzles distintos |
| chess-lm XS (LLM de listas de movimientos) | 5,2M | ~1182 vs Stockfish a fuerza fija | Escala similar, ajustes distintos |
| Chessformer GAB-2.5M | 2,5M | 61,5% puzles DeepMind | Puzles: sí |

El autor señala que solo la comparación de puzles con DeepMind es like-for-like; el resto debe tratarse como colocación aproximada. Según la estimación de "rating de puzle resuelto la mitad de las veces" usada por searchless-chess, Pawn se sitúa en torno a 1880–1960.

## Limitaciones y advertencias

- El Elo contra Stockfish está inflado: la mayoría de tablas son repeticiones triples en posiciones donde el modelo va perdiendo y Stockfish a fuerza limitada no convierte. Sirve para comparar modelos propios, no como rating humano.
- Sin historial de partida: el modelo solo ve la posición actual y no puede detectar repeticiones ni la regla de las cincuenta jugadas; el filtro `--avoid-repetition` es opcional y heurístico.
- Las promociones de peón siempre se resuelven como promoción a dama; las subpromociones no se representan de forma diferenciada.
- El modo searchless tiene un techo táctico claro: 12,7% de resolución en puzles de rating 2400–2799.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción.
- Formato MLX: la portabilidad a entornos no Apple requiere conversión de pesos, no documentada en la información disponible.
- No es un modelo de propósito general: no procesa lenguaje natural, no tiene capacidades multilingües ni soporte de herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d3xvn/pawn
- Demo jugable en navegador: https://d3xvn.com/pawn
- Artículo técnico en Medium: https://medium.com/@d3xvn/how-i-trained-pawn-the-strongest-transformer-based-searchless-chess-model-below-1m-parameters-67c5a58b31e8
- Paper DeepMind searchless chess: https://arxiv.org/abs/2402.04494
- Paper Chessformer: https://arxiv.org/abs/2605.19091
- Base de datos de evaluaciones de Lichess: https://database.lichess.org/#evals
- Repositorio searchless-chess: https://github.com/mateuszgrzyb-pl/searchless-chess
- Maia chess: https://github.com/CSSLab/maia-chess
- Pesos Lc0: https://github.com/dkappe/leela-chess-weights
- chess-lm XS: https://huggingface.co/sinha/chess-lm
