# advaycc/bettertile-chess-classifier

## Resumen

BetterTile 0.3.0 es una red neuronal convolucional (CNN) pequena desarrollada por Advay Chandorkar (advaycc) que clasifica casillas individuales de tableros de ajedrez 2D renderizados. Recibe un tile de 32 x 32 pixeles en escala de grises y devuelve, entre 13 clases posibles, si la casilla esta vacia o contiene una de las seis piezas en cualquiera de los dos colores. El modelo pesa 689 kB en formato ONNX y esta pensado para ejecutarse tanto en navegador como en Node mediante ONNX Runtime.

El problema que resuelve es el reconocimiento de posiciones de ajedrez a partir de capturas de pantalla de sitios como Chess.com o Lichess. No se trata de un modelo de lenguaje ni de un transformer: es un clasificador de vision por computadora de proposito muy especifico, integrado en el paquete npm `@advayc/chess-tile-cnn`, que ademas incluye un localizador de tablero para encontrar la cuadricula dentro de la captura completa.

Su relevancia actual es practica: permite construir herramientas de analisis, volcado de partidas o entrenadores que conviertan una imagen de tablero en una posicion legible por maquina, con un consumo de recursos minimo y sin dependencia de GPU. La version 0.3.0 corrige errores de la 0.2.0 (por ejemplo, puntos de movimiento legal interpretados como caballos) y amplia la red un 1,5x manteniendo el diseno de cuatro convoluciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con cuatro convoluciones (clasificador de tiles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 32 x 32 pixeles por tile, hasta 64 tiles por tablero) |
| Tipos de cuantizacion | no disponible (pesos ONNX float32) |
| Idiomas soportados | en (la salida son clases de piezas, no texto) |
| Licencia | other (codigo MIT; licencia de los pesos sin resolver) |
| Formato de pesos | ONNX (`chess-tile-cnn-v2.onnx`, 689 kB) |

## Arquitectura y entrenamiento

BetterTile es una red convolucional de cuatro capas de convolucion, descrita por el autor como una version "1,5x mas ancha" respecto a la 0.2.0 manteniendo el mismo diseno. La entrada es un lote de tiles de 32 x 32 en escala de grises, aplanados en un tensor float32 de forma `[N, 1024]` normalizado a `[0, 1]`, con N de hasta 64 tiles por tablero. La salida es `probs`, un tensor `[N, 13]` con las probabilidades en el orden `1 K Q R B N P k q r b n p`, donde `1` representa casilla vacia y las mayusculas denotan piezas blancas.

El entrenamiento utilizo 1,47 millones de tiles extraidos de 23.000 tableros renderizados con texturas de Chess.com y colores de Lichess, mas 262.144 tiles individuales renderizados. Los tiles se recortaron con hasta un 7% de error de cuadricula para que pequenos fallos del localizador no alteren la lectura. En la version 0.3.0 solo se reportan piezas: puntos de movimiento legal, anillos de captura, flechas, resaltados de ultima jugada y de jaque, y las letras de filas y columnas se etiquetan como la casilla subyacente. El localizador de tablero ajusta la cuadricula a los bordes de las casillas y la lectura final promedia la CNN sobre desplazamientos de un pixel. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no ser un modelo generativo.

## Capacidades

- Clasificacion de casillas de ajedrez en 13 clases: vacia, seis piezas blancas y seis piezas negras.
- Lectura de tableros 2D renderizados y alineados con los ejes, con texturas de Chess.com y colores de Lichess.
- Localizacion del tablero dentro de una captura de pantalla completa mediante el paquete npm complementario.
- Tolerancia a errores de cuadricula de hasta el 7% gracias al entrenamiento con recortes desalineados.
- Procesamiento por lotes de hasta 64 tiles por tablero en una sola pasada.
- Ejecucion en navegador o en Node con ONNX Runtime, sin GPU.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio: es un clasificador de imagenes de dominio especifico.
- No interpreta el estado de la partida (turno, enroque, al paso); solo la colocacion de piezas.

## Casos de uso

