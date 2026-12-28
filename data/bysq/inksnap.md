# bysq/InkSnap

## Resumen

InkSnap 0.8.1 es un modelo de segmentacion asistida por contorno disenado para ajustar selecciones aproximadas sobre dibujos de line art. Lo desarrolla el autor independiente bysq (usuario bysq-2006 en GitHub) y se publica en Hugging Face bajo el identificador bysq/InkSnap. El problema que resuelve es concreto: el usuario traza un circulo o lazo aproximado alrededor de una zona (por ejemplo, el pelo de un personaje) y el modelo desplaza los puntos de control de esa seleccion para que encajen en el contorno real del trazo, sin redibujar el dibujo.

La arquitectura es una red de convolucion unidimensional que opera punto a punto sobre una polilinea cerrada ordenada. No es un transformer ni un modelo de difusion: recibe una secuencia de N puntos y predice, para cada uno, un desplazamiento normal, un desplazamiento tangencial, un logit de esquina y un logit de parada. Funciona de forma iterativa: tras mover los puntos se vuelve a muestrear la imagen original en las nuevas posiciones y se invoca de nuevo la red, hasta un maximo de cuatro rondas en modo automatico.

Su relevancia estriba en el despliegue: el repositorio incluye un modelo ONNX de 337.205 bytes (opset 17) que se ejecuta en el navegador, junto con los pesos PyTorch en safetensors (84.140 parametros), el generador de datos sinteticos, el codigo de entrenamiento, las herramientas de exportacion y los scripts de evaluacion. Es una herramienta pequena, ligera y de codigo abierto (CC BY 4.0 para los pesos, MIT para el codigo) orientada a editores de dibujo y flujos de trabajo de artistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional 1D sobre secuencia de puntos (path refinement iterativo) |
| Parametros totales | 84.140 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de N puntos de la polilinea, con 18 puntos de muestreo circular adicionales en cada extremo del lazo cerrado |
| Tipos de cuantizacion | no disponible; solo se distribuyen pesos float32 en ONNX y safetensors |
| Idiomas soportados | no disponible (modelo de imagen, no procesa texto) |
| Licencia | CC BY 4.0 para pesos; MIT para el codigo de entrenamiento, exportacion y evaluacion |
| Formato de pesos | ONNX (chain.onnx, opset 17, 337.205 bytes) y safetensors (model.safetensors) |
| Tensor de entrada | `nodes` float32, forma `[1, 60, N]`: 49 intensidades de tinta muestreadas en la normal, 8 rasgos geometricos de vecinos, 2 de desplazamiento relativo al punto inicial, 1 de ronda |
| Tensor de salida | `move` float32, forma `[1, 4, N]`: desplazamiento normal, desplazamiento tangencial, logit de esquina y logit de parada |
| Pipeline declarado en el Hub | image-segmentation |
| Tamano del repositorio | 0.0 GB segun metadatos del Hub |

## Arquitectura y entrenamiento

InkSnap es una red convolucional unidimensional que procesa una polilinea cerrada ordenada de N puntos. Para cada punto se extraen 60 caracteristicas: 49 intensidades de tinta muestreadas a lo largo de la normal al contorno, 8 caracteristicas geometricas de los puntos vecinos, 2 coordenadas de desplazamiento respecto al punto inicial y 1 caracteristica de ronda. La red predice cuatro valores por punto: desplazamiento normal, desplazamiento tangencial y los logits de esquina y de parada (los dos ultimos convertidos a puntuacion mediante sigmoide).

El proceso es iterativo: tras cada ronda de prediccion y movimiento de los puntos, el programa vuelve a muestrear la imagen original a resolucion completa en las nuevas posiciones y llama de nuevo a la misma red. En modo automatico se ejecutan como maximo cuatro rondas; un punto se fija cuando su puntuacion de parada alcanza 0,8 y no requiere extender una esquina cercana. El modo manual omite el criterio de parada por punto y, pasadas las cuatro rondas, conserva la ultima configuracion.

