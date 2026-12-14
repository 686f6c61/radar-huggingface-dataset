# ChessDS/BT4_FT_ChessDS_Dec_26

## Resumen

BT4_FT_ChessDS_Dec_26 es un modelo de prediccion de movimientos de ajedrez desarrollado por ChessDS. Se trata de un ajuste fino del network BT4-it332 de Leela Chess Zero (LCZero), un transformer de ajedrez de 183,9 millones de parametros, reentrenado para predecir el movimiento que hara un jugador humano dada una posicion y los ratings de ambos jugadores. A diferencia del modelo base, que estima valor y movimientos restantes, este ajuste elimina esas cabezas y se centra exclusivamente en la prediccion de la politica de movimiento humano.

El modelo resuelve un problema concreto: modelar el comportamiento humano en ajedrez de alto nivel, no el juego optimo. Fue ajustado sobre 34,3 millones de posiciones de 418.329 partidas clasicas presenciales (over-the-board) de jugadores con rating 2400 o superior, extraidas de The Week in Chess. La innovacion metodologica principal es que los objetivos de entrenamiento fueron pronosticos retenidos generados por dos copias del modelo entrenadas sobre mitades disjuntas de las partidas, de modo que la red aprende de predicciones fuera de muestra en lugar de memorizar los movimientos jugados.

Es relevante para investigadores en modelado de comportamiento humano, analisis de ajedrez y sistemas de prediccion de decisiones, ya que ofrece una alternativa especializada frente a modelos de proposito general. Su licencia GPL-3.0-or-later y su dependencia del ecosistema LCZero condicionan su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BT4 (15 capas encoder, anchura 1024, 32 cabezas de atencion, cabeza de politica con atencion) mas red de rating (4 entradas → 128 → 1024) delante de la cabeza de politica |
| Parametros totales | 183.911.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 7 posiciones anteriores mas la posicion actual y los ratings de ambos jugadores |
| Tipos de cuantizacion | No disponible (pesos publicados en fp32) |
| Idiomas soportados | No aplica (modelo especifico de ajedrez) |
| Licencia | GPL-3.0-or-later |
| Formato de pesos | safetensors (735.715.280 bytes, fp32) |

## Arquitectura y entrenamiento

El modelo parte del network BT4-it332 de Leela Chess Zero, convertido con la herramienta leela2onnx de lc0 v0.32.1 y cargado en PyTorch. La arquitectura BT4, descrita en el paper "Chessformer: A Unified Architecture for Chess Modeling" (ICLR 2026), consta de 15 capas encoder con anchura 1024 y 32 cabezas de atencion, con una cabeza de politica basada en atencion. ChessDS anadio una pequena red que introduce los ratings de ambos jugadores (4 entradas → 128 → 1024) delante de la cabeza de politica, y elimino las cabezas de valor y de movimientos restantes del modelo original. Se ajustaron todos los pesos del cuerpo y de la cabeza de politica.

El ajuste fino uso 34.322.927 posiciones de 418.329 partidas clasicas presenciales de The Week in Chess (hasta el numero 1664, septiembre de 2026), con ambos jugadores con rating 2400 o superior, learning rate 5e-5 y batch 256. La innovacion clave es el esquema de objetivos: se entrenaron primero dos copias del ajuste, cada una sobre una mitad de las partidas, y cada una pronostico los movimientos de la mitad no vista; la red final aprendio de esos pronosticos retenidos, no directamente de los movimientos jugados. El modelo base BT4 se entreno con partidas de self-play de LCZero (Open Database License 1.0); este ajuste no uso datos de self-play de Leela.

## Capacidades

- Prediccion de movimientos humanos: asigna una probabilidad a cada movimiento legal dada la posicion actual, hasta 7 posiciones anteriores y los ratings de ambos jugadores.
- Modelado de comportamiento por nivel: incorpora los ratings como entrada, lo que permite condicionar la prediccion al nivel de los jugadores.
- Puntuacion completa de movimientos legales: genera una distribucion de probabilidad sobre todos los movimientos legales, no solo el mejor.
- Sin busqueda: el modelo no realiza busqueda de arbol; produce la prediccion directamente.
- Sin salida de valor ni de movimientos restantes: esas cabezas del modelo base no forman parte de este archivo.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues (es un modelo especifico de ajedrez).

## Casos de uso

