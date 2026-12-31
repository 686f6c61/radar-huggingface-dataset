# Arisp/chess-moves-1000-1300

## Resumen

`Arisp/chess-moves-1000-1300` (nombre posterior en la model card: `chess-pgn-weak-twin`) es un transformer decoder-only de 52,6 millones de parámetros entrenado por el usuario Arisp para predecir jugadas de ajedrez a partir del historial de movimientos de una partida. El modelo lee la partida como una secuencia de tokens UCI (un token por jugada) y genera la siguiente jugada, sin recibir en ningún momento el tablero ni las reglas del juego: la legalidad la aprende de los datos.

El modelo está entrenado exclusivamente con 10 millones de partidas de Lichess en las que ambos jugadores tenían una puntuación Elo de 1000-1300, y se presenta como el gemelo a nivel de jugada de `chess-pgn-weak` (que lee la partida carácter a carácter) y como pareja experimental de `chess-pgn-strong-twin` (versión entrenada con partidas de 2400+). La única diferencia entre ambos gemelos es el corpus de partidas: comparten arquitectura, tokenizador, contexto, optimizador, schedule, batch y criterio de parada.

Su relevancia es principalmente de investigación: permite comparar de forma controlada el efecto del nivel de juego del corpus de entrenamiento sobre un mismo modelo, y evaluar hasta qué punto un transformer pequeño puede aprender legalidad y estructura de ajedrez únicamente desde la secuencia de movimientos, con una ventana de contexto de 184 jugadas (~2,9 partidas de esta franja). El repositorio ocupa 0,2 GB y la licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (16 capas, d=512, 8 cabezas, MLP con ReLU, posiciones aprendidas) |
| Parametros totales | 52.552.704 (52,6 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 184 movimientos (tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje natural; el vocabulario es de jugadas UCI y resultados) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), librería PyTorch |
| Vocabulario | 1.972 tokens (1.792 pares origen-destino, 176 promociones, `;`, `1-0`, `0-1`, `1/2-1/2`) |
| Tamano del repo | 0,2 GB |
| Fecha de creacion / actualizacion | 2026-11-18 / 2026-12-30 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas con dimensión de modelo 512, 8 cabezas de atención, MLPs con activación ReLU, embeddings posicionales aprendidos y una ventana de contexto de 184 movimientos. El vocabulario cubre todo el espacio de jugadas UCI (1.792 pares desde-hasta, 176 promociones, más `;` como marcador de inicio de partida y los tres resultados `1-0`, `0-1` y `1/2-1/2`). No se aplica máscara sobre el vocabulario: el modelo predice sobre los 1.972 tokens y aprende la legalidad implícitamente a partir de las partidas.

Los datos de entrenamiento son 10 millones de partidas de Lichess (ambos jugadores con Elo 1000-1300, tiempo base ≥ 180 s, tablas incluidas), las mismas partidas y en el mismo orden que `chess-pgn-weak`, con un promedio de 61,1 movimientos por partida y 610,6 millones de movimientos totales; se reservan 5.000 partidas para validación. El entrenamiento usa entropía cruzada por token en ventanas que comienzan al inicio de una partida, con 128 ventanas de 184 movimientos (23.552 tokens) por paso, AdamW (beta 0,9/0,95, weight decay 0,1), learning rate 2e-4 tras 2.000 pasos de warmup y decaimiento coseno hasta 2e-5 en 200.000 pasos, en bf16 sobre una única GPU B200, con early stopping tras 16 evaluaciones sin mejora contadas a partir de la primera época (no se activó). Después se aplican tres etapas de fine-tuning encadenadas, cada una partiendo de los mejores pesos de la etapa anterior con optimizador nuevo, con learning rates máximos de 5e-5, 2e-5 y 1e-5 tras 20.000 pasos de warmup, también con early stopping. Las pérdidas en validación (nats por movimiento) por etapa son 1,5376 (base, mejor a los 199.000 pasos), 1,5358 (ft1, 500 pasos), 1,5343 (ft2, 1.000 pasos) y 1,5311 (ft3, 12.000 pasos). El checkpoint publicado corresponde a la última etapa, con 212.500 pasos de optimizador acumulados en su ruta.

