# ChessDS/DSC-315M-FEN

## Resumen

DSC-315M-FEN es un modelo neuronal disenado para predecir jugadas humanas de ajedrez, con enfasis en el juego de maestros y grandes maestros. Lo desarrolla ChessDS como parte de la familia DSC, y constituye una reimplementacion independiente y ampliada de Chessformer, la arquitectura introducida por el equipo de Maia-3 (Monroe, Eilender, Chalmers, Tang y Anderson). El modelo asigna una probabilidad a cada jugada legal desde una posicion dada, incorporando las valoraciones de los jugadores y contexto de partida como entradas adicionales.

La variante FEN trabaja exclusivamente con una unica posicion de tablero, sin utilizar posiciones anteriores, a diferencia del modelo principal `dsc-315m`, que acepta hasta 7 posiciones previas. Con 314.624.966 parametros, 22 capas, anchura 1280 y 40 cabezas de atencion, se posiciona como el modelo FEN mas preciso de la familia DSC. Ademas de la distribucion de probabilidad sobre jugadas, devuelve probabilidades auxiliares de victoria, tablas y derrota para el bando que mueve.

Su relevancia actual radica en la precision alcanzada en la prediccion del comportamiento humano en ajedrez: un top-1 del 62,94% y un top-3 del 89,85% en un conjunto de validacion de 81.939 partidas clasicas con jugadores de 2400+ Elo, superando de forma clara a Maia-3 79M (55,73% top-1) y Maia-3 23M (54,11% top-1). El modelo se distribuye con licencia CC-BY-4.0 y binarios UCI listos para usar en Windows, Linux y macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Chessformer (reimplementacion ampliada), transformer con 22 capas, anchura 1280, 40 cabezas de atencion, normalizacion de query y key en cada capa |
| Parametros totales | 314.624.966 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de posicion unica; no usa posiciones previas) |
| Tipos de cuantizacion | no disponible (pesos en fp32) |
| Idiomas soportados | no aplica (modelo especifico de ajedrez, no linguistico) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (`dsc-315m-fen-v1.safetensors`, 1.258.550.352 bytes, fp32); binarios UCI para Windows x64, Linux x64, Apple silicon e Intel Mac |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Chessformer, un transformer adaptado a la representacion de posiciones de ajedrez, con 22 capas, anchura 1280 y 40 cabezas de atencion. Cada capa incorpora normalizacion de query y key. La entrada combina la posicion en formato FEN (incluyendo bando a mover, derechos de enroque, casilla de captura al paso y contador de medios movimientos), las valoraciones de ambos jugadores, contexto de partida (control de tiempo y sistema de rating) y, opcionalmente, indicadores de repeticion de posicion. Las valoraciones omitidas toman por defecto 2578 Elo, la media del conjunto de ajuste fino clasico a nivel de gran maestro; el contexto omitido toma por defecto partidas clasicas y sistema FIDE.

El preentrenamiento utilizo 1.799.995.392 posiciones muestreadas (1.326.209.024 distintas) procedentes de partidas de Lichess (junio 2020 a diciembre 2025; ambos jugadores con 2200+ en rapida y clasica, 2500+ en blitz, sin bullet, licencia CC0) y de partidas presenciales de The Week in Chess (numeros 1 a 1642, hasta abril de 2026). Las jugadas de Lichess realizadas con menos de 30 segundos restantes, y todas las posteriores de esa partida, no se usaron como objetivo. El ajuste fino empleo 71.491.584 posiciones en dos pasadas sobre 437.051 partidas clasicas presenciales con ambos jugadores de 2400+. Las partidas de evaluacion se excluyeron del entrenamiento mediante huella digital (fingerprint) de partida, calculada como SHA-256 del FEN inicial, `|standard|` y las jugadas en UCI separadas por espacios.

## Capacidades