- Analisis de partidas de alto nivel: dado un conjunto de partidas de jugadores 2400+, el modelo permite estimar la probabilidad de cada movimiento jugado y detectar desviaciones respecto al comportamiento esperado para ese nivel y rating.
- Prediccion de movimientos en retransmisiones: en directo, el modelo puede asignar probabilidades a los movimientos legales de la posicion actual y anteriores, util para mostrar al publico que movimientos son mas probables segun el nivel de los jugadores.
- Entrenamiento de jugadores: comparar los movimientos propios con la distribucion predicha para un rating objetivo permite identificar decisiones atipicas y areas de mejora.
- Investigacion en modelado de comportamiento: el esquema de objetivos retenidos y la evaluacion sobre partidas no vistas lo hacen adecuado para estudiar hasta que punto el comportamiento humano en ajedrez es predecible.
- Generacion de datos sinteticos de comportamiento: la distribucion sobre movimientos legales puede usarse para simular partidas con un perfil de rating determinado.
- Evaluacion de motores y modelos: sirve como referencia de prediccion de politica humana para comparar con otros modelos de ajedrez, como DSC-315M.

## Benchmarks y rendimiento

| Conjunto | Modelo | top-1 | top-3 | log loss |
|---|---|---:|---:|---:|
| Holdout final (58.402 partidas, 4.764.307 movimientos) | Fine-tuned BT4 | 66,26% | 91,49% | 0,9353 |
| Holdout final | DSC-315M | 64,00% | 90,39% | 0,9992 |
| Partidas nuevas (816 partidas TWIC 1668-1673, 71.548 movimientos) | Fine-tuned BT4 | 66,20% | 91,45% | 0,9401 |
| Partidas nuevas | DSC-315M | 63,29% | 89,96% | 1,0228 |
| Muestra retenida (12.288 posiciones) | Fine-tuned BT4 | 66,16% | no disponible | 0,9385 |
| Muestra retenida (12.288 posiciones) | BT4-it332 (politica stock) | 58,05% | no disponible | 1,2791 |

La evaluacion sobre 12.288 pares de posiciones muestra que el modelo no rinde mejor en partidas de su conjunto de entrenamiento que en partidas no vistas: −0,36 puntos de top-1 (intervalo del 95%: −1,44 a +0,79) y +0,012 de log loss (−0,006 a +0,031).

## Requisitos de hardware

- VRAM estimada: los pesos en fp32 ocupan aproximadamente 0,7 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo con 4 GB o mas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; para lotes grandes, A100 o H100 no son necesarias pero aceleran el procesamiento masivo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060 en adelante).
- Opciones de despliegue: el codigo de carga y ejecucion esta en `chessds_chomp.bt4` del repositorio ChessDS/chessds-chomp (GPL-3.0-or-later); el modelo base se convirtio con leela2onnx y se ejecuta en PyTorch.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | top-1 (holdout final) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BT4_FT_ChessDS_Dec_26 | 183,9 M | 7 posiciones previas + ratings | 66,26% | GPL-3.0-or-later | Hugging Face |
| DSC-315M | no disponible | no disponible | 64,00% | no disponible | no disponible |
| BT4-it332 (politica stock) | 183,9 M (arquitectura BT4) | posicion actual | 58,05% (muestra retenida) | GPL-3.0 (segun LCZero) | storage.lczero.org |

## Limitaciones y advertencias

- Modelo especifico de ajedrez: no genera texto, codigo ni realiza otras tareas; no dispone de capacidades generales.
- Sin busqueda: la prediccion es directa y no incorpora busqueda de arbol, por lo que no debe confundirse con la fuerza de juego de un motor.
- Sin salida de valor ni de movimientos restantes: no puede evaluar posiciones ni estimar el numero de movimientos restantes.
- Dominio restringido: entrenado solo con partidas clasicas presenciales de jugadores 2400+; su comportamiento fuera de ese rango de rating o en otros formatos (rapidas, bullet) no esta validado.
- Riesgo de sesgo de datos: la muestra proviene de The Week in Chess, lo que puede introducir sesgos de seleccion de partidas y jugadores.
- Licencia GPL-3.0-or-later: impone obligaciones de copyleft para obras derivadas; el uso comercial requiere revisar el cumplimiento de la GPL.
- Sin aval de LCZero: el proyecto Leela Chess Zero no hizo, reviso ni respalda este ajuste.
- Riesgo de alucinacion en el sentido de predicciones poco calibradas en posiciones atipicas o fuera de la distribucion de entrenamiento.
- Idiomas: no aplica; no hay soporte linguistico.

## Enlaces

- Hugging Face: https://huggingface.co/ChessDS/BT4_FT_ChessDS_Dec_26
- Paper Chessformer (arXiv:2605.19091): https://arxiv.org/abs/2605.19091
- Network base BT4-it332: https://storage.lczero.org/files/networks-contrib/BT4-1024x15x32h-swa-6147500-policytune-332.pb.gz
- Redes recomendadas de LCZero: https://lczero.org/play/networks/bestnets/
- Codigo de carga y ejecucion: https://github.com/ChessDS/chessds-chomp
- Licencia de datos de entrenamiento de LCZero: https://storage.lczero.org/files/training_data/LICENSE.txt
