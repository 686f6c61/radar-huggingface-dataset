# 42ailab/PaddleOCR-ONNX

## Resumen

PaddleOCR-ONNX es un paquete de modelos ONNX para reconocimiento optico de caracteres (OCR) y deteccion de maquetacion de documentos, publicado por 42ailab como espejo reproducible de los pesos convertidos por GreatV (proyecto oar-ocr) a partir de los modelos oficiales de PaddleOCR del equipo PaddlePaddle de Baidu. Incluye dos familias: PP-OCRv6, en variantes small y medium, que combina un modelo de deteccion de texto y otro de reconocimiento, y PP-DocLayoutV3, un modelo de segmentacion de paginas en regiones estructurales (titulos, cuerpo de texto, tablas, figuras y formulas).

El interes practico del repositorio reside en que empaqueta los pesos en formato ONNX con digests sha256 fijados, lo que permite ejecutar OCR completo en CPU convencional sin depender de la cadena de herramientas PaddlePaddle. Los tamanos son reducidos: desde 9,4 MiB del detector small hasta 123,9 MiB del modelo de maquetacion, con un total de repositorio de 0,3 GB. La licencia Apache-2.0 y la ausencia de dependencias de GPU lo hacen adecuado para procesamiento documental en produccion y en entornos con recursos limitados.

