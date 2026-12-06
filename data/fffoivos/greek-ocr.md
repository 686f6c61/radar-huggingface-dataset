# fffoivos/greek-ocr

## Resumen

Greek OCR (v0.11) es un reconocedor de texto a nivel de linea para griego impreso, desarrollado por el usuario fffoivos. El modelo lee griego moderno (monotonico) y politonico, asi como texto latino y cirilico, incluyendo lineas mixtas, numeros y elementos de pagina, mediante un codec CTC unificado NFD de 278 clases (v2.1+t0). Su funcion es convertir una imagen recortada de una linea de texto en su transcripcion, de modo que solo necesita un segmentador de lineas por delante, sin requerir un modelo de layout.

Se publican tres tamanos (x1, x1.5 y x2) con 3,78 M, 8,40 M y 14,84 M de parametros respectivamente, lo que lo convierte en un modelo muy ligero (15,1 MB, 33,6 MB y 59,4 MB de pesos). La version v0.11 amplia el codec de 266 a 278 clases y mejora los resultados respecto a v0.10 en la mayoria de paneles de validacion. Es relevante para digitalizacion de patrimonio bibliografico griego, incluyendo textos politonicos historicos y documentos parlamentarios escaneados.

La arquitectura es un reconocedor compacto convolucional con atencion global y cabeza CTC NFD, con stride de salida 4. El modelo forma parte de un ecosistema mas amplio que incluye un toolkit de entrenamiento, un plugin para Docling y un dataset de lineas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor de lineas convolucional + atencion global, cabeza CTC NFD (`arch=compact`, `head=nfd`, `output_stride=4`) |
| Parametros totales | 3,78 M (x1) / 8,40 M (x1.5) / 14,84 M (x2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: imagen de linea a altura 48, con padding de margen 128) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Griego moderno (el), griego antiguo/politonico (grc), latin y cirilico |
| Licencia | No disponible |
| Formato de pesos | safetensors (`model.safetensors`, acompanado de `config.json`, `codec.json` y `MANIFEST.json`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto compacto que combina capas convolucionales con atencion global y una cabeza CTC con salida en forma NFD (letra base mas acentos y espiritus combinantes), devolviendo el texto en NFC. El codec tiene 278 clases (v2.1+t0) y la entrada es una imagen en escala de grises redimensionada a altura 48, normalizada con media 0,5 y desviacion 0,5, y rellenada por la derecha con el propio fondo de la linea (`pad_margin=128`). La decodificacion es CTC voraz.

El entrenamiento comprende 200.000 actualizaciones con batch de 256, optimizador AdamW, 500 pasos de warm-up, pico plano y decaimiento coseno en el ultimo 15%. La mezcla de datos conserva todos los libros escaneados heredados y anade griego politonico parlamentario escaneado (+50%), griego moderno nativo digital (+100%) y lineas nativas mixtas/latinas/cirilicas junto con lineas sinteticas nuevas (39% de la mezcla). Las tres variantes comparten receta de 200k actualizaciones pero difieren en el ancho, el learning rate y las estrategias de aumento de datos (padding de margen en x1; pools reales sin tope y aumento completo de escaneo+digital en x1.5 y x2).

## Capacidades

- Reconocimiento optico de texto (OCR) a nivel de linea sobre imagenes recortadas.
- Lectura de griego moderno monotonico y griego politonico (con espiritus y acentos).
- Lectura de texto latino y cirilico, incluidas lineas mixtas con varios alfabetos.
- Reconocimiento de numeros y elementos de pagina (page furniture).
- Salida normalizada: prediccion en NFD y retorno en NFC.
- Integracion con Docling mediante un plugin que ejecuta el segmentador de lineas del toolkit por pagina y despues este reconocedor por linea.
- No requiere modelo de layout: solo un segmentador de lineas por delante.
- Capacidades multilingues limitadas a los alfabetos griego, latino y cirilico.

## Casos de uso

- Digitalizacion de libros escaneados en griego: el modelo procesa cada linea segmentada de la pagina y devuelve su transcripcion, con un CER de entorno al 1,06-1,08% en el panel de libros escaneados, adecuado para pipelines de patrimonio bibliografico.
- Corpus de griego politonico historico: permite transcribir ediciones antiguas con espiritus y acentos, con un CER del 1,49-1,54% en el panel de politonico historico.
- Actas parlamentarias escaneadas: la variante x1.5 destaca en este dominio (0,387% de CER), lo que la hace idonea para digitalizar boletines y diarios de sesiones.
- Texto nativo digital: con un CER del 0,67-0,79% en el panel born-digital, sirve para extraer texto de PDFs con capa de imagen o para reprocesar documentos digitales.
- Procesamiento de documentos mixtos greco-latinos: al soportar lineas mixtas y alfabeto cirilico, puede emplearse en publicaciones cientificas o administrativas con citas y terminos en varios alfabetos.
- Integracion en Docling: mediante el plugin del toolkit, se puede anadir OCR griego a un pipeline de conversion de documentos que ya use Docling para el layout, sin necesidad de un modelo de layout adicional.
- Despliegue en entornos con recursos limitados: con 15,1 MB y 3,78 M de parametros en la variante x1, es viable en CPU o en GPUs de gama baja para volumenes moderados de digitalizacion.

## Benchmarks y rendimiento

Los resultados se expresan en porcentaje de tasa de error de caracteres (CER), donde menor es mejor. Son valores sobre paneles de validacion; los conjuntos de test reservados (`harvest_test` y `seal04_test`) no se han tocado en v0.11.

| Panel de validacion | v0.11 x1 | v0.11 x1.5 | v0.11 x2 |
|---|---:|---:|---:|
| Libros escaneados (`scanned_v05/all`) | 1,084% | 1,086% | 1,062% |
| Politonico escaneado (`scanned_v05/polytonic`) | 1,170% | 1,179% | 1,150% |
| Moderno escaneado (`scanned_v05/modern`) | 0,469% | 0,448% | 0,441% |
| `harvest_dev` (16.350 lineas) | 0,946% | 0,982% | 0,943% |
| `seal04_dev` (revisado a mano) | 0,688% | 0,772% | 0,730% |
| Politonico historico (`native/validation/polytonic`) | 1,539% | 1,502% | 1,494% |
| Parlamento escaneado (`eleni_validation`) | 0,554% | 0,387% | 0,474% |
| Parlamento escaneado interior (`eleni_validation/inside`) | 0,361% | 0,270% | 0,354% |
| Nativo digital (`b1_digital/all`) | 0,792% | 0,671% | 0,694% |

Segun el autor, x2 es el mas preciso en libros escaneados, `harvest_dev` y texto nativo digital; x1.5 es casi la mitad de tamano y el mejor en actas parlamentarias escaneadas; x1 es la opcion ligera mas rapida y aun supera a v0.10 x2 en varios paneles. No se han publicado comparaciones con modelos OCR de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos ocupan 15,1 MB (x1), 33,6 MB (x1.5) y 59,4 MB (x2), por lo que la inferencia cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput se pueden usar A100, H100 o RTX 4090, aunque el cuello de botella sera el segmentador de lineas y el preprocesado de imagen mas que el reconocedor.
- Cabe en GPU consumer: si, en cualquier modelo (GTX 1060 en adelante, RTX 3060/4090, etc.), y tambien en CPU.
- Opciones de despliegue: el toolkit `greekocr` (paquete del repositorio `fffoivos/greek-ocr-toolkit`) y el plugin para Docling. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos OCR comparables en la informacion proporcionada. Como referencia interna, la comparativa entre las tres variantes del propio modelo es la siguiente:

| Variante | Parametros | Pesos | Mejor panel | Licencia |
|---|---:|---:|---|---|
| x1 | 3,78 M | 15,1 MB | Rapida y ligera; mejor en `seal04_dev` (0,688%) | No disponible |
| x1.5 | 8,40 M | 33,6 MB | Parlamento escaneado (0,387%) | No disponible |
| x2 | 14,84 M | 59,4 MB | Libros escaneados (1,062%), `harvest_dev` (0,943%), nativo digital (0,694%) | No disponible |

## Limitaciones y advertencias

- Solo reconoce a nivel de linea: requiere un segmentador de lineas previo; no realiza deteccion de layout por si mismo.
- Los idiomas cubiertos se limitan a griego (moderno y politonico), latin y cirilico; no se documenta soporte para otros alfabetos o sistemas de escritura.
- Los resultados publicados corresponden a paneles de validacion; los conjuntos de test reservados no se han evaluado en v0.11, por lo que la generalizacion a datos no vistos no esta verificada en esta version.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido; es un caveat importante para produccion.
- No se documentan sesgos especificos ni tasas de alucinacion; al ser un modelo OCR discriminativo con CTC, el riesgo principal es la sustitucion o confusion de caracteres, no la generacion libre de texto.
- La version v0.11 requiere el toolkit `main` en el commit `e1eb75881` o posterior; los usuarios anclados a la version de 266 clases deben cargar `revision="v0.10"`.
- El rendimiento puede degradarse en imagenes de baja calidad, ruido de escaneo o tipografias no representadas en el conjunto de entrenamiento.
- El modelo no dispone de cuantizaciones publicadas ni de formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fffoivos/greek-ocr
- Coleccion Greek OCR (modelos y datasets): https://huggingface.co/collections/fffoivos/greek-ocr-6ae31daecc6287d823a870ba
- Dataset de lineas: https://huggingface.co/datasets/fffoivos/greek-ocr-lines
- Codigo (entrenamiento, exportacion, plugin Docling): https://github.com/fffoivos/greek-ocr-toolkit
- Docling: https://github.com/docling-project/docling
