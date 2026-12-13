# aminwoo/bughouse-rise-v3

## Resumen

Bughouse RISEv3.3 (cross-board) es una red neuronal entrenada por refuerzo que sirve como funcion de evaluacion y politica para Hivemind, un motor UCI de bughouse chess (ajedrez a cuatro jugadores en dos tableros donde las piezas capturadas se transfieren al companero). Lo desarrolla el autor independiente aminwoo y corresponde a la iteracion 04 del bucle de aprendizaje por refuerzo por autojuego. Su relevancia radica en que no existen practicamente redes publicas para esta variante: la mayoria de motores de ajedrez asumen un unico tablero y dos bandos, mientras que aqui la red evalua ambos tableros de forma conjunta.

La arquitectura, denominada CrossBoardRiseV3, combina un cuerpo convolucional de 15 bloques residuales bottleneck con 384 canales y dos bloques de atencion cruzada de 192 dimensiones y 6 cabezas, que permiten que la representacion de un tablero atienda al otro, incluido el estado de los bolsillos (pockets) de piezas. El modelo tiene 13,57 M de parametros en formato ONNX (BatchNorm plegado) y 14,18 M en el checkpoint de entrenamiento, con una perdida de validacion de 1,556 y una precision de politica del 82,0 %.

El modelo no es un modelo de lenguaje: es una red de politica y valor para busqueda MCGS (Monte Carlo Graph Search). No procesa texto ni mantiene conversaciones, y su utilidad se limita a la inferencia dentro de un motor de bughouse. El repositorio ocupa 0,3 GB y se distribuye bajo licencia MIT, lo que permite uso comercial y modificacion sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CrossBoardRiseV3 (RISEv3.3 con atencion cruzada entre tableros) |
| Parametros totales | 13,57 M (ONNX, BatchNorm plegado); 14,18 M (checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 74 planos de 8x8) |
| Tipos de cuantizacion | FP32 (ONNX); FP16 via TensorRT; no se documentan otras |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (opset 18, IR 8, batch dinamico) y checkpoint PyTorch en `.tar` (en realidad `torch.save` comprimido) |

## Arquitectura y entrenamiento

El cuerpo de la red esta formado por 15 bloques residuales bottleneck con 384 canales, anchura operativa de 256 y expansion de 64. El kernel es de tamano 3, ensanchado a 5 en los bloques 7, 11, 12 y 13, e incorpora squeeze-excitation ECA en los bloques 5, 8, 12, 13 y 14. Sobre este cuerpo convolucional se aplican dos bloques de atencion cruzada con dimension de embedding 192 y 6 cabezas, cuyo objetivo es que cada tablero integre informacion del otro, incluido el contenido de los bolsillos. La cabeza de valor proyecta 16 canales a 512 unidades totalmente conectadas; las dos cabezas de politica comparten pesos (192 canales) y emiten una distribucion sobre las 4672 acciones del codificado estandar de movimientos de AlphaZero, una por tablero.

El entrenamiento se realizo por aprendizaje por refuerzo con autojuego, en la iteracion 04 del bucle. El checkpoint conserva el estado del modelo y del optimizador, con metadatos de iteracion de entrenamiento 13315, paso de evaluacion 34 y 400 pasos de batch. El autor no detalla en la informacion disponible el volumen de partidas, la composicion del dataset ni si se aplicaron etapas de ajuste supervisado previas. La entrada se codifica con la representacion version 3 del motor (`src/domain/board2planes.py`), compuesta por 74 planos de 8x8 que codifican ambos tableros, los bolsillos y el contexto de turno.

## Capacidades

- Evaluacion conjunta de posiciones de bughouse: emite un valor escalar de posicion y una distribucion de politica para cada uno de los dos tableros.
- Cabeza WDL de tres clases (victoria, tablas, derrota) para estimacion de resultado.
- Cabeza `moves_left` que estima las jugadas restantes hasta el final de la partida.
- Integracion con busqueda MCGS (Monte Carlo Graph Search) sobre el grafo de estados de ambos tableros.
- Inferencia con batch dinamico en ONNX Runtime y construccion de planes FP16 en TensorRT.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni generacion de texto.
- No tiene capacidades multilingues: no procesa lenguaje natural.

## Casos de uso