La version 0.8.1 se entreno con una mezcla de 60% de line art real y 40% de lineas sinteticas, medida sobre el numero de muestras realmente extraidas durante el entrenamiento. El material real proviene de seis obras con licencia CC BY del Anita Dataset, de las que solo se usaron line art y color final; los lazos aproximados se simularon programaticamente y no se emplearon dibujos personales ni registros de trazos humanos. El conjunto de entrenamiento incluye 8.000 grupos de muestras reales y 12.000 sintetizadas, con una extraccion fija de 144 reales y 96 sinteticas por cada 240 muestras (cada cinco lotes). Cada muestra empareja 97 puntos de trazo aproximado con sus puntos objetivo, y el modelo aprende simultaneamente a desplazar el contorno y a decidir cuando detenerse.

## Capacidades

- Refinamiento de contornos: ajusta una polilinea cerrada aproximada sobre line art desplazando cada punto de control en direccion normal y tangencial.
- Deteccion de esquinas: predice un logit de esquina por punto que indica si el contorno debe prolongarse hasta un vertice.
- Detencion adaptativa: predice un logit de parada por punto que fija los puntos ya alineados (umbral 0,8 en modo automatico).
- Funcionamiento iterativo: hasta cuatro rondas de refinamiento con remuestreo de la imagen original a resolucion completa entre rondas.
- Inferencia local: el modelo ONNX corre en el dispositivo del usuario, incluido el navegador, sin llamadas a servidores externos.
- Integracion en editor: no repinta ni colorea; solo mueve la ruta seleccionada, y el color lo aplica el editor tras la confirmacion del usuario.
- No soporta: generacion de texto, tool calling, razonamiento multi-paso, agentes, vision general, audio ni capacidades multilingues de lenguaje.

## Casos de uso

- Seleccion asistida en editors de pintura digital: el artista dibuja un lazo aproximado alrededor de una zona (pelo, brazo, ropa) y el modelo ajusta los puntos de control al contorno del line art para rellenar esa region con un color de capa.
- Relleno de color por regiones en workflows de entintado: tras refinar el contorno, el editor aplica el color selectivo sobre la seleccion cerrada, reduciendo tiempos de mascara manual en bocetos complejos.
- Herramienta web sin servidor: el archivo chain.onnx de 337 KB permite ejecutar todo el refinamiento en el navegador, lo que facilita editores o plugins distribuidos como aplicacion estatica.
- Preprocesado de line art para pipelines de animacion: las selecciones refinadas se pueden exportar como mascaras o polilineas para tareas de segmentacion por region y asignacion de color.
- Simulacion y evaluacion de trazos aproximados: los scripts de evaluation permiten reproducir las pruebas sinteticas y comparar el refinamiento antes y despues, util para validar cambios de version.
- Generacion de datos de entrenamiento: el generador sintetico incluido produce pares de trazo aproximado y objetivo para reentrenar o adaptar el modelo a un estilo de linea nuevo.
- Integracion en menu de extensiones de un editor de codigo abierto (plugin en JS): el flujo de trace.js documenta el muestreo y la actualizacion de la ruta, de modo que el plugin puede llamar al ONNX y actualizar puntos de control en tiempo real.

## Benchmarks y rendimiento

Resultados de la evaluacion de la version 0.8.1 sobre muestras sinteticas (64 casos por clase; distancias en pixeles, menor es mejor):

| Input | Metrica | Inicial | Tras ajuste automatico |
|---|---|---:|---:|
| Lazo aproximado desviado de una esquina | Distancia media vertice a borde de la seleccion | 12,87 | 2,65 |
| Esquina ya trazada con precision | Distancia media vertice a borde de la seleccion | 0,00 | 0,37 |
| Forma circular | Desviacion absoluta media del radio | 3,35 | 0,66 |

Evaluacion de retencion sobre el Anita Dataset (obra Trapeze Artist no vista en entrenamiento, 11 fotogramas, 38 regiones, tres lazos aproximados simulados por region):

| Metrica | Antes del ajuste | Tras ajuste automatico |
|---|---:|---:|
| Error bidireccional medio de frontera | 2,73 px | 2,44 px |

No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores. El autor advierte explicitamente de que estos resultados sobre muestras sinteticas no son extrapolables a trazos humanos reales ni a todos los estilos de line art.

## Requisitos de hardware

