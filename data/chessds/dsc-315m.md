# ChessDS/DSC-315M

## Resumen

DSC-315M es un modelo neuronal disenado para predecir jugadas humanas de ajedrez, con enfasis en el juego de maestros y grandes maestros. Lo desarrolla ChessDS y reimplementa de forma independiente la arquitectura Chessformer, introducida por el equipo de Maia-3 (Monroe, Eilender, Chalmers, Tang y Anderson), anadiendo entradas adicionales de contexto de partida. El modelo asigna una probabilidad a cada jugada legal desde una posicion dada, condicionada por las valoraciones de los jugadores y el contexto de la partida.

Se trata del modelo mas grande y preciso de la familia DSC, con 314.624.966 parametros distribuidos en 22 capas de anchura 1280 y 40 cabezas de atencion. Su rasgo distintivo frente a los modelos basados en FEN es que lee la posicion actual y hasta 7 posiciones anteriores, lo que le permite modelar el comportamiento humano incorporando el historial de la partida. Ademas devuelve probabilidades auxiliares de victoria, tablas y derrota para el bando que mueve.

Es relevante porque aborda una tarea distinta a la de los motores de ajedrez tradicionales: no busca la jugada optima, sino la jugada que un humano de determinado nivel probablemente jugaria. Esto lo hace util para entrenamiento, analisis del comportamiento humano y modelado cognitivo del ajedrez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chessformer (reimplementacion y extension), transformer con 22 capas, anchura 1280, 40 cabezas de atencion, normalizacion de query y key en cada capa |
| Parametros totales | 314.624.966 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | posicion actual mas hasta 7 posiciones anteriores |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | no disponible (modelo especifico de ajedrez, no linguistico) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (fp32) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Chessformer, un transformer adaptado al tablero de ajedrez que procesa la posicion como una secuencia de casillas y piezas. La implementacion de DSC anade entradas de contexto de partida (valoraciones de los jugadores, control de tiempo, sistema de puntuacion y sede derivada) y consume el historial de hasta 7 posiciones previas mediante un `chess.Board` con su pila de movimientos. Incluye normalizacion de query y key en todas las capas y produce, ademas de la distribucion sobre jugadas legales, probabilidades auxiliares de victoria, tablas y derrota.

El preentrenamiento utilizo 2.099.994.624 posiciones muestreadas (1.326.209.024 distintas) procedentes de partidas de Lichess (junio de 2020 a diciembre de 2025; ambos jugadores con 2200+ en rapid y classical, 2500+ en blitz, sin bullet; licencia CC0) y de partidas presenciales de The Week in Chess (numeros 1 a 1642, hasta abril de 2026). Se excluyeron como objetivo las jugadas de Lichess realizadas con menos de 30 segundos restantes y todas las posteriores de esa partida. El ajuste fino empleo 71.491.584 posiciones, con dos pasadas sobre 437.051 partidas presenciales classical con ambos jugadores por encima de 2400. Las partidas de evaluacion se excluyeron del entrenamiento mediante huella de partida (fingerprint).

## Capacidades

- Prediccion de jugadas humanas: asigna una probabilidad a cada jugada legal desde la posicion actual, condicionada por las valoraciones de los jugadores y el contexto de la partida.
- Modelado del historial: lee hasta 7 posiciones anteriores cuando se le pasa un `chess.Board` con su pila de movimientos.
- Prediccion de resultado: devuelve probabilidades auxiliares de victoria, tablas y derrota para el bando que mueve.
- Condicionamiento por nivel de juego: las valoraciones de los jugadores modulan la prediccion; por defecto se asume 2578 (media del conjunto de ajuste fino classical de nivel GM).
- Contexto de partida configurable: control de tiempo, sistema de puntuacion y sede derivada; por defecto classical y FIDE.
- Deteccion de repeticiones: mediante pila completa de movimientos o el parametro explicito `repetition=(seen_once_before, seen_twice_before)`.
- Integracion como motor UCI: descargas listas para usar en Windows x64, Linux x64, Apple silicon e Intel Mac.
- No soporta tool calling, agentes, vision ni audio; es un modelo especializado exclusivamente en ajedrez.

## Casos de uso

- Entrenamiento de ajedrecistas: dado un tablero con historial, el modelo estima que jugada es mas probable en un nivel dado, lo que permite comparar la eleccion del jugador con la distribucion esperada y detectar desviaciones de estilo o errores tipicos.
- Analisis del comportamiento humano en investigacion: permite estudiar como varian las decisiones con el nivel de juego, el control de tiempo y el contexto de la partida, gracias al condicionamiento por valoraciones y a la prediccion de resultados.
- Preparacion de aperturas y repertorio: al modelar las jugadas probables de un rival de rating conocido, se pueden anticipar lineas y preparar respuestas en funcion de la distribucion de probabilidad.
- Herramientas de analisis en GUI de ajedrez: al distribuirse como motor UCI, se integra en interfaces como Arena, Cute Chess o similar para explorar la probabilidad de jugadas humanas junto al analisis de motor.
- Docencia y divulgacion: permite ilustrar por que un humano de cierto nivel elige una jugada concreta y como se aleja de la jugada optima del motor, con probabilidades cuantificadas.
- Modelado de la toma de decisiones bajo presion de tiempo: al condicionar por control de tiempo y excluir del entrenamiento jugadas con menos de 30 segundos restantes en Lichess, sirve para estudiar el efecto del reloj en la eleccion de jugadas.
- Evaluacion de la previsibilidad de jugadores: la probabilidad asignada a la jugada realmente jugada y la log loss permiten medir cuanto se ajusta un jugador al modelo poblacional de su nivel.