## Capacidades

- Generación de la siguiente jugada en formato UCI a partir del historial completo de movimientos de la partida (por ejemplo, `; e2e4 e7e5 g1f3 ...`).
- Predicción sobre todo el espacio de jugadas UCI, incluyendo enroques (codificados como `e1g1`, etc.) y promociones.
- Inferencia de legalidad de forma implícita a partir de los datos, sin representación explícita del tablero ni reglas programadas.
- Generación de partidas completas o parciales con muestreo o decodificación greedy (`temperature=0.0`).
- Resampleo interno en la utilidad de generación: hasta 5 intentos si la jugada predicha es ilegal.
- Lectura de hasta 184 movimientos de contexto, lo que cubre aproximadamente 2,9 partidas de esta franja de nivel.
- No dispone de soporte de tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Simulación de jugadores de nivel intermedio-bajo: el modelo reproduce el estilo de jugadores con Elo 1000-1300, incluidos sus errores, lo que lo hace adecuado para generar adversarios sintéticos o partidas de prueba con un nivel de juego realista en lugar de motor perfecto.
- Análisis de modelado de errores humanos: dada una posición y su historial, se puede consultar la probabilidad que asigna el modelo a la jugada realmente jugada frente a otras, útil para estudiar por qué un jugador de esa franja elige ciertos movimientos.
- Generación de datos sintéticos de partidas: con muestreo aleatorio (`temperature > 0`) se pueden producir partidas nuevas dentro de la distribución de nivel 1000-1300 para aumentar corpus de entrenamiento de otros modelos o para pruebas de carga de pipelines de ajedrez.
- Estudio controlado de efecto del corpus: junto a `chess-pgn-strong-twin`, permite aislar el impacto del nivel de los datos en el rendimiento, manteniendo constante arquitectura y receta de entrenamiento, en experimentos de scaling o de análisis de datos.
- Benchmark de representación sin reglas: sirve como línea base para evaluar si un transformer pequeño puede aprender la dinámica del ajedrez solo a partir de secuencias de movimientos, comparándolo con modelos que sí ven el tablero (`chess-board-weak`).
- Predicción de continuación en herramientas de revisión de partidas: dado un PGN en formato UCI, el modelo puede proponer la jugada más probable que un jugador de ese nivel habría hecho a continuación, útil para anotación automática o para generar variantes plausibles de una partida dada.
- Docencia y divulgación: permite ilustrar conceptos de tokenización específica de dominio, entrenamiento de transformers pequeños y evaluación de modelos generativos en dominios estructurados sin representación explícita del estado.

## Benchmarks y rendimiento

Los datos publicados en la model card evalúan la coincidencia entre la jugada principal predicha y la jugada realmente jugada en 1.000 posiciones de validación de cada franja de nivel (seleccionando la mejor jugada legal):

| Modelo | Partidas 1000-1300 | Partidas 2400+ |
|---|---|---|
| `chess-pgn-weak-twin` (este modelo) | 52,3 % | 40,8 % |
| `chess-pgn-weak` | 52,1 % | 41,1 % |

Probabilidad asignada a jugadas ilegales en las mismas posiciones (T=1, un movimiento muestreado): 1,7 % en partidas 1000-1300 y 2,2 % en partidas 2400+.

Pérdida en validación (nats por movimiento) a lo largo del entrenamiento: 1,5376 en la etapa base, 1,5358 tras la primera etapa de fine-tuning, 1,5343 tras la segunda y 1,5311 tras la tercera (checkpoint publicado).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a este dominio.

## Requisitos de hardware

