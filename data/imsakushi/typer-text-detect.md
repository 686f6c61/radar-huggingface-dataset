# ImSakushi/typer-text-detect

## Resumen

TypeR Text Detect v4 es un detector de objetos basado en YOLO11s, desarrollado por el usuario ImSakushi para TypeR Studio, un editor orientado a rotulistas de manga. El modelo localiza y clasifica los bloques de texto presentes en paginas de manga, manhwa y webtoon, distinguiendo entre texto en globo, texto libre sobre el dibujo, efectos de sonido (SFX) y texto integrado en objetos de la escena. Su proposito no es reconocer el contenido del texto, sino segmentar regiones para facilitar su limpieza y rotulacion posterior.

La relevancia del modelo radica en su enfoque practico: las cuatro clases siguen un criterio de limpieza editorial, no semantico, lo que lo hace directamente utilizable en flujos de trabajo de traduccion y lettering. Se distribuye en dos formatos, pesos Ultralytics (.pt) y ONNX con altura y anchura dinamicas, lo que facilita su integracion en pipelines propios sin depender del framework de entrenamiento.

El modelo se entreno sobre 16.456 paginas con un esquema de etiquetado semiautomatico y se evaluo sobre 169 paginas manualmente anotadas, con un F1 global del 93,5 % para texto en general (excluyendo objetos) y un 98,1 % para texto en globo. Su licencia AGPL-3.0, heredada de YOLO11, condiciona su uso en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 para ONNX y pesos .pt) |
| Idiomas soportados | ja, en (referido al idioma del texto en las paginas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | .pt (Ultralytics) y .onnx (altura/anchura dinamicas, multiplos de 32) |

## Arquitectura y entrenamiento

El modelo es un YOLO11s, la variante pequena de la familia YOLO11 de Ultralytics, entrenado a una resolucion de 1280 px. Detecta cuatro clases: `text_bubble` (texto en globo o caja de narracion, incluidos sonidos dentro de globo), `text_free` (texto suelto sobre el dibujo: narracion, notas, numeros de pagina, marcas de agua), `sfx` (efectos de sonido dibujados sobre el arte) y `text_object` (texto sobre objetos de la escena como carteles, pantallas, ropa o libros). Cada caja corresponde a un bloque de texto completo, no a caracteres individuales.

El entrenamiento utilizo 16.456 paginas. La mayoria de las etiquetas son automaticas: dos detectores votan, una version anterior del modelo confirma y las regiones en las que hay desacuerdo se pintan fuera de la imagen; una parte menor fue corregida manualmente. Las paginas no se distribuyen. Entre las fuentes de datos figuran manga-layout de mayocream (anotaciones CC BY 4.0) con paginas de Pepper&Carrot de David Revoy, y WARD-Webtoon-SFX (MIT). La preanotacion se realizo con koharu-layout-highres de mayocream y comic-text-and-bubble-detector de ogkalu (Apache-2.0). No se documenta el uso de RLHF ni de tecnicas de alineacion, algo esperable en un detector de objetos.

## Capacidades

- Deteccion de bloques de texto en paginas de manga, manhwa, webtoon y comics, con cuatro clases funcionales orientadas a la limpieza editorial.
- Salida de cajas delimitadoras por bloque de texto, no de pixeles de las letras ni de reconocimiento optico de caracteres.
- Distincion entre texto en globo, texto libre, efectos de sonido y texto sobre objetos.
- Exportacion ONNX con entrada `images` float32 `[1, 3, H, W]` en RGB 0..1, letterbox sobre gris 114 con el lado largo a 1280, y salida `output0` `[1, 8, N]` con centro x, centro y, ancho, alto y cuatro puntuaciones de clase.
- Soporte de altura y anchura dinamicas en ONNX (multiplos de 32), util para tiras verticales de webtoon.
- No incluye NMS interno en el modelo ONNX; debe aplicarse externamente con IoU 0.7.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.

## Casos de uso

- Limpieza de globos en rotulacion profesional: el modelo detecta y clasifica los bloques de texto de una pagina para que el rotulista pueda borrarlos y sustituirlos por la traduccion, con un F1 del 98,1 % en `text_bubble`, la clase mas fiable para este flujo.
- Traduccion y localizacion de manga: integrado en un pipeline que recorta cada caja detectada y la envia a un OCR o a un modelo de traduccion, el detector actua como primer paso de segmentacion y reduce el ruido al separar texto de dibujo.
- Procesamiento de tiras de webtoon: gracias a la entrada ONNX con altura y anchura dinamicas, se pueden procesar tiras largas cortandolas en fragmentos solapados y ajustando la resolucion a multiplos de 32 sin reentrenar.
- Catalogacion y busqueda en archivos de comics: detectar y clasificar regiones de texto permite indexar paginas por presencia de SFX, texto narrativo o carteles, y construir busquedas sobre el archivo.
- Preanotacion para nuevos datasets: el modelo sirve como generador de etiquetas iniciales en proyectos de anotacion de texto en comics, reduciendo el trabajo manual antes de la revision humana.
- Control de calidad editorial: detectar automaticamente numeros de pagina, marcas de agua o notas sueltas (`text_free`) para verificar que una pagina esta limpia antes de publicacion.
- Analisis de densidad textual: medir cuantos bloques de texto y de que tipo contiene una pagina ayuda a estimar carga de trabajo de rotulacion o a filtrar paginas en un flujo automatizado.

## Benchmarks y rendimiento

Evaluacion sobre 169 paginas anotadas a mano, de titulos no vistos por el modelo, con confianza 0,45 e IoU 0,5:

| Clase | Precision | Recall | F1 | Textos |
|---|---|---|---|---|
| `text_bubble` | 98,6 % | 97,5 % | 98,1 % | 725 |
| `text_free` | 82,2 % | 69,0 % | 75,0 % | 187 |
| `sfx` | 76,8 % | 80,3 % | 78,5 % | 259 |
| `text_object` | 50,0 % | 50,0 % | 50,0 % | 18 |
| Cualquier texto salvo objetos, clase ignorada | 94,6 % | 92,5 % | 93,5 % | 1171 |

No se han publicado resultados de benchmarks estandar (COCO, MMLU, HumanEval u otros) en la informacion disponible; las cifras anteriores son la unica evaluacion reportada por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un YOLO11s a 1280 px, el consumo es moderado y cabe holgadamente en GPUs de consumo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamano del modelo (variante "s" de YOLO11) es razonable esperar buen rendimiento en RTX 3060, RTX 4090, A100 o H100, pero el autor no publica mediciones.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM; no se confirma cifra exacta.
- Opciones de despliegue: Ultralytics (Python, pesos .pt), ONNX Runtime u otros runtimes ONNX para el archivo .onnx. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|
| TypeR Text Detect v4 | YOLO11s, deteccion de texto en comics | 4 (globo, libre, SFX, objeto) | AGPL-3.0 | Hugging Face (ImSakushi) |
| comic-text-and-bubble-detector (ogkalu) | Detector de texto y globos en comics | no disponible | Apache-2.0 | Hugging Face (ogkalu) |
| koharu-layout-highres (mayocream) | Deteccion de layout de manga | no disponible | no disponible | Hugging Face (mayocream) |
| YOLO11 (Ultralytics) | Detector de objetos generico | 80 (COCO) | AGPL-3.0 | Ultralytics / Hugging Face |

Los dos primeros se usaron como preanotadores en el entrenamiento de este modelo, por lo que no son comparaciones independientes. No se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El conjunto de prueba es pequeno: 49 titulos, mayoritariamente japoneses y con muy pocas paginas de webtoon, por lo que la generalizacion a otros estilos o idiomas no esta garantizada.
- `text_object` solo tiene 18 ejemplos de prueba, por lo que su F1 del 50 % tiene escasa significacion estadistica.
- Falla en algunos efectos de sonido con trazo de pincel, numeros de pagina diminutos y marcas de agua tenues.
- Confunde ocasionalmente lineas de movimiento con efectos de sonido.
- Devuelve cajas delimitadoras, no los pixeles de las letras; para OCR o inpainting se necesita un paso adicional.
- El modelo ONNX no incluye NMS interno: es obligatorio aplicarlo externamente (IoU 0,7) para obtener resultados utilizables.
- Las tiras largas de webtoon deben cortarse en fragmentos solapados antes de la inferencia.
- Licencia AGPL-3.0, heredada de YOLO11: el uso en productos o servicios comerciales puede obligar a liberar el codigo fuente derivado; conviene revisar las implicaciones antes de integrarlo en produccion.
- No se documentan sesgos especificos, pero el sesgo hacia manga japones en los datos de entrenamiento puede reducir el rendimiento en comics occidentales o de otros mercados.
- El modelo no realiza reconocimiento de texto ni traduccion; no debe confundirse con un sistema OCR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ImSakushi/typer-text-detect
- TypeR Studio: https://typer.hayasaku.fr
- Dataset manga-layout (mayocream): https://huggingface.co/datasets/mayocream/manga-layout
- Pepper&Carrot (David Revoy): https://www.peppercarrot.com
- Dataset WARD-Webtoon-SFX: https://huggingface.co/datasets/KyungsuLee/WARD-Webtoon-SFX-dataset
- comic-text-and-bubble-detector (ogkalu): https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
