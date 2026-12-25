# bubblewright/manga-ocr-onnx

## Resumen

`bubblewright/manga-ocr-onnx` es la conversion a ONNX Runtime del modelo MangaOCR base de kha-white, un sistema de reconocimiento optico de caracteres especializado en texto japones presente en bocadillos de manga. La arquitectura es encoder-decoder: un encoder de vision derivado de DeiT (entrada 224×224) y un decoder autorregresivo de tipo transformer inicializado a partir de `bert-base-japanese-char-v2` de Tohoku NLP. El autor original entrenó el modelo sobre Manga109-s y ejemplos sinteticos.

La relevancia de esta version radica en que elimina la dependencia de PyTorch: los pesos se exportan a dos ficheros ONNX (encoder y decoder) con cache de pares clave-valor para decodificacion incremental, lo que permite ejecutar inferencia con `onnxruntime` en entornos ligeros y sin GPU. Los pesos se almacenan en precision de 16 bits, reduciendo el repositorio a unos 0,2 GB.

El modelo esta pensado para el proyecto Bubblewright, una aplicacion de codigo abierto para traducir, limpiar y rotular manga. Segun el autor, la conversion produce exactamente el mismo texto que el original en las 397 piezas de texto comparadas procedentes de 47 paginas de manga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (encoder de vision tipo DeiT + decoder autorregresivo iniciado en bert-base-japanese-char-v2) |
| Parametros totales | No disponible (el repositorio ocupa 0,2 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la generacion admite hasta 300 tokens de salida en el ejemplo de la model card |
| Tipos de cuantizacion | Pesos almacenados en 16 bits (FP16) y convertidos a 32 bits al cargar; exportacion ONNX |
| Idiomas soportados | Japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`manga_ocr_encoder.onnx`, `manga_ocr_decoder.onnx`) y vocabulario en texto plano (`manga_ocr_vocab.txt`) |

## Arquitectura y entrenamiento

El modelo sigue el esquema de MangaOCR original: un encoder de vision que procesa la imagen del bocadillo (1 × 3 × 224 × 224, normalizada en el rango de -1 a 1) y un decoder autoregresivo que genera los caracteres uno a uno con atencion sobre las representaciones visuales. En esta version se separa en dos grafos ONNX para poder ejecutar el encoder una sola vez por imagen y reutilizar la memoria (claves y valores pasados, con forma `(beams, 12, longitud, 64)`) en cada paso de decodificacion.

El modelo original fue entrenado por kha-white sobre el conjunto Manga109-s y ejemplos artificiales. La parte textual del decoder parte de `bert-base-japanese-char-v2` (CC BY-SA 4.0) y la parte visual de DeiT (Apache-2.0). El autor de la conversion indica que replico el procedimiento de seleccion de texto del original mediante busqueda por haces (por defecto 4 haces), aplicando penalizacion sobre repeticiones y puntuando las hipotesis por longitud al cuadrado; la decodificacion codiciosa daba resultados claramente peores segun sus pruebas. Tras la decodificacion, el original normaliza la salida (por ejemplo, convierte los puntos suspensivos a tres puntos y pasa letras y digitos a ancho completo).

## Capacidades

- Reconocimiento de texto japones en bocadillos de manga: texto vertical u horizontal, con furigana y en multiples tipos de letra.
- Conversion de imagen a texto (pipeline `image-to-text`) donde la imagen es un recorte que contiene un unico bloque de texto.
- Decodificacion por haces configurable (el ejemplo usa 4 como valor por defecto).
- Ejecucion sin PyTorch mediante `onnxruntime`, con cache de claves y valores para acelerar la generacion.
- Decodificacion de varios candidatos de texto de forma simultanea (haces) en el propio grafo del decoder.
- No incluye deteccion de texto ni segmentacion de bocadillos: cada imagen debe contener un unico fragmento de texto.
- No soporta otros idiomas distintos del japones.

## Casos de uso

