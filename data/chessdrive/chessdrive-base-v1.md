# ChessDrive/ChessDrive-base-v1

## Resumen

ChessDrive base-v1 es un modelo de lenguaje especializado en ajedrez de 1.700 millones de parámetros, desarrollado por ChessDrive y publicado en Hugging Face. Se trata de un ajuste fino (fine-tune) del modelo LiquidAI/LFM3-1.7B que responde preguntas de sí o no sobre conceptos ajedrecísticos aplicados a una posición concreta dada en formato FEN: desde "¿el alfil negro de b7 es un alfil malo?" hasta "¿tiene el blanco compensación por el material que le falta?". El modelo combina un decodificador de lenguaje con un codificador de tablero basado en Maia 3, lo que le permite "ver" la posición además de leerla.

Su relevancia radica en que actúa como especialista verificable dentro de pipelines más amplios: según la model card, utilizado como herramienta por Claude Opus 5.5 junto a Stockfish, eleva la precisión en el ChessDrive Term Benchmark del 83,7% al 88,1% (p = 0,005). De forma autónoma alcanza el 80,9%, por delante de Claude Opus 5.5 (74,6%), GPT 6.2 Sol (69,4%) y Claude Haiku 5.5 (62,6%), y a la par de Opus 5.5 con Stockfish (83,7%).

El modelo está pensado para etiquetar posiciones, verificar explicaciones de comentaristas o entrenadores y servir de herramienta a modelos generales. No es un modelo conversacional: está entrenado para preguntas únicas con respuestas cortas en inglés, y su licencia LFM Open License v1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de dólares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de lenguaje (fine-tune de LiquidAI/LFM3-1.7B) con codificador de tablero multimodal basado en Maia 3 (79M) |
| Parametros totales | 1.700 millones (1.7B) en el decodificador; codificador de tablero Maia 3 de 79M adicional |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License v1.0 (pesos); Apache 2.0 (código `chessdrive.py`); Maia 3 bajo AGPLv3 (no incluido) |
| Formato de pesos | safetensors (`decoder/`, `projector.safetensors`) |
| Modelo base | LiquidAI/LFM3-1.7B |
| Tamaño del repositorio | 7,0 GB |
| Entrada | FEN (o lista de FEN) + pregunta en lenguaje natural |
| Salida | Respuesta corta en texto ("Yes.", "No. ...") |
| Dataset de evaluación | EdgeCaseLabs/ChessDrive-TermBench (497 preguntas sí/no) |

## Arquitectura y entrenamiento

ChessDrive base-v1 es un modelo multimodal compuesto por dos piezas: un decodificador de lenguaje derivado de LFM3-1.7B de Liquid AI y un codificador de tablero que utiliza Maia 3 (79M parámetros, disponible en `UofTCSSLab/Maia3-79M`). Un proyector (`projector.safetensors`) conecta la representación del tablero con el espacio del decodificador, de forma análoga a los adaptadores de visión de los modelos multimodales. La entrada combina una posición en formato FEN con una pregunta en lenguaje natural; la salida es una respuesta corta y codiciosa (greedy).

El ajuste fino se realizó sobre preguntas y respuestas acerca de posiciones extraídas de partidas reales. El conjunto de evaluación (ChessDrive Term Benchmark) se mantuvo fuera del entrenamiento salvo una posición (`tb-0381`, que apareció con una pregunta distinta; sin ella la puntuación sería del 80,8%). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el modelo está entrenado para preguntas de sí o no con respuestas cortas, y que funciona mejor con las formas de pregunta vistas en entrenamiento (por ejemplo, terminando con "Just answer with a yes or no.").

## Capacidades

- Evaluación de conceptos ajedrecísticos sobre una posición dada en FEN, respondiendo sí o no.
- Conceptos de posición completa: posición ganadora, equilibrada, poco clara, crítica, compensación, etc.
- Conceptos que requieren juicio sobre una pieza, casilla o jugada: outpost, alfil malo, casilla débil, zwischenzug, peón envenenado, blunder, etc.
- Distinción entre casos reales y "near misses" (posiciones que parecen cumplir el concepto pero no lo cumplen), donde destaca con un 84,9% frente al 51-67% de los modelos generales.
- Preguntas con jugadas previas: "After e2e4 e7e5: is ...". Las jugadas se escriben de casilla a casilla (`e2e4`, `e7e8q`).
- Soporte de múltiples tableros mediante listas de FEN en `ask`.
- Procesamiento por lotes mediante `ask_many([(fen, question), ...])`.
- Integración como herramienta (tool) para modelos generales que combinan su respuesta con un motor de ajedrez.
- No soporta tool calling genérico, agentes multi-paso ni capacidades de visión, audio o thinking mode más allá del análisis de tableros.

## Casos de uso

- Etiquetado de posiciones en bases de datos: procesar partidas o bases de datos completas para anotar cada posición con los conceptos que le aplican (posición crítica, alfil malo, casilla débil, etc.), usando `ask_many` para el procesamiento por lotes.
- Verificación de explicaciones de comentaristas o entrenadores: comprobar si afirmaciones como "este es un alfil malo" o "el caballo está en un outpost" se sostienen sobre el tablero, aprovechando su fortaleza frente a los near misses.
- Herramienta para un LLM general: dar a un modelo como Claude Opus 5.5 acceso a ChessDrive base-v1 como tool, combinándolo con Stockfish para elevar la precisión de 83,7% a 88,1% en el benchmark del autor.
- Análisis de partidas para jugadores: integrar el modelo en un asistente propio que responda preguntas sobre posiciones concretas de una partida en curso o histórica.
- Filtrado y curación de datasets de ajedrez: identificar posiciones que cumplen un concepto determinado para construir conjuntos de entrenamiento o evaluación especializados.
- Detección de errores en anotaciones automáticas: validar pipelines existentes que generan descripciones de posiciones y marcar discrepancias entre la descripción y el tablero.
- Evaluación comparativa de modelos: usar el ChessDrive Term Benchmark y este modelo como referencia para medir la comprensión ajedrecística de LLMs generales.

