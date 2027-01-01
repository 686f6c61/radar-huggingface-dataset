# Arisp/chess-board-2400plus-a

## Resumen
chess-board-2400plus-a (renombrado en la model card como chess-board-strong-5ep) es un transformer de 22,2 millones de parámetros desarrollado por Arisp (AriSpiesberger) que predice el movimiento que jugaría un ajedrecista humano con Elo 2400+ a partir de la posición actual del tablero. El modelo recibe el tablero como 64 tokens de casilla desde el punto de vista del bando al que le toca mover, aplica un stem convolucional y 12 bloques transformer, y dispone de dos cabezas: una de movimiento (clasificación sobre un vocabulario fijo de 1.968 movimientos) y otra de resultado (victoria, tablas o derrota).

Se entrenó exclusivamente mediante imitación (imitation learning) de partidas de Lichess con jugadores 2400+, sin búsqueda, sin etiquetas de motor y sin máscara de legalidad, lo que lo convierte en una herramienta útil tanto para modelado del juego humano como para investigar interpretabilidad del razonamiento aprendido en redes neuronales. Su relevancia actual radica en que reproduce a escala reducida experimentos de look-ahead (Jenner et al., 2024) y alcanza una calificación estimada en la escala Maia-2 de 2366 ± 74, con sólo 22M de parámetros y licencia MIT.