## Benchmarks y rendimiento

Resultados en el conjunto retenido de 81.939 partidas classical 2400+ (6.698.641 movimientos) y en partidas nuevas (816 partidas de TWIC numeros 1668 a 1673, 71.548 movimientos), con valoraciones reales e historial:

| Conjunto / valoraciones, historial | Modelo | top-1 | top-3 | log loss |
|---|---|---:|---:|---:|
| Retenido / reales, historial | DSC-315M | 64,03% | 90,39% | 0,9988 |
| Retenido / reales, historial | DSC-150M | 62,74% | 89,63% | 1,0384 |
| Retenido / reales, historial | Maia-3 79M | 57,61% | 86,04% | 1,2210 |
| Retenido / reales, historial | Maia-3 23M | 56,39% | 85,06% | 1,2644 |
| Partidas nuevas / reales, historial | DSC-315M | 63,29% | 89,96% | 1,0228 |

Diferencia DSC-315M menos DSC-150M en el conjunto retenido: +1,29 pp en top-1 (IC 95% [+1,27, +1,32]), +0,76 pp en top-3 ([+0,75, +0,78]) y -0,0396 en log loss ([-0,0399, -0,0393]), con intervalo bootstrap pareado por partida completa ponderado por posicion. Las puntuaciones de DSC-315M se calcularon en fp32 con TF32 desactivado en GPU NVIDIA H100; las referencias de DSC-150M y Maia-3 en GPU NVIDIA RTX PRO 4500; las de partidas nuevas en Apple silicon (MPS).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos fp32 ocupan aproximadamente 1,26 GB (1.258.550.352 bytes), por lo que la inferencia cabe en GPU de consumo con holgura.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; el autor reporta evaluacion en NVIDIA H100, NVIDIA RTX PRO 4500 y Apple silicon (MPS).
- Cabe en GPU de consumo: si, incluidas tarjetas de gama media y media-baja con suficiente VRAM.
- Opciones de despliegue: paquete Python `chessds-dsc` (`pip install "git+https://github.com/ChessDS/chessds-dsc.git@v1"`), con descargas de modelo cacheadas y verificadas por sha256; binarios UCI listos para usar en Windows x64, Linux x64, Apple silicon e Intel Mac (macOS 26 o superior en Apple silicon, macOS 10.13.6 o superior en Intel).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (historial) | Top-1 (retenido) | Log loss | Licencia |
|---|---|---:|---:|---:|---|
| DSC-315M | 314,6M | hasta 7 posiciones previas | 64,03% | 0,9988 | cc-by-4.0 |
| DSC-150M | no disponible | hasta 7 posiciones previas (segun familia) | 62,74% | 1,0384 | no disponible |
| Maia-3 79M | 79M | historial, sin control de tiempo ni sistema de puntuacion | 57,61% | 1,2210 | no disponible |
| Maia-3 23M | 23M | historial, sin control de tiempo ni sistema de puntuacion | 56,39% | 1,2644 | no disponible |

## Limitaciones y advertencias

- Es un modelo de prediccion de jugadas humanas, no un motor de ajedrez: no busca la jugada optima y no debe usarse como sustituto de un motor de analisis.
- El modelo principal requiere un `chess.Board` con su pila de movimientos; pasar solo una FEN no aporta posiciones previas. Para posiciones sin historial debe usarse `dsc-315m-fen`.
- Las valoraciones omitidas se sustituyen por 2578 y el contexto omitido por classical y FIDE, lo que puede sesgar predicciones si el nivel real difiere.
- Entrenado principalmente con partidas de alto nivel (2200+ en Lichess, 2400+ en el ajuste fino classical); su comportamiento con jugadores de niveles bajos no esta documentado.
- Se excluyeron del entrenamiento las jugadas de Lichess con menos de 30 segundos restantes y las posteriores, lo que puede limitar la fidelidad en situaciones de apuro de tiempo.
- Riesgo de alucinacion en el sentido de asignar probabilidad a jugadas poco realistas en posiciones atipicas o fuera de la distribucion de entrenamiento; no se documentan sesgos especificos.
- Licencia cc-by-4.0: permite uso comercial con atribucion; conviene verificar los terminos exactos antes de redistribuir.
- No se han publicado datos de latencia ni throughput, ni informacion sobre cuantizaciones distintas de fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChessDS/DSC-315M
- Paper de Chessformer (Maia-3): https://arxiv.org/abs/2605.19091
- Codigo de Maia-3: https://github.com/CSSLab/maia3
- Repositorio del proyecto chessds-dsc: https://github.com/ChessDS/chessds-dsc
- Instrucciones de primer arranque en macOS: https://github.com/ChessDS/chessds-dsc/blob/main/standalone/MACOS_FIRST_RUN.md