- VRAM estimada para inferencia: con 52,6 M de parámetros en precisión completa (bf16/fp16) los pesos ocupan aproximadamente 105 MB; en fp32 unos 210 MB. El consumo real dependerá del marco de ejecución y del tamaño de lote, pero en cualquier caso es muy inferior a 1 GB para inferencia con lotes pequeños.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere GPU de centro de datos. Funciona en CPU (la model card muestra un ejemplo con `dev="cpu"`). Para entrenamiento se usó una B200, pero para inferencia no es necesaria.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos ~1 GB de VRAM libre (RTX 3060, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: la model card solo documenta uso directo con PyTorch y `safetensors` mediante el código del repositorio (`pgn_model.py`, `move_tokens.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de entrada | Rendimiento (jugada top = jugada real, 1000-1300) | Licencia |
|---|---|---|---|---|---|
| `chess-pgn-weak-twin` (este modelo) | 52,6 M | 184 movimientos | PGN tokenizado por jugada UCI | 52,3 % | MIT |
| `chess-pgn-weak` | No disponible (mismo transformer de 51 M según la model card) | No disponible | PGN tokenizado por carácter | 52,1 % | MIT |
| `chess-pgn-strong-twin` | 52,6 M (según la model card, mismo transformer) | 184 movimientos | PGN tokenizado por jugada UCI, entrenado con partidas 2400+ | No disponible para esta franja; la model card no detalla cifras de este modelo | MIT |
| `chess-board-weak` | No disponible | No disponible | Tablero actual (no historial) | No disponible | MIT |

Todos los modelos comparables pertenecen al mismo autor (Arisp) y están publicados en Hugging Face con licencia MIT. El modelo `chess-board-weak` se recomienda en la model card como opción por defecto si el lector no tiene preferencia por el enfoque PGN.

## Limitaciones y advertencias

- El modelo solo conoce la posición a través del historial de movimientos; no ve el tablero ni las reglas, por lo que puede predecir jugadas ilegales (probabilidad del 1,7 % en partidas 1000-1300 y 2,2 % en 2400+ con T=1). La utilidad de generación resamplea hasta 5 intentos y devuelve `None` si todos son ilegales.
- Las partidas de más de 184 movimientos no caben en el contexto; según la model card, el 0,18 % de las partidas de validación supera esa longitud.
- El modelo imita el nivel de juego de la franja 1000-1300, incluidos los errores; no es un motor de ajedrez ni debe usarse como tal.
- El rendimiento fuera de la distribución de entrenamiento (partidas de nivel 2400+, aperturas atípicas, variantes del ajedrez) cae notablemente (40,8 % de coincidencia en partidas 2400+ frente a 52,3 % en 1000-1300).
- No hay información sobre sesgos, alucinaciones o comportamiento en idiomas distintos del dominio de ajedrez; el modelo no es un modelo de lenguaje natural y no debe evaluarse como tal.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo se distribuye sin garantías y su autor lo califica explícitamente como no apto para uso como motor.
- La model card indica que el nombre del repositorio (`chess-moves-1000-1300`) corresponde a un nombre anterior; el nombre actual del modelo en la card es `chess-pgn-weak-twin`. Conviene usar el identificador de Hugging Face (`Arisp/chess-moves-1000-1300`) para descargarlo, pero el nombre del modelo en la documentación es el segundo.
- El código de inferencia debe extraerse junto con los pesos (`pgn_model.py`, `move_tokens.py`, `config.json` y `model.safetensors`); el repositorio no publica un pipeline estándar de Hugging Face para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Arisp/chess-moves-1000-1300
- `chess-pgn-weak` (gemelo a nivel de carácter): https://huggingface.co/Arisp/chess-pgn-weak
- `chess-pgn-strong-twin` (gemelo entrenado con partidas 2400+): https://huggingface.co/Arisp/chess-pgn-strong-twin
- `chess-board-strong`: https://huggingface.co/Arisp/chess-board-strong
- `chess-board-weak`: https://huggingface.co/Arisp/chess-board-weak
- `chess-board-strong-twin`: https://huggingface.co/Arisp/chess-board-strong-twin
- `chess-board-strong-rl`: https://huggingface.co/Arisp/chess-board-strong-rl
- `chess-board-weak-rl`: https://huggingface.co/Arisp/chess-board-weak-rl
- `chess-board-strong-5ep`: https://huggingface.co/Arisp/chess-board-strong-5ep
- `chess-board-strong-5ep-reply`: https://huggingface.co/Arisp/chess-board-strong-5ep-reply
- `chess-pgn-strong`: https://huggingface.co/Arisp/chess-pgn-strong
- `chess-pgn-strong-seed1`: https://huggingface.co/Arisp/chess-pgn-strong-seed1
