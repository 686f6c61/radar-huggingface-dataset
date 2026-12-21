# LForster/rv-elonet

## Resumen

RV-EloNet es un modelo de estimacion de nivel de juego en ajedrez desarrollado por LForster. A partir unicamente de los movimientos de una partida, predice en una sola pasada hacia adelante el movimiento que un humano jugaria en 11 niveles de rating distintos (de 700 a 2700 en pasos de 200). La calidad del ajuste entre los movimientos jugados y cada nivel de rating indica la fuerza aparente del jugador.

El modelo es un transformer de 5,5 millones de parametros con arquitectura estilo Maia-3 (dimension 192, 8 bloques, 6 cabezas), destilado de Maia-3 23M y entrenado sobre 73.606 partidas de Lichess. Se distribuye en formato ONNX (INT8 y FP32) y esta disenado para ejecutarse en el navegador sobre CPU, con un coste de 27 a 30 ms por posicion en un nucleo. Su relevancia radica en que reduce de 11 pasadas (una por rating, como requiere Maia-3) a una sola pasada, habilitando estimacion de rating en tiempo real en aplicaciones web.

La estimacion final en produccion combina las puntuaciones de RV-EloNet con caracteristicas de Stockfish mediante arboles LightGBM y un segundo modelo secuencial (RV-SeqElo), alcanzando un error absoluto medio de 172 a 147 puntos segun el control de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Maia-3 (dim 192, 8 bloques, 6 cabezas) con cabeza de politica bilineal y cabeza de valor W/D/L |
| Parametros totales | 5,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8 tableros consecutivos (ultimas 8 posiciones) |
| Tipos de cuantizacion | INT8 (7,4 MB) y FP32 (22 MB) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 17) |

## Arquitectura y entrenamiento

RV-EloNet es un transformer de 5,5 millones de parametros con dimension 192, 8 bloques y 6 cabezas de atencion, inspirado en Maia-3. Incorpora una cabeza de politica bilineal con un pequeno adaptador no lineal por rating y una cabeza de valor que predice victoria/empate/derrota. La entrada es un tensor float32 de forma `[n, 64, 96]`: para cada una de las 64 casillas se codifican los ultimos 8 tableros (12 planos one-hot por tablero para las piezas de ambos bandos). La salida de politica tiene forma `[n, 11, 4352]` (logits de movimiento para cada uno de los 11 ratings) y la de valor `[n, 3]`.

El entrenamiento se realizo por destilacion de conocimiento desde Maia-3 23M, con inicializacion desde Maia-3 3M, sobre 73.606 partidas de Lichess con rating (base de datos abierta de Lichess, CC0). Los jugadores se dividieron en grupos de entrenamiento, calibracion y test, de modo que ninguna partida de jugadores de calibracion o test se uso en entrenamiento. La funcion de perdida combina divergencia KL enmascarada sobre movimientos legales en los 11 ratings, error cuadratico medio sobre la curva de verosimilitud relativa entre ratings para el movimiento jugado y el mejor movimiento legal, y divergencia KL sobre la cabeza de valor del profesor.

## Capacidades

- Estimacion de fuerza de juego en ajedrez a partir de los movimientos de una partida.
- Prediccion de politica de movimiento humano en 11 niveles de rating (700 a 2700) en una sola pasada.
- Prediccion de valor win/draw/loss para el bando que mueve.
- Inferencia en navegador sobre CPU via ONNX Runtime Web (27-30 ms por posicion en un nucleo).
- Integracion con caracteristicas de Stockfish y arboles LightGBM para calibracion de rating final.
- Segundo estimador secuencial (RV-SeqElo) combinable con RV-EloNet.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Revision de partidas en aplicaciones web de ajedrez: RV-EloNet puntua cada posicion en el navegador sobre CPU y alimenta la estimacion de rating de rendimiento mostrada bajo cada jugador, sin leer los ratings declarados.
- Entrenadores y plataformas de analisis: estimar la fuerza aparente de un jugador a partir de una partida para detectar discrepancias entre el rating declarado y el rendimiento observado.
- Deteccion de trampas o cuentas sospechosas: comparar el rating estimado por movimientos con el rating del perfil para identificar anomalias.
- Analisis post-partida sin infraestructura GPU: el modelo INT8 de 7,4 MB cabe en cualquier cliente y permite estimacion en tiempo real sin backend.
- Investigacion en modelado de comportamiento humano en ajedrez: la salida de logits por rating permite estudiar la distribucion de niveles y calibrar modelos de politica humana.
- Sistemas de emparejamiento o recomendacion: estimar el nivel real de jugadores nuevos a partir de pocas partidas para ajustar su rating inicial.
- Benchmarking de motores de ajedrez: usar la curva de verosimilitud por rating como metrica complementaria de la calidad de los movimientos generados.

