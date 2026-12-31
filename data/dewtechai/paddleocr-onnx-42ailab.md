# DewTechAI/PaddleOCR-ONNX-42ailab

## Resumen

PaddleOCR-ONNX-42ailab es un repositorio de modelos ONNX para OCR y deteccion de layout de documentos, preparado por 42ailab a partir de los pesos oficiales de PP-OCRv6 y PP-DocLayoutV3 del equipo PaddleOCR de Baidu. No es un modelo de lenguaje, sino un conjunto de seis ficheros ONNX que cubren deteccion de texto, reconocimiento de texto y analisis de layout, con variantes small y medium para el pipeline OCR. El objetivo es ejecutar OCR sobre CPU ordinaria y distribuir los ficheros de forma reproducible mediante el cliente 42model, con hashes sha256 fijados.

El repositorio ocupa 0,3 GB y contiene 0 descargas y 0 likes en el momento de la consulta. Los ficheros son copias byte a byte de la conversion ONNX publicada por GreatV en su repositorio `greatv/oar-ocr` de ModelScope, realizada desde los pesos oficiales de PaddlePaddle. Su relevancia actual es operativa: permite desplegar OCR y segmentacion de layout en entornos sin GPU y con dependencia minima de ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PP-OCRv6 (deteccion y reconocimiento) y PP-DocLayoutV3 (deteccion de layout), exportados a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision, no de texto autoregresivo) |
| Tipos de cuantizacion | no disponible; solo pesos ONNX sin cuantizar |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

Desglose de ficheros incluidos:

| Fichero | Funcion | Tamano |
|---|---|---:|
| `pp-ocrv6_small_det.onnx` | deteccion de texto (small) | 9,4 MiB |
| `pp-ocrv6_small_rec.onnx` | reconocimiento de texto (small) | 20,2 MiB |
| `pp-ocrv6_medium_det.onnx` | deteccion de texto (medium) | 59,2 MiB |
| `pp-ocrv6_medium_rec.onnx` | reconocimiento de texto (medium) | 73,0 MiB |
| `ppocrv6_dict.txt` | diccionario de reconocimiento compartido | 73 KiB |
| `pp-doclayoutv3.onnx` | deteccion de layout de documento | 123,9 MiB |

## Arquitectura y entrenamiento

El pipeline PP-OCRv6 es un sistema en dos etapas: un detector que localiza cajas de texto en la imagen y un reconocedor que transcribe cada recorte. Se ofrecen dos configuraciones de tamano, small y medium, que comparten el diccionario `ppocrv6_dict.txt`. PP-DocLayoutV3 es un modelo independiente que segmenta una pagina en regiones estructurales (titulos, cuerpo de texto, tablas, figuras y formulas) para ordenar y filtrar el contenido antes del reconocimiento.

La informacion disponible no detalla la arquitectura interna de las redes, el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si hubo etapas de ajuste como RLHF o DPO. Los modelos proceden de los pesos oficiales publicados por el equipo PaddleOCR de Baidu y la conversion a ONNX fue realizada por GreatV (oar-ocr) sin modificaciones posteriores por parte de 42ailab.

## Capacidades

- Deteccion de regiones de texto en imagenes (PP-OCRv6 det):
- Reconocimiento y transcripcion de texto en chino e ingles.
- Deteccion de layout documental con regiones como titulos, cuerpo, tablas, figuras y formulas (PP-DocLayoutV3).
- Ejecucion sobre CPU mediante ONNX Runtime.
- No soporta tool calling, function calling ni modo agente.
- No dispone de capacidades de razonamiento, matematicas, vision general ni audio fuera del ambito OCR.
- No dispone de ventana de contexto textual al no ser un modelo generativo.

## Casos de uso

- Digitalizacion masiva de documentos: ejecutar PP-DocLayoutV3 para segmentar pagina y luego PP-OCRv6 (small o medium) para transcribir cada region en un pipeline por lotes sobre CPU.
- Extraccion de texto de facturas y formularios: combinar layout detection para localizar tablas y campos con reconocimiento para obtener el texto estructurado, sin requerir GPU.
- Indexado de PDFs escaneados para busqueda: procesar paginas escaneadas con la variante small para minimizar latencia y almacenar las transcripciones en un indice textual.
- Procesamiento embebido o de escritorio: con modelos de 9,4 a 124 MiB, el pipeline cabe en equipos sin GPU y puede distribuirse en aplicaciones cliente mediante ONNX Runtime.
- Extraccion de contenido de articulos y publicaciones en chino e ingles: usar layout detection para separar titulos, cuerpo y figuras y aplicar OCR solo a las regiones textuales.
- Normalizacion de archivos historicos: procesar documentos con orden de lectura no trivial usando el analisis de regiones de PP-DocLayoutV3 antes de la transcripcion.
- Reproducibilidad en pipelines de datos: verificar los sha256 fijados en el repositorio antes de la ejecucion para garantizar que los pesos no han cambiado en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Ejecucion prevista sobre CPU ordinaria, segun la propia model card.
- VRAM estimada para inferencia en GPU: no disponible.
- GPU recomendadas: no disponibles.
- El modelo puede ejecutarse sin GPU, por lo que es apto para entornos consumer y servidores sin aceleracion.
- Opciones de despliegue: ONNX Runtime y el cliente 42model (`42model download pp-ocrv6:small`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de rendimiento ni especificaciones de modelos comparables en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; otros idiomas no estan soportados segun la model card.
- Al ser un sistema OCR, no realiza razonamiento ni generacion de texto libre.
- Riesgo de errores de reconocimiento en imagenes de baja calidad, rotaciones severas o tipografias no cubiertas; no se aportan metricas de error.
- Diagonal de sesgos: no se documentan sesgos conocidos, pero la precision dependera de la distribucion de los datos de entrenamiento oficiales no detallados.
- La licencia Apache-2.0 permite uso comercial con atribucion; el texto completo se encuentra en el fichero `LICENSE` del repositorio, con copyright de PaddlePaddle Authors.
- El repositorio es un envoltorio de distribucion de terceros: la responsabilidad sobre las capacidades del modelo recae en los autores upstream (PaddleOCR), y la conversion ONNX en GreatV (oar-ocr).
- El repositorio tiene 0 descargas y 0 likes, sin evidencia publica de adopcion en el momento de la consulta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DewTechAI/PaddleOCR-ONNX-42ailab
- Repositorio upstream de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Proyecto oar-ocr (conversion ONNX): https://github.com/greatv/oar-ocr
- Repositorio ModelScope de referencia: https://www.modelscope.cn/models/greatv/oar-ocr
- Repositorio ModelScope de 42ailab: https://modelscope.cn/models/42ailab/PaddleOCR-ONNX
- Sitio del mantenedor: https://42ailab.com
- Cliente 42model: https://42model.com