No se trata de un modelo generativo ni de un LLM: no hay parametros de lenguaje, contexto de tokens ni razonamiento. Es una cadena de vision por computador especializada en extraer texto e informacion estructural de imagenes de documentos. Los idiomas declarados en la model card son chino (zh) e ingles (en).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales de deteccion y reconocimiento de texto (PP-OCRv6, variantes small y medium) y modelo de deteccion de maquetacion documental (PP-DocLayoutV3); exportadas a ONNX |
| Parametros totales | No disponible (no se publican recuentos de parametros; los tamanos de fichero van de 9,4 MiB a 123,9 MiB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje); no disponible |
| Tipos de cuantizacion | No disponible (se distribuyen pesos ONNX sin cuantizar; no se documentan variantes INT8/FP16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (.onnx) mas diccionario de reconocimiento de texto (`ppocrv6_dict.txt`) |

## Arquitectura y entrenamiento

El paquete contiene cinco ficheros de pesos ONNX. PP-OCRv6 se organiza en dos etapas: un modelo de deteccion de texto (`pp-ocrv6_small_det.onnx`, 9,4 MiB; `pp-ocrv6_medium_det.onnx`, 59,2 MiB) que localiza las regiones con texto, y un modelo de reconocimiento (`pp-ocrv6_small_rec.onnx`, 20,2 MiB; `pp-ocrv6_medium_rec.onnx`, 73,0 MiB) que transcribe el contenido de cada region. Ambos comparten el diccionario `ppocrv6_dict.txt` (73 KiB). PP-DocLayoutV3 (`pp-doclayoutv3.onnx`, 123,9 MiB) segmenta la pagina en regiones semanticas para determinar que leer y en que orden.

Los pesos originales fueron entrenados por el equipo de PaddleOCR de Baidu y liberados bajo Apache-2.0. La conversion a ONNX la realizo GreatV, autor de oar-ocr, y se publico en su repositorio personal de ModelScope (`greatv/oar-ocr`); los ficheros de este repositorio son identicos byte a byte a los de aquel, con digests sha256 fijados para garantizar reproducibilidad. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino como RLHF o DPO (no procede en un modelo de OCR). Tampoco se detallan innovaciones arquitectonicas especificas de PP-OCRv6 ni de PP-DocLayoutV3 mas alla de su funcion de deteccion, reconocimiento y maquetacion.

## Capacidades

- Deteccion de texto en imagenes de documentos, con variantes small y medium segun el equilibrio entre precision y coste computacional.
- Reconocimiento de texto (transcripcion) en chino e ingles a partir de las regiones detectadas.
- Deteccion de maquetacion documental: clasificacion de regiones como titulos, cuerpo de texto, tablas, figuras y formulas, y determinacion del orden de lectura.
- Ejecucion en CPU convencional, sin requerir GPU, gracias al formato ONNX y al reducido tamano de los modelos.
- Integracion en pipelines de procesamiento documental mediante inferencia ONNX (por ejemplo, con ONNX Runtime).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, capacidades de agente, modo de razonamiento ni procesamiento de audio o video.

## Casos de uso

- Digitalizacion masiva de archivos escaneados: la cadena deteccion + reconocimiento permite extraer el texto de lotes de imagenes en CPU, sin infraestructura GPU, lo que abarata el proceso en volumen.
- Procesamiento de facturas y documentos administrativos: PP-DocLayoutV3 identifica tablas y campos, y el reconocedor transcribe su contenido, lo que facilita la extraccion estructurada de datos.
- Indexacion y busqueda de documentos: el texto extraido de PDFs e imagenes puede alimentar un motor de busqueda o un sistema RAG, usando el modelo como etapa de OCR previa.
- Extraccion de contenido de articulos academicos: la deteccion de formulas, figuras y secciones permite separar el cuerpo de texto de los elementos no textuales antes de su analisis.
- Automatizacion de entrada de datos en aplicaciones empresariales: captura de formularios y comprobantes en chino e ingles para volcar la informacion a bases de datos, con despliegue en servidores sin GPU.
- Preprocesado en pipelines de vision documental: el modelo de maquetacion puede actuar como etapa previa que recorta y ordena regiones antes de pasarlas a otros modelos especializados (por ejemplo, un reconocedor de tablas o un clasificador).
- Digitalizacion de documentacion bilingue chino-ingles: catalogos, manuales o contratos con contenido en ambos idiomas, aprovechando el diccionario compartido de reconocimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; los modelos estan pensados para ejecucion en CPU. En caso de usar GPU con ONNX Runtime, el consumo seria minimo (los pesos van de 9,4 MiB a 123,9 MiB), aunque no se documentan requisitos oficiales.
- GPU recomendadas: no disponibles; cualquier GPU compatible con ONNX Runtime serviria, pero el diseno apunta a CPU.
- Cabe en GPU de consumo: si, en cualquier GPU moderna, dado el reducido tamano de los pesos; no obstante, el caso de uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), y cualquier runtime compatible con ONNX. La aplicacion 42model descarga el paquete PP-OCRv6 directamente (`42model download pp-ocrv6:small`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PaddleOCR-ONNX (este) | OCR + maquetacion | zh, en | Apache-2.0 | ONNX | Pesos identicos a oar-ocr, digests fijados, ejecucion en CPU |
| PaddleOCR oficial (PaddlePaddle) | OCR + maquetacion | Multiples | Apache-2.0 | PaddlePaddle | Pesos originales; requiere la cadena PaddlePaddle |
| oar-ocr (GreatV) | OCR + maquetacion | zh, en | Apache-2.0 | ONNX | Origen de la conversion ONNX de este repositorio |
| Tesseract OCR | OCR | Multiples | Apache-2.0 | Propio | Motor clasico de OCR; sin deteccion de maquetacion documental equivalente documentada |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Cobertura linguistica limitada a chino e ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- No es un modelo generativo: no realiza razonamiento, resumen ni comprension semantica del texto; solo lo localiza y transcribe.
- Riesgo de errores de reconocimiento en imagenes de baja calidad, rotadas, con ruido o con tipografias no habituales; no se documentan tasas de error.
- La deteccion de maquetacion puede fallar en disenos de pagina atipicos o documentos muy degradados.
- Este repositorio es un espejo mantenido por 42ailab; la responsabilidad sobre las capacidades del modelo recae en los autores originales (PaddleOCR, Baidu) y en el conversor (GreatV).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar el fichero `LICENSE` incluido, tomado del repositorio de PaddleOCR.
- No se documentan sesgos especificos, pero al ser un modelo entrenado por terceros, pueden existir sesgos derivados de los datos de entrenamiento originales, no detallados.
- No se publican garantias de soporte ni actualizaciones por parte de 42ailab mas alla de la inmutabilidad de los digests.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/42ailab/PaddleOCR-ONNX
- Repositorio en ModelScope: https://modelscope.cn/models/42ailab/PaddleOCR-ONNX
- Sitio de 42ailab: https://42ailab.com
- Sitio de 42model: https://42model.com
- PaddleOCR (repositorio oficial): https://github.com/PaddlePaddle/PaddleOCR
- oar-ocr (autor de la conversion ONNX): https://github.com/greatv/oar-ocr
- Repositorio ModelScope de oar-ocr: https://www.modelscope.cn/models/greatv/oar-ocr
