# jj-walzer/talisman-bughouse-v9

## Resumen

Talisman v9 (`twin-s-v9`) es un motor neuronal de MCTS para bughouse, la variante de ajedrez a cuatro jugadores y dos tableros. Lo desarrolla jj-walzer y se distribuye con licencia MIT en Hugging Face y en el repositorio jaycewalzer1/talisman-bughouse-engine. El modelo es de pequeno tamano (1,63 millones de parametros) y esta pensado como pieza central de un motor de busqueda, no como modelo de lenguaje.

La relevancia del proyecto radica en su enfoque: una red residual de 130 planos que observa ambos tableros de forma conjunta, con capas de atencion cruzada `_BoardAttentionLite` (d=64), pooling de diferencia de valor `[A+B, |A-B|]`, y cabeceras especificas para bughouse: una de 20 salidas sobre llegadas del bolsillo a 5 segundos, una logica de pase aditiva y una de escalado de presupuesto `think_gain`, ademas de una cabecera `optimistic_policy` al estilo de KataGo. El conflicto entre "modelo de lenguaje" y "modelo de ajedrez" explica por que carece de contexto, idiomas o capacidad de generacion de texto: aqui "contexto" es el estado de dos tableros y los relojes.

Se entreno en el cluster PACE Phoenix de Georgia Tech con 32 GPU NVIDIA Quadro RTX 6000, con 2,5 millones de partidas de autojuego en dos fases y evaluacion contra Fairy-Stockfish Bughouse NNUE y contra `upstream-it13`. Las cifras de fuerza (El +821,7 frente a `upstream-it13` en juego real a 120 s) son las mas altas publicadas para este motor hasta la fecha. El repositorio de pesos figura con tamano 0,0 GB, senal de que los artefactos pueden no estar subidos o estarlo de forma fragmentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red residual convolucional de 130 planos en dos tableros (`twin-s-v9`), con dos capas de atencion cruzada `_BoardAttentionLite` (d=64), pooling de valor `[A+B, |A-B|]`, cabeceras de politica 20-via (bolsillo), pase aditivo y `think_gain` |
| Parametros totales | 1,63 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada fija de estado de dos tableros) |
| Tipos de cuantizacion | no disponible (no se documenta cuantizacion int8/fp16 ni formatos GGUF) |
| Idiomas soportados | no disponible (no aplica: no procesa texto) |
| Licencia | MIT |
| Formato de pesos | ONNX y PyTorch (`.onnx`, `.pt`) |

## Arquitectura y entrenamiento

`twin-s-v9` es una red residual de 130 planos que codifica simultaneamente los dos tableros de bughouse y las piezas disponibles en el bolsillo de cada jugador. Dos capas `_BoardAttentionLite` (d=64) intercambian informacion entre tableros, lo que permite al motor modelar dependencias de la pareja de jugadores (por ejemplo, el impacto de una captura en el tablero A sobre el material entregable en el tablero B). El pooling de valor combina suma y diferencia absoluta `[A+B, |A-B|]`, diseniado para capturar la ventaja en equipo. Las cabeceras de salida incluyen una politica de 20 salidas para las llegadas del bolsillo a 5 segundos, un termino aditivo de pase en logit (`wait`), un head `think_gain` que escala el presupuesto de busqueda, y una politica `optimistic_policy` inspirada en KataGo.

El entrenamiento consistio en 2,5 millones de partidas de autojuego en dos fases. La fase 1 (1,45 millones de partidas, 29 iteraciones) fue un generalista de regimen dual: 40 % de juego a ritmo igualado forzado (k=110) y 60 % con ritmo de reloj aleatorizado real (k entre 80 y 300), con una compuerta de promocion `dual` anti-cheese; las puntuaciones a 120 s frente a la ancla `upstream-it13` pasaron de -38,4 Elo (it5) a -2,6 Elo (it10) y a +28,7 Elo (it15). La fase 2 (1,05 millones de partidas, 21 iteraciones) partio del mejor punto de la fase 1 con KL=0,02 y aplico una compuerta `equal_first`, alcanzando 0,5387 (it11) contra el campeon vigente. El paso 0 con reglas reales a 120 s obtuvo 99,1 % (+821,7 Elo) frente a `upstream-it13`, y 74,0 % en ritmo igualado y 83,3 % en juego real frente a Fairy-Stockfish Bughouse NNUE.

## Capacidades

- Juego de bughouse: generacion de movimientos en dos tableros y gestion simultanea del bolsillo de piezas.
- Dos regimenes de juego: tiempo real con relojes continuos y ritmo igualado en semipasos fijos (k=110).
- Politica de llegadas al bolsillo con horizonte de 5 segundos (cabecera de 20 salidas).
- Decision de pase (`wait`) modelada como logit adicional.
- Escalado dinamico del presupuesto de pensamiento mediante `think_gain`.
- Guiado optimista de politicas para la busqueda MCTS (estilo KataGo).
- No soporta generacion de texto, razonamiento verbal, codigo, matematicas, vision, audio, tool calling ni function calling.
- No soporta conversaciones multi-turno ni agentes; su unica interfaz es el estado del juego al arbol de busqueda.

## Casos de uso

