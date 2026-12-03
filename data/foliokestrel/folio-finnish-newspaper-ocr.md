# foliokestrel/folio-finnish-newspaper-ocr

## Resumen

Folio Finnish Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto de periódicos históricos finlandeses, desarrollado por el usuario foliokestrel. Se trata de un modelo convolucional/recurrente con decodificación CTC de tan solo 1,31 millones de parámetros, diseñado para transcribir texto impreso histórico en finlandés sobre CPU, sin necesidad de GPU. Su relevancia radica en la dificultad del dominio: la tipografía fraktur y los escaneos de prensa histórica degradados suponen un reto para los OCR convencionales, y este modelo reduce el error de carácter (CER) a un 0,65% en líneas recortadas frente al 2,68% de su modelo padre.

El modelo se distribuye junto con un detector de líneas opcional que permite procesar escaneos completos sin coordenadas de maquetación previas. Incluye artefactos en formato ONNX y safetensors, así como herramientas para generar PDFs con texto buscable, revisar transcripciones ALTO y validar maquetaciones PAGE XML. El repositorio ocupa 0,1 GB y está orientado a archivos, bibliotecas y proyectos de humanidades digitales que necesitan digitalizar prensa finlandesa histórica con recursos limitados.

Su licencia CC BY-SA 4.0 permite uso comercial con atribución y obligación de compartir bajo la misma licencia, lo que lo hace útil para instituciones culturales y proyectos de preservación documental que operan con presupuestos de hardware reducidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional/recurrente con decodificacion CTC (lector de lineas) |
| Parametros totales | 1.309.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por linea, no de texto secuencial) |
| Tipos de cuantizacion | float16 (artefacto compacto); ONNX; safetensors |
| Idiomas soportados | finlandes (fi) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un lector OCR de lineas basado en una arquitectura convolucional seguida de capas recurrentes y decodificacion CTC (Connectionist Temporal Classification). Con 1,31 millones de parametros, es un modelo extremadamente compacto disenado para inferencia en CPU. El modelo base es foliokestrel/folio-newspaper-fraktur, un lector mixto austriaco/luxemburgues entrenado sobre tipografia fraktur, que fue adaptado al finlandes mediante un proceso de ajuste fino cuyos detalles completos de composicion del dataset no se especifican en la informacion disponible.

La evaluacion se realizo sobre 1.639 lineas procedentes de 18 publicaciones reservadas antes del entrenamiento, con 26 paginas de prueba. El modelo padre cometio 1.666 ediciones frente a las 402 del modelo finlandes sobre las mismas lineas recortadas, lo que evidencia una mejora sustancial por la especializacion linguistica y tipografica. El repositorio incluye un detector de lineas opcional de 2,63 MB que permite localizar lineas en escaneos sin maquetacion previa. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en un modelo OCR de este tamano).

## Capacidades

- Transcripcion de lineas de texto impreso historico en finlandes, incluyendo tipografia fraktur.
- Procesamiento de lineas recortadas directamente (imagen a texto).
- Lectura de escaneos con poligonos de linea en formato PAGE XML, enmascarando texto adyacente.
- Deteccion automatica de lineas en escaneos completos sin coordenadas de maquetacion (detector opcional incluido).
- Salida en JSON con cadena de texto y rectangulo de pixeles `[left, top, right, bottom]` por cada linea detectada.
- Salida en formato PAGE XML con las mismas lineas detectadas.
- Generacion de PDFs con texto buscable a partir de un escaneo y su transcripcion ALTO.
- Revision de transcripciones ALTO de archivo y guardado de lecturas verificadas sobre la caja de palabra original.
- Inferencia local en CPU, sin dependencia de GPU ni de servicios en la nube.
- Ejecucion en navegador mediante el artefacto compacto incluido.

## Casos de uso

- Digitalizacion de hemerotecas historicas finlandesas: el modelo transcribe lineas de periodicos de principios del siglo XX con un CER del 0,65% en lineas recortadas, lo que permite convertir colecciones escaneadas en texto indexable para buscadores de archivo.
- Generacion de PDFs con texto buscable: a partir de un escaneo y su transcripcion ALTO, el modelo permite crear documentos donde la busqueda de una palabra sigue la posicion impresa en la imagen, util para bibliotecas digitales.
- Revision de transcripciones ALTO existentes: el flujo de proofreading permite comparar una maquetacion OCR completa contra el escaneo y detectar errores de transcripcion en archivos ya procesados.
- Procesamiento de escaneos sin maquetacion: con el detector de lineas incluido, el modelo puede procesar un TIFF de pagina completa y devolver texto y coordenadas por linea, adecuado para archivos que no disponen de PAGE XML.
- Investigacion en humanidades digitales: investigadores que analizan discurso publico historico finlandes pueden extraer texto de corpus de prensa con recursos de hardware minimos (CPU), sin depender de infraestructura GPU.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1,31M de parametros y 0,1 GB de repositorio, puede ejecutarse en portatiles, servidores modestos o incluso en el navegador, lo que facilita su integracion en herramientas de escritorio para archivistas.
- Preservacion digital en instituciones culturales: la licencia CC BY-SA 4.0 permite su uso en proyectos institucionales con obligacion de compartir mejoras, fomentando la reutilizacion por parte de otras bibliotecas nacionales o regionales.

## Benchmarks y rendimiento

Los resultados publicados comparan el modelo con su padre y con lectores externos sobre lineas recortadas a resolucion original. La metrica es CER (tasa de error de caracter) tras normalizacion NFC y colapso de espacios.

