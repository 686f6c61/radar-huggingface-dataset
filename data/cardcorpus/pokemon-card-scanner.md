# cardcorpus/pokemon-card-scanner

## Resumen

CardCorpus Scanner es un paquete de modelos de vision por computador publicado por cardcorpus que identifica cartas coleccionables de Pokemon en fotografias, devolviendo la impresion exacta (conjunto y numero) de la carta. No es un modelo unico sino un pipeline de seis redes especializadas (detector de cuadrilateros, emparejador basado en DINOv3, cabezales de orientacion, lector CRNN de numeros de coleccionista, selector de impresion con PE-Core y clasificador de idioma) acompanado de un indice de referencia de 314.071 huellas de imagenes de 223.963 cartas distintas.

El sistema cubre cartas impresas entre 1996 y 2026 en dieciseis idiomas (ingles, japones, chino simplificado y tradicional, coreano, tailandes, indonesio, frances, aleman, italiano, espanol, portugues, espanol latinoamericano, neerlandes, ruso y polaco) y devuelve la direccion de la carta dentro del dataset CardCorpus. Es relevante porque resuelve un problema practicamente inabordable por OCR puro: distinguir impresiones que comparten ilustracion y numero pero difieren en conjunto, edicion, sello de 1st Edition, reverso holo de e-Card o idioma de impresion.

La biblioteca de modelos ocupa 6,0 GB en el repositorio de Hugging Face, con pesos en float32 safetensors e indice de huellas en float16 (la model card indica aproximadamente 647 MB para el conjunto, cifra que no concuerda con el tamano reportado por la plataforma).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de vision por computador: detector de cuadrilateros sobre rejilla de stride 4 (MobileNetV4-small), emparejador DINOv3 ViT-S/16 con proyeccion lineal 384 a 512, cabezales MLP (512 a 256 a 4 giros), CRNN con CTC sobre 40 caracteres, selector PE-Core S/16 y clasificador de idioma LCNet-050 exportado a ONNX |
| Parametros totales | No disponible como cifra unica; por componente: detector 1,4M, matcher 21,8M, heads 0,1M, number-reader 1,1M, picker 23,8M, corner-reader 1,1M, clasificador de idioma no cuantificado en la model card (figura como 0K) |
| Parametros activos | No procede (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision); entradas por componente: fotografia con lado mayor 1280, carta enderezada 224 x 224, carta completa 448 x 320, tira gris 48 x 384, pila de nombre/pie/reglas 448 x 336 |
| Tipos de cuantizacion | Pesos en float32 safetensors e indice en float16; no se documentan formatos GGUF o INT8/INT4. Etiqueta base_model:quantized:timm/lcnet_050.ra2_in1k |
| Idiomas soportados | 16 idiomas en el indice de cartas (en, ja, zh-CN, zh-TW, ko, th, id, fr, de, it, es, pt, es-419, nl, ru, pl); el clasificador de idioma cubre 12 (todos menos neerlandes, ruso y polaco, con una sola clase para los dos espanoles) |
| Licencia | `other`, con nombre `cardcorpus-scanner-mixed` y enlace a LICENSE.md |
| Formato de pesos | safetensors (float32), ONNX (clasificador de idioma) e indice en float16 |

## Arquitectura y entrenamiento

El pipeline encadena deteccion, orientacion, recuperacion y verificacion. QuadDet localiza el centro, el tamano y las cuatro esquinas de cada carta sobre una rejilla de stride 4 a partir de una foto con lado mayor 1280. La carta se endereza en sus cuatro giros y el matcher (DINOv3 ViT-S/16 afinado con un mapa lineal de 384 a 512 dimensiones) genera una huella por giro; el cabezal de orientacion elige la posicion vertical. Con esa huella se recuperan las 20 imagenes mas cercanas del indice, un candidato por carta, y se conservan diez. La carta se endereza de nuevo a 960 x 1340, el CRNN lee 180 tiras alrededor de las zonas donde se imprime el numero de coleccionista y vota. El selector (PE-Core S/16 afinado) desempata entre impresiones de una misma ilustracion, y la fusion con un verificador sin entrenamiento (SIFT y homografia) compara la carta con las imagenes de referencia de las impresiones hermanas. Por ultimo se puntuan el sello de 1st Edition y el reverso holo de e-Card mediante coincidencia de plantillas y periodicidad de las tiras.

