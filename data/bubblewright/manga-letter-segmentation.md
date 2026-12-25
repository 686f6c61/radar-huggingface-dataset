# bubblewright/manga-letter-segmentation

## Resumen

Manga letter segmentation es un modelo de segmentacion de imagen desarrollado por bubblewright, el autor de la aplicacion de codigo abierto Bubblewright para traducir, limpiar y rotular manga. Su tarea es marcar los pixeles exactos que corresponden a letras dentro de una region de una pagina de manga, como el interior de un bocadillo de dialogo o la zona alrededor de una onomatopeya. De este modo, las letras pueden borrarse sin destruir el dibujo que las rodea, lo que resuelve el paso de limpieza en los flujos de traduccion de comics.

El modelo se distribuye como un unico archivo ONNX de 20 MB que se ejecuta con ONNX Runtime sin necesidad de tarjeta grafica. Segun el autor, una region tarda aproximadamente 0,15 segundos en el procesador de un portatil. Esta pensado para integrarse en herramientas de edicion o pipelines de traduccion donde el coste computacional y la dependencia de GPU deben ser minimos.

Es relevante porque ofrece un rendimiento medido sobre 1127 piezas de rotulacion etiquetadas o revisadas por personas: IoU de 0,918 en texto y 0,806 en efectos de sonido, frente a 0,748 y 0,587 respectivamente con las reglas escritas a mano que usaba antes Bubblewright. El modelo esta entrenado principalmente con manga japones en blanco y negro, y se publica bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net con encoder MobileNetV3-Large (inicializado con pesos ImageNet de torchvision) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | ONNX estandar (archivo de 20 MB); no se detallan otras cuantizaciones |
| Idiomas soportados | ja (principalmente manga japones en blanco y negro; otros idiomas y color fueron una parte minoritaria del entrenamiento) |
| Licencia | agpl-3.0 |
| Formato de pesos | ONNX (`manga-letter-segmentation.onnx`) |

Entrada y salida del grafo ONNX:

| Nombre | Forma | Contenido |
|---|---|---|
| `planes` (entrada) | 1 x 4 x alto x ancho, dimensiones divisibles por 32 | Canales azul, verde, rojo y region, cada uno en rango 0 a 1 |
| `logits` (salida) | 1 x 1 x alto x ancho | Valores mayores que 0 indican pixeles de letra |

## Arquitectura y entrenamiento

Se trata de una U-Net pequena construida sobre un encoder MobileNetV3-Large que parte de los pesos ImageNet de torchvision. La entrada combina los tres canales de color de la pagina junto con una mascara binaria de region, de modo que el modelo sabe en que zona debe buscar las letras. La salida es un mapa de logits por pixel que se umbraliza en 0 para generar la mascara final.

El entrenamiento se realizo durante 30 rondas sobre recortes de 512 px. Los datos proceden de paginas de Manga109-s (Universidad de Tokio, publicacion del 21 de mayo de 2026) y de las mascaras del conjunto Manga Layout de mayocream, que a su vez recopila MangaSegmentation de Minshan Xie y coautores, COO de Jeonghun Baek, Yusuke Matsui y Kiyoharu Aizawa (CC BY 4.0) y las mascaras pintadas a mano de Julian Del Gobbo y Rosana Matuk Herrera (CC BY 4.0). El codigo de entrenamiento esta en el repositorio de Bubblewright, en la ruta `Backend/letter_segmentation`. No se menciona uso de RLHF ni de DPO.

La evaluacion se hizo sobre 1127 piezas de rotulacion con mascaras pintadas o verificadas por personas, procedentes de libros que no se usaron ni para entrenar ni para seleccionar la mejor ronda. Las mascaras se dilatan 3 px antes de medir y los pixeles a menos de 4 px de una letra no cuentan como error.

## Capacidades