- Volcado de posiciones desde capturas de pantalla: el modelo convierte una imagen de tablero de Chess.com o Lichess en una representacion de piezas por casilla, adecuado para generar FEN a partir de capturas y alimentar motores de analisis.
- Herramientas de analisis de partidas: integrado en una aplicacion web, permite reconstruir la posicion tras cada jugada a partir de capturas y comparar con las lineas de un motor.
- Entrenadores de ajedrez interactivos: el modelo lee el tablero mostrado al usuario y valida sus jugadas o sugiere correcciones sin requerir integracion con la API del sitio.
- Extensiones de navegador: al ejecutarse en el navegador con ONNX Runtime y pesar solo 689 kB, puede clasificar tableros en tiempo real dentro de una extension sin enviar imagenes a un servidor.
- Digitalizacion de diagramas de libros o articulos: para tableros 2D renderizados y alineados, permite extraer la posicion y pasarla a un editor de FEN.
- Pipelines de pruebas automatizadas: util para verificar que un renderizador de tableros produce la posicion esperada comparando la salida del clasificador con el estado interno.
- Prototipado rapido en Node: el paquete npm y el tarball de la version 0.3.0 permiten montar un servicio de lectura de tableros con dependencias minimas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| BetterTile 0.3.0 | Tableros exactos sobre 400 capturas de sitios no vistas (seeds 4242 y 777) | 397 / 400 |
| BetterTile 0.3.0 | Fallos marcados para revision | 3 / 3 |
| BetterTile 0.2.0 (historico) | Tableros exactos con Fenshot como localizador | 145 / 155 |

Los tres fallos de la 0.3.0 se debieron a piezas leidas con el color equivocado en conjuntos cuyas piezas negras son azules o grises y se confunden con las blancas al pasar a escala de grises. Las capturas de evaluacion son renderizadas, no un conjunto recogido de usuarios reales.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo pesa 689 kB y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU. Cualquier CPU moderna es suficiente; opcionalmente puede acelerarse con ONNX Runtime en GPU, pero no es necesario.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU (navegador, Node, dispositivos embebidos).
- Opciones de despliegue: ONNX Runtime (navegador y Node), paquete npm `@advayc/chess-tile-cnn`, tarball de la version 0.3.0.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo y la entrada (hasta 64 tiles de 1024 valores) se espera un coste de inferencia muy bajo, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BetterTile 0.3.0 | CNN clasificadora de tiles | no disponible (689 kB ONNX) | 32 x 32 gris, hasta 64 tiles | other (pesos sin resolver) | Hugging Face, npm |
| Fenshot (mencionado en la model card) | Localizador de tablero | no disponible | Captura completa | no disponible | referenciado en el repositorio del autor |
| Alternativas genericas de vision (p. ej. clasificadores de imagenes) | CNN/ViT de proposito general | millones a miles de millones | imagenes RGB | variable | amplia |

No se dispone de datos de rendimiento de Fenshot ni de otros clasificadores especificos de ajedrez en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Solo lee la colocacion de piezas: el turno, los derechos de enroque y la captura al paso requieren contexto adicional.
- Disenado para capturas 2D renderizadas y alineadas con los ejes; no funciona con fotografias ni tableros 3D.
- Riesgo de confusion de color en conjuntos de piezas cuyas piezas negras son azules o grises, que se vuelven indistinguibles de las blancas en escala de grises (origen de los 3 fallos del benchmark).
- La evaluacion se hizo sobre capturas renderizadas, no sobre un conjunto de capturas reales de usuarios, por lo que el rendimiento en produccion puede diferir.
- La licencia de los pesos esta sin resolver: el codigo es MIT, pero los tiles de entrenamiento se renderizaron a partir de ilustraciones de terceros (temas de Lichess con licencias individuales y arte de Chess.com sin cesion verificada). El uso comercial de los pesos no esta claro.
- El modelo no genera texto ni razona: no debe presentarse como un modelo de lenguaje ni usarse para tareas fuera de la clasificacion de casillas.
- No se han publicado cifras de latencia ni de throughput.

## Enlaces

- Hugging Face: https://huggingface.co/advaycc/bettertile-chess-classifier
- Repositorio GitHub: https://github.com/advayc/chess-classifier
- Paquete npm: https://www.npmjs.com/package/@advayc/chess-tile-cnn
- Tarball de la version 0.3.0: https://github.com/advayc/chess-classifier/releases/download/chess-tile-cnn-v0.3.0/advayc-bettertile-0.3.0.tgz
- Instrucciones del paquete: https://github.com/advayc/chess-classifier/tree/main/packages/bettertile
- Codigo de entrenamiento: https://github.com/advayc/chess-classifier/tree/main/packages/bettertile/training
- Resultados historicos de la 0.2.0: https://github.com/advayc/chess-classifier/tree/chess-tile-cnn-v0.2.0/docs/vision
