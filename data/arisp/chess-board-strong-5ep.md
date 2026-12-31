# Arisp/chess-board-strong-5ep

## Resumen

`Arisp/chess-board-strong-5ep` es un transformer de 22,2 millones de parámetros desarrollado por el usuario Arisp (código asociado en el repositorio GitHub AriSpiesberger/Memorize) que predice el movimiento que jugaría un humano con Elo 2400+ a partir de la posición actual del tablero. Recibe 64 tokens de casilla en el marco del jugador que tiene el turno e incorpora además derechos de enroque, casilla de al paso, recuento de repeticiones y casillas del movimiento anterior.

El modelo se entrenó exclusivamente por imitación de movimientos humanos sobre 10 millones de partidas de Lichess (marzo de 2023 a junio de 2025) con ambos jugadores por encima de 2400, sin búsqueda, sin etiquetas de motor y sin máscara de legalidad. Dispone de dos cabezas: una de movimiento (clasificación sobre un vocabulario fijo de 1.968 movimientos) y otra de resultado (victoria, tablas o derrota para el jugador que tiene el turno).

Su interés actual es doble: por un lado, es un modelo de modelado del comportamiento humano fuerte pero ligero (22M parámetros, inferior a 100 MB en safetensors), y por otro se ha evaluado con los experimentos de *look-ahead* aprendido de Jenner et al. (2024), mostrando señales de planificación de varios movimientos mediante parcheado de activaciones, sondas lineales y patrones de atención. El propio autor indica que, para la mayoría de usos, conviene emplear la versión posterior `chess-board-strong`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con stem convolucional: 3 convoluciones 3x3 sobre el tablero 8x8, embedding por casilla y cuerpo de 12 bloques transformer pre-LayerNorm, d=384, 6 cabezas, MLP ReLU (x4), sin máscara |
| Parametros totales | 22.246.727 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica en el sentido de ventana de tokens: la entrada es una posición completa de 64 casillas; no hay historial de jugadas más allá del movimiento anterior y el recuento de repeticiones |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16/fp; no se documentan cuantizaciones GGUF ni int8) |
| Idiomas soportados | no aplica: el modelo opera sobre notación de tablero de ajedrez, no sobre texto natural |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), librería pytorch |

## Arquitectura y entrenamiento

La entrada se construye desde el punto de vista del jugador que tiene el turno (para las negras se refleja el tablero y se intercambian los colores). Cada casilla recibe un código de pieza y un embedding aprendido; los metadatos de partida (derechos de enroque, casilla de al paso, recuento de repeticiones y casillas del movimiento previo) se embeben y se suman a todos los tokens de casilla. El stem aplica tres convoluciones 3x3 sobre el tablero 8x8 y el cuerpo son 12 bloques transformer sin máscara. La cabeza de movimiento es de tipo origen-destino: cada casilla produce una query y una key, y el logit de un movimiento es el producto de la query de la casilla de origen por la key de la casilla de destino, más un término de promoción; se puntúa sobre un vocabulario fijo de 1.968 movimientos en el marco del jugador que mueve. La cabeza de resultado promedia los tokens finales y produce tres clases (victoria, tablas, derrota).

El entrenamiento se realizó por *imitation learning* sobre 10.000.000 de partidas estándar de Lichess valoradas (marzo 2023–junio 2025) con ambos jugadores por encima de 2400 y reloj inicial mínimo de 180 segundos, con 5.000 partidas de validación (las más recientes) y excluyendo partidas que fueran origen de puzzles de Lichess usados en evaluación. Cada época muestrea 16 posiciones aleatorias por partida (160M posiciones por época). La pérdida es entropía cruzada sobre movimientos (peso 1,0) más entropía cruzada sobre resultado (peso 0,3). Se usó AdamW (betas 0,9/0,95, weight decay 0,1), batch de 2.048 posiciones y bf16 sobre una NVIDIA B200. El entrenamiento constó de dos fases: 2 épocas con coseno (pico 1e-3, 2.000 pasos de warmup) y 3 épocas adicionales continuando pesos y estado del optimizador (re-warmup a 5e-4, coseno hasta 1e-5), totalizando 5 épocas, 389.900 pasos y unos 800M posiciones vistas. No se emplearon búsqueda, etiquetas de motor ni RLHF/DPO.

## Capacidades

- Predicción del movimiento más probable de un jugador humano de Elo 2400+ a partir de la posición, con salida de probabilidades sobre movimientos legales.
- Estimación del resultado esperado (victoria, tablas o derrota) para el jugador que tiene el turno mediante la cabeza de resultado.
- Modelado de la perspectiva del jugador (las posiciones de negras se procesan con tablero reflejado), incluida información de enroques, al paso, repeticiones y jugada anterior.
- Tasas muy bajas de ilegalidad: 0,0005 de probabilidad sobre movimientos ilegales y 0,0000 de que el movimiento top bruto sea ilegal en el conjunto de validación.
- Señales de *look-ahead* aprendido de varias jugadas: en los experimentos de Jenner et al. (2024), el parcheo de la casilla destino del tercer movimiento en la capa 12 produce una caída de log-odds de 2,30 frente a 0,58 de otras casillas, y una sonda lineal predice esa casilla con 0,888 de precisión (0,371 con inicialización aleatoria, capa 10).
- Patrón de atención específico de la casilla destino del primer movimiento a la del tercero (tasa de top-key 0,808 en la capa 11, cabeza 3).
- No soporta tool calling, ni funcionamiento como agente, ni capacidades multimodales de texto, visión o audio: su dominio es exclusivamente el ajedrez.

