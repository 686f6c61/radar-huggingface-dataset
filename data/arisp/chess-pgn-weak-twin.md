# Arisp/chess-pgn-weak-twin

## Resumen

chess-pgn-weak-twin es un modelo de lenguaje específico para ajedrez desarrollado por el usuario Arisp, que predice la siguiente jugada en una partida leyendo el historial de movimientos en notación UCI, un token por jugada. Forma parte de la familia de modelos "PGN" de ajedrez del autor y es el gemelo de chess-pgn-weak: utiliza exactamente las mismas partidas y la misma receta de entrenamiento, pero tokeniza las partidas movimiento a movimiento en lugar de carácter a carácter.

Con 52,6 millones de parámetros, es un transformer decoder-only de 16 capas (d=512, 8 cabezas, MLP con ReLU, posiciones aprendidas) entrenado exclusivamente con 10 millones de partidas de Lichess en las que ambos jugadores tenían una puntuación entre 1000 y 1300 (y 5.000 partidas de validación). El modelo nunca ve un tablero ni las reglas del ajedrez: aprende la legalidad de las jugadas únicamente a partir de las partidas.

Su interés actual es tanto metodológico como práctico: permite comparar dos tokenizaciones (movimiento frente a carácter) sobre los mismos datos y el mismo presupuesto de cómputo, y ofrece un modelo ligero (ventana de 184 jugadas) capaz de generar partidas o continuaciones realistas al estilo de jugadores de nivel de club bajo, cuantizable en tarjetas gráficas de consumo. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (16 capas, d=512, 8 cabezas, MLP ReLU, posiciones aprendidas) |
| Parametros totales | 52.552.704 (52,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 184 jugadas (aprox. 2,9 partidas de la banda 1000-1300; 0,18 % de las partidas de validación la superan) |
| Tipos de cuantizacion | No disponible (checkpoint en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No aplica: no es un modelo de lenguaje natural; usa un vocabulario de 1.972 tokens de ajedrez (pares from-to UCI, promociones, `;`, `1-0`, `0-1`, `1/2-1/2`) |
| Licencia | MIT |
| Formato de pesos | safetensors (PyTorch); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

Es un transformer decoder-only estándar con 16 capas, dimensión de modelo 512, 8 cabezas de atención, MLPs con activación ReLU y embeddings posicionales aprendidos. El vocabulario cubre todo el espacio de jugadas UCI: 1.792 pares from-to posibles para dama o caballo (incluido el enroque como e1g1), 176 promociones y los tokens especiales `;` (inicio de partida) y resultados. Nada está enmascarado: el modelo predice sobre los 1.972 tokens y aprende la legalidad del juego a partir de los datos.

Los datos son los mismos que los de chess-pgn-weak, en el mismo orden: 10.000.000 de partidas de entrenamiento y 5.000 de validación de Lichess con ambos jugadores en 1000-1300, tiempo base de al menos 180 s y tablas incluidas, convertidas movimiento a movimiento desde SAN (61,1 jugadas por partida, 610,6 M de jugadas de entrenamiento). El entrenamiento sigue la receta de chess-pgn-strong-twin: entropía cruzada del siguiente token sobre ventanas de 184 jugadas (128 ventanas, 23.552 tokens por paso), AdamW (β=0,9/0,95, weight decay 0,1), lr 2e-4 con 2.000 pasos de calentamiento y decaimiento coseno hasta 2e-5 en 200.000 pasos, bf16, una GPU B200 y parada temprana tras 16 evaluaciones sin mejora (no se activó). A continuación tres etapas de ajuste fino (lr pico 5e-5, 2e-5 y 1e-5 tras 20.000 pasos de calentamiento), la última de las cuales da el checkpoint publicado: pérdida de validación de 1,5311 nats por jugada (base: 1,5376; ft1: 1,5358; ft2: 1,5343), tras 212.500 pasos de optimizador en total.

## Capacidades

- Predicción de la siguiente jugada en partidas de ajedrez en formato UCI, un token por jugada, condicionada al historial completo (hasta 184 jugadas).
- Aprendizaje de legalidad implícito: no se le proporciona tablero ni reglas, y aprende qué movimientos son legales a partir de las partidas.
- Generación de partidas completas (hasta finales `1-0`, `0-1` o `1/2-1/2`) o continuaciones desde una posición dada por su historial de jugadas.
- Ventana multi-partida: con 184 jugadas de contexto caben aproximadamente 2,9 partidas de la banda 1000-1300 por ventana.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües o multimodales.
- No dispone de modo de pensamiento ni de visión: su entrada es únicamente una secuencia de tokens de movimientos.

## Casos de uso

- Generación de partidas sintéticas de nivel 1000-1300: el modelo produce secuencias realistas al estilo de jugadores de esa banda, incluidos los errores típicos, útil para aumentar datos de entrenamiento de motores de análisis o de modelos de predicción de resultados.
- Investigación sobre tokenización en modelos de dominio específico: al compartir datos y receta con chess-pgn-weak (tokenización por carácter), permite aislar el efecto de tokenizar por movimiento frente a por carácter sobre exactamente el mismo conjunto de partidas.
- Aprendizaje de modelos de política sin conocimiento de reglas: sirve como referencia para estudiar cómo un transformer aprende la legalidad del ajedrez solo a partir de datos, sin tablero ni reglas codificadas.
- Completado y anonimización de PGN: dada la parte inicial de una partida, el modelo puede completarla o evaluar si una secuencia de jugadas pertenece a la distribución de juegos de nivel intermedio.
- Estudio de errores y "blunders" humanas: al estar entrenado solo con partidas de nivel bajo, permite muestrear jugadas plausibles pero subóptimas y analizar patrones de error de jugadores de club.
- Despliegue ligero en CPU o GPU de consumo para demos interactivas: 52,6 M de parámetros y 0,2 GB de pesos permiten ejecutar el modelo en una portátil o en un navegador con un entorno Python mínimo (pytorch + python-chess).
- Comparación controlada con chess-pgn-strong-twin: mismo arquitectura, tokens, optimizador, planificación, lote y regla de parada, cambiando solo las partidas, lo que permite estudiar el efecto de la calidad de los datos (1000-1300 frente a 2400+) en el rendimiento.
- Evaluación de modelos en anotación automática de calidad de jugada: combinado con un motor, las probabilidades del modelo sobre la jugada humana aportan una señal de "plausibilidad humana" para calibrar comentarios de partidas.

## Benchmarks y rendimiento

| Metrica | 1000-1300 (partidas de validación) | 2400+ (partidas de validación) |
|---|---|---|
| Top-1 igual a la jugada jugada (mejor jugada legal) | 52,3 % | 40,8 % |
| chess-pgn-weak (tokenización por carácter) | 52,1 % | 41,1 % |
| Probabilidad en jugadas ilegales (T=1, una muestra) | 1,7 % | 2,2 % |
| Pérdida de validación (nats por jugada) | 1,5311 (checkpoint final) | No disponible |

Evaluación sobre 1.000 posiciones de las partidas de validación de cada banda, comparando la mejor jugada legal. En el ajuste fino, las pérdidas de validación de las etapas fueron 1,5376 (base), 1,5358 (ft1), 1,5343 (ft2) y 1,5311 (ft3).

## Requisitos de hardware

- VRAM estimada para inferencia: unos 0,2 GB para los pesos en fp32 (52,6 M de parámetros × 4 bytes) más las activaciones del contexto (184 jugadas); el repositorio ocupa 0,2 GB, por lo que cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no requiere hardware de gama alta; cualquier RTX 30/40/50 o equivalente es sobrada. El entrenamiento se realizó en una B200, pero la inferencia corre en CPU según el ejemplo de la model card (`dev="cpu"`).
- Cabe en GPU de consumo: sí, ampliamente (incluidas GPU integradas y portátiles).
- Opciones de despliegue: PyTorch + safetensors, con los módulos `pgn_model.py` y `move_tokens.py` incluidos en el repositorio; no hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje natural con formato GGUF).
- Latencia y throughput estimados: no disponibles. El proceso de generación resamplea hasta 5 intentos si la jugada es ilegal, lo que añade pasos adicionales en caso de error.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (1000-1300, 2400+) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chess-pgn-weak-twin (este) | 52,6 M | 184 jugadas | 52,3 % / 40,8 % | MIT | Hugging Face, repo 0,2 GB |
| chess-pgn-weak | 52,6 M (mismo tamaño) | No disponible para comparar (tokenización por carácter) | 52,1 % / 41,1 % | MIT | Hugging Face |
| chess-pgn-strong-twin | Mismo tamaño (51 M según la card, 52,6 M) | 184 jugadas | No disponible; entrenado con partidas 2400+ | MIT | Hugging Face |
| chess-board-weak / strong | Mismos modelos en versión "Board" (ven la posición directamente) | No disponible | No disponible | MIT | Hugging Face |

Los gemelos "PGN" comparten arquitectura, vocabulario de 1.972 tokens y contexto; la única diferencia para weak-twin frente a strong-twin son las partidas de entrenamiento (1000-1300 frente a 2400+), según la card.

## Limitaciones y advertencias

- Solo conoce la posición derivándola del historial de jugadas; no ve el tablero y puede predecir movimientos ilegales (se resamplea hasta 5 intentos, con un 1,7-2,2 % de probabilidad de ilegalidad por muestra).
- Las partidas de más de 184 jugadas no caben en su contexto (0,18 % de las partidas de validación lo superan).
- Juega como un humano de la banda 1000-1300, errores incluidos; no es un motor de ajedrez ni debe usarse para análisis de fuerza de juego.
- Vocabulario y alcance limitados: solo ajedrez en formato UCI; no procesa lenguaje natural, PGN con comentarios ni SAN.
- Riesgo de alucinación: aunque el espacio de salida está restringido a 1.972 tokens, puede seleccionar jugadas ilegales o incoherentes con la posición, por lo que conviene validar con un tablero legal (python-chess).
- Licencia MIT: permite uso comercial sin restricciones significativas, siempre que se conserve el aviso de copyright.
- En producción, el modelo no tiene parada temprana de partida ni validación de legalidad integrada fuera del script de ejemplo; hay que añadir envoltorio propio.
- Carencias de idioma, sesgos o datos personales: no disponibles (no maneja texto libre ni datos personales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-pgn-weak-twin
- chess-pgn-weak (gemelo por tokenización de carácter): https://huggingface.co/Arisp/chess-pgn-weak
- chess-pgn-strong-twin (gemelo con partidas 2400+): https://huggingface.co/Arisp/chess-pgn-strong-twin
- chess-pgn-strong: https://huggingface.co/Arisp/chess-pgn-strong
- chess-board-strong: https://huggingface.co/Arisp/chess-board-strong
- chess-board-weak: https://huggingface.co/Arisp/chess-board-weak
- chess-board-strong-twin: https://huggingface.co/Arisp/chess-board-strong-twin
- chess-board-strong-rl: https://huggingface.co/Arisp/chess-board-strong-rl
- chess-board-weak-rl: https://huggingface.co/Arisp/chess-board-weak-rl
- chess-board-strong-5ep: https://huggingface.co/Arisp/chess-board-strong-5ep
- chess-board-strong-5ep-reply: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- chess-pgn-strong-seed1: https://huggingface.co/Arisp/chess-pgn-strong-seed1
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