- Motor de analisis de bughouse: la red puede cargarse en ONNX Runtime y usarse como evaluador dentro de Hivemind para analizar partidas grabadas y senalar errores en la coordinacion entre companeros.
- Entrenamiento de jugadores humanos: al evaluar ambos tableros de forma conjunta, permite estudiar el momento optimo de transferir una pieza al companero frente a mantenerla en el bolsillo.
- Investigacion en variantes de ajedrez: sirve como punto de partida reproducible para experimentos de RL en juegos de informacion imperfecta y multiples tableros, dado que el codigo del motor es abierto.
- Desarrollo de herramientas de analisis post-partida: las salidas WDL y `moves_left` permiten construir graficos de probabilidad de victoria a lo largo de una partida de bughouse.
- Base para destilacion y modelos derivados: el propio autor publica una red menor destilada de esta (`bughouse-twin-s`), lo que la convierte en referencia para experimentos de compresion.
- Despliegue en hardware modesto: con 13,57 M de parametros y 27,3 MB en ONNX, cabe en GPUs de consumo e incluso en CPU para analisis por lotes no interactivo.
- Benchmark de referencia para futuras iteraciones: al estar etiquetada con perdida de validacion y precision de politica, permite comparar avances de otras redes de bughouse.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perdida de validacion | 1,556 |
| Precision de politica | 82,0 % |
| Parametros (ONNX) | 13,57 M |
| Parametros (checkpoint) | 14,18 M |

No se han publicado resultados de benchmarks de fuerza de juego (Elo, confrontaciones contra otros motores) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para el grafo ONNX de 27,3 MB con batch pequeno; el consumo real depende del tamano de batch y de la implementacion de busqueda.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime o TensorRT; para maximizar throughput, tarjetas con Tensor Cores (A100, H100, RTX 4090, RTX 3090) al construir planes FP16.
- Cabe holgadamente en GPU de consumo (GTX 1060 en adelante, RTX 2060, RTX 3060) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: ONNX Runtime (ruta documentada), TensorRT (planes FP16 construidos en la maquina destino), o exportacion a otros runtimes compatibles con ONNX. No se menciona soporte de llama.cpp, Ollama ni TGI, que no aplican a este tipo de red.
- Latencia y throughput: no disponibles en la informacion proporcionada. Los planes `.engine` de TensorRT no se publican porque dependen de la arquitectura de GPU, la version de TensorRT y el tamano de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bughouse-rise-v3 (este) | 13,57 M (ONNX) | 74x8x8, dos tableros | valor, dos politicas, WDL, moves_left | MIT | Hugging Face |
| bughouse-twin-s | no disponible (menor que este) | no disponible | no disponible | no disponible | Hugging Face |
| Redes de ajedrez estilo AlphaZero (p. ej. Leela Chess Zero) | del orden de millones a decenas de millones | 8x8, un tablero | valor y politica | GPL o similar segun proyecto | publicas |

La comparacion con motores de ajedrez convencional no es directa: estos no modelan dos tableros ni bolsillos de piezas, por lo que no resuelven el mismo problema. No se dispone de datos de fuerza relativa entre este modelo y alternativas de bughouse.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no admite instrucciones en lenguaje natural.
- La codificacion de entrada es estricta: alimentar planos construidos con otra version de la representacion produce evaluaciones incorrectas sin aviso de error.
- El archivo `.tar` no es un archivo tar real, sino un `torch.save`; debe cargarse con `torch.load` y no extraerse con `tar -x`.
- Los planes TensorRT no se distribuyen y deben compilarse en la maquina destino, lo que anade un paso de despliegue.
- Solo se ha validado en la iteracion 04 del bucle de RL; no hay evidencia publicada de robustez frente a aperturas exoticas o lineas poco frecuentes de bughouse.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de evaluaciones erroneas cuando la posicion cae fuera de la distribucion de autojuego.
- No se documentan sesgos en el sentido sociotecnico, aunque el autojuego puede heredar sesgos estrategicos de la politica explorada durante el entrenamiento.
- La licencia MIT permite uso comercial sin restricciones, pero no se ofrece ninguna garantia de idoneidad ni soporte.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aminwoo/bughouse-rise-v3
- Red destilada relacionada: https://huggingface.co/aminwoo/bughouse-twin-s
- Repositorio del motor Hivemind: https://github.com/aminwoo/hivemind
- Articulo sobre bughouse chess en Wikipedia: https://en.wikipedia.org/wiki/Bughouse_chess
