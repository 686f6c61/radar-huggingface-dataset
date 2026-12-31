# Arisp/chess-board-strong-5ep-reply

## Resumen

Chess-board-strong-5ep-reply es un transformer de 22,4 millones de parámetros desarrollado por Arisp que predice el movimiento que jugaría un humano con Elo 2400+ a partir de la posición actual del tablero. El modelo se entrena exclusivamente por imitación sobre partidas de Lichess donde ambos jugadores superaban los 2400 puntos, sin búsqueda, sin etiquetas de motor y sin máscara de movimientos legales.

La entrada se codifica como 64 tokens de casilla (una por escaque, en la perspectiva del bando que mueve) más características auxiliares como derechos de enroque, casilla de paso al paso, contador de repeticiones y casillas del último movimiento. El cuerpo son 12 bloques transformer pre-LayerNorm con dimensión 384, 6 cabezas de atención y MLP con activación ReLU (factor 4), sin máscara de atención.

Su relevancia radica en dos aspectos: por un lado, combina una cabeza principal de movimiento y otra de resultado (victoria/tablas/derrota) con dos cabezas auxiliares que predicen la réplica del oponente y el seguimiento del jugador; por otro, sirve como caso de estudio de interpretabilidad, ya que reproduce los experimentos de mirada hacia adelante (look-ahead) descritos por Jenner et al. (2024) con resultados comparables a Leela Chess Zero y Maia-3.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de 12 bloques pre-LayerNorm con 3 convoluciones 3x3 previas sobre el tablero 8x8 |
| Parámetros totales | 22.446.927 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencia fija de 64 tokens de casilla (tablero completo); sin ventana de contexto variable |
| Tipos de cuantización | No disponible (pesos en safetensors, no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo especializado en notación de ajedrez, no textual) |
| Licencia | MIT |
| Formato de pesos | safetensors (pytorch) |

## Arquitectura y entrenamiento

La entrada incluye, para cada una de las 64 casillas, un código de pieza; además se embeben y suman a todos los tokens los derechos de enroque, la casilla de paso al paso, el contador de repeticiones y las casillas del movimiento previo. Todo se normaliza a la perspectiva del bando que mueve (para las negras, el tablero se refleja y los colores se intercambian). Tras tres convoluciones 3x3 sobre el tablero y una embedding por casilla, el cuerpo de 12 bloques transformer con d=384, 6 cabezas y MLP ReLU (factor 4) produce los tokens finales.

La cabeza de movimiento utiliza un esquema origen-destino: cada casilla emite una query y una key, y el logit de un movimiento es el producto query de la casilla origen por key de la casilla destino, más un término de promoción. Se puntúa sobre un vocabulario fijo de 1.968 movimientos en el marco del que mueve. La cabeza de resultado produce victoria, tablas o derrota a partir de la media de los tokens finales. Las dos cabezas auxiliares predicen la réplica del oponente y el siguiente movimiento propio tras esa réplica.

El entrenamiento usó 10 millones de partidas estándar de Lichess (marzo de 2023 a junio de 2025, ambos jugadores con Elo 2400+ y reloj inicial de al menos 180 segundos), con 5.000 partidas reservadas (las más recientes). Cada época muestrea 16 posiciones aleatorias por partida (160 millones de posiciones por época). La pérdida combina entropía cruzada de movimiento (peso 1,0), resultado (0,3), réplica (0,3) y seguimiento (0,3). Se optimizó con AdamW (betas 0,9/0,95, weight decay 0,1), batch de 2.048 posiciones y bf16, en una NVIDIA B200. Se entrenaron 2 épocas con schedule coseno (pico 1e-3, 2.000 pasos de calentamiento) seguidas de 3 épocas adicionales retomando pesos y estado del optimizador (recalentado a 5e-4, coseno hasta 1e-5): 5 épocas, 389.900 pasos y unos 800 millones de posiciones.

## Capacidades