- Segmentacion de letras de dialogo dentro de una region dada: marca los pixeles exactos de las letras para permitir su borrado o su reemplazo.
- Segmentacion de onomatopeyas y efectos de sonido (sound effects) dentro de una region.
- Deteccion de pixeles de letra a nivel de pixel mediante mapa de logits con umbral en 0.
- Ejecucion en CPU con ONNX Runtime, sin dependencia de GPU, y con 20 MB de peso que caben en cualquier entorno.
- Entrada guiada por region: la mascara de region forma parte de la entrada, lo que permite al modelo concentrarse en el bocadillo o zona indicada.
- Integracion con el detector de bocadillos del mismo autor (`bubblewright/manga-speech-bubble-segmentation`) o con regiones dibujadas manualmente por el usuario.
- No es un modelo de lenguaje: no hay generacion de texto, razonamiento, codigo, tool calling ni soporte multilingue. La lengua de entrenamiento dominante es el japones (ja).

## Casos de uso

- Limpieza de paginas de manga para traduccion: el modelo genera la mascara de letras dentro de cada bocadillo, y la herramienta borra esos pixeles y repinta el fondo para rotular posteriormente en otro idioma. Su IoU de 0,918 en texto facilita que no queden fantasmagorias.
- Borrado de onomatopeyas y efectos de sonido: para rotulacion de efectos graficos que suelen quedar fuera de los bocadillos, el modelo marca la zona de la onomatopeya (IoU de 0,806) para sustituirla por una version localizada.
- Pipeline automatico de traduccion de manga: combinado con un detector de bocadillos, una OCR y un motor de traduccion, el modelo completa el paso de limpieza sin requerir GPU ni servicios en la nube.
- Herramienta de edicion interactiva: en Bubblewright o en una aplicacion propia, el usuario define una region con un rectangulo o un poligono, el modelo devuelve la mascara de letras en unos 0,15 s en CPU y la interfaz la pinta para su borrado.
- Reentrenamiento o ajuste fino de utilidades de limpieza de comics: el ejecutable ONNX y el codigo del repositorio permiten usarlo como base o componente de un flujo propio de limpieza de rotulacion.
- Procesado por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime y pesar 20 MB, se pueden procesar cientos de paginas en un servidor de CPU, lo que abarata la preparacion de catalogos de manga traducidos.
- Analisis de composicion de rotulacion: extraer las mascaras de letras para medir densidad de texto por pagina o alimentar estudios sobre layout de manga.

## Benchmarks y rendimiento

Medidos sobre 1127 piezas de rotulacion con mascaras pintadas o verificadas por personas, de libros no usados en entrenamiento ni en seleccion de ronda. Las mascaras se dilatan 3 px y los pixeles a menos de 4 px de una letra no cuentan como error.

| Categoria | Overlap (IoU) | Pixeles de letra perdidos | Pixeles marcados que no son letra |
|---|---:|---:|---:|
| Texto | 0,918 | 1,4% | 7,0% |
| Efectos de sonido | 0,806 | 8,4% | 13,0% |
| Texto, con reglas escritas a mano (referencia anterior) | 0,748 | 11,2% | 17,4% |
| Efectos de sonido, con reglas escritas a mano (referencia anterior) | 0,587 | 20,7% | 30,7% |

No se han publicado resultados de otros benchmarks (por ejemplo, metricas estandar de segmentacion como mIoU sobre Manga109) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica para CPU; el modelo pesa 20 MB en disco y en memoria, por lo que cabe holgadamente en cualquier equipo.
- GPU recomendadas: no requiere GPU; se ejecuta con ONNX Runtime en CPU. No hay datos publicados sobre aceleracion en GPU especifica.
- Cabe en GPU de consumo: si, aunque no es necesario; el propio autor indica que corre sin tarjeta grafica.
- Opciones de despliegue: ONNX Runtime (biblioteca `onnxruntime`, con `opencv-python`, `numpy` y `huggingface_hub` para descargar el archivo). Tambien es posible integrarlo en el Backend de Bubblewright.
- Latencia y throughput: aproximadamente 0,15 segundos por region en el procesador de un portatil, segun el autor. No hay datos de throughput por lotes.
- Entrada: recortes con dimensiones divisibles por 32, con un minimo de 512 px segun el codigo de ejemplo del autor; el modelo se entreno con paginas de 1170 px de alto en recortes de 512 px.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de resultados ni especificaciones de otros modelos de segmentacion de letras de manga para hacer una comparativa cuantitativa fiable. Como referencia dentro del propio ecosistema Bubblewright, el autor publica un modelo complementario:

| Modelo | Tarea | Tamano | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bubblewright/manga-letter-segmentation | Segmentacion de pixeles de letras dentro de una region | ONNX de 20 MB | Imagen + mascara de region | agpl-3.0 | Hugging Face y GitHub de Bubblewright |
| bubblewright/manga-speech-bubble-segmentation | Deteccion de bocadillos de dialogo | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face |
| Reglas escritas a mano previas de Bubblewright | Limpieza por heuristica | no aplica | no aplica | no disponible | Integradas en versiones anteriores de Bubblewright |

No se conocen otros modelos comparables de segmentacion de letras de manga con datos publicados en la informacion disponible.

## Limitaciones y advertencias

- Requiere una region de entrada: no esta pensado para localizar texto en una pagina completa. Hay que aportar la mascara de region (bocadillo o zona de efecto de sonido).
- Puede marcar letras situadas justo fuera de la region, como las del bocadillo contiguo. Bubblewright descarta las formas que caen mayoritariamente fuera.
- Las onomatopeyas grandes, con trazo de pincel o muy decoradas se marcan a veces solo en parte, igual que las letras blancas muy juntas sobre fondo negro.
- Entrenado mayoritariamente con manga japones en blanco y negro: los comics en color y otros alfabetos fueron una parte minoritaria del entrenamiento y no tienen puntuacion propia. Los webtoons no se han probado.
- Antes de borrar, la mascara debe crecer unos 3 px para cubrir los bordes suaves de las letras. El contorno blanco alrededor de las letras no forma parte de la mascara.
- Alucinacion en sentido estricto no aplica, pero si hay falsos positivos: entre el 7,0% y el 13,0% de los pixeles marcados no son letra en las categorias evaluadas.
- Sesgos: la evaluacion procede de libros japoneses, por lo que el rendimiento en otros idiomas, tipografias o estilos de color no esta garantizado.
- Licencia AGPL-3.0: si se integra en un producto o servicio en red, las obligaciones de copyleft pueden afectar a la distribucion del codigo. Conviene revisarlo antes de uso comercial cerrado.
- El entrenamiento uso Manga109-s, cuyos terminos no permiten redistribuir las paginas del conjunto. El modelo no incluye paginas de manga, pero los datos originales no pueden compartirse.
- El archivo del modelo tiene un tamano de repositorio que la ficha de Hugging Face muestra como 0.0 GB en el momento de la consulta; conviene verificar la descarga segun el autor (20 MB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bubblewright/manga-letter-segmentation
- Repositorio de Bubblewright: https://github.com/hackermen0/Bubblewright
- Codigo de entrenamiento de segmentacion de letras: https://github.com/hackermen0/Bubblewright/tree/main/Backend/letter_segmentation
- Modelo de segmentacion de bocadillos: https://huggingface.co/bubblewright/manga-speech-bubble-segmentation
- Manga109-s: http://www.manga109.org/
- Conjunto Manga Layout: https://huggingface.co/datasets/mayocream/manga-layout
- Conjunto MangaSegmentation: https://huggingface.co/datasets/MS92/MangaSegmentation
- COO-Comic-Onomatopoeia: https://github.com/ku21fan/COO-Comic-Onomatopoeia
- Mascaras pintadas a mano (Del Gobbo y Matuk Herrera): https://doi.org/10.5281/zenodo.4511796
- Pesos ImageNet de MobileNetV3 en torchvision: https://pytorch.org/vision/stable/models/mobilenetv3.html
- Ejemplo de obra usada en la model card (Pepper&Carrot, CC BY 4.0): https://www.peppercarrot.com
- Licencia AGPL-3.0: https://www.gnu.org/licenses/agpl-3.0.html