## Benchmarks y rendimiento

Resultados en el ChessDrive Term Benchmark (497 preguntas sí/no; precisión con IC del 95%):

| Modelo | Precisión (IC 95%) | Yes | Near miss | Posición completa | Juicio | Tras jugadas |
|---|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 (medium) + Stockfish + ChessDrive base-v1 | **88,1%** (85,0–90,7) | 92,5 | 84,9 | 86,5 | 88,7 | 82,9 |
| Claude Opus 5.5 (medium) + Stockfish | 83,7% (80,2–86,7) | 92,0 | 77,5 | 81,2 | 84,6 | 77,6 |
| **ChessDrive base-v1** | **80,9%** (77,2–84,1) | 75,6 | **84,9** | **85,0** | 79,4 | **78,8** |
| Claude Opus 5.5 (medium) | 74,6% (70,6–78,3) | 85,4 | 66,5 | 69,2 | 76,6 | 67,6 |
| GPT 6.2 Sol | 69,4% (65,2–73,3) | 93,9 | 51,1 | 68,4 | 69,8 | 60,6 |
| Claude Haiku 5.5 | 62,6% (58,2–66,7) | 76,5 | 52,1 | 62,4 | 62,6 | 50,6 |
| Siempre "No" | 57,1% | 0 | 100 | — | — | — |

Pruebas de McNemar emparejadas: ChessDrive base-v1 supera a Opus 5.5 (p = 0,017), GPT 6.2 Sol (p = 2e-5) y Haiku 5.5 (p = 1e-11). Su diferencia con Opus 5.5 + Stockfish no es significativa (p = 0,27). Añadirlo a Opus 5.5 + Stockfish produce una mejora significativa (p = 0,005). En IFEval, sigue todas las instrucciones en el 50,7% de los prompts, frente al 69,9% del LFM3-1.7B original.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 1,7B parámetros en el decodificador y un codificador de tablero de 79M, en FP16 el modelo requiere aproximadamente 3,4-3,6 GB de VRAM; en cuantizaciones de 8 bits o 4 bits, alrededor de 2-2,5 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090) debería poder ejecutar el modelo en FP16 o cuantizado. Para lotes grandes, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en la mayoría de GPU con 8 GB o más.
- Opciones de despliegue: el repositorio proporciona `chessdrive.py` con la clase `ChessDrive` y los métodos `from_pretrained`, `ask` y `ask_many`. Requiere instalar `requirements.txt`, que incluye Maia 3 (AGPLv3). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.
- Nota: los pesos de Maia 3 se descargan de `UofTCSSLab/Maia3-79M` en el primer uso; se puede indicar una copia local con la variable `MAIA3_WEIGHTS`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión en Term Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChessDrive base-v1 | 1,7B (+ 79M codificador) | No disponible | 80,9% | LFM Open License v1.0 | Hugging Face |
| Claude Opus 5.5 (con Stockfish) | No disponible | No disponible | 83,7% | Propietaria | API de Anthropic |
| Claude Opus 5.5 | No disponible | No disponible | 74,6% | Propietaria | API de Anthropic |
| GPT 6.2 Sol | No disponible | No disponible | 69,4% | Propietaria | API de OpenAI |
| Claude Haiku 5.5 | No disponible | No disponible | 62,6% | Propietaria | API de Anthropic |

La comparación se limita al benchmark del autor (ChessDrive Term Benchmark). No se dispone de datos de otros benchmarks de ajedrez ni de modelos especializados comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un especialista en ajedrez, no un modelo conversacional: en IFEval sigue todas las instrucciones en el 50,7% de los prompts, frente al 69,9% del LFM3-1.7B original.
- Movimientos ilegales: si se le pide la mejor jugada, nombra una jugada ilegal aproximadamente 3 de cada 10 veces; conviene validar las jugadas con un generador de movimientos.
- Formato restringido: entrenado para preguntas únicas con respuestas cortas, en inglés. No está pensado para conversaciones multi-turno.
- Idioma: solo inglés; no se documenta soporte de otros idiomas.
- Licencia restrictiva: LFM Open License v1.0 permite uso comercial solo a organizaciones con ingresos anuales inferiores a 10 millones de dólares; los términos se aplican a cualquiera que use los pesos.
- Dependencia de Maia 3: el codificador de tablero es AGPLv3 y no está incluido en el repositorio; su uso añade obligaciones de licencia adicionales.
- Riesgo de alucinación en conceptos no vistos o en formatos de pregunta distintos a los de entrenamiento; la model card recomienda terminar las preguntas de sí o no con "Just answer with a yes or no.".
- Una posición del benchmark (`tb-0381`) apareció en entrenamiento con otra pregunta; sin ella la puntuación baja al 80,8%.
- No se documentan sesgos específicos más allá de las limitaciones de formato e idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChessDrive/ChessDrive-base-v1
- Dataset de evaluación: https://huggingface.co/datasets/EdgeCaseLabs/ChessDrive-TermBench
- Plataforma ChessDrive: https://platform.chessdrive.io
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Codificador de tablero Maia 3 (pesos): https://huggingface.co/UofTCSSLab/Maia3-79M
- Repositorio Maia 3: https://github.com/CSSLab/maia3
- Paper referenciado (arXiv:2605.19091): https://arxiv.org/abs/2605.19091
