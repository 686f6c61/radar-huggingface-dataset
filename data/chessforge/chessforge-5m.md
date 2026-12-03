# chessforge/chessforge-5m

## Resumen

chessforge-5m es un modelo de ajedrez de 5,12 millones de parámetros desarrollado por Rishiraj Acharya (investigador independiente) y Soumik Rakshit (eka.care), publicado bajo la organización chessforge en Hugging Face. No es un motor de ajedrez convencional orientado a maximizar la fuerza de juego, sino un modelo de imitación del comportamiento humano que predice conjuntamente la jugada seleccionada por un ajedrecista y su esfuerzo cognitivo normalizado (tiempo de reflexión). Resuelve el problema de modelar la alineación humano-IA en ajedrez: reproducir no solo qué mueve un humano, sino cuánto piensa antes de mover.

La arquitectura es un transformer tipo Chessformer implementado en JAX / Flax NNX, con 8 capas, dimensión oculta de 192 y 6 cabezas de atención, entrenado sobre 512 millones de posiciones. Incorpora innovaciones como un sesgo de atención geométrico espacial con máscaras analíticas de línea de visión, rayos X y clavadas, además de un módulo de atención cruzada para el readout global y una factorización bilineal de rango 16 que condiciona la política de jugadas al esfuerzo cognitivo estimado.

Su relevancia radica en que, con menos parámetros que MAIA-3-5M (5,12M frente a 5,23M), supera a modelos mucho mayores en predicción de jugadas humanas y calibración de resultados, lo que lo convierte en una referencia eficiente para investigación en clonación de comportamiento y alineación humano-IA en ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Chessformer (8 capas, D=192, 6 cabezas, Pre-RMSNorm + QK-Norm MHA + SwiGLU), JAX / Flax NNX |
| Parametros totales | 5.123.809 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (entrada basada en tablero de 64 casillas, no en secuencia de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de ajedrez, sin capacidades de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | Flax / NNX (librería flax); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer Chessformer con 8 capas y dimensión oculta de 192, que procesa el estado del tablero como 64 tokens (uno por casilla) con un flujo residual en fp32. Frente a MAIA-3, introduce un estado de tablero completamente markoviano (v3): historial de piezas, derechos de enroque relativos, casilla de peón al paso y repeticiones Zobrist. Además, condiciona la predicción con relojes bilaterales enmascarados en escala logarítmica, una puerta has_clock y un embedding de formato (Blitz / Rapid / OTB-Classical), junto con un embedding de título humano (CM/NM, FM, IM, GM) a través de un cuello de botella AdaLN de 128 dimensiones y un Elo codificado con 16 funciones RBF.

La atención incorpora un sesgo geométrico espacial (d1=8) y un Ray-GAB de copia cero que codifica analíticamente líneas de visión sin bloqueadores, con un bloqueador (clavadas, rayos X) y dos bloqueadores. El readout global usa un CrossAttentionPool post-trunk con tokens [CLS_VALUE, CLS_PONDER]. La cabeza de política combina una prior de casilla de origen, una residual de atención de las dos últimas capas, una prior de esfuerzo HL-Gauss (16 bins) y un EffortMoveResidual bilineal de rango 16 que condiciona los logits de jugada al esfuerzo cognitivo. Se entrena con 512 millones de posiciones (frente a los 4.100 millones de MAIA-3), todas con fecha límite en julio de 2025, y se evalúa zero-shot en conjuntos post-cutoff de agosto-septiembre de 2025 anotados con Stockfish 16 a 5.000 nodos por jugada.

## Capacidades

- Predicción de jugada humana: estima la distribución de probabilidad sobre jugadas legales dado un estado de tablero, con una precisión del 60,55% en ajedrez online titulado y del 54,87% en clásico OTB de la FIDE.
- Predicción de esfuerzo cognitivo: modela una distribución HL-Gauss de 16 bins sobre el esfuerzo normalizado u en [0,1], con correlación de Pearson r=0,6559 y MAE=0,1024.
- Factorización conjunta jugada-esfuerzo: condiciona la política de jugadas al esfuerzo estimado mediante EffortMoveResidual, capturando la diferencia entre intuición rápida (System-1) y cálculo lento (System-2), con información mutua I(A;U|S)=0,0260 nats.
- Calibración de resultado (WDL): predice victoria/empate/derrota con una precisión del 61,54% en online y del 62,21% en OTB.
- Condicionamiento por formato y reloj: distingue Blitz, Rapid y OTB-Classical e incorpora relojes bilaterales.
- Condicionamiento por nivel y título: usa Elo (16 RBF), asimetría de rating y título oficial (CM/NM, FM, IM, GM).
- Motor UCI: la model card lo etiqueta como uci-engine, lo que permite integrarlo en interfaces de ajedrez compatibles con UCI.
- Sin capacidades de lenguaje natural, visión, audio ni tool calling; es un modelo específico de dominio ajedrecístico.

## Casos de uso

- Análisis de alineación humano-IA: comparar las jugadas predichas por el modelo con las de humanos reales en posiciones Anti-SF (donde el humano discrepa del motor) para estudiar sesgos cognitivos y errores sistemáticos.
- Entrenamiento y tutoría personalizada: usar el condicionamiento por Elo y título para generar recomendaciones ajustadas al nivel del jugador, mostrando jugadas plausibles para su rango en lugar de las óptimas del motor.
- Modelado de gestión del tiempo: predecir el tiempo de reflexión esperado en cada posición para analizar la distribución de esfuerzo cognitivo en partidas online y OTB.
- Investigación en clonación de comportamiento: emplear el modelo como referencia ligera (5,12M parámetros) para experimentos de behavioral cloning en ajedrez con bajo coste computacional.
- Evaluación de jugadores y detección de anomalías: comparar el esfuerzo y las jugadas observadas con la distribución predicha para identificar patrones atípicos o posibles asistencias externas.
- Integración como motor UCI en herramientas de análisis: desplegar el modelo en interfaces compatibles con UCI para obtener líneas de juego "humanas" en lugar de líneas de máximo rendimiento.
- Estudio de calibración de resultados: analizar la probabilidad de victoria/empate/derrota estimada por el modelo en función del formato y del nivel de los jugadores.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), sobre conjuntos post-cutoff de agosto-septiembre de 2025:

| Benchmark | Metrica | chessforge-5m | MAIA-3-5M | MAIA-3-23M | MAIA-3-79M |
|---|---|---|---|---|---|
| Eval-Titled-Online | Move Accuracy (%) | 60,55 | 59,00 | No disponible | No disponible |
| Eval-Titled-Online | Top-3 (%) | 87,37 | 86,15 | No disponible | No disponible |
| Eval-Titled-Online | Perplexity | 3,143 | 3,330 | No disponible | No disponible |
| Eval-Titled-Online | WDL Value Accuracy (%) | 61,54 | 59,77 | No disponible | 60,64 |
| Eval-FIDE-OTB | Move Accuracy (%) | 54,87 | 51,99 | 54,57 | No disponible |
| Eval-FIDE-OTB | Top-3 (%) | 83,69 | No disponible | No disponible | No disponible |
| Eval-FIDE-OTB | Perplexity | 3,721 | No disponible | No disponible | No disponible |
| Eval-FIDE-OTB | WDL Value Accuracy (%) | 62,21 | No disponible | No disponible | 57,08 |

El autor reporta además significación estadística con prueba de McNemar pareada: +1,55% de precisión frente a MAIA-3-5M en online (χ²=211,11, p=7,88×10⁻⁴⁸) y +2,88% en OTB (χ²=892,78, p=3,64×10⁻¹⁹⁶). Frente a MAIA-3-23M en OTB, la mejora es de +0,30% (p=7,28×10⁻⁴).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 5,12M de parámetros (el repositorio completo ocupa 0,1 GB), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutarlo.
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas tarjetas de gama baja.
- Opciones de despliegue: al estar implementado en JAX / Flax NNX, requiere el stack de JAX; la model card lo etiqueta como motor UCI, por lo que puede integrarse en interfaces UCI. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Move Acc Online (%) | Move Acc OTB (%) | WDL Acc OTB (%) | Licencia |
|---|---|---|---|---|---|---|
| chessforge-5m | 5,12M | Jugada + esfuerzo cognitivo, Markov completo | 60,55 | 54,87 | 62,21 | Apache 2.0 |
| MAIA-3-5M | 5,23M | Jugada humana, Blitz | 59,00 | 51,99 | No disponible | No disponible |
| MAIA-3-23M | No disponible | Jugada humana | No disponible | 54,57 | No disponible | No disponible |
| MAIA-3-79M | No disponible | Jugada humana | No disponible | No disponible | 57,08 | No disponible |

chessforge-5m iguala o supera a modelos hasta 15,4 veces mayores en calibración de resultados y a MAIA-3-23M en predicción de jugadas OTB con 4,5 veces menos parámetros y 8 veces menos datos de entrenamiento.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (campo verified=false en el model-index).
- El modelo imita el comportamiento humano, incluidos sus errores; no está diseñado para maximizar la fuerza de juego ni para sustituir a un motor de análisis como Stockfish.
- La predicción de esfuerzo cognitivo depende de la disponibilidad de relojes; en contextos sin reloj se activa la puerta has_clock y la señal puede degradarse.
- El condicionamiento por título y Elo requiere metadatos fiables del jugador; entradas mal etiquetadas pueden sesgar las predicciones.
- No dispone de capacidades de lenguaje natural, por lo que no puede explicar sus predicciones en texto sin un componente externo.
- No se documentan sesgos específicos más allá de los inherentes a los datos de entrenamiento (partidas online tituladas y OTB de la FIDE), que pueden sobrerrepresentar ciertos estilos o niveles.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican garantías ni soporte.
- Al ser un modelo de 5M de parámetros, su capacidad de generalización a formatos o niveles poco representados en los datos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chessforge/chessforge-5m
- Modelo insignia más grande: https://huggingface.co/chessforge/chessforge-35m
- Organización en Hugging Face: https://huggingface.co/chessforge
- Repositorio de código: https://github.com/soumik12345/chessforge
- Perfil del autor Rishiraj Acharya: https://profile.google.com/@rishirajacharya
- eka.care (afiliación de Soumik Rakshit): https://eka.care