## Casos de uso

- Modelado de jugadores humanos para entrenamiento y análisis: el modelo genera movimientos con Elo estimado de 2366 ± 74 en la escala Maia-2, lo que permite construir ropes o sparrings ajustados a niveles altos sin necesidad de motores.
- Predicción de comportamiento en posiciones reales: dado un tablero y su pila de jugadas, devuelve la distribución de probabilidad sobre movimientos legales, útil para estimar qué jugará un humano fuerte y evaluar sorpresa de una jugada observada (log-probabilidad).
- Análisis de errores y detección de jugadas atípicas: comparar la probabilidad que asigna el modelo a la jugada realmente disputada con la del top legal sirve para identificar cuándo un jugador se aparta de su nivel nominal (por ejemplo, en detección de fraude o revisión de partidas).
- Investigación en interpretabilidad: es un sustrato de 22M parámetros entrenado solo por imitación, adecuado para replicar experimentos de look-ahead aprendido (parcheo de activaciones, sondas lineales y análisis de atención) a bajo coste computacional frente a Leela Chess Zero.
- Evaluación de agentes y benchmarks de jugabilidad: el autor proporciona puntuaciones frente a los niveles 1, 3 y 5 de Lichess (0,995 / 1,000 / 0,910) con aperturas de partidas de validación, lo que permite usarlo como referencia débil en pruebas de agentes.
- Generación de datasets y etiquetado débil de posiciones: al puntuar movimientos y resultado sin motor, puede preetiquetar posiciones o filtrar partidas para otras tareas de aprendizaje automático en ajedrez.
- Integración en proyectos de ajedrez en Python: el ejemplo de la model card carga el modelo con `snapshot_download` y `safetensors`, y predice movimientos y resultado con `python-chess`, por lo que encaja en herramientas de análisis offline sobre CPU o GPU doméstica.

## Benchmarks y rendimiento

Resultados de validación sobre las 5.000 partidas reservadas (posición del movimiento predicho, jugadas registradas; "twin" hace referencia al modelo de secuencia `chess-pgn-strong-twin` evaluado en las mismas posiciones, plies 0-182):

| Metrica | Valor |
|---|---|
| Pérdida de movimiento, plies 0-182 | 1,1978 (twin: 1,3798) |
| Top-1 (la jugada disputada es la top), plies 0-182 | 0,5896 (twin: 0,5445) |
| Pérdida / top-1, todas las plies | 1,2047 / 0,5873 |
| Entropía cruzada de resultado (baseline de frecuencia; por ply y color) | 0,8620 (1,0531; 1,0243) |
| Error de calibración de resultado (ECE) | 0,0239 |
| Probabilidad sobre movimientos ilegales (twin incl. tokens especiales) | 0,0005 (0,0158) |
| Top bruto ilegal | 0,0000 |
| Puntuación frente a Lichess nivel 1 / 3 / 5 (twin) | 0,995 (0,985) / 1,000 (0,890) / 0,910 (0,440) |
| Elo en escala Maia-2 (twin) | 2366 ± 74 (1897) |
| Puntuación frente a la twin | 0,825 |

Partidas de prueba: jugada legal top en modo greedy, 50 aperturas de partidas reservadas jugadas con ambos colores, 100 partidas por oponente. Los niveles son los niveles de Stockfish de Lichess (Fairy-Stockfish).

Experimentos de look-ahead (Jenner et al., 2024) sobre puzzles de Lichess:

| Metrica | Valor |
|---|---|
| Puzzles resueltos, primer movimiento / línea completa (22.517 puzzles) | 0,687 / 0,674 |
| Parcheo de la casilla destino del 3er movimiento, caída de log-odds vs otras casillas (puzzles resueltos) | 2,30 vs 0,58 en L3/12 (1er movimiento: 2,39; n=1736) |
| Sonda de la casilla destino del 3er movimiento (puzzles resueltos) | 0,888 vs 0,371 con inicialización aleatoria (mejor capa 10) |
| Atención destino del 1er movimiento -> destino del 3er, tasa de top-key (puzzles resueltos) | 0,808 (L11H3); anulándola, 1,48 vs 0,05 en el resto de entradas |
| Parcheo (puzzles fallidos) | 0,28 vs 0,24 en L4/12 (1er movimiento 0,32; n=3085) |
| Sonda (puzzles fallidos) | 0,634 vs 0,117 con inicialización aleatoria (mejor capa 9) |