- VRAM: el modelo tiene 84.140 parametros y el ONNX ocupa 337.205 bytes, por lo que cabe holgadamente en cualquier GPU y en el dispositivo de un navegador; no requiere cuantizacion.
- GPU recomendadas: no disponible; por el tamano, ejecuta en CPU, GPU de sobremesa de gama baja o incluso movil.
- Cabe en GPU de consumo: si, en cualquier tarjeta moderna e incluso en CPU o WebAssembly/WebGPU en el navegador, segun el entorno de ejecucion del ONNX.
- Opciones de despliegue: ONNX Runtime en navegador o escritorio (el modelo se instala con `node scripts/models.cjs` en el repositorio de GitHub), carga en PyTorch con safetensors para entrenamiento o evaluacion.
- Latencia y throughput: no disponibles de forma explicita; el coste esta dominado por el remuestreo de la imagen a resolucion completa en cada ronda y por el numero de puntos N, con un maximo de cuatro rondas en modo automatico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InkSnap 0.8.1 | 84.140 | N puntos de la polilinea; 4 rondas max. | Error de frontera 2,73 -> 2,44 px en Anita; 12,87 -> 2,65 px en sinteticas | CC BY 4.0 (pesos) / MIT (codigo) | Hugging Face, GitHub, demo web |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado en la informacion disponible otros modelos comparables publicados en el mismo nicho (ajuste de selecciones sobre line art) con los que establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Esquinas ya trazadas con precision pueden desplazarse: en la evaluacion sintetica, una esquina correcta (0,00 px) pasa a 0,37 px tras el ajuste.
- Fallos en estructuras complejas: el autor senala que las lineas cruzadas, las lineas paralelas densas y los bordes profundos bajo trazos gruesos pueden requerir correccion manual.
- Generalizacion limitada: los resultados sobre muestras sinteticas no representan trazos humanos reales ni todos los estilos de line art; en la evaluacion real la mejora fue modesta (2,73 a 2,44 px).
- Sin garantias de colocacion de color: el modelo no decide el color; el editor y el artista confirman la seleccion antes de rellenar.
- Confianza del umbral de parada: el umbral 0,8 de parada fija puntos en modo automatico; un umbral mal calibrado puede dejar puntos sin mover o sobreajustar.
- Licencia de pesos: CC BY 4.0 exige atribucion a "InkSnap 0.8.1 · bysq-2006" y, al redistribuir, indicar cambios; el codigo asociado es MIT.
- Repositorio recien creado (25 de diciembre de 2026) y 0 descargas, por lo que no hay historial de uso ni de incidencias en produccion.
- No se declaran idiomas ni capacidad de texto; el modelo es exclusivamente de imagen y no debe usarse fuera de la tarea de refinamiento de contornos.

## Enlaces

- Hugging Face: https://huggingface.co/bysq/InkSnap
- Modelo ONNX (chain.onnx, v0.8.1): https://huggingface.co/bysq/InkSnap/resolve/v0.8.1/chain.onnx
- Pesos PyTorch (model.safetensors): https://huggingface.co/bysq/InkSnap/resolve/v0.8.1/model.safetensors
- Sumas de verificacion SHA256SUMS: https://huggingface.co/bysq/InkSnap/blob/main/SHA256SUMS
- Licencia de codigo (MIT): https://huggingface.co/bysq/InkSnap/blob/main/LICENSE-CODE
- Guia de datos y entrenamiento: https://huggingface.co/bysq/InkSnap/blob/main/training/DATA.md
- Guia de entrenamiento y exportacion: https://huggingface.co/bysq/InkSnap/blob/main/training/README.md
- Evaluacion (scripts y JSON): https://huggingface.co/bysq/InkSnap/tree/main/evaluation
- Resultados sinteticos 0.8.1 (controls081.json): https://huggingface.co/bysq/InkSnap/blob/main/evaluation/controls081.json
- Resultados Anita 0.8.1 (anita081.json): https://huggingface.co/bysq/InkSnap/blob/main/evaluation/anita081.json
- Implementacion de muestreo y ruta (trace.js): https://huggingface.co/bysq/InkSnap/blob/main/evaluation/trace.js
- Demo web (canvas): https://bysq.top/inksnap/
- Repositorio GitHub: https://github.com/bysq-2006/InkSnap
- Anita Dataset: https://github.com/zhenglinpan/AnitaDataset#information