- Motores de ajedrez en linea para bughouse: `talisman-v9-phase2.onnx` puede servir como evaluador y guia de un MCTS en un servidor de partidas de bughouse a tiempo real, explotando su entrenamiento especifico en ritmo continuo.
- Investigacion en juegos multiagente y equipos: el pooling `[A+B, |A-B|]` y la atencion cruzada entre tableros lo hacen idoneo para estudiar cooperacion a dos bandas en entornos con informacion compartida.
- Aprendizaje por refuerzo y reproduccion de experimentos: los codigos y los checkpoints de fase 1 (generalista de regimen dual) y fase 2 (especialista en ritmo igualado) permiten reproducir curvas de fuerza Elo y politicas de promocion.
- Evaluacion de motores clasicos y redes neurales: comparar contra Fairy-Stockfish Bughouse NNUE usando las mismas condiciones documentadas (120 s reales y ritmo igualado).
- Despliegue en produccion con ONNX o TensorRT: el modelo de 1,63 M parametros es lo bastante compacto para inferencia de baja latencia en CPU o GPU, aunque el autor no publica cifras de throughput.
- Analisis postpartida y ensenanza: la red puede anotar movimientos alternativos de las cabeceras de politica y de optimismo para explicar por que se obtienen llegadas al bolsillo a corto plazo.
- Investigacion sobre tiempo gestionado: el head `think_gain` permite estudiar politicas de reparto de tiempo de pensamiento en juegos con relojes continuos.
- Linea de base para nuevas arquitecturas: 1,63 M de parametros y dos fases de autojuego lo convierten en un punto de partida economico para ablar comparativas en bughouse.

## Benchmarks y rendimiento

| Prueba | Modelo | Resultado | Contexto |
|---|---|---|---|
| Paso 0 (reglas reales, 120 s) vs. upstream-it13 | Talisman v9 | 99,1 % (+821,7 Elo), 400 partidas | juego continuo |
| Paso 0 vs. Fairy-Stockfish Bughouse NNUE | Talisman v9 | 74,0 % ritmo igualado / 83,3 % reglas reales | fase inicial |
| Fase 1 (v9_p1), promocion it10, Gate 2 | Talisman v9 fase 1 | 0,4688 ritmo igualado / 0,9738 libre | compuerta Gate 2 dual |
| Fase 1, 120 s vs. upstream-it13 | Talisman v9 fase 1 | -38,4 Elo (it5) → -2,6 Elo (it10) → +28,7 Elo (it15) | ancla fija |
| Fase 2 (v9_p2), promocion it11, Gate 2 | Talisman v9 fase 2 | 0,5387 ritmo igualado | compuerta `equal_first` |

No se han publicado resultados de benchmarks adicionales (por ejemplo, ELO de ruletas estandar como SPRT o partidas de ajedrez convencional) en la informacion disponible. Las cifras de Elo se refieren al marco de bughouse propio del autor y no son comparables con benchmarks de ajedrez clasico.

## Requisitos de hardware

- VRAM estimada: no disponible; con 1,63 M de parametros el modelo es muy pequeno (del orden de kilobytes a decenas de MBs segun precision), pero el autor no publica estimaciones de memoria.
- GPU recomendadas: ninguna especificada a nivel de inferencia; el entrenamiento se realizo con 32 NVIDIA Quadro RTX 6000.
- Cabe en GPU de consumo: con casi total seguridad si, dado el tamano, pero no hay datos publicados de VRAM ni de dispositivo recomendado.
- Opciones de despliegue: ONNX (con TensorRT sugerido por el autor), PyTorch, y cualquier runtime compatible con ONNX runtime si se integra en un MCTS existente.
- Latencia y throughput estimados: no disponible.
- El repo pesa 0,0 GB, lo que sugiere que los artefactos pueden no estar accesibles en el momento de la consulta; conviene verificar antes de planificar despliegues.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / regimen | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talisman v9 (v9_p2) | 1,63 M | dos tableros bughouse, tiempo real y ritmo igualado k=110 | Gate 2 0,5387 vs. incumbente; 74,0 %/83,3 % vs. Fairy-Stockfish Bughouse NNUE | MIT | ONNX y PyTorch en Hugging Face y GitHub |
| Talisman v9 (v9_p1) | 1,63 M | generalista regimen dual | 0,4688 igualado / 0,9738 libre Gate 2 | MIT | mismo repo |
| Fairy-Stockfish Bughouse NNUE | no disponible | bughouse con NNUE | 26,0 % / 16,7 % frente a Talisman v9 (dato invertido) | GPL-3.0 | repositorio publico de Fairy-Stockfish |
| upstream-it13 | no disponible | bughouse | ancla de referencia del autor | no disponible | linea base del proyecto |

No se han identificado otros modelos bughouse neuronales comparables en la informacion disponible. Las comparativas con motores de ajedrez clasico no son validas porque las reglas y el numero de jugadores difieren.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde en castellano ni en ningun idioma, y no admite cuantizacion documentada ni formatos GGUF.
- Solo aplica a bughouse; no es transferible directamente a ajedrez estandar ni a otras variantes sin reentrenamiento.
- Entrada y codificacion dependen del repositorio de codigo; el modelo no es autocontenido y requiere el entorno MCTS del autor.
- El sesgo de promocion `equal_first` de la fase 2 puede reducir su rendimiento en regimenes de reloj muy distintos a k=110.
- Las cifras de Elo publicadas proceden de compuertas internas y partidas frente a anclas especificas del autor; no equivalen a Elo estandar de ajedrez y no se han validado en torneos externos.
- Riesgo de sobreajuste a Fairy-Stockfish Bughouse NNUE y a `upstream-it13`, los dos unicos referentes evaluados.
- Advertencia operativa: el tamano reportado del repositorio (0,0 GB) puede indicar artefactos ausentes o en LFS mal enlazado.
- Vista la licencia MIT, no hay restricciones documentadas de uso comercial, pero debe verificarse el cumplimiento de las dependencias del codigo del motor.
- Fecha de creacion 2026-12-30 y cero descargas/likes en el momento de la consulta: madurez comunitaria baja.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/jj-walzer/talisman-bughouse-v9)
- [Repositorio de codigo y paper](https://github.com/jaycewalzer1/talisman-bughouse-engine)
- No hay otros enlaces (paper, blog, demo) disponibles en la informacion proporcionada.
