# Arisp/chess-pgn-2400plus

## Resumen

Arisp/chess-pgn-2400plus es un transformer decoder-only de 51 millones de parametros que juega al ajedrez escribiendo texto PGN, un caracter cada vez. Lo desarrolla el autor independiente Arisp y se entrenó exclusivamente con 10 millones de partidas de Lichess en las que ambos jugadores tenian rating ELO 2400 o superior. El modelo nunca ve un tablero ni conoce las reglas de forma explicita: aprende a imitar jugadas de alto nivel leyendo la notacion algebraica (`;1.e4 e5 2.Nf3 Nc6 ...`) como si fuera una secuencia de caracteres.

El modelo sigue el planteamiento del paper "Transcendence: Generative Models Can Outperform The Experts That Train Them" (Zhang et al., NeurIPS 2024), donde modelos generativos entrenados por maxima verosimilitud sobre jugadas expertas logran superara los expertos en tareas como el ajedrez. Es relevante para investigacion sobre modelos generativos, imitacion conductual y modelado de secuencias estructuradas sin conocimiento de dominio, y como pieza didactica por su tamano reducido y licencia MIT.

Fue publicado el 25 de octubre de 2026 y actualizado el 30 de diciembre del mismo ano, con 23 descargas y 0 likes en el momento de redactar esta ficha. El autor indica que el modelo se llama actualmente `chess-pgn-strong` en la model card, pero el repositorio en el Hub mantiene el ID `Arisp/chess-pgn-2400plus`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con 16 capas, d_model=512, 8 cabezas de atencion, MLPs con ReLU, embeddings posicionales aprendidos |
| Parametros totales | 50.997.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 caracteres (≈ 80-100 jugadas PGN) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16 segun el proceso de entrenamiento; no se documentan cuantizaciones GGUF) |
| Idiomas soportados | no disponible (vocabulario de 33 caracteres propios de PGN, no es un modelo de lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB con `config.json`, `pgn_model.py`, `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimension de modelo 512, 8 cabezas de atencion y MLPs con activacion ReLU. Usa embeddings posicionales aprendidos y una ventana de contexto de 1.024 caracteres. El vocabulario es de 33 caracteres, suficiente para PGN reducido (SAN movetext, `;` inicial y resultado de la partida). Cada juego se representa como una linea de texto y el modelo predice el siguiente caracter por entropia cruzada, con ventanas de 1.024 caracteres que empiezan al inicio de la partida.

Los datos de entrenamiento son 10 millones de partidas estandar de Lichess con rating de ambos jugadores >= 2400, publicadas entre marzo de 2023 y junio de 2025 (28 meses), con reloj inicial de al menos 180 segundos, ordenadas de mas nueva a mas antigua. En total suman 4.820 millones de caracteres (482 de media por partida). Se retuvieron 5.000 partidas (las mas recientes) como conjunto de validacion. Se eliminaron 22 partidas que eran origen de puzzles usados en las evaluaciones. Se mantienen las tablas (empates).

El entrenamiento principal usó AdamW (betas 0,9/0,95, weight decay 0,1), learning rate de 2e-4 tras 2.000 pasos de warmup y decay coseno a 2e-5 durante 200.000 pasos, en bf16, sobre una NVIDIA B200. A continuacion se aplicaron tres fases de fine-tuning partiendo de los mejores pesos de cada fase: learning rate pico 5e-5 (mejor tras 500 pasos), 2e-5 (mejor tras 1.000) y 1e-5 tras warmup de 20.000 pasos (mejor tras 18.500). En total, la trayectoria hasta este checkpoint acumula 220.000 pasos de optimizador; el autor indica que se ejecutaron 246.500 pasos, equivalentes a unas 6,0 pasadas sobre los caracteres de entrenamiento. No hay RLHF ni DPO; es puro modelado autoregresivo de siguiente caracter.

## Capacidades

- Generacion de partidas de ajedrez en formato PGN a nivel de caracteres, imitando el estilo de jugadores con rating 2400 o superior en Lichess.
- Prediccion de la siguiente jugada dado el historial de la partida codificado como texto, con exactitud del top-1 (greedy) frente a la jugada real del 53,3 % en posiciones de la banda 2400+.
- Inferencia autoregresiva con decodificacion greedy o con muestreo (temperatura configurable).
- Integracion con `python-chess` para convertir jugadas SAN generadas en movimientos legales y verificar su validez.
- No soporta tool calling, function calling, ni agentes en el sentido de los modelos de lenguaje actuales.
- No soporta vision, audio ni otras modalidades.
- Las "etiquetas think" y modos de razonamiento extendido no aplican a este modelo.

## Casos de uso

- Investigacion sobre modelos generativos en dominios expertos: reproduce el planteamiento del paper Zhang et al. para estudiar como un transformer pequeno puede imitar estrategas de 2400+ sin conocer las reglas, gracias a su entrenamiento sobre 4.820 millones de caracteres de PGN.
- Analisis de estilo de juego: dado un fragmento de partida PGN, el modelo completa o reordena variantes simulando decisiones de un jugador de alto nivel; util para generar ejercicios de "que jugaria un gran maestro".
- Generacion de datasets sinteticos de posiciones jugables: usando decodificacion con temperatura y `python-chess` para filtrar ilegales obtiene partidas plausibles a bajo coste computacional, con un modelo de solo 51 millones de parametros y 0,4 GB en disco.
- Prototipado de entornos self-play y evaluacion adversarial: como modelo pequeno cabe en una consumer GPU (por ejemplo RTX 4090) y permite iterar rapido en pipelines de investigacion en vez de usar engines clasicos.
- Educacion: muestra pedagogica de como una tokenizacion a nivel de caracter (sin tokenizador BPE) y una ventana de 1.024 caracteres son suficientes para aprender sintaxis de notacion ajedrecistica, util en cursos de NLP y modelado de secuencias.
- Comparaciones controladas sobre imitacion de expertos: al existir la pareja `chess-pgn-weak` (entrenada con jugadores 1000-1300) y la variante `chess-pgn-strong-twin` (que lee jugada a jugada frente a caracter a caracter), permite experimentos A/B sobre granularidad de la secuencia y banda de rating con el mismo procedimiento.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Loss en validation (5.000 partidas) | 0,3622 bits por caracter |
| Top-1 (greedy) coincidente con jugada real, posiciones de partidas 1000-1300 | 42,6 % |
| Top-1 (greedy) coincidente con jugada real, posiciones de partidas 2400+ | 53,3 % |
| Sorpresa media de la jugada real (nats), banda 1000-1300 | 1,99 |
| Sorpresa media de la jugada real (nats), banda 2400+ | 1,40 |
| Porcentaje de jugadas ilegales (greedy, 3.000 posiciones banda 1000-1300) | 0,87 % |
| Porcentaje de jugadas ilegales (greedy, 3.000 posiciones banda 2400+) | 0,30 % |
| Porcentaje de jugadas ilegales (muestreo T=1, banda 1000-1300) | 2,03 % |
| Porcentaje de jugadas ilegales (muestreo T=1, banda 2400+) | 1,03 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) ni metricas de Elo de motor frente a Stockfish o Lichess bots en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al entrenarse en bf16, los pesos ocupan entorno a 102 MB (51M parametros x 2 bytes). En inferencia en CPU con un batch pequeno de posiciones el pico de memoria es del orden de unos cientos de MB.
- GPU recomendadas: cualquier GPU moderna con al menos 1 GB de VRAM, o directamente CPU; el autor incluye un ejemplo de uso con `dev="cpu"`.
- Cabe en cualquier consumer GPU, incluidas integradas; incluso en portatiles modestos. No requiere una A100, H100 ni RTX 4090.
- Opciones de despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. El autor proporciona un script propio `pgn_model.py` con `PGNTransformer` y `generate_moves`, que carga los safetensors con `safetensors.torch` y `torch.load_state_dict`.
- Latencia y throughput: no disponible en la informacion. Al ser un modelo de 51 millones de parametros con contexto de 1.024 caracteres, la generacion de una jugada (unos pocos caracteres por jugada) deberia ser del orden de milisegundos en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento clave | Licencia |
|---|---|---|---|---|---|
| Arisp/chess-pgn-2400plus (este) | 51M | 1.024 caracteres | Jugar ajedrez escribiendo PGN caracter a caracter | Loss 0,3622 bpc; top-1 53,3 % en posiciones 2400+ | MIT |
| Arisp/chess-pgn-strong-twin | no disponible | no disponible | Igual, pero lee jugada a jugada | no disponible | no disponible |
| Arisp/chess-pgn-weak | no disponible | no disponible | Receta identica entrenada con jugadores 1000-1300 | no disponible | no disponible |
| Arisp/chess-board-strong | no disponible | no disponible | Ve directamente la posicion del tablero | no disponible | no disponible |

Los unicamente comparables claros en la informacion son los modelos de la misma familia Arisp; no hay datos comparativos publicados frente a otros modelos de ajedrez basados en lenguaje.

## Limitaciones y advertencias

- Jugadas ilegales: el modelo solo conoce la posicion a partir del historial de jugadas en texto, y ocasionalmente genera SAN que no es legal (0,30 % en posiciones 2400+ en greedy, 1,03 % en muestreo T=1). En produccion es imprescindible verificar con `python-chess` y reintentar.
- Ventana de contexto limitada a 1.024 caracteres: en partidas largas, alrededor de la jugada 80-100, el inicio de la partida ya no cabe en el contexto y la exactitud de jugada se reduce aproximadamente a la mitad. El entrenamiento nunca mostro caracteres mas alla del primer bloque de 1.024 de cada partida.
- Imita a jugadores humanos de una banda concreta (2400+) incluyendo sus errores tacticos: no es un engine y no debe usarse como sustituto de Stockfish, Leela u otros motores de analisis.
- No generaliza a otras bandas de rating por construccion: fue entrenado solo con partidas 2400+ y 1000-1300 como referencia; comportamiento fuera de esas bandas no esta documentado.
- Sin documentacion sobre sesgos, ya que no es un modelo de lenguaje natural; el "sesgo" implicito es el del pool de jugadores de Lichess 2400+ en el rango temporal 2023-2025.
- Licencia MIT: uso comercial permitido sin restricciones adicionales, atribuyendo al autor segun los terminos MIT.
- El ID del repositorio (`Arisp/chess-pgn-2400plus`) y el nombre que el autor usa en la model card (`chess-pgn-strong`) no coinciden, lo que puede causar confusion en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-2400plus
- Variante twin (lee jugada a jugada): https://huggingface.co/Arisp/chess-pgn-strong-twin
- Variante debil (misma receta, jugadores 1000-1300): https://huggingface.co/Arisp/chess-pgn-weak
- Variante debil twin: https://huggingface.co/Arisp/chess-pgn-weak-twin
- Modelos de la familia Board: https://huggingface.co/Arisp/chess-board-strong , https://huggingface.co/Arisp/chess-board-weak
- Board twins y variantes RL: https://huggingface.co/Arisp/chess-board-strong-twin , https://huggingface.co/Arisp/chess-board-strong-rl , https://huggingface.co/Arisp/chess-board-weak-rl
- Board 5 epochs: https://huggingface.co/Arisp/chess-board-strong-5ep , https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Paper de referencia: Zhang et al., "Transcendence: Generative Models Can Outperform The Experts That Train Them", NeurIPS 2024 (referencia citada en la model card; no se aporta URL directa en la informacion disponible).
- Repositorios adicionales del autor, demos ni blogs: no disponible en la informacion proporcionada.