- Prediccion de jugadas humanas: asigna una probabilidad a cada jugada legal desde una posicion dada, condicionada por las valoraciones de los jugadores y el contexto de partida.
- Prediccion de resultado: devuelve probabilidades auxiliares de victoria, tablas y derrota para el bando que mueve.
- Entrada de contexto de partida: acepta control de tiempo y sistema de rating de forma independiente; el lugar se deriva del sistema de rating.
- Deteccion de repeticion: admite indicadores de repeticion mediante una pila completa de jugadas o el parametro explicito `repetition=(seen_once_before, seen_twice_before)`.
- Modelado del comportamiento humano: entrenado sobre partidas reales de jugadores de alto nivel, no sobre motores de ajedrez.
- Integracion como motor UCI: binarios autonomos que se seleccionan directamente en una interfaz grafica de ajedrez, sin necesidad de Python.
- Uso programatico: API Python (`chessds_dsc`) con verificacion sha256 y cache de descargas.
- No soporta: generacion de texto, codigo, vision, audio ni tool calling; es un modelo especifico de ajedrez.

## Casos de uso

- Analisis de partidas humanas: dado un registro de partida, el modelo puede puntuar cada jugada con su probabilidad bajo el nivel de los jugadores, permitiendo identificar errores atipicos o jugadas caracteristicas de un determinado rango de Elo.
- Entrenamiento y estudio personalizado: un jugador puede introducir su Elo real y obtener predicciones ajustadas a su nivel, usando el modelo como sparring que juega la jugada mas probable de un humano de fuerza similar.
- Investigacion sobre comportamiento humano en ajedrez: el conjunto de validacion de 81.939 partidas y la prediccion calibrada por rating permiten estudiar sesgos cognitivos y patrones de decision en funcion del nivel y el control de tiempo.
- Evaluacion de motores y modelos: sirve como referencia para comparar la "humanidad" de otros modelos o motores, midiendo la divergencia entre sus jugadas y la distribucion predicha por DSC-315M-FEN.
- Docencia y divulgacion: la prediccion de resultado (victoria/tablas/derrota) y la distribucion de jugadas permiten generar explicaciones sobre posiciones concretas y las expectativas realistas de cada bando.
- Integracion en plataformas de ajedrez: mediante la API Python o el binario UCI, se puede incorporar a analisis post-partida, sistemas de recomendacion de estudios o funcionalidades de "jugada mas humana" en interfaces web y de escritorio.
- Creacion de contenido y narracion de partidas: las probabilidades por jugada y de resultado facilitan la generacion automatica de comentarios cuantitativos sobre el desarrollo de una partida.

## Benchmarks y rendimiento

Conjunto de validacion: 81.939 partidas clasicas con jugadores de 2400+, 6.698.641 jugadas. "Real" indica la valoracion registrada de cada jugador. Evaluacion en fp32 con TF32 desactivado.

| Conjunto / ratings, historial | Modelo | top-1 | top-3 | log loss |
|---|---|---:|---:|---:|
| Validacion / real, sin historial | DSC-315M-FEN | 62,94% | 89,85% | 1,0300 |
| Validacion / real, sin historial | DSC-150M-FEN | 61,84% | 89,19% | 1,0633 |
| Validacion / real, sin historial | Maia-3 79M | 55,73% | 84,95% | 1,2798 |
| Validacion / real, sin historial | Maia-3 23M | 54,11% | 83,78% | 1,3319 |
| Validacion / real, con historial | DSC-315M (modelo principal, referencia) | 64,03% | 90,39% | 0,9988 |

