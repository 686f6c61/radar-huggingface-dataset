# ImSakushi/typer-text-detect

## Resumen

TypeR Text Detect v5 es un modelo de deteccion y segmentacion de texto en paginas de manga, manhwa, webtoon y comics, desarrollado por ImSakushi para TypeR Studio, un editor orientado a rotulistas de manga. Se trata de un modelo YOLO11s-seg (Ultralytics) afinado a 1280 px que, ademas de localizar bloques de texto con bounding boxes, genera una mascara por bloque que delimita los trazos de las letras, lo que facilita tareas de limpieza de rotulacion.

La relevancia del modelo radica en su taxonomia de cuatro clases orientada al flujo de trabajo de limpieza (`text_bubble`, `text_free`, `sfx`, `text_object`) y en la incorporacion de mascaras a resolucion 1/4 de la entrada, pensadas para borrar el texto sin destruir el arte subyacente. Se distribuye en pesos Ultralytics (`.pt`) y ONNX con altura y anchura dinamicas (multiplos de 32) y sin NMS embebido.

El modelo se publica bajo licencia AGPL-3.0, heredada de Ultralytics YOLO11, y esta etiquetado para japones e ingles, aunque su uso principal es visual y no linguistico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-seg (Ultralytics), deteccion y segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (se ofrece exportacion ONNX float32) |
| Idiomas soportados | ja, en (etiquetas del modelo; el texto detectado puede ser de cualquier idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (Ultralytics) y `.onnx` (float32, altura y anchura dinamicas) |

## Arquitectura y entrenamiento

El modelo parte de YOLO11s-seg de Ultralytics y se entrena a una resolucion de 1280 px. La salida consta de dos tensores en ONNX: `output0` con forma `[1, 40, N]` (cx, cy, w, h, cuatro puntuaciones de clase y 32 coeficientes de mascara por deteccion) y `output1` con forma `[1, 32, H/4, W/4]` (prototipos de mascara). La mascara de cada caja se obtiene combinando los prototipos con los coeficientes de la deteccion, recortando a la caja e interpolando antes del umbral. El ONNX no incluye NMS; el autor recomienda aplicar NMS con IoU 0.7 y confianza 0.45.

El entrenamiento utilizo 16.456 paginas. La mayoria de las etiquetas son automaticas: dos detectores votan, una version anterior del modelo confirma y las regiones en desacuerdo se enmascaran en la imagen. Una parte menor fue corregida manualmente. Las mascaras provienen de `koharu-layout-highres` (o de un umbral cuando este no encuentra nada). Las paginas no se distribuyen. Entre las fuentes citadas figuran `manga-layout` de mayocream (CC BY 4.0), paginas de Pepper&Carrot de David Revoy (CC BY 4.0), `WARD-Webtoon-SFX` (MIT), `koharu-layout-highres` (Apache-2.0) y `comic-text-and-bubble-detector` de ogkalu (Apache-2.0).

## Capacidades

- Deteccion de bloques de texto en paginas de manga, manhwa, webtoon y comics, con una caja por bloque (todo el texto de una burbuja o un efecto de sonido completo).
- Clasificacion en cuatro clases orientadas a la limpieza de rotulacion: `text_bubble` (texto en burbuja o caja de narracion, incluidos sonidos), `text_free` (texto fuera de burbuja: narracion sobre el arte, notas, numeros de pagina, marcas de agua), `sfx` (efectos de sonido dibujados sobre el arte) y `text_object` (texto sobre objetos de la escena: carteles, pantallas, ropa, libros).
- Segmentacion de instancias: genera una mascara por bloque que delimita los trazos de las letras, con resolucion 1/4 respecto a la entrada.
- Entrada ONNX con altura y anchura dinamicas (multiplos de 32), lo que permite procesar paginas de distintos tamanos sin reexportar.
- Recomendacion explicita de trocear tiras largas de webtoon en fragmentos solapados antes de la inferencia.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agente: es un modelo puramente perceptivo.

## Casos de uso

- Limpieza de rotulacion en flujos de scanlation: el modelo localiza cada bloque y devuelve una mascara de los trazos, de modo que un paso posterior puede borrar el texto original e inpaintar el fondo sin afectar al dibujo. La clase asignada indica el tratamiento adecuado (por ejemplo, `sfx` requiere un criterio distinto al de `text_bubble`).
- Editor de manga para rotulistas (TypeR Studio): integrado como paso de preprocesado, permite al rotulista revisar y corregir cajas y mascaras antes de reescribir el texto en otro idioma.
- Traduccion automatica de comics: las cajas detectadas sirven como regiones de recorte para pasar a un OCR multilingue y, despues, a un motor de traduccion; la clasificacion por tipo ayuda a decidir si un `sfx` debe traducirse o mantenerse.
- Catalogacion y busqueda de archivos de manga: indexar paginas por presencia y tipo de texto (por ejemplo, filtrar paginas con `text_object` o `sfx`) para construir un buscador sobre una biblioteca digital.
- Control de calidad de escaneos: detectar `text_free` de baja confianza (numeros de pagina, marcas de agua) para revisar si el escaneo tiene artefactos o texto residual.
- Procesado por lotes de webtoon: gracias a las dimensiones dinamicas del ONNX y al troceado en fragmentos solapados, se puede procesar tiras verticales largas en un pipeline con ONNX Runtime, TensorRT o el propio runtime de Ultralytics.
- Extraccion de datos de entrenamiento: las cajas y mascaras pueden usarse como pseudoetiquetas para ampliar un dataset propio de deteccion de texto en comics.

## Benchmarks y rendimiento

Deteccion de cajas: 169 paginas revisadas a mano, de titulos no vistos en entrenamiento, con confianza 0.45 e IoU 0.5.

| Clase | Precision | Recall | F1 | F1 de v4 | Textos |
|---|---|---|---|---|---|
| `text_bubble` | 98.5 % | 97.2 % | 97.8 % | 98.1 % | 725 |
| `text_free` | 81.0 % | 68.4 % | 74.2 % | 75.0 % | 187 |
| `sfx` | 77.5 % | 82.2 % | 79.8 % | 78.5 % | 259 |
| `text_object` | 58.3 % | 38.9 % | 46.7 % | 50.0 % | 18 |
| Cualquier texto salvo objetos, clase ignorada | 94.8 % | 93.0 % | 93.9 % | 93.5 % | 1171 |

Mascaras: evaluadas sobre los bloques detectados frente a las mascaras de `koharu-layout-highres` (profesor del modelo), no frente a mascaras humanas.

| Clase | IoU | Pixeles del profesor cubiertos |
|---|---|---|
| `text_bubble` | 81.2 % | 98.6 % |
| `text_free` | 74.2 % | 96.9 % |
| `sfx` | 81.4 % | 97.4 % |
| `text_object` (10 bloques) | 76.2 % | 99.2 % |

El autor senala que las diferencias con v4 son demasiado pequenas para ser concluyentes: v5 detecta textos igual de bien que v4 y anade las mascaras.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Para un YOLO11s-seg a 1280 px en float32, la inferencia cabe holgadamente en GPUs consumer de 6-8 GB; el ONNX de 0.1 GB de repo sugiere un peso muy reducido.
- GPU recomendadas: cualquier GPU con soporte CUDA, desde RTX 3060/4060 en adelante; A100/H100 no son necesarias para este tamano de modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con al menos 6 GB de VRAM; tambien es viable en CPU para lotes pequenos.
- Opciones de despliegue: Ultralytics (`.pt`), ONNX Runtime, TensorRT, OpenVINO o cualquier runtime compatible con ONNX. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada. La resolucion de trabajo (1280 px) y el troceado de tiras de webtoon condicionan el coste por pagina.

## Comparativa con modelos similares

| Modelo | Tipo | Clases / salida | Mascaras | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TypeR Text Detect v5 | YOLO11s-seg | 4 clases de texto + mascara | Si | AGPL-3.0 | Hugging Face (ImSakushi) |
| koharu-layout-highres (mayocream) | Deteccion/segmentacion de layout | Layout de manga | Si (profesor de este modelo) | Apache-2.0 | Hugging Face |
| comic-text-and-bubble-detector (ogkalu) | Deteccion de texto y burbujas | Texto y burbuja | No documentado | Apache-2.0 | Hugging Face |
| YOLO11s-seg (Ultralytics) | Segmentacion generica | 80 clases COCO | Si | AGPL-3.0 | Ultralytics |

No se dispone de cifras comparativas de rendimiento entre estos modelos en la informacion proporcionada, salvo la comparacion interna con la version v4 del propio TypeR Text Detect.

## Limitaciones y advertencias

- El conjunto de test es pequeno: 49 titulos, mayoritariamente japoneses y con muy pocas paginas de webtoon. La clase `text_object` solo tiene 18 ejemplos, por lo que su puntuacion es poco representativa.
- Fallos conocidos: pierde algunos efectos de sonido con trazo de pincel, numeros de pagina diminutos y marcas de agua tenues; a veces confunde lineas de movimiento con efectos de sonido.
- Las mascaras tienen un cuarto de la resolucion de la entrada: son algo mas anchas que los trazos y pueden omitir marcas pequenas como los puntos de unos puntos suspensivos. El autor recomienda dilatarlas unos pixeles antes de borrar el texto.
- Las mascaras se evaluaron contra el modelo profesor (`koharu-layout-highres`), no contra anotaciones humanas, por lo que errores compartidos por ambos modelos no quedan reflejados.
- La licencia AGPL-3.0 impone obligaciones de copyleft en caso de distribucion o de ofrecer el modelo como servicio en red; para uso comercial cerrado conviene revisar la compatibilidad con la politica del producto.
- El ONNX no incluye NMS: es responsabilidad del integrador aplicar NMS (IoU 0.7) y el umbral de confianza (0.45) recomendados.
- Las paginas de entrenamiento no se distribuyen, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImSakushi/typer-text-detect
- TypeR Studio: https://typer.hayasaku.fr
- Dataset manga-layout (mayocream): https://huggingface.co/datasets/mayocream/manga-layout
- Pepper&Carrot (David Revoy): https://www.peppercarrot.com
- Dataset WARD-Webtoon-SFX: https://huggingface.co/datasets/KyungsuLee/WARD-Webtoon-SFX-dataset
- comic-text-and-bubble-detector (ogkalu): https://huggingface.co/ogkalu/comic-text-and-bubble-detector
