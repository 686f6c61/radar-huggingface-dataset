# HeOCR/heocr-lines-print

## Resumen

heocr-lines-print (v1.1, tambien comercializado como heocr-reader-print) es un modelo OCR especializado en lineas de texto hebreo impreso antiguo, desarrollado por HeOCR. Resuelve la transcripcion de libros, periodicos y literatura de finales del siglo XIX y principios del XX, incluyendo texto con niqqud (puntuacion vocalica) y escritura Rashi, terrenos donde los OCR genericos fallan con frecuencia.

La arquitectura combina convoluciones con un encoder transformer y salida CTC, con 15,3 millones de parametros entrenados desde cero. El modelo recibe una linea en escala de grises de 48 pixeles de alto y cualquier anchura, y devuelve los caracteres en el orden en que aparecen en la pagina, de izquierda a derecha, con niqqud incluido.

Es relevante porque forma parte del paquete heocr (desde la version 0.4.10) y opera en tandem con Tesseract: Tesseract detecta las lineas y la segmentacion, mientras que este modelo lee el contenido, y el texto de Tesseract se conserva cuando la confianza del modelo cae por debajo de un umbral configurable. La version 1.1 es una copia cuantizada a int8 de la 1.0, con aproximadamente la mitad de tamano (16,6 MB frente a 30,6 MB) y un rendimiento practicamente identico segun la comprobacion de desarrollo del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + encoder transformer con salida CTC (tipo CRNN) |
| Parametros totales | 15,3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada: linea de imagen de 48 px de alto y anchura variable) |
| Tipos de cuantizacion | int8 (v1.1: cuantizacion dinamica de ONNX Runtime 1.32.0, int8 con signo, solo MatMul, una escala por canal de salida); fp16 (v1.0) |
| Idiomas soportados | Hebreo (he), incluido niqqud |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`heocr-reader-print-v1.1.onnx`, 16.630.109 bytes; v1.0: 30.638.224 bytes) |

## Arquitectura y entrenamiento

El modelo es un CRNN: una pila de convoluciones extrae caracteristicas de la imagen de la linea, un encoder transformer modela las dependencias secuenciales y una cabeza CTC emite los caracteres sin necesidad de segmentacion previa. Fue entrenado desde cero, sin partir de ningun otro modelo. La version 1.0 almacena los pesos en 16 bits; la 1.1 cuantiza las matrices de producto a int8 con una escala por canal de salida. Los metadatos del archivo ONNX incluyen el alfabeto (`heocr.crnn.alphabet`) y un limite de confianza por defecto (`heocr.crnn.min_confidence`, 0,927; heocr usa 0,80 para texto con niqqud).

Los datos de entrenamiento provienen de cinco fuentes principales: lineas del dataset Rivok Labs (`Rivok/tesseract-heb-rivok-v2-lines`, CC BY-SA 4.0), con imagenes recortadas de escaneos de dominio publico en Wikimedia Commons y textos de Wikisource en hebreo; lineas del dataset propio `HeOCR/hebrew-print-line-pairs` (CC BY-SA 4.0), con escaneos de dominio publico en Israel, textos de Project Ben-Yehuda y de Wikisource, mas 123.032 lineas del Talmud de Vilna (Romm) incluyendo 21.007 lineas de Gemara basadas en el Talmud Bavli de Wikisource via Sefaria; actas plenarias de la Knesset y boletines oficiales israelies (Reshumot), excluidos de derechos de autor por ley israeli; hojas impresas propias de HeOCR escaneadas y fotografiadas (imagenes bajo CC0); y lineas sinteticas generadas con fuentes abiertas sobre textos de dominio publico de Project Ben-Yehuda. No se menciona en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto (OCR) sobre lineas de impresion hebrea antigua, en escritura cuadrada y en escritura Rashi.
- Transcripcion de niqqud (puntuacion vocalica) junto con las consonantes.
- Entrada de imagen en escala de grises, 48 pixeles de alto y anchura arbitraria; admite una linea o un lote de lineas.
- Salida en orden visual (izquierda a derecha tal como aparecen los caracteres en la pagina); la correccion al orden de lectura hebreo la realiza la herramienta heocr.
- Puntuacion de confianza implicita en la salida CTC, comparable con el umbral `heocr.crnn.min_confidence` para decidir si se acepta la lectura o se conserva la de Tesseract.
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- No soporta tool calling, agentes, vision general, audio ni generacion de texto libre: su unica tarea es imagen de linea a texto.

## Casos de uso