Maia-3 se evaluo con las mismas posiciones y valoraciones, sin historial, y no dispone de entrada de control de tiempo ni sistema de rating; las valoraciones FIDE se pasaron sin conversion. DSC se ajusto sobre partidas clasicas presenciales, mientras que Maia-3 se entreno sobre Lichess. No existe todavia evaluacion sobre partidas jugadas despues del entrenamiento para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en fp32 ocupan aproximadamente 1,26 GB (1.258.550.352 bytes); con overhead de activaciones y contexto de ajedrez, el consumo real es moderado, aunque el dato exacto de VRAM no esta disponible en la informacion proporcionada.
- GPU recomendadas: la evaluacion oficial se realizo en NVIDIA H100 (DSC-315M-FEN) y NVIDIA RTX PRO 4500 (referencias DSC-150M-FEN y Maia-3), en fp32 con TF32 desactivado.
- GPU de consumo: por el tamano de los pesos (unos 1,26 GB en fp32), cabe con holgura en GPU de consumo; no se especifican modelos concretos ni requisitos minimos en la informacion disponible.
- Opciones de despliegue: binarios UCI autonomos para Windows x64, Linux x64, Apple silicon Mac (macOS 26 o posterior) e Intel Mac (macOS 10.13.6 o posterior), sin necesidad de Python; API Python instalable con `pip install "git+https://github.com/ChessDS/chessds-dsc.git@v1"`; comando `dsc-uci --model dsc-315m-fen`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / historial | top-1 (validacion) | top-3 (validacion) | log loss | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| DSC-315M-FEN | 314,6M | Posicion unica, sin historial | 62,94% | 89,85% | 1,0300 | CC-BY-4.0 | Hugging Face + binarios UCI |
| DSC-150M-FEN | no disponible | Posicion unica, sin historial | 61,84% | 89,19% | 1,0633 | no disponible | familia DSC |
| Maia-3 79M | 79M | Posicion unica, sin historial | 55,73% | 84,95% | 1,2798 | no disponible | paper y codigo publicos |
| Maia-3 23M | 23M | Posicion unica, sin historial | 54,11% | 83,78% | 1,3319 | no disponible | paper y codigo publicos |
| DSC-315M (principal) | no disponible | Hasta 7 posiciones previas | 64,03% | 90,39% | 0,9988 | no disponible | familia DSC |

## Limitaciones y advertencias

- Modelo de posicion unica: no utiliza posiciones anteriores, por lo que no puede aprovechar el historial de la partida; para ello existe el modelo principal `dsc-315m`, que acepta hasta 7 posiciones previas y obtiene mejores metricas (64,03% top-1).
- Sin evaluacion post-entrenamiento: no existen resultados sobre partidas jugadas despues del periodo de entrenamiento, lo que limita la confianza en la generalizacion temporal.
- Dependencia de las valoraciones: si se omiten las valoraciones, se asume 2578 Elo por defecto; predicciones con ratings mal especificados o no convertidos pueden degradarse (Maia-3 recibio ratings FIDE sin conversion en la comparativa).
- Sesgo de dominio: entrenado sobre partidas de Lichess de alto nivel y partidas presenciales de The Week in Chess, con ajuste fino en clasicas de 2400+; el comportamiento en niveles bajos, bullet o controles de tiempo no representados puede ser menos fiable.
- Repeticion no registrada en FEN: sin una pila de jugadas o el parametro `repetition`, la repeticion se trata como ausente, lo que puede sesgar la prediccion en posiciones repetidas.
- Exclusiones de datos: las jugadas de Lichess con menos de 30 segundos restantes (y las posteriores de esa partida) no se usaron como objetivo, por lo que el modelo no modela explicitamente el juego en apuros de tiempo.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; es necesario citar al autor y conservar el aviso de licencia.
- Ambito restringido: no es un modelo de lenguaje ni un motor de ajedrez convencional; no genera texto, codigo ni admite tool calling.
- Riesgo de alucinacion: no aplica en el sentido linguistico, pero la distribucion de probabilidad puede asignar masa a jugadas legalmente validas aunque poco realistas en contextos atipicos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChessDS/DSC-315M-FEN
- Paper de Chessformer / Maia-3: https://arxiv.org/abs/2605.19091
- Codigo de Maia-3: https://github.com/CSSLab/maia3
- Repositorio del proyecto DSC: https://github.com/ChessDS/chessds-dsc
- Instrucciones de primer arranque en macOS: https://github.com/ChessDS/chessds-dsc/blob/main/standalone/MACOS_FIRST_RUN.md
- Lista de partidas de validacion: `heldout_games.csv` en el repositorio de Hugging Face
