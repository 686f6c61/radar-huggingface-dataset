# Arisp/chess-moves-2400plus

## Resumen

chess-pgn-strong-twin es un modelo de lenguaje especializado en ajedrez desarrollado por Arisp (publicado originalmente en el Hub como chess-moves-2400plus). Es un transformer decoder-only de 52,6 millones de parametros que lee y genera partidas de ajedrez a nivel de movimiento (un token UCI por jugada), en lugar de a nivel de caracter, y aprendio exclusivamente de partidas de Lichess en las que ambos jugadores tenian una puntuacion de 2400 o superior.

El modelo nunca ve el tablero ni las reglas del ajedrez: aprende la legalidad de los movimientos a partir de los datos. Es el gemelo "a nivel de movimiento" de chess-pgn-strong (que opera a nivel de caracter), con los mismos juegos y la misma receta de entrenamiento: 10 millones de partidas de entrenamiento y 5.000 retenidas, con una media de 88,4 movimientos por partida.

Es relevante como ejemplo de modelado generativo de dominios estructurados con una tokenizacion semantica (1.972 tokens frente a unos 33 del modelo por caracteres), y porque su coste por partida en bits (173,0) es practicamente identico al del modelo por caracteres (171,7), lo que permite comparar ambas representaciones. El checkpoint publico corresponde a la tercera etapa de ajuste fino (213.500 pasos de optimizador) con una perdida retenida de 1,3682 nats por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (16 capas, d=512, 8 cabezas, MLP con ReLU, posiciones aprendidas) |
| Parametros totales | 52.552.704 (52,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 184 movimientos (equivale a 1.024 caracteres del modelo por caracteres) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio especifico: notacion UCI de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Transformer decoder-only con 16 capas, dimension de modelo 512, 8 cabezas de atencion, MLP con activacion ReLU y embeddings posicionales aprendidos. La diferencia clave respecto al modelo por caracteres es el vocabulario: 1.972 tokens, formados por los 1.792 pares origen-destino posibles de dama y caballo (incluido el enroque como e1g1, etc.), 176 promociones, el token `;` (inicio de partida) y los resultados 1-0, 0-1 y 1/2-1/2. Una partida se representa como `; e2e4 e7e5 g1f3 ... 1-0`. No se enmascara ningun token: el modelo predice sobre los 1.972 tokens y aprende la legalidad a partir de los datos.

Los datos son las mismas partidas que las del modelo por caracteres, en el mismo orden: 10.000.000 de partidas de entrenamiento y 5.000 retenidas de Lichess (marzo de 2023 a junio de 2025), con ambos jugadores a 2400+, tiempo base de al menos 180 segundos y tablas incluidas, convertidas movimiento a movimiento desde SAN. Entrenamiento con entropia cruzada next-token sobre ventanas que comienzan al inicio de una partida, 128 ventanas por paso (cada paso ve unas 270 partidas). Optimizador AdamW (betas 0,9/0,95, weight decay 0,1), lr 2e-4 tras 2.000 pasos de calentamiento, coseno hasta 2e-5 en 200.000 pasos, bf16 y una sola GPU H100. Despues, tres etapas de ajuste fino, cada una partiendo de los mejores pesos de la anterior con optimizador nuevo y parada temprana (lr pico 5e-5, 2e-5 y 1e-5 tras 20.000 pasos de calentamiento).

Perdida retenida por etapa (nats por token): base 1,3801 (mejor en el paso 199.500); ft1 1,3767 (paso 500); ft2 1,3749 (paso 1.000); ft3 1,3682 (paso 12.500). El checkpoint publicado es el de la ultima etapa, con 213.500 pasos de optimizador acumulados.

## Capacidades

- Generacion de movimientos de ajedrez en notacion UCI a partir del historial de jugadas, sin acceso al tablero ni a las reglas.
- Prediccion de fin de partida (1-0, 0-1, 1/2-1/2) como parte de la secuencia.
- Modelado generativo de partidas completas condicionado al historial (temperature=0 para decodificacion determinista).
- Reintento con remuestreo ante movimientos ilegales (hasta 5 intentos) mediante la funcion `generate_moves`.
- Aprendizaje implicito de legalidad y de calidad de jugada de jugadores de 2400+ sin supervisar reglas.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues genericas.

## Casos de uso

- Prediccion de la siguiente jugada en visores y analizadores de partidas: dado el historial UCI, el modelo devuelve la jugada mas probable (top-1 coincide con la jugada jugada en el 54,9% de los casos en 4.875 partidas retenidas), util para autocompletar o detectar desvios en un estudio.
- Evaluacion comparativa de representaciones en investigacion de NLP: permite medir bits por partida y perplejidad frente a un modelo equivalente a nivel de caracter (173,0 vs 171,7 bits por partida), igestionando si la tokenizacion semantica compensa el mayor vocabulario.
- Generacion de partidas sinteticas de estilo humano fuerte para ampliar conjuntos de datos de entrenamiento o para pruebas de regresion de sistemas de registro PGN.
- Analisis de sorpresa por jugada en entrenadores: la sorpresa en nats de cada movimiento (1,3728 de media) sirve para señalar errores o jugadas inesperadas dentro de la banda 2400+.
- Filtrado y limpieza de bases de datos ajedreztisticas: al detectar movimientos con baja verosimilitud o secuencias que terminan fuera de lo esperable, puede marcar partidas corruptas o mal transcritas.
- Docencia sobre modelos de lenguaje: ejemplo real de transformer pequeno (52,6 M) entrenado sobre un dominio formal, sin reglas explicitas, para ilustrar sobreajuste de vocabulario, legalidad emergente y comparacion entre tokenizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K). Los unicos datos de evaluacion proporcionados son internos del autor sobre el mismo conjunto retenido.:

| Metrica | chess-pgn-strong (caracteres) | chess-pgn-strong-twin (movimientos) |
|---|---|---|
| Bits por partida (4.875 partidas, 417.045 movimientos) | 171,7 | 173,0 |
| Sorpresa del movimiento jugado (nats) | 1,3587 | 1,3728 |
| Resultado (nats) | 2,418 | 2,467 |
| Top-1 igual al movimiento jugado | no disponible | 54,9% |

| Etapa | Mejor tras (pasos) | Perdida retenida (nats por token) |
|---|---|---|
| base | 199.500 | 1,3801 |
| ft1 | 500 | 1,3767 |
| ft2 | 1.000 | 1,3749 |
| ft3 (checkpoint publicado) | 12.500 | 1,3682 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 105 MB en fp32 (52,6 M de parametros x 4 bytes), alrededor de 53 MB en bf16/fp16 y unos 27 MB en int8. No se dispone de cifras de cuantizacion oficiales.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor entrena en H100, pero para inferencia es innecesaria.
- Cabe con holgura en GPU de consumo: cualquier RTX, e incluso en CPU, como muestra el ejemplo de uso del autor con `dev="cpu"`.
- Opciones de despliegue: el modelo se carga con `safetensors.torch.load_file` y el codigo propio del repositorio (`pgn_model.py`, `move_tokens.py`); no hay soporte anunciado para vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput estimados: no disponible; por el tamano del modelo y el decodificado autoregresivo (hasta 184 movimientos) la latencia por partida sera baja, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Representacion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chess-pgn-strong-twin (este) | 52,6 M | 184 movimientos | UCI, un token por movimiento | 173,0 bits/partida; perdida 1,3682 nats/token | MIT | Hugging Face |
| chess-pgn-strong | 51 M (segun la model card) | 1.024 caracteres | SAN, un token por caracter | 171,7 bits/partida; sorpresa 1,3587 nats | MIT | Hugging Face |
| chess-pgn-strong-rl | no disponible | no disponible | PGN a nivel de caracter | no disponible | MIT | Hugging Face |
| chess-board-strong | no disponible | no disponible | Tablero (posicion actual) | no disponible | MIT | Hugging Face |

La familia incluye tambien variantes "weak" (jugadores de 1000-1300), un segundo entrenamiento con otra semilla (`chess-pgn-strong-seed1`) y variantes RL; el autor recomienda chess-board-strong o chess-board-weak si duda entre opciones.

## Limitaciones y advertencias

- Solo conoce la posicion a traves del historial de movimientos; puede predecir movimientos ilegales, que se remuestrean hasta 5 intentos (si los 5 fallan, `generate_moves` devuelve None).
- Las partidas de mas de 184 movimientos (aproximadamente el 2%) no caben en el contexto.
- Juega como un humano fuerte de su banda, con errores incluidos; no es un motor de ajedrez ni se ha entrenado con busqueda.
- No hay datos de sesgos; al entrenarse solo con partidas de 2400+ de Lichess, el estilo esta sesgado hacia esa poblacion y plataforma.
- Riesgo de alucinacion limitado al dominio: puede producir secuencias verosimiles pero ilegales o resultados incoherentes con la posicion.
- La licencia MIT permite uso comercial sin restricciones conocidas; no obstante, el uso del modelo requiere el codigo auxiliar del repositorio para cargar y generar.
- No hay pesos cuantizados publicados ni integracion con frameworks de inferencia estandar; la puesta en produccion exige envolver el codigo del autor.
- El ID del modelo en el Hub (chess-moves-2400plus) no coincide con el nombre usado en la model card (chess-pgn-strong-twin, tambien referenciado como Arisp/chess-pgn-strong-twin en el ejemplo de codigo); conviene verificar la ruta al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Arisp/chess-moves-2400plus
- Modelo relacionado (por caracteres): https://huggingface.co/Arisp/chess-pgn-strong
- Variante debil: https://huggingface.co/Arisp/chess-pgn-weak-twin
- Variante RL: https://huggingface.co/Arisp/chess-pgn-strong-rl
- Variantes de tablero: https://huggingface.co/Arisp/chess-board-strong y https://huggingface.co/Arisp/chess-board-weak