El entrenamiento de cada componente usa imagenes de cartas y fotografias reales con aumento de tipo fotografico (perspectiva, rotacion, iluminacion, color, desenfoque, brillos y compresion). El detector parte de pesos ImageNet y se entrena con escenas compuestas y fotos reales con esquinas marcadas o revisadas a mano. El lector de numeros se entrena con tiras recortadas con aumento tipo camara; el lector de esquinas reutiliza su arquitectura y lee codigos de conjunto como `MEW EN` o `M6a F`. El clasificador de idioma (LCNet-050) se afina con fotos reales y aumenta con brillos metalizados, promediando tres ejecuciones de entrenamiento. No se mencionan RLHF ni DPO por tratarse de modelos discriminativos.

## Capacidades

- Deteccion simultanea de todas las cartas presentes en una pagina de archivador, una mesa o una mano, con centro, tamano y cuatro esquinas por carta.
- Reconocimiento de la impresion exacta: conjunto y numero de coleccionista, con identificador tipo `english/base-set/4`.
- Recuperacion de imagenes por huella visual sobre un indice de 314.071 huellas de 223.963 cartas y una galeria de 75.112 huellas para el selector de impresion.
- Clasificacion de idioma de impresion a partir del nombre, pie y texto de reglas apilados, sin necesidad de leer palabras, sobre 12 clases.
- Lectura de codigos de conjunto y marcas de idioma en el pie de la carta con el lector de esquinas y diccionario por conjunto en `corner-reader.json`.
- Deteccion de variantes: sello de 1st Edition y reverso holo de e-Card.
- Emparejamiento de cartas con giro arbitrario mediante los cuatro giros evaluados y el cabezal de orientacion.
- Exportacion a ONNX del clasificador de idioma; el resto de componentes se distribuye en safetensors.
- No dispone de generacion de texto, razonamiento simbolico, tool calling ni capacidad conversacional.

## Casos de uso

- Catalogacion de colecciones personales: el usuario fotografia pagina a pagina un archivador y el pipeline devuelve, por carta, el conjunto, el numero y la impresion, con lo que se puede construir el inventario sin teclear codigos a mano.
- Tasacion y compraventa: identificar exactamente la impresion permite distinguir variantes de valor muy distinto (por ejemplo 1st Edition frente a ediciones posteriores) gracias a los puntuadores de sello y de reverso holo.
- Verificacion de lotes en tienda o almacen: el detector procesa imagenes con varias cartas a la vez, lo que acelera el registro de entradas y reduce errores de clasificacion manual.
- Clasificacion por idioma para mercado internacional: el clasificador de idioma y el lector de esquinas senalan cuando una carta esta impresa en otro idioma que el de la candidata seleccionada, util para separar stock por mercado.
- Gestion de inventario en bases de datos: la salida en forma de identificador `set/card` enlaza directamente con el dataset CardCorpus y con URLs de tipo `https://pokemon.cardcorpus.com/v1/sets/english/base-set.json`, lo que simplifica la sincronizacion con un catalogo.
- Herramienta local de linea de comandos o pagina web: el paquete `cardcorpus-scanner` ofrece ambas interfaces, por lo que se puede desplegar en un equipo sin servidores ni API externa.
- Control de calidad de escaneos masivos: las puntuaciones de tiras, votaciones de numero y verificacion por homografia permiten marcar automaticamente las cartas dudosas para revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el pipeline completo suma aproximadamente 40 millones de parametros en float32 entre todos los componentes, mas el indice en float16 de 314.071 huellas de 512 dimensiones (aproximadamente 320 MB solo en vectores). Debe preverse un uso de memoria de varios cientos de megas a 1-2 GB segun cuantizacion y solapamiento de fases; no hay cifras oficiales de latencia ni VRAM publicadas.
- GPU recomendadas: no disponible. Por tamano de los componentes, el clasificador LCNet-050 y los lectores CRNN pueden ejecutarse en CPU; el matcher DINOv3 ViT-S/16 y el selector PE-Core S/16 se benefician de CUDA.
- Tarjetas de consumo: por la escala de los modelos (ViT-S/16 y PE-Core S/16 con entradas de 224 x 224 y 448 x 320), es razonable su ejecucion en RTX 3060/4060 en adelante, aunque no hay confirmacion oficial en la informacion disponible.
- Opciones de despliegue: el paquete Python `cardcorpus-scanner` incluye herramienta de linea de comandos y pagina web local; el clasificador de idioma esta en ONNX (compatible con ONNX Runtime). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de vision discriminativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cardcorpus/pokemon-card-scanner | Pipeline de vision para reconocimiento de cartas Pokemon | ~40M en el conjunto de componentes | Imagen; lados 1280, 224, 448 y 48 x 384 segun fase | other (cardcorpus-scanner-mixed) | Hugging Face y GitHub |
| timm/lcnet_050.ra2_in1k | Clasificador de imagenes ImageNet | No disponible en la ficha | 224 x 224 | No disponible en la ficha | Hugging Face (timm) |
| timm/vit_small_patch16_dinov3.lvd1689m | Extractor de caracteristicas DINOv3 ViT-S/16 | No disponible en la ficha | 224 x 224 | No disponible en la ficha | Hugging Face (timm) |
| timm/vit_pe_core_small_patch16_384.fb | Extractor de caracteristicas PE-Core S/16 | No disponible en la ficha | 384 x 384 | No disponible en la ficha | Hugging Face (timm) |