## Benchmarks y rendimiento

Error absoluto medio en puntos de rating sobre 40.221 partidas-jugador retenidas (solo jugadores de test):

| Modelo | Bullet | Blitz | Rapid | Classical |
|---|---:|---:|---:|---:|
| Solo caracteristicas de Stockfish (arboles) | 291,8 | 275,0 | 259,0 | 201,3 |
| Maia-3 5M, 11 pasadas (arboles) | 177,1 | 143,7 | 145,0 | 131,8 |
| RV-EloNet (arboles) | 181,7 | 151,4 | 151,9 | 135,9 |
| RV-EloNet arboles + RV-SeqElo | 172,0 | 146,6 | 147,0 | 132,5 |

En 86 partidas sin reloj (172 bandos, ejecutado en codigo de navegador), el MAE es 329,8 solo con caracteristicas de Stockfish y 186,9 con RV-EloNet + RV-SeqElo. El modelo INT8 difiere de la referencia en precision completa en 7,5 puntos de rating por bando de media (maximo 44) en esas partidas, sin perdida de MAE (186,9 frente a 187,4).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo INT8 ocupa 7,4 MB y el FP32 22 MB en memoria.
- GPU recomendadas: no aplica; disenado para CPU (un nucleo es suficiente).
- Cabe en cualquier dispositivo consumer, incluido navegador, por su tamano reducido.
- Opciones de despliegue: ONNX Runtime Web (navegador), ONNX Runtime (CPU), integracion en TypeScript (implementacion de referencia en ReviewChess).
- Latencia estimada: 27-30 ms por posicion en un nucleo de CPU con ONNX Runtime Web.

## Comparativa con modelos similares

| Modelo | Parametros | Pasadas por posicion | MAE Blitz (puntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maia-3 5M | 5 M | 11 | 143,7 | no disponible | GitHub CSSLab/maia3 |
| Maia-3 23M | 23 M | 11 | no disponible | no disponible | GitHub CSSLab/maia3 |
| RV-EloNet | 5,5 M | 1 | 151,4 | AGPL-3.0 | Hugging Face + ONNX |
| RV-EloNet + RV-SeqElo | 5,5 M + 1 M | 1 | 146,6 | AGPL-3.0 | Hugging Face + ONNX |

RV-EloNet sacrifica una pequena diferencia de MAE frente a Maia-3 5M (151,4 frente a 143,7 en Blitz) a cambio de reducir de 11 pasadas a una sola, lo que permite ejecucion en navegador sobre CPU.

## Limitaciones y advertencias

- Los ratings estan en la escala de Lichess; los ratings de Chess.com no usan la misma escala.
- El modelo de movimientos cubre solo de 700 a 2700; las estimaciones fuera de ese rango son menos fiables.
- Una sola partida es una muestra pequena: las bandas de confianza son amplias (aproximadamente ±150 a ±220 puntos al 68%).
- Las partidas sin datos de reloj son mas dificiles de estimar (MAE 186,9 frente a valores inferiores con reloj).
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir liberar el codigo fuente bajo la misma licencia.
- El modelo solo cubre ajedrez estandar desde la posicion inicial (la model card se corta en ese punto).
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, codigo ni multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/LForster/rv-elonet
- Repositorio de referencia (TypeScript): https://github.com/L-Forster/ReviewChess
- Maia-3 (profesor): https://github.com/CSSLab/maia3
- Aplicacion web: https://rvchess.com
- Dataset: base de datos abierta de Lichess (CC0)
