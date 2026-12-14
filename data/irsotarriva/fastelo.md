# irsotarriva/fastelo

## Resumen

fastelo es un conjunto de dos redes neuronales transformer pequeñas (aproximadamente 6,93 millones de parámetros cada una) desarrolladas por el usuario de Hugging Face irsotarriva para jugar al ajedrez con un nivel de fuerza humano ajustable. El modelo resuelve un problema concreto: generar jugadas que se parezcan a las de un ajedrecista humano de un Elo determinado, en lugar de jugar de forma óptima como haría un motor tradicional. Además, el mismo modelo permite estimar el nivel de un jugador a partir de sus propias jugadas, sin depender del rival.

La arquitectura es un transformer de 8 capas con dimensión 256, que procesa 64 tokens de casilla más 3 tokens de contexto (posición, Elo propio y Elo del rival). El entrenamiento combina destilación de conocimiento desde Leela Chess Zero con una fase de ajuste sobre 500 millones de posiciones de partidas humanas de Lichess, seguida de una calibración sin entrenamiento mediante Stockfish. Es relevante porque ofrece una alternativa ligera y controlable para simular jugadores humanos realistas en entornos de entrenamiento, análisis o investigación sobre comportamiento humano en ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (8 capas, d=256, 64 tokens de casilla + 3 tokens de contexto) |
| Parametros totales | 6,93 M por red (player y strong_player) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una posición completa con 67 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer supervisado de tipo policy network. Cada red procesa una posición de ajedrez representada como 64 tokens (uno por casilla) más 3 tokens de contexto que codifican la posición, el Elo propio y el Elo del oponente. La salida es una distribución de probabilidad sobre las jugadas legales. El entrenamiento se realizó en tres fases: primero, destilación desde la red T1-256x10-distilled-swa-2432500 de Leela Chess Zero sobre 300 millones de posiciones extraídas de partidas reales de Lichess (nunca de self-play de motor, para preservar la variedad de posiciones humanas). Segundo, una fase humana sobre 500 millones de posiciones de partidas rápidas y clásicas de Lichess (agosto a noviembre de 2025, 42,7 millones de partidas tras filtrar bots, ratings provisionales y partidas abandonadas), condicionada por el rating del jugador y del rival. Tercero, una calibración sin entrenamiento sobre 30.000 posiciones reservadas analizadas con Stockfish, ajustando temperatura, proporción de la red fuerte y una pequeña corrección del Elo de entrada para igualar la pérdida de puntuación esperada por jugada a la de humanos en cada banda de rating.

No se emplea aprendizaje por refuerzo en ninguna fase. La red strong_player se destila de Leela Chess Zero y se mezcla para objetivos por encima de aproximadamente 2100 Elo. La calibración permite que la política iguale la calidad de jugada humana desde 600 hasta aproximadamente 2400 Elo, y se acerca a un error estándar en la banda 2400-2600.

## Capacidades

- Generación de jugadas de ajedrez con nivel de fuerza ajustable mediante un Elo objetivo (desde 600 hasta aproximadamente 2600).
- Estimación del rating de un jugador a partir de sus propias jugadas, usando la probabilidad de cada movimiento bajo la política condicionada por el rating.
- Cálculo de incertidumbre estadística asimétrica y error sistemático en la estimación de rating.
- Detección de fases de una partida en las que un jugador rindió por encima o por debajo de su nivel, gracias a que cada jugada se puntúa individualmente.
- Combinación de múltiples partidas para mejorar la estimación, ponderando cada partida por el error típico según su longitud.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Simulación de jugadores humanos para entrenamiento: el modelo permite generar partidas sintéticas con fuerza dependiente de la fase y del Elo objetivo, útil para crear datasets de entrenamiento de otros sistemas de ajedrez o de análisis de comportamiento.
- Análisis de partidas de jugadores reales: usando la estimación de rating por jugadas, se puede evaluar el nivel de un jugador a lo largo de una partida y detectar momentos de rendimiento superior o inferior a su media.
- Calibración de sistemas de rating alternativos: el modelo ofrece una medida independiente del rating basada únicamente en las decisiones del jugador, útil para comparar con sistemas como Elo o Glicko.
- Investigación sobre comportamiento humano en ajedrez: al modelar la distribución de jugadas humanas condicionada por el rating, permite estudiar sesgos, errores típicos y patrones de decisión por nivel.
- Generación de oponentes para entrenamiento de jugadores humanos: se puede configurar un bot que juegue a un Elo concreto, con una fuerza que evoluciona de forma realista durante la partida.
- Evaluación de motores de ajedrez: como referencia de jugadas humanas probables, puede servir para medir la "humanidad" de las jugadas de un motor o para generar posiciones de prueba realistas.
- Detección de trampas o anomalías: comparar la probabilidad de las jugadas de un jugador bajo su rating estimado puede revelar actuaciones anómalas respecto a su nivel habitual.

## Benchmarks y rendimiento

Los resultados publicados en la model card son los siguientes:

| Metrica | Valor |
|---|---|
| Coincidencia top-1 con la jugada humana en partidas reservadas | 53,9% |
| Correlación entre el Elo de entrada más probable y la banda de rating | 0,998 |
| Fuerza bruta con Elo de entrada | Sube hasta ~2400 y luego se estanca |
| Calibración de calidad de jugada | Iguala a humanos de 600 a ~2400; dentro de ~1 error estándar en 2400-2600 |

Ajustes calibrados (Elo objetivo -> Elo de entrada, temperatura, proporción de red fuerte):

| Objetivo | Elo entrada | Temperatura | Proporción fuerte |
|---|---|---|---|
| 700 | 696 | 0,93 | 0,00 |
| 900 | 919 | 0,93 | 0,00 |
| 1100 | 1084 | 0,93 | 0,00 |
| 1300 | 1286 | 0,93 | 0,00 |
| 1500 | 1517 | 0,93 | 0,00 |
| 1700 | 1639 | 0,89 | 0,00 |
| 1900 | 2017 | 0,75 | 0,00 |
| 2100 | 2032 | 0,61 | 0,00 |
| 2300 | 2300 | 0,47 | 0,10 |

Prueba de cierre tras 20 jugadas propias (Elo):

| Rating real | Sesgo bruto | Sesgo corregido | Error estadístico | Dentro de 1 sigma | Sistemático | Error medio de 5 partidas combinadas |
|---|---|---|---|---|---|---|
| 400-600 | +93 | +28 | −137 / +127 | 57% | 32 | 59 |
| 600-800 | +78 | +11 | −168 / +149 | 58% | 19 | 79 |
| 800-1000 | +55 | -56 | −170 / +218 | 49% | 59 | 100 |
| 1000-1200 | +114 | +15 | −258 / +302 | 56% | 28 | 138 |
| 1200-1400 | +32 | -38 | −303 / +316 | 61% | 45 | 148 |
| 1400-1600 | +35 | +34 | −360 / +300 | 69% | 40 | 125 |
| 1600-1800 | -14 | +15 | −326 / +270 | 68% | 22 | 105 |
| 1800-2000 | -62 | -35 | −289 / +289 | 70% | 39 | 91 |
| 2000-2200 | -37 | +2 | −263 / +300 | 66% | 17 | 91 |
| 2200-2400 | -91 | -21 | −277 / +296 | 76% | 27 | 105 |
| 2400-2600 | -181 | -59 | −301 / +232 | 81% | 61 | 108 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de redes de 6,93 millones de parámetros, el modelo cabe holgadamente en cualquier GPU consumer. En FP32 ocuparía aproximadamente 28 MB por red; en FP16, unos 14 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente. Funciona en CPU sin problemas.
- Cabe en GPU consumer: sí, en cualquier modelo (GTX 1050, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: al ser un modelo PyTorch con pesos safetensors, se puede cargar directamente con la librería `fastelo` del autor o con PyTorch estándar. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastelo (irsotarriva) | 6,93 M por red | Posición completa (67 tokens) | Transformer supervisado para ajedrez humano con Elo ajustable | GPL-3.0 | Hugging Face |
| Leela Chess Zero (red T1-256x10-distilled-swa-2432500) | No disponible | No aplica | Motor de ajedrez de alto rendimiento | GPL-3.0 | Pública |
| Stockfish | No aplica (motor clásico) | No aplica | Motor de ajedrez de alto rendimiento | GPL-3.0 | Pública |
| Maia Chess | No disponible | No aplica | Redes neuronales para ajedrez humano por niveles | GPL-3.0 | Pública |

No se dispone de datos comparativos de rendimiento entre fastelo y estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con partidas de Lichess de un periodo concreto (agosto a noviembre de 2025), por lo que puede reflejar sesgos de esa plataforma y de ese intervalo temporal.
- La estimación de rating tiene un error sistemático que no se reduce al jugar más partidas; es común a todas las partidas de un jugador.
- El error estadístico es asimétrico y considerable (por ejemplo, −303 / +316 en la banda 1200-1400 tras 20 jugadas), lo que limita la precisión en partidas cortas.
- La fuerza bruta del modelo se estanca por encima de aproximadamente 2400 Elo; para niveles superiores se mezcla la red strong_player, pero la calibración solo está verificada hasta 2600.
- La licencia GPL-3.0 implica obligaciones de copyleft para uso comercial y distribución; es necesario revisar las implicaciones antes de integrarlo en productos propietarios.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling ni otras capacidades fuera del ajedrez.
- No se han publicado datos sobre cuantización, latencia ni throughput.
- El modelo no ha sido entrenado con aprendizaje por refuerzo, lo que puede limitar su capacidad de generalización a estilos de juego no representados en los datos de Lichess.

## Enlaces

- Hugging Face: https://huggingface.co/irsotarriva/fastelo
- Dataset de partidas sintéticas: https://huggingface.co/datasets/irsotarriva/fastelo-synthetic-games