No se dispone de informacion sobre alternativas especializadas en reconocimiento de cartas coleccionables con las que comparar directamente.

## Limitaciones y advertencias

- Licencia `cardcorpus-scanner-mixed` gestionada en LICENSE.md: hay que revisar las condiciones antes de uso comercial, ya que se trata de pesos derivados de varios modelos base con licencias propias.
- El clasificador de idioma no cubre neerlandes, ruso ni polaco, y agrupa espanol de Espana y latinoamericano en una sola clase; esas distinciones dependen del lector de esquinas o de verificacion posterior.
- Las impresiones de una misma carta en distintos idiomas comparten ilustracion y numero, por lo que la imagen por si sola no siempre las separa; la model card advierte de que la deteccion de otro idioma marca la carta con la impresion correspondiente sin cambiar la seleccion salvo peticion expresa.
- El reconocimiento de sello de 1st Edition y de reverso holo de e-Card se basa en coincidencia de plantillas y periodicidad, tecnicas sensibles a brillos, encuadre y calidad de la foto.
- Las cartas con texto pequeno o poco contraste pueden degradar la lectura del numero de coleccionista y del codigo de conjunto; el sistema mitiga con votacion sobre 180 tiras.
- La model card esta truncada en la informacion proporcionada, de modo que las limitaciones declaradas por el autor pueden ser mas extensas que las transcritas aqui.
- No se documentan sesgos demograficos ni riesgos de alucinacion generativa, pero si errores de clasificacion en impresiones visualmente proximas, por lo que conviene no usar la salida como verificacion unica de autenticidad.
- La discrepancia entre los 6,0 GB del repositorio y los aproximadamente 647 MB indicados en la model card debe comprobarse antes de planificar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cardcorpus/pokemon-card-scanner
- Repositorio del paquete y codigo: https://github.com/cardcorpus/pokemon-card-scanner
- Dataset CardCorpus (repositorio): https://github.com/cardcorpus/pokemon-card-dataset
- Dataset CardCorpus (web): https://cardcorpus.com
- Ejemplo de ficha de conjunto: https://pokemon.cardcorpus.com/v1/sets/english/base-set.json
- Licencia: LICENSE.md en el repositorio de Hugging Face (https://huggingface.co/cardcorpus/pokemon-card-scanner/blob/main/LICENSE.md)