- Predicción del movimiento más probable desde una posición de tablero, restringido a un vocabulario de 1.968 movimientos en el marco del jugador que mueve.
- Estimación del resultado esperado (victoria, tablas o derrota) para el bando que mueve.
- Predicción auxiliar de la réplica del oponente y del siguiente movimiento propio tras esa réplica.
- Codificación de información de estado de partida: derechos de enroque, casilla de paso al paso, repeticiones y último movimiento.
- Capacidad emergente de mirada hacia adelante (look-ahead): en experimentos de parcheado y sondas, el modelo muestra representación anticipada del tercer movimiento.
- No dispone de tool calling, function calling, capacidades multimodales ni generación de texto libre; es un modelo discriminativo especializado en ajedrez.

## Casos de uso

- Modelado del comportamiento humano en ajedrez: usar las probabilidades sobre los movimientos legales para simular el estilo de jugadores de 2400+ en estudios de conducta, análisis de aperturas o construcción de agentes que imitan decisiones humanas.
- Análisis de partidas con estimación de resultado: combinar la probabilidad del movimiento jugado con la salida de la cabeza de resultado para detectar errores o cambios bruscos de evaluación a lo largo de una partida.
- Generación de datos sintéticos de partidas: jugar partidas completas seleccionando el movimiento legal con mayor probabilidad (la model card reporta un rating estimado de 2390 ± 74 en escala Maia-2 y 0,955/0,990 de puntuación frente a los niveles 1/3/5 de Stockfish de Lichess).
- Investigación en interpretabilidad: reproducir los experimentos de mirada hacia adelante (parcheado de la casilla destino del tercer movimiento y sondas lineales) con un modelo abierto y reentrenable.
- Entrenamiento de sistemas de predicción de jugadas humanas a partir de tableros: al tomar la posición como 64 tokens de casilla, sirve como componente de pipelines que trabajan con tableros en lugar de secuencias PGN.
- Estudio de la predicción de la réplica: usar las cabezas auxiliares para estimar la siguiente jugada secuencial del oponente en herramientas de preparación o didáctica.

## Benchmarks y rendimiento

Resultados en las 5.000 partidas reservadas; la columna "Twin" corresponde al modelo de secuencia de movimientos entrenado con las mismas partidas (evaluado en los mismos turnos 0-182, su ventana de contexto).

| Métrica | Este modelo | Twin |
|---|---|---|
| Pérdida de movimiento (turnos 0-182) | 1,1838 | 1,3798 |
| Top-1 (el movimiento jugado es el primero) (turnos 0-182) | 0,5943 | 0,5445 |
| Pérdida de movimiento / top-1 (todos los turnos) | 1,1909 / 0,5920 | No disponible |
| Entropía cruzada de resultado (línea base de frecuencias) | 0,8594 (1,0531; por turno y color 1,0243) | No disponible |
| Error de calibración de resultado (ECE) | 0,0227 | No disponible |
| Probabilidad sobre movimientos ilegales (twin incluye tokens especiales) | 0,0006 | 0,0158 |
| Movimiento top-1 ilegal | 0,0000 | No disponible |
| Puntuación frente a Lichess nivel 1 / 3 / 5 | 0,990 / 0,990 / 0,955 | 0,985 / 0,915 / 0,485 |
| Rating en escala Maia-2 | 2390 ± 74 | 1953 |
| Puntuación frente al twin | 0,890 | No disponible |

Cabezas auxiliares (conjunto reservado): top-1 (pérdida) de la réplica 0,4554 (1,7174); top-1 (pérdida) del seguimiento 0,3034 (2,5365).

Experimentos de mirada hacia adelante (Jenner et al., 2024) sobre puzles de Lichess:

| Prueba | Resultado |
|---|---|
| Puzles resueltos, primer movimiento / línea completa (22.517 puzles) | 0,712 / 0,701 |
| Parcheado de la casilla destino del tercer movimiento: caída de log-odds frente a otras casillas (puzles "common") | Capa 5/12: 2,21 frente a 0,64 (primer movimiento 2,08; n=1.883) |
| Sonda para la casilla destino del tercer movimiento ("common") | 0,912 frente a 0,334 en inicialización aleatoria (mejor capa 11) |
| Atención destino del primer movimiento → destino del tercer movimiento, tasa de top-key ("common") | 0,846 (capa 10, cabeza 4), anulándola 2,65 frente a 0,11 en el resto |
| Parcheado ("failed") | Capa 9/12: 0,28 frente a 0,16 (primer movimiento 0,38; n=3.010) |
| Sonda ("failed") | 0,687 frente a 0,119 en inicialización aleatoria (mejor capa 10) |

