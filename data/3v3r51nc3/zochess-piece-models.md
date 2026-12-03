# 3v3r51nc3/zochess-piece-models

## Resumen

zochess-piece-models es un paquete de dos modelos de vision por computador para reconocimiento de piezas de ajedrez a partir de una fotografia, desarrollado por el usuario 3v3r51nc3 para la aplicacion Zochess. No es un modelo de lenguaje: es un sistema de deteccion de objetos y clasificacion de imagenes disenado para ejecutarse en dispositivos moviles, con pesos en TFLite, ONNX y PyTorch.

El sistema combina un detector YOLO11n de 12 clases (piezas blancas y negras de cada tipo) con un clasificador DINOv2-S afinado en sus ultimos cuatro bloques. El detector localiza las casillas con piezas y el clasificador etiqueta cada recorte; las puntuaciones se combinan (0,3 detector / 0,7 clasificador) y se aplican reglas de recuento de piezas de ajedrez para corregir predicciones imposibles.

Es relevante para desarrolladores de aplicaciones de ajedrez que necesiten digitalizar posiciones desde una foto sin enviar imagenes a un servidor: los modelos int8 ocupan 3 MB y 22 MB respectivamente, y el detector corre en 14 ms en CPU Apple M1. El paquete no incluye deteccion de tablero ni generacion de FEN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector: YOLO11n (Ultralytics). Clasificador: DINOv2-S con los ultimos 4 bloques afinados |
| Parametros totales | no disponible (no se indica el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | int8 (TFLite y ONNX), fp32 (PyTorch y ONNX) |
| Idiomas soportados | en (etiquetas de clase en ingles) |
| Licencia | Detector: AGPL-3.0. Clasificador y resto: MIT. Conjunto: mit-and-agpl-3.0 |
| Formato de pesos | TFLite, ONNX, PyTorch |
| Entrada del detector | Imagen 640x640 |
| Entrada del clasificador | Recorte 224x224 de una pieza |
| Clases | 12: white/black x pawn, knight, bishop, rook, queen, king |
| Tamano del repo | 0,2 GB |

## Arquitectura y entrenamiento

El detector es un YOLO11n de Ultralytics con 12 clases, exportado a TFLite int8 (3 MB) y ONNX. El clasificador parte de facebook/dinov2-small, un transformer de vision, y se afina en sus ultimos cuatro bloques para clasificar recortes de 224x224; se distribuye en TFLite int8 (22 MB) y ONNX int8 (25 MB, con el mismo rendimiento que fp32 segun el autor).

El pipeline de inferencia encadena detector y clasificador: el detector propone cajas, cada recorte se amplia un factor de 1,25 y se pasa al clasificador, las puntuaciones se mezclan con pesos 0,3/0,7 y finalmente se aplican reglas de recuento de piezas (un rey por bando, como maximo 8 peones, 2 caballos, alfiles, torres y damas) para descartar predicciones imposibles. Los datos de entrenamiento no se redistribuyen; las fuentes citadas son ChessRender360 (CC BY 4.0) y el dataset Chess Pieces de Roboflow. Las recetas de entrenamiento estan en training/TRAINING.md y en los cuadernos de training/.

## Capacidades

- Deteccion de piezas de ajedrez en fotografias de tablero (12 clases, blancas y negras).
- Clasificacion del tipo y color de cada pieza a partir de un recorte.
- Pipeline combinado detector + clasificador + reglas de recuento para producir el conjunto de piezas de una posicion.
- Ejecucion en dispositivo (on-device): TFLite para iOS y Android, ONNX para navegador y servidor.
- Exportacion a int8 con perdida minima de precision declarada por el autor.
- No incluye deteccion del tablero ni conversion a FEN.
- No soporta tool calling, agentes ni generacion de texto: no es un modelo de lenguaje.

## Casos de uso

- Digitalizacion de partidas sobre tablero fisico: el usuario fotografia la posicion y la aplicacion detecta y clasifica las piezas para reconstruir el estado, con 92,5% de acierto por pieza en el conjunto de 20 escaneos del autor.
- Aplicaciones moviles de ajedrez sin conexion: los modelos int8 de 3 MB y 22 MB caben en el binario de una app iOS o Android y se ejecutan en local sin enviar imagenes a un servidor.
- Analisis posterior a partida: a partir de una foto de la posicion final, el pipeline extrae las piezas para introducirlas en un motor de analisis, aceptando la limitacion de que la conversion a FEN debe implementarla la aplicacion.
- Entrenamiento y docencia: correccion automatica de ejercicios donde el alumno fotografia su tablero, usando las reglas de recuento para evitar posiciones ilegales.
- Demostracion web en el navegador: el export ONNX int8 permite ejecutar el pipeline en una pagina con WASM; un tablero completo de 32 piezas tarda unos 10 s con un hilo.
- Herramientas de accesibilidad: asistencia a personas con discapacidad visual para identificar las piezas presentes en un tablero mediante captura de camara.
- Prototipado rapido de vision para ajedrez: los cuadernos y recetas de entrenamiento permiten reajustar el detector o el clasificador a un conjunto de piezas propio.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Modelo / prueba | Metrica | Valor |
|---|---|---|
| Detector YOLO11n, 125 fotos publicas reservadas | Precision | 0,861 |
| Detector YOLO11n, 125 fotos publicas reservadas | Recall | 0,870 |
| Detector YOLO11n, 125 fotos publicas reservadas | mAP50 | 0,857 |
| Detector YOLO11n, 125 fotos publicas reservadas | mAP50-95 | 0,692 |
| Clasificador DINOv2-S, recortes reservados (piezas del autor) | Accuracy | 0,964 |
| Clasificador DINOv2-S, recortes reservados (otras fotos) | Accuracy | 0,982 |
| Clasificador DINOv2-S, recortes reservados (conjunto antiguo) | Accuracy | 0,949 |
| 20 escaneos reales, 359 piezas | Piezas encontradas | 98,9% |
| Mismos escaneos | Nombradas correctamente, solo detector | 77,4% |
| Mismos escaneos | Con mezcla de clasificador | 91,9% |
| Mismos escaneos | Con reglas de recuento (pipeline completo) | 92,5% |

Rendimiento por clase en el pipeline completo (piezas nombradas correctamente): white-pawn 100% (72), white-knight 100% (18), white-bishop 96% (22), white-rook 100% (17), white-queen 100% (19), white-king 95% (20), black-pawn 91% (77), black-knight 83% (23), black-bishop 74% (27), black-rook 89% (28), black-queen 88% (17), black-king 90% (19).

Latencia en CPU Apple M1 (TFLite): detector 14 ms, clasificador 52 ms por recorte. En navegador con WASM y un solo hilo, un tablero de 32 piezas tarda unos 10 s.

## Requisitos de hardware

- Inferencia en CPU: el detector corre en 14 ms y el clasificador en 52 ms por recorte en un Apple M1; no requiere GPU.
- Memoria: los modelos int8 ocupan 3 MB (detector) y 22-25 MB (clasificador), por lo que caben en cualquier dispositivo movil moderno.
- GPU: no se especifican requisitos de GPU; para entrenamiento o reajuste se puede usar cualquier GPU compatible con PyTorch y Ultralytics.
- Despliegue: TFLite (iOS y Android), ONNX Runtime (servidor y navegador con WASM), PyTorch. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a modelos de vision.
- Throughput: no disponible mas alla de las latencias indicadas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de reconocimiento de piezas de ajedrez en la informacion disponible. Como referencia de la familia base:

| Modelo | Tarea | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| zochess-piece-models (detector) | Deteccion de 12 clases de piezas | 3 MB int8 | AGPL-3.0 | Hugging Face |
| zochess-piece-models (clasificador) | Clasificacion de piezas | 22 MB int8 | MIT | Hugging Face |
| Ultralytics YOLO11n (base) | Deteccion de objetos generica | no disponible | AGPL-3.0 | Ultralytics |
| facebook/dinov2-small (base) | Vision transformer generico | no disponible | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Peon, alfil y caballo vistos desde arriba se confunden; ahi se concentran la mayoria de errores.
- Las piezas negras sobre casillas oscuras y los tableros pequenos (piezas de menos de unos 30 px) se pierden con frecuencia.
- Entrenado principalmente con los conjuntos de piezas del autor; se espera peor rendimiento con piezas poco habituales, reflejos o angulos bajos.
- Los conjuntos de prueba son pequenos y los revisores partieron de las predicciones de la propia app Zochess, por lo que las etiquetas favorecen su salida; el autor califica los numeros de indicativos.
- El detector deriva de Ultralytics YOLO11 y esta bajo AGPL-3.0: su uso en productos comerciales exige cumplir esa licencia o negociar una licencia alternativa con Ultralytics. El resto del paquete es MIT.
- No detecta el tablero ni genera FEN; la aplicacion debe implementar esa logica.
- Las etiquetas de clase y la documentacion estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/3v3r51nc3/zochess-piece-models
- Demo en vivo: https://huggingface.co/spaces/3v3r51nc3/zochess-piece-demo
- Aplicacion Zochess: https://zochess.com
- Dataset ChessRender360: https://www.kaggle.com/datasets/mmkoya/chessrender360
- Dataset Chess Pieces (Roboflow): https://universe.roboflow.com/joseph-nelson/chess-pieces-new
- Modelo base detector: https://huggingface.co/Ultralytics/YOLO11
- Modelo base clasificador: https://huggingface.co/facebook/dinov2-small