Referencias citadas en la model card: Leela T82 en su conjunto común obtiene parcheo 2,21 vs 0,48 y sonda 95% vs 42%; Maia-3 23M @1900 obtiene 2,13 vs 0,41, 86% vs 24% y resuelve el 46,9% / 45,7% de los mismos puzzles.

No se han publicado resultados de benchmarks generales de lenguaje (MMLU, HumanEval, GSM8K): este modelo no es un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 22,2M parámetros (repo de 0,1 GB en safetensors), cabe en cualquier CPU y en GPUs domésticas de gama baja; una estimación conservadora con overhead de activaciones es de menos de 1 GB en fp32 y por debajo de 0,5 GB en bf16.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA B200, pero la inferencia puntual no requiere ninguna GPU moderna (también válidas RTX 3060, RTX 4090, A100 o H100 si se procesan lotes grandes).
- Cabe en GPU consumer: sí, en prácticamente todas las tarjetas con PyTorch, y también en CPU para uso interactivo.
- Opciones de despliegue: las usadas en la model card son `huggingface_hub.snapshot_download` + `safetensors.torch.load_file` + PyTorch y `python-chess`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (el modelo no es un modelo de lenguaje y usa código Python propio en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Contexto/entrada | Rendimiento citado |
|---|---|---|---|---|
| `Arisp/chess-board-strong-5ep` | 22,2M | MIT | Posición completa de 64 casillas | Elo 2366 ± 74 en escala Maia-2; top-1 0,5896 en validación |
| `Arisp/chess-board-strong` (versión posterior recomendada por el autor) | 22M (misma familia) | MIT | Posición completa de 64 casillas | no disponible en la información proporcionada (el autor recomienda usarla para la mayoría de fines) |
| `Arisp/chess-pgn-strong-twin` (mismo entrenamiento, entrada de secuencia de jugadas) | 22M (misma familia) | MIT | Secuencia de jugadas, ventana de 182 plies | Elo 1897 en escala Maia-2; top-1 0,5445; 0,440 frente a nivel 5 |
| `Arisp/chess-board-strong-5ep-reply` (con cabezas de respuesta del rival y continuación) | 22M (misma familia) | MIT | Posición completa de 64 casillas | no disponible en la información proporcionada |
| Maia-3 23M @1900 (referencia citada) | 23M | no disponible | no disponible | Look-ahead: parcheo 2,13 vs 0,41 y sonda 86% vs 24% |
| Leela Chess Zero T82 (referencia citada) | no disponible | no disponible | no disponible | Look-ahead: parcheo 2,21 vs 0,48 y sonda 95% vs 42% |

## Limitaciones y advertencias

- El propio autor indica que existe una versión posterior (`chess-board-strong`) más indicada para la mayoría de usos; este modelo es la variante intermedia de 5 épocas.
- Entrenado solo sobre partidas de Lichess con ambos jugadores por encima de 2400 y reloj inicial mínimo de 180 s: los sesgos de esa población (aperturas populares, estilo agresivo o posicional de la plataforma, ausencia de bullet/blitz de reloj corto) se trasladan al modelo.
- Al ser un modelo de imitación sin búsqueda ni etiquetas de motor, reproduce errores humanos y no busca la jugada óptima; no debe usarse como oráculo de calidad ajedrecística.
- No tiene máscara de legalidad: la legalidad del movimiento se obtiene filtrando las salidas por `board.legal_moves` en la integración. La probabilidad sobre movimientos ilegales es pequeña (0,0005) pero no nula.
- La cabeza de resultado solo devuelve victoria, tablas o derrota para el jugador que tiene el turno, con ECE de 0,0239; no ofrece puntuación centipawn ni valoración de posición.
- Depende de mantener la pila de jugadas en `python-chess` para codificar el movimiento anterior y el recuento de repeticiones; sin ese estado la entrada está incompleta.
- La licencia MIT permite uso comercial y modificaciones, sin restricciones adicionales más allá de conservar el aviso de copyright y permisos.
- Advertencia de producción: el repositorio requiere cargar código Python desde los archivos descargados (`bt_model.py`, `bt_data.py`, `move_tokens.py`) mediante `sys.path.insert`, práctica que expone a ejecución de código de terceros; conviene auditar los archivos y, en su caso, fijar una revisión concreta del repositorio.
- La evaluación de look-ahead mostrada en la model card procede de experimentos concretos (Jenner et al., 2024) en puzzles de Lichess; no implica que el modelo resuelva tácticamente posiciones fuera de ese marco (0,687 de puzzles resueltos en el primer movimiento).
- Los idiomas y la longitud de contexto en el sentido habitual de modelos de lenguaje no son aplicables; la ventana de información es una sola posición más metadatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-strong-5ep
- Versión posterior recomendada: https://huggingface.co/Arisp/chess-board-strong
- Modelo gemelo por secuencia de jugadas: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Variante con cabezas de respuesta y continuación: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Código y experimentos: https://github.com/AriSpiesberger/Memorize
- Paper de look-ahead citado en la model card: *Evidence of Learned Look-Ahead in a Chess-Playing Neural Network* (Jenner et al., 2024); no se proporciona enlace en la información disponible.