Referencia de comparación en sus respectivos conjuntos "common": Leela T82, parcheado 2,21 frente a 0,48 y sonda 95 % frente a 42 %; Maia-3 23M @1900, parcheado 2,13 frente a 0,41, sonda 86 % frente a 24 % y resolución del 46,9 % / 45,7 % de los mismos puzles.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida por el tamaño (22,4 millones de parámetros, aproximadamente 45 MB en FP32 y unos 45 MB en BF16/FP16 para los pesos); la model card no publica cifras de memoria.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA B200, pero por el tamaño del modelo cualquier GPU con al menos unos pocos cientos de MB de VRAM libre es suficiente en inferencia.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el repositorio distribuye pesos en safetensors con código Python propio (`bt_model.py` y `bt_data.py` en el repo), cargables con PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Rating escala Maia-2 | Top-1 (turnos 0-182) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chess-board-strong-5ep-reply (este modelo) | 22,4 M | Tablero (64 tokens de casilla) | 2390 ± 74 | 0,5943 | MIT | Hugging Face (Arisp) |
| chess-board-strong-5ep | No disponible | Tablero (64 tokens de casilla) | No disponible | No disponible | MIT (según model card) | Hugging Face (Arisp) |
| chess-pgn-strong-twin | No disponible | Secuencia de movimientos (PGN) | 1953 | 0,5445 | No disponible | Hugging Face (Arisp) |
| Maia-3 23M @1900 | 23 M | Tablero | 1900 | No disponible (resuelve el 46,9 % / 45,7 % de los puzles "common" del benchmark de look-ahead) | No disponible | No disponible |

El modelo supera al twin en todas las métricas de movimiento y resultado, con una puntuación de 0,890 en enfrentamientos directos, y reduce la probabilidad asignada a movimientos ilegales de 0,0158 a 0,0006.

## Limitaciones y advertencias

- Solo modela jugadores de Elo 2400+ en partidas estándar de Lichess con reloj inicial de al menos 180 segundos; su comportamiento fuera de ese perfil (jugadores de menor nivel, otras modalidades o ritmos) no está validado.
- No aplica máscara de movimientos legales durante el entrenamiento ni la inferencia: la legalidad debe imponerse externamente filtrando el vocabulario de 1.968 movimientos.
- El movimiento se puntúa sobre un vocabulario fijo en el marco del jugador que mueve; variantes de ajedrez distintas de la estándar no están contempladas.
- La cabeza de resultado es una estimación estadística del resultado esperado, no una evaluación de motor; no debe usarse como sustituto de un análisis de Stockfish.
- Las cabezas auxiliares de réplica y seguimiento predicen jugadas humanas probables, no jugadas óptimas.
- Riesgo de alucinación en el sentido de asignar probabilidad a movimientos no jugados por humanos de 2400+ en posiciones atípicas o fuera de la distribución de entrenamiento; la calibración de resultado (ECE 0,0227) se midió solo en el conjunto reservado de partidas 2400+.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías sobre el comportamiento en producción.
- No se documentan sesgos específicos, idiomas soportados ni cuantizaciones; las métricas de rendimiento provienen de una única evaluación con 100 partidas por oponente y 50 aperturas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- Modelo hermano sin cabezas auxiliares: https://huggingface.co/Arisp/chess-board-strong-5ep
- Modelo gemelo de secuencia de movimientos: https://huggingface.co/Arisp/chess-pgn-strong-twin
- Código y experimentos: https://github.com/AriSpiesberger/Memorize
- Paper de referencia sobre look-ahead: Jenner et al., 2024, "Evidence of Learned Look-Ahead in a Chess-Playing Neural Network" (no se proporciona URL en la información disponible)