| Lector | CER held-out | CER panel oficial |
|---|---:|---:|
| Folio Finnish Newspaper OCR | 0,65% | 2,02% |
| Folio Mixed (padre austriaco/luxemburgues) | 2,68% | 7,32% |
| Mannheim frak2021, single-line | 6,29% | 5,45% |
| Mannheim frak2021, raw-line | 6,23% | 7,40% |
| Tesseract Finnish tessdata_best, single-line | 15,41% | 7,55% |
| Tesseract Finnish tessdata_best, raw-line | 16,35% | 8,18% |

En el conjunto held-out de 1.639 lineas, el modelo devolvio la referencia normalizada exacta en 1.453 lineas, con un CER medio de 0,81% entre las 18 publicaciones. En escaneos completos (8 raster oficiales sin tocar), el detector encontro 2.847 lineas candidatas, de las cuales 2.478 coincidieron con anotaciones a IoU >= 0,5; el CER en pares coincidentes fue de 2,56%, y contabilizando caracteres perdidos y detecciones extra el error ascendio a 11,29%. El padre obtuvo 13,17% en esa misma medida, Mannheim nativo 15,78% y Tesseract finlandes en modo pagina automatico 17,76%.

Excepciones documentadas: en la publicacion held-out `fk00636`, Tesseract finlandes single-line obtuvo menor CER (1,63% frente a 2,58%); en la pagina oficial marcada como Antiqua, la misma linea base logro 1,67% frente a 4,30%.

## Requisitos de hardware

- Inferencia en CPU: el modelo esta disenado explicitamente para ejecutarse en CPU, con 1,31M de parametros y un grafo ONNX de 2,63 MB en el artefacto compacto.
- VRAM estimada: no aplica en el caso de uso principal (CPU); en GPU el modelo cabria en cualquier tarjeta con unos pocos cientos de MB, aunque no se documentan requisitos de VRAM especificos.
- GPU recomendadas: no se especifican; el modelo no esta optimizado para GPU y su caso de uso declarado es CPU.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; el repositorio completo ocupa 0,1 GB.
- Opciones de despliegue: scripts Python incluidos (`folio_fraktur.py`, `read_page.py`, `read_scan.py`), artefacto ONNX, ejecucion en navegador mediante el paquete compacto. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo OCR de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | CER held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio Finnish Newspaper OCR | 1,31M | OCR lineas finlandes historico | 0,65% | CC BY-SA 4.0 | Hugging Face |
| Folio Mixed (padre) | no disponible | OCR fraktur mixto austriaco/luxemburgues | 2,68% | no disponible | Hugging Face |
| Mannheim frak2021 | no disponible | OCR fraktur single-line | 6,29% | no disponible | externo |
| Tesseract Finnish tessdata_best | no disponible | OCR finlandes generico | 15,41% | Apache 2.0 (Tesseract) | open source |

La comparativa se limita a los lectores usados como linea base en la model card. No se dispone de datos sobre otros modelos OCR historicos finlandeses especificos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta finlandes; no transcribe otros idiomas ni variantes no documentadas.
- El detector de lineas maneja unicamente impresion horizontal; la reconstruccion del orden de lectura en articulos multicolumna puede requerir trabajo adicional.
- En escaneos completos, el error asciende al 11,29% al contabilizar lineas perdidas y detecciones extra, muy por encima del 0,65% en lineas recortadas; la localizacion de lineas introduce errores adicionales.
- Existen casos documentados donde Tesseract supera al modelo (publicacion `fk00636` y pagina Antiqua), por lo que conviene validar por publicacion antes de confiar ciegamente en el.
- Riesgo de alucinacion: como todo modelo generativo CTC, puede producir caracteres plausibles pero incorrectos en lineas degradadas; se recomienda revision humana en materiales criticos.
- La licencia CC BY-SA 4.0 exige atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos propietarios.
- El solapamiento de entrenamiento de los lectores externos comparados es desconocido, lo que limita la comparabilidad estricta de los benchmarks.
- No se documentan sesgos especificos, numero de tokens de entrenamiento ni composicion del dataset; la evaluacion se limita a las publicaciones y lineas descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-finnish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Puntuaciones held-out por publicacion: evaluation/heldout-scores.json (en el repositorio)
- Mediciones en escaneo completo: evaluation/field/README.md (en el repositorio)
- Lector compacto con ejemplo de 1910: compact/float16/finnish-line-reader.zip (en el repositorio)
- Comparacion de transcripciones: compact/float16/README.md (en el repositorio)
- Lector en navegador: compact/browser/finnish-line-reader-browser.zip (en el repositorio)
- Revision de maquetacion OCR: evaluation/scan-quality/proofreading/README.md (en el repositorio)
- Revision de ALTO de archivo: alto/archive-review/README.md (en el repositorio)
- Alternativas de palabra sobre caja original: alto/word-alternatives/README.md (en el repositorio)
- PDF buscable: alto/searchable-pdf/README.md (en el repositorio)
- Ejemplo de PDF buscable de 1910: alto/searchable-pdf/finnish-1910.pdf (en el repositorio)
- Predicciones held-out: evaluation/heldout-predictions.jsonl.gz (en el repositorio)
- Predicciones panel oficial: evaluation/official-predictions.jsonl.gz (en el repositorio)
- Resultados por pagina: evaluation/official-scores.json (en el repositorio)