- Digitalizacion de libros y periodicos de finales del siglo XIX y principios del XX: integrado en el pipeline heocr (Tesseract detecta lineas, este modelo las lee), permite transcribir escaneos historicos en hebreo con niqqud que los OCR generalistas degradan gravemente.
- Tratamiento del Talmud de Vilna con sus comentarios: el modelo fue entrenado con 123.032 lineas del Talmud de Vilna, por lo que reconoce la tipografia y la mezcla de escritura cuadrada y Rashi propia de estas ediciones.
- Archivos y bibliotecas digitales: procesado por lotes en CPU de colecciones escaneadas (por ejemplo fondos de la Internet Archive o Wikimedia Commons), aceptable en coste porque el modelo ocupa 16,6 MB y corre en un procesador comun con ONNX Runtime.
- Recuperacion de texto en corpus con capa OCR deficiente: heocr puede forzar el re-OCR con `--force-ocr` de escaneos de bibliotecas que traen una capa de texto propia, usando este modelo para regenerar lineas mas fiables.
- Revision asistida de transcripciones humanas: la confianza CTC por linea sirve para priorizar que lineas de una transcripcion manual o de Tesseract requieren revision, manteniendo el texto original en las lineas por debajo del umbral.
- Proyectos de investigacion linguistica en hebreo historico: extraccion masiva de texto vocalizado (niqqud) de fuentes impresas antiguas para estudios lexicos o historicos, ya que el modelo preserva los puntos vocalicos en texto impreso de buena calidad.
- Empaquetado en herramientas de escritorio sin dependencias pesadas: al ser un unico archivo ONNX de 16,6 MB con cuantizacion int8, puede distribuirse dentro de una aplicacion local (como hace heocr desde la version 0.4.10) sin descargas adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor indica que v1.1 lee practicamente igual que v1.0 (diferencias de unos pocos caracteres en las lineas de desarrollo propias), pero subraya que se trata de una comprobacion de desarrollo y no de un resultado sobre conjunto retenido. No existe un resultado publicado de este archivo por separado; HeOCR solo publica cifras de sistemas completos sobre paginas que no participaron ni en el entrenamiento ni en la seleccion del modelo (heocr 0.4.4 con `old-print`, `modern-literature` o `pointed`), disponibles en la pagina de benchmarks de HeOCR.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado para ejecutarse en un procesador corriente con ONNX Runtime; no requiere GPU.
- Memoria: el archivo pesa 16,6 MB (v1.1) o 30,6 MB (v1.0), por lo que el modelo cabe holgadamente en cualquier equipo actual.
- GPU: no se especifican GPU recomendadas porque el despliegue previsto es en CPU; en caso de querer acelerar lotes grandes, ONNX Runtime permite ejecucion en GPU, aunque no hay datos publicados de rendimiento.
- Encaje en GPU de consumo: si, en cualquier GPU consumer o incluso sin GPU, al ser un modelo de 15,3 millones de parametros en int8.
- Opciones de despliegue: ONNX Runtime (via heocr o directamente sobre el archivo `.onnx`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| heocr-lines-print (v1.1) | OCR de lineas, CTC en ONNX | 15,3 M | Linea de 48 px de alto, anchura variable | Apache 2.0 | Hugging Face, incluido en el paquete heocr |
| HeOCR lines modern | OCR de lineas de impresion hebrea moderna | No disponible | No disponible | No disponible | https://huggingface.co/HeOCR/heocr-lines-modern |
| Tesseract | OCR generalista | No disponible | Pagina o linea completa | Apache 2.0 (proyecto base) | Ampliamente disponible |
| No disponible | Otros OCR especializados en hebreo historico | No disponible | No disponible | No disponible | No disponible |

La model card indica explicitamente que este modelo no esta hecho para documentos de oficina modernos (para eso remite a HeOCR lines modern) ni para escritura manuscrita. Frente a Tesseract, del que el propio pipeline heocr depende para la deteccion de lineas, este modelo actua como lector especializado de linea en impresion antigua; no se publican cifras comparativas por archivo.

## Limitaciones y advertencias

- Puntos debiles conocidos segun el autor: impresion desvanecida; palabras vocalizadas junto a texto pequeno sin vocales en la misma linea, donde se pierden los puntos; confusion entre ג y נ, y entre ה y ח, en impresion desgastada.
- No es adecuado para documentos de oficina modernos ni para escritura manuscrita.
- Riesgo de alucinacion: como todo modelo CTC, puede emitir caracteres segun su distribucion de entrenamiento; el pipeline mitiga esto manteniendo el texto de Tesseract en lineas cuya confianza cae por debajo del umbral (0,927 por defecto; 0,80 para impresion vocalizada).
- El niqqud se transcribe cuando esta presente en la imagen, pero puede perderse en las condiciones de ruido mencionadas; para texto vocalizado conviene usar el umbral de confianza mas bajo.
- Limitacion idiomatica: solo hebreo (`he`), incluido niqqud.
- La salida no viene en orden de lectura hebreo, sino en orden visual de izquierda a derecha; el consumidor debe reordenar (heocr lo hace).
- Licencia Apache 2.0 para el modelo, pero los datasets de entrenamiento son CC BY-SA 4.0 (Rivok Labs, Wikisource, Sefaria) y parte del material procede de fuentes de dominio publico o excluidas de copyright en Israel; en usos derivados conviene revisar las atribuciones requeridas por las fuentes de datos.
- No hay resultados publicados de benchmark sobre conjunto retenido para este archivo concreto, por lo que las afirmaciones de calidad proceden de la comprobacion de desarrollo del autor y de las mediciones del sistema completo heocr.
- El zeitgeist de la cuantizacion int8: la equivalencia con v1.0 se verifico en lineas de desarrollo propias, no en un conjunto externo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HeOCR/heocr-lines-print
- Repositorio heocr: https://github.com/HeOCR/heocr
- Pagina de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Modelo hermano para impresion moderna: https://huggingface.co/HeOCR/heocr-lines-modern
- Dataset Rivok Labs: https://huggingface.co/datasets/Rivok/tesseract-heb-rivok-v2-lines
- Dataset HeOCR hebrew-print-line-pairs: https://huggingface.co/datasets/HeOCR/hebrew-print-line-pairs
- Wikisource hebreo: https://he.wikisource.org
- Project Ben-Yehuda: https://benyehuda.org
- Talmud Bavli en Wikisource: https://he.wikisource.org/wiki/תלמוד_בבלי
