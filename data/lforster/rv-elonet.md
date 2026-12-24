# LForster/rv-elonet

## Resumen
RV-EloNet es un modelo ONNX desarrollado por LForster que estima la fuerza de juego de una persona en una partida de ajedrez a partir únicamente de los movimientos realizados, sin consultar el rating declarado del jugador. Para cada posición predice, en una sola pasada, el movimiento que jugaría un humano en 11 niveles de rating (de 700 a 2700, en pasos de 200); a partir del ajuste de los movimientos jugados a cada nivel se obtiene una señal de fuerza.

Técnicamente es un transformer de estilo Maia-3 con 5,5 millones de parámetros (dimensión 256, 8 bloques, 8 cabezas), cabeza de política bilineal con un pequeño adaptador no lineal por rating y cabeza de valor victoria/empate/derrota. Se destila de Maia-3 y se inicializa en caliente con los pesos del transformer de Maia-3 5M. Su ventaja frente al profesor es la eficiencia: Maia-3 requiere una pasada por cada uno de los 11 niveles de rating, mientras que RV-EloNet resuelve todos en una única pasada.

Es relevante porque, junto con RV-SeqElo y un árbol de LightGBM por control de tiempo, forma el componente de estimación de rendimiento de la revisión de partidas de rvchess.com, ejecutándose en el navegador sobre CPU. El repositorio incluye los pesos en ONNX (INT8 de 7,4 MB y FP32 de 22 MB), los árboles calibrados, el meta de RV-SeqElo, un script de evaluación sobre PGN y un fichero de paridad para validar implementaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (estilo Maia-3), dimension 256, 8 bloques, 8 cabezas, cabeza de politica bilineal con adaptador no lineal por rating y cabeza de valor WDL |
| Parametros totales | 5,5 M en el grafo exportado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 casillas x 96 canales de entrada (8 tableros historicos x 12 planos one-hot); cada posicion se procesa de forma independiente |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) |
| Idiomas soportados | No disponible (modelo especifico de ajedrez, sin capacidades de lenguaje natural) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 17), JSON para arboles y metadatos, PGN/JSON en ejemplos |

## Arquitectura y entrenamiento
RV-EloNet es un transformer con dimensión 256, 8 bloques y 8 cabezas cuya entrada es una secuencia de 64 casillas con 96 canales cada una: los últimos 8 tableros (del más antiguo al más reciente, con copias del primero al inicio de la partida) codificados como 12 planos one-hot de piezas (peón, caballo, alfil, torre, dama y rey del bando que mueve y del oponente). Cuando mueven las negras, el tablero se invierte verticalmente para que el bando que mueve siempre juegue hacia arriba, y las casillas se numeran de a1 = 0 a h8 = 63 en esa vista.

El modelo se destila de Maia-3 y se inicializa en caliente con los pesos del transformer de Maia-3 5M. La pérdida combina una divergencia KL enmascarada sobre movimientos legales en los 11 niveles de rating, un error cuadrático medio sobre la curva de log-verosimilitud relativa entre ratings para el movimiento jugado y los mejores legales, y una divergencia KL sobre la cabeza de valor del profesor. Se entrenó con 2,2 millones de posiciones procedentes de jugadores del conjunto de entrenamiento de partidas valoradas de Lichess (base de datos abierta, CC0), con partición de jugadores en grupos de entrenamiento, calibración y test para evitar fuga de datos. Las salidas son `logits` con forma `[n, 11, 4352]` (hay que enmascarar a los movimientos legales antes del softmax) y `value` con forma `[n, 3]` para victoria, empate y derrota del bando que mueve.

## Capacidades
- Predicción de movimiento humano en 11 niveles de rating (700, 900, ..., 2700) en una única pasada.
- Estimación de valor victoria/empate/derrota para el bando que mueve.
- Puntuación de posiciones de ajedrez a partir de los movimientos jugados, con independencia del rating declarado del jugador.
- Integración con árboles de LightGBM (un modelo por control de tiempo) y con RV-SeqElo para obtener un rating calibrado con bandas conformales del 68 % y el 80 %.
- Ejecución en CPU y en navegador mediante ONNX Runtime Web (opsets 17), con INT8 y FP32.
- No soporta tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso
- Revisión de partidas en el navegador: RV-EloNet puntúa cada posición en una sola pasada y, combinado con los árboles y RV-SeqElo, muestra un rating de rendimiento bajo cada jugador sin depender de los ratings declarados; su formato INT8 de 7,4 MB y su coste de CPU lo hacen apto para ejecución local.
- Estimación de rendimiento en partidas de Lichess: el modelo se entrenó con partidas valoradas de Lichess y permite analizar partidas PGN del jugador con el script incluido, obteniendo medias de log-probabilidad del movimiento jugado por rating y una posterior sobre la rejilla de ratings.
- Detección de partidas anómalas o de mejora repentina de nivel: comparar la posterior de rating derivada del ajuste de los movimientos con el rating declarado puede señalar discrepancias, siempre con las bandas de calibración como referencia de incertidumbre.
- Análisis por fases y controles de tiempo: al combinar las puntuaciones de RV-EloNet con 30 características de Stockfish por bando (precisión por fase, tasa de errores graves, uso del reloj, etc.) se obtiene un rating específico para bullet, blitz, rápida y clásica.
- Herramientas de entrenamiento para ajedrecistas: la posterior sobre los 11 niveles de rating, con media y dispersión, ofrece una lectura directa de la fuerza demostrada en una partida concreta sin infraestructura de servidor.
- Aplicaciones sin reloj: en partidas sin marcas de tiempo, la combinación de RV-EloNet y RV-SeqElo mantiene un error absoluto medio de 186,9 puntos frente a 329,8 de las características de Stockfish por sí solas, lo que permite usarlo en partidas analizadas fuera de plataformas con reloj.
- Investigación sobre estimación de fuerza ajedrecística: el fichero de paridad con los logits del código de entrenamiento permite validar reimplementaciones con una tolerancia de 0,0005 en la diferencia máxima de logits.