La versión publicada corresponde a un entrenamiento por etapas: 2 épocas iniciales más 3 épocas de continuación. El autor recomienda usar chess-board-strong para la mayoría de casos de uso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder pre-LayerNorm con stem convolucional (3 convoluciones 3x3) sobre tablero 8x8 |
| Parámetros totales | 22.246.727 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | Tablero de 64 tokens de casilla (más codificaciones de estado: enroques, en passant, repeticiones y último movimiento) |
| Tipos de cuantización | No disponible en la model card (los pesos se distribuyen en safetensors y bf16) |
| Idiomas soportados | No aplica (modelo de ajedrez; sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (con config.json y scripts bt_model.py / bt_data.py incluidos) |

## Arquitectura y entrenamiento
El modelo procesa la posición desde el punto de vista del bando al que le toca mover: para las negras, el tablero se refleja y los colores se intercambian. La entrada consiste en un código de pieza por casilla más embeddings de derechos de enroque, casilla de en passant, contador de repeticiones y las casillas del último movimiento, que se suman a cada token de casilla. El cuerpo son 12 bloques transformer con d=384, 6 cabezas, MLP con ReLU y expansión x4, sin máscara. La cabeza de movimiento puntúa cada movimiento como el producto (query de la casilla origen) · (key de la casilla destino) más un término de promoción, sobre un vocabulario fijo de 1.968 movimientos en el marco del jugador. La cabeza de resultado predice victoria/tablas/derrota a partir de la media de los tokens finales.

El entrenamiento se realizó sobre 10.000.000 partidas de Lichess (marzo de 2023 a junio de 2025), con ambos jugadores a 2400+ y reloj inicial ≥180 segundos; se reservaron 5.000 partidas (las más recientes) como conjunto de evaluación, eliminando las vinculadas a puzles de Lichess en los conjuntos de evaluación. Cada época muestrea 16 posiciones aleatorias por partida (160M posiciones/epóca), acumulando ~800M posiciones en 5 épocas y 389.900 pasos. La pérdida combina cross-entropy de movimiento (peso 1,0) y de resultado (0,3). Optimizador AdamW (betas 0,9/0,95, weight decay 0,1), batch 2.048, precisión bf16, sobre una NVIDIA B200. Se utilizó una schedule coseno con 2.000 pasos de warmup (pico 1e-3 en las 2 primeras épocas, re-warm a 5e-4 y coseno a 1e-5 en las 3 épocas de continuación). No hubo RLHF ni DPO, y no se aplicó máscara de legalidad en entrenamiento.

## Capacidades
- Predicción del movimiento más probable que jugaría un humano 2400+ en una posición dada.
- Estimación de resultado (victoria/tablas/derrota) desde la perspectiva del bando al que le toca mover, calibrada (ECE 0,0239).
- Inferencia con top-1 sobre movimientos legales mediante máscara externa en tiempo de inferencia (el modelo por sí solo apenas asigna probabilidad a movimientos ilegales: 0,0005).
- Juego autónomo mediante selección greedy del movimiento top legal, con rendimiento frente a niveles 1, 3 y 5 de Lichess (scores 0,995 / 1,000 / 0,910).
- Fenómenos emergentes de look-ahead: probing y patching muestran que el modelo "mira" dos jugadas por delante, lo que lo hace útil para interpretabilidad.
- Sin soporte de tool calling, function calling, agentes, ni capacidades multilingües (modelo de dominio cerrado).
- No tiene modo thinking ni visión; el análisis de la posición está implícito en la atención y puede inspeccionarse con herramientas de probing.

## Casos de uso
- Simulación de oponentes humanos para entrenamiento de jugadores: el modelo puede generar partidas con un perfil de Elo ~2366 en escala Maia-2 frente a alumnos, permitiendo practicar contra un estilo más humano que Stockfish y con tiempos de inferencia muy bajos.
- Investigación en interpretabilidad de redes neuronales: réplica a pequeña escala de los experimentos de Jenner et al. (2024) sobre evidencias de look-ahead en modelos de ajedrez; el modelo resuelve el 68,7% del primer movimiento en 22.517 puzles de Lichess y muestra señales de patching (L3/12 = 2,30 vs 0,58) y probes (0,888 vs 0,371).
- Análisis de estilo por rating: como el modelo fue entrenado sobre partidas 2400+, puede utilizarse como referencia de "jugada de experto" en herramientas de análisis de partidas de club, midiendo qué tan cerca juega un humano del top-1 del modelo.
- Generación de partidas etiquetadas con rating 2400+ para fine-tuning de modelos más pequeños: el modelo puede actuar como generador de movimientos plausibles con un coste computacional muy reducido (0,1 GB de repo).
- Detección de errores humanos en partidas: dado que proporciona una distribución de probabilidad sobre movimientos legales y probabilidades de resultado, puede integrare en pipelines que señalen jugadas anómalas o fuera de la distribución de jugadores 2400+.
- Evaluación de modelos de ajedrez en puzles: el modelo sirve como baseline barato (22M parámetros) para comparar con Leela Chess Zero, Maia-2 o Maia-3 en experimentos de predicción de jugadas y resolución de puzles (67,4% de líneas completas frente a 46,9% / 45,7% de Maia-3 23M @1900).
- Módulo de estimación de resultado de partida en aplicaciones de análisis en tiempo real: la cabeza de resultado calibrada puede complementar motores en análisis en vivo de partidas de jugadores amateur.

## Benchmarks y rendimiento

Resultados publicados en la model card (5.000 partidas reservadas; entre paréntesis, el modelo twin basado en secuencia de movimientos):

| Métrica | Valor |
|---|---|
| Move loss, plies 0-182 | 1,1978 (1,3798) |
| Top-1 (jugada jugada es la top), plies 0-182 | 0,5896 (0,5445) |
| Move loss / top-1, todos los plies | 1,2047 / 0,5873 |
| Result cross-entropy (baseline de frecuencia; por ply y color) | 0,8620 (1,0531; 1,0243) |
| Error de calibración de resultado (ECE) | 0,0239 |
| Probabilidad en movimientos ilegales | 0,0005 (0,0158) |
| Top move crudo ilegal | 0,0000 |
| Score vs Lichess nivel 1 / 3 / 5 | 0,995 (0,985) / 1,000 (0,890) / 0,910 (0,440) |
| Rating escala Maia-2 | 2366 ± 74 (1897) |
| Score vs twin | 0,825 |

Puzles de Lichess (22.517 puzles):
- Puzles resueltos, primer movimiento / línea completa: 0,687 / 0,674.
- Patching de la casilla objetivo del 3er movimiento: caída de log-odds 2,30 vs 0,58 en otros (L3/12; n=1.736); fallidos: 0,28 vs 0,24 (L4/12; n=3.085).
- Probe del objetivo del 3er movimiento: 0,888 vs 0,371 de init aleatorio (mejor capa: 10); fallidos 0,634 vs 0,117 (capa 9).
- Tasa de top-key en atención del objetivo del 1er movimiento al 3er movimiento: 0,808 (L11H3); anulándola, la caída es 1,48 vs 0,05 del resto.

Comparativa de referencia: Leela T82: patching 2,21 vs 0,48, probe 95% vs 42%. Maia-3 23M @1900: 2,13 vs 0,41, 86% vs 24%, con 46,9%/45,7% de los mismos puzles resueltos.

## Requisitos de hardware
- VRAM estimada para inferencia: el modelo pesa 22,2M de parámetros (en bf16, ~44 MB de pesos; ~0,1 GB de repo completo con código y utilidades), por lo que cabe en prácticamente cualquier GPU consumer (RTX 3050, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en GPU consumer, NVIDIA B200 en entrenamiento según la model card. Para lotes grandes de posiciones conviene RTX 4090 o A100/H100.
- Cabe en GPU consumer: sí, en cualquier modelo actual con más de 2 GB libres; también en Apple Silicon y CPU.
- Opciones de despliegue: librería de Python (torch, python-chess, numpy, safetensors) con snapshot_download desde Hugging Face Hub. No se mencionan compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican a este modelo de ajedrez).
- Latencia y throughput estimados: no disponibles en la información proporcionada. A título orientativo, con 22M parámetros y 64 tokens de entrada, la inferencia por posición es del orden de milisegundos en GPU consumer, pero no hay datos oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Arisp/chess-board-2400plus-a (este) | 22,2M | Transformer sobre tablero + 2 cabezas | MIT | Top-1 0,5896; Maia-2 2366 ± 74; 0,687 puzles primer mov. | Hugging Face, pesos safetensors |
| Maia-3 (23M @1900) | 23M aprox. | No disponible | No disponible | Patching 2,13 vs 0,41; probe 86% vs 24%; 46,9%/45,7% puzles | No disponible en la información |
| Maia-2 | No disponible | No disponible | No disponible | Escala de rating usada como referencia | No disponible en la información |
| Leela Chess Zero (T82) | No disponible | Red neuronal con búsqueda | Open source | Patching 2,21 vs 0,48; probe 95% vs 42% | Disponible como proyecto open source |
| Arisp/chess-board-strong-5ep-reply | 22M aprox. | Variante con cabezas de respuesta y continuación | MIT | Variante recomendada para otras tareas | Hugging Face |
| Arisp/chess-pgn-strong-twin | No disponible | Twin basado en secuencia de movimientos | Licencia no disponible | Top-1 0,5445; rating 1897 | Hugging Face |

## Limitaciones y advertencias
- El autor recomienda usar chess-board-strong (modelo superior) para la mayoría de usos; esta ficha corresponde a un modelo de 5 épocas entrenadas por etapas (2+3).
- Sesgos conocidos: al imitar partidas humanas 2400+ de Lichess, hereda los sesgos y estilos de esa población; jugadores de niveles más bajos o de otras plataformas quedan mal representados.
- Riesgo de alucinación: aunque asigna muy poca probabilidad a movimientos ilegales (0,0005), no está garantizado; en producción hay que aplicar siempre máscara de movimientos legales con python-chess.
- Limitaciones de contexto: el modelo no utiliza búsqueda; su calidad decae en posiciones muy tácticas donde un humano 2400+ recurriría a cálculo profundo. No usa la lista completa de movimientos previos, sólo el último movimiento y contador de repeticiones.
- Restricciones de licencia: MIT, permite uso comercial, modificación y redistribución con atribución. Verificar los términos de la base de partidas de Lichess para redistribuciones de datos derivados.
- Caveats para producción: la model card indica que los puzles de Lichess de los conjuntos de evaluación fueron excluidos del entrenamiento; en evaluación no oficial, la validez de las métricas depende de la correcta aplicación de las máscaras de legalidad y del reflejo del tablero para negras.
- El modelo no tiene idiomas ni capacidades de texto general; no es válido para aplicaciones fuera del ajedrez.
- Riesgo de contaminación: el entrenamiento con datos de 2023-2025 podría solaparse con partidas usadas en otros benchmarks de ajedrez.

## Enlaces
- Hugging Face: https://huggingface.co/Arisp/chess-board-2400plus-a
- Variante reply: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Twin basado en movimientos: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Repositorio de código y experimentos: https://github.com/AriSpiesberger/Memorize
- Paper de referencia sobre look-ahead: Jenner et al., 2024, "Evidence of Learned Look-Ahead in a Chess-Playing Neural Network" (no se proporciona URL en la información disponible)
- Lichess (fuente de datos): https://lichess.org (referencia de la base de partidas; URL no explícita en la model card)