- Traduccion de manga por aficionados: el modelo transcribe el texto de cada bocadillo recortado a japones; combinado con un traductor posterior, forma la primera etapa de un pipeline de localizacion.
- Integracion en Bubblewright: la aplicacion ejecuta la inferencia con `onnxruntime` sin instalar PyTorch, lo que reduce el tamano de la distribucion y simplifica el empaquetado.
- Procesado por lotes en CPU: al no requerir GPU y con pesos de 16 bits convertidos a 32 en carga, puede procesar paginas completas en un servidor sin acelerador grafico.
- Analisis de colecciones digitalizadas: extraccion de texto de bocadillos para construir indices de busqueda o corpus de estudio de estilo grafico.
- Pipelines de vision encadenados: el autor sugiere combinarlo con su modelo de segmentacion de bocadillos (`bubblewright/manga-speech-bubble-segmentation`) para detectar las regiones y pasar cada recorte al OCR.
- Documentacion y accesibilidad: generar transcripciones de paginas de manga para lectores de pantalla o para versiones textuales de una obra.
- Prototipado en aplicaciones web o moviles: el formato ONNX permite embeber la inferencia en runtimes multiplataforma sin el stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato comparativo aportado por el autor es una comprobacion de equivalencia: la conversion ONNX genero exactamente el mismo texto que el modelo original en las 397 piezas de texto evaluadas, procedentes de 47 paginas de manga.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio pesa 0,2 GB (230 MB segun el autor) con pesos de 16 bits; la carga en memoria en 32 bits es mayor, pero del orden de unas pocas centenas de MB.
- GPU recomendadas: no se especifican. `onnxruntime` puede ejecutarse en CPU; con GPU se usaria el proveedor CUDA o similar.
- GPU de consumo: al no haber requisitos de VRAM publicados y poder ejecutarse en CPU, cabe en cualquier equipo con varios cientos de MB de memoria libre.
- Opciones de despliegue: `onnxruntime` (libreria `onnxruntime` con `numpy`, `pillow` y `huggingface_hub` para la descarga). No hay indicaciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no son compatibles con este formato de encoder-decoder ONNX.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificacion por haces con 4 candidatos requirio hasta 300 pasos de generacion en su implementacion de ejemplo.

## Comparativa con modelos similares

| Modelo | Formato | Idiomas | Licencia | Comentario |
|---|---|---|---|---|
| `bubblewright/manga-ocr-onnx` | ONNX (encoder + decoder) | Japones | Apache-2.0 | Conversion del original sin PyTorch, pesos en 16 bits, 0,2 GB |
| `kha-white/manga-ocr-base` | PyTorch | Japones | Apache-2.0 | Modelo original; requiere PyTorch; entrenado sobre Manga109-s y ejemplos artificiales |
| `bubblewright/manga-speech-bubble-segmentation` | No disponible | No disponible | No disponible | Modelo del mismo autor comentado en la model card como paso previo de segmentacion de bocadillos |
| Otros modelos OCR japoneses (p. ej. basados en Tesseract o PaddleOCR) | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada para comparar parametros ni rendimiento |

## Limitaciones y advertencias

- Solo procesa un fragmento de texto por imagen: no detecta ni localiza bocadillos. Es necesario recortar previamente cada bocadillo.
- Solo reconoce japones; no soporta otros idiomas.
- Siempre devuelve una respuesta, incluso si la imagen no contiene texto, lo que puede producir transcripciones espurias.
- La decodificacion codiciosa degrada la calidad; el autor recomienda usar busqueda por haces con 4 candidatos.
- La salida no aplica la normalizacion de texto del modelo original (puntos suspensivos y ancho completo) en el ejemplo proporcionado, aunque la model card senala que el original si lo hace.
- Pesos almacenados en 16 bits: la model card afirma que se convierten a 32 bits al cargar, pero no detalla el impacto en precision numerica.
- Licencias heredadas de los modelos base: el componente textual proviene de `bert-base-japanese-char-v2` (CC BY-SA 4.0) y la parte visual de DeiT (Apache-2.0). La model card declara Apache-2.0 para el conjunto, pero la atribucion CC BY-SA 4.0 es una obligacion a revisar antes de uso comercial.
- El modelo se distribuye sin paginas de manga; el entrenamiento usa Manga109-s, cuyas condiciones de uso del dataset original deben respetarse.
- No hay informacion sobre sesgos, tasas de alucinacion por tipo de fuente ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/bubblewright/manga-ocr-onnx
- Repositorio original: https://github.com/kha-white/manga-ocr
- Modelo original: https://huggingface.co/kha-white/manga-ocr-base
- Proyecto Bubblewright: https://github.com/hackermen0/Bubblewright
- Modelo de segmentacion de bocadillos: https://huggingface.co/bubblewright/manga-speech-bubble-segmentation
- Modelo base textual: https://huggingface.co/tohoku-nlp/bert-base-japanese-char-v2
- Modelo base visual: https://huggingface.co/facebook/deit-base-patch16-224
- Dataset Manga109-s: http://www.manga109.org/