## Benchmarks y rendimiento

Error absoluto medio en puntos de rating sobre 40.221 partidas-jugador retenidas (solo jugadores de test):

| Modelo | Bullet | Blitz | Rápida | Clásica |
|---|---:|---:|---:|---:|
| Solo características de Stockfish (árboles) | 291,8 | 275,0 | 259,0 | 201,3 |
| RV-EloNet (árboles) | 181,7 | 151,4 | 151,9 | 135,9 |
| Maia-3 5M, 11 pasadas (árboles) | 177,1 | 143,7 | 145,0 | 131,8 |
| Árboles de RV-EloNet + RV-SeqElo | 172,0 | 146,6 | 147,0 | 132,5 |
| Árboles de Maia-3 5M + RV-SeqElo | 168,8 | 140,5 | 141,5 | 128,8 |

En 86 partidas sin reloj (172 bandos, ejecutadas con el código de navegador), el error absoluto medio es de 329,8 con solo características de Stockfish, 186,9 con RV-EloNet + RV-SeqElo, 180,7 con Maia-3 5M sola y 178,2 con Maia-3 5M + RV-SeqElo. Según la model card, el modelo INT8 difiere del de precisión completa (la frase queda truncada en la información disponible). Los pesos de mezcla y los multiplicadores de banda se ajustaron únicamente con jugadores de calibración.

## Requisitos de hardware
- VRAM estimada: no aplica en escenarios de CPU; el modelo INT8 ocupa 7,4 MB y el FP32 22 MB, con 5,5 M de parámetros, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: no se indican; el modelo está pensado para ejecutarse en CPU, incluido el navegador.
- Cabe en GPU de consumo: sí, con un margen amplio, aunque no es el escenario previsto por el autor.
- Opciones de despliegue: ONNX Runtime Web (un hilo, lotes de 16 posiciones) y servicios compatibles con ONNX opset 17; el repositorio incluye `examples/score_game.py` para ejecutar sobre un PGN.
- Latencia y throughput: aproximadamente 18 ms por posición (1,2 s para una partida de 70 semijugadas) en ONNX Runtime Web sobre CPU, a un hilo y en lotes de 16 posiciones. La cadena de rating completa requiere además la revisión de Stockfish y las características de juego.

## Comparativa con modelos similares

| Modelo | Parámetros | Pasadas por posición | MAE blitz | MAE rápida | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| RV-EloNet | 5,5 M | 1 | 151,4 | 151,9 | AGPL-3.0 | Hugging Face (ONNX INT8 y FP32) |
| Maia-3 5M | 5 M (transformer reutilizado) | 11 | 143,7 | 145,0 | No disponible | Repositorio CSSLab/maia3 |
| Árboles de Stockfish (solo características) | No aplica | No aplica | 275,0 | 259,0 | No disponible | Dentro del paquete de rating |
| RV-SeqElo | No disponible (modelo de 1,0 MB en INT8) | No disponible | Se integra en la mezcla | Se integra en la mezcla | AGPL-3.0 | Hugging Face (ONNX) |

Maia-3 5M ofrece menor error en todos los controles de tiempo, pero con 11 pasadas por posición en lugar de una; la ventaja de RV-EloNet es su coste, que le permite funcionar en CPU en cualquier dispositivo.

## Limitaciones y advertencias
- Precisión inferior a Maia-3 5M: usado del mismo modo, Maia-3 5M obtiene menor error absoluto medio en todos los controles de tiempo.
- La salida `logits` debe enmascararse a los movimientos legales antes del softmax; no hacerlo invalida la posterior sobre la rejilla de ratings.
- La posterior es la señal cruda, no el rating calibrado; para obtener un rating con bandas fiables hay que aplicar los árboles por control de tiempo y la mezcla con RV-SeqElo.
- El error es apreciablemente mayor en partidas sin reloj (186,9 con RV-EloNet + RV-SeqElo) y en controles bullet.
- La estimación no lee el rating declarado del jugador: no debe usarse como verificación oficial de rating ni atribuir causalmente diferencias a conductas concretas sin análisis adicional.
- Licencia AGPL-3.0: el uso comercial y la distribución de servicios modificados están sujetos a sus obligaciones de copyleft.
- Sin capacidades de lenguaje natural ni de otro dominio; el modelo solo interpreta posiciones de ajedrez en el formato de entrada descrito.
- El modelo INT8 difiere del FP32 (magnitud no disponible en la documentación); para reproducir resultados de referencia conviene validar con el fichero de paridad.

## Enlaces
- Hugging Face: https://huggingface.co/LForster/rv-elonet
- Aplicación: https://rvchess.com
- Maia-3 (CSSLab): https://github.com/CSSLab/maia3
- Repositorio ReviewChess (implementación de referencia en TypeScript): https://github.com/L-Forster/ReviewChess
- Base de datos abierta de Lichess: https://database.lichess.org
