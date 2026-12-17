# JonasWeinert/key-pp-doclayoutv3-onnx

## Resumen

`JonasWeinert/key-pp-doclayoutv3-onnx` es un repositorio de distribucion que contiene las exportaciones ONNX de PP-DocLayoutV3, un modelo de deteccion de layout documental desarrollado por el equipo PaddlePaddle de Baidu. Su funcion es localizar y clasificar los elementos estructurales de una pagina (titulos, parrafos, columnas, tablas, figuras) y reconstruir el orden de lectura cuando se analizan PDF en local.

El repositorio no introduce pesos nuevos: redistribuye sin modificar los ficheros ONNX publicados en el dataset `embedpdf/embed-pdf-viewer` (revision `0833193a430ce271aa434cf1eecfab19412ac6a0`), en dos variantes, fp32 (130.502.041 bytes) y fp16 (65.546.435 bytes), con sus hashes SHA-256 documentados. El modelo base es `PaddlePaddle/PP-DocLayoutV3`, bajo licencia Apache 2.0.

Es relevante porque ofrece un artefacto listo para ONNX Runtime, pensado para ejecucion en CPU dentro de la aplicacion Key, con descarga fijada a una revision concreta y verificacion de integridad. La model card indica que en CPU el fichero fp32 es aproximadamente un quinto mas rapido que el fp16 con los mismos resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos para layout documental (modelo base PP-DocLayoutV3 de PaddlePaddle); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (exportaciones ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_fp16.onnx`) |

## Arquitectura y entrenamiento

Se trata de un modelo de deteccion de objetos aplicado a layout de documentos, no de un modelo generativo. La model card de este repositorio no detalla la arquitectura interna (backbone, cabezas de deteccion, resolucion de entrada) ni el proceso de entrenamiento; esos datos corresponden al modelo original `PaddlePaddle/PP-DocLayoutV3`, cuya documentacion no se incluye en la informacion disponible.

La innovacion practica del repositorio es de empaquetado y despliegue: exportaciones ONNX sin modificar respecto al dataset de origen, con tamano y SHA-256 publicados, pensadas para cargarse con ONNX Runtime. La aplicacion Key descarga `model_fp32.onnx` una sola vez desde una revision fijada, verifica el hash y lo conserva en el dispositivo. El codigo que lo ejecuta en Key se encuentra en `plugins/org.key.pdf/crates/opendataloader-pdf-rs`.

## Capacidades

- Deteccion de layout documental en PDF: localizacion de titulos, parrafos, columnas, tablas y figuras.
- Reconstruccion del orden de lectura a partir de los elementos detectados.
- Inferencia local en CPU mediante ONNX Runtime, sin necesidad de GPU.
- Ejecucion en dos precisiones (fp32 y fp16), con rendimiento superior del fp32 en CPU segun la model card.
- Verificacion de integridad del fichero mediante SHA-256 antes del uso.
- No consta soporte de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales de otro tipo.

## Casos de uso

- Extraccion de estructura de PDF en aplicaciones de escritorio: el modelo identifica titulos, parrafos y tablas para segmentar el documento antes de extraer texto, con inferencia local en CPU y sin enviar el fichero a un servidor.
- Reconstruccion del orden de lectura en documentos multi-columna: los elementos detectados permiten ordenar el contenido de articulos, revistas o informes con columnas antes de serializarlo a texto.
- Deteccion de tablas y figuras para pipelines de conversion PDF a Markdown o HTML: el modelo marca las regiones que requieren tratamiento especifico (extraccion tabular, recorte de imagenes) frente al texto corrido.
- Indexacion y busqueda documental: la segmentacion por bloques y el orden de lectura mejoran la calidad de los fragmentos que se indexan en un sistema RAG o en un buscador interno.
- Procesamiento por lotes de archivadores PDF en servidores sin GPU: al ser un ONNX ejecutable en CPU, permite procesar volumenes de documentos con ONNX Runtime en infraestructura estandar.
- Integracion en visores de PDF (como el propio Key o EmbedPDF): el modelo alimenta funciones de navegacion por secciones, resaltado de bloques y extraccion selectiva de contenido dentro del visor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado por la model card es relativo: en CPU, `model_fp32.onnx` se ejecuta aproximadamente un quinto mas rapido que `model_fp16.onnx`, con los mismos resultados.

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; la model card describe explicitamente el uso en CPU dentro de la aplicacion Key.
- Tamano de los artefactos: 130.502.041 bytes (fp32) y 65.546.435 bytes (fp16); el repositorio completo ocupa 0,2 GB.
- VRAM estimada: no disponible; el caso de uso documentado es CPU.
- GPU recomendadas: no disponibles; no se documenta aceleracion por GPU.
- Opciones de despliegue: ONNX Runtime (unica libreria indicada en la model card).
- Latencia y throughput: no disponibles; solo la comparacion relativa fp32 frente a fp16 en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| JonasWeinert/key-pp-doclayoutv3-onnx | Deteccion de layout documental (ONNX) | no disponible | no aplica | Apache 2.0 | Hugging Face, repo de 0,2 GB |
| PaddlePaddle/PP-DocLayoutV3 | Deteccion de layout documental (modelo original) | no disponible | no aplica | Apache 2.0 | Hugging Face |
| embedpdf/embed-pdf-viewer (dataset, exportaciones ONNX) | Deteccion de layout documental (ONNX) | no disponible | no aplica | no disponible | Hugging Face (dataset) |

No se dispone de datos de benchmarks ni de especificaciones de parametros que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde preguntas; solo detecta y clasifica regiones de layout.
- La arquitectura interna, el tamano en parametros y los datos de entrenamiento no estan documentados en este repositorio.
- La model card no detalla sesgos, tasas de error ni comportamiento en idiomas o tipos de documento concretos.
- El rendimiento en CPU depende de la variante: la fp16 es mas pequena en disco pero aproximadamente un quinto mas lenta que la fp32 en CPU segun la model card.
- Los ficheros se redistribuyen sin modificar; cualquier correccion o actualizacion depende del modelo original y del dataset de origen.
- La licencia Apache 2.0 permite uso comercial, pero la titularidad del modelo corresponde a los autores originales (PaddlePaddle); debe conservarse el aviso de licencia y la atribucion.
- Para uso fuera de Key, la model card remite al codigo de la aplicacion (`plugins/org.key.pdf/crates/opendataloader-pdf-rs`), por lo que el preprocesado y postprocesado esperados no estan documentados de forma independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JonasWeinert/key-pp-doclayoutv3-onnx
- Modelo original: https://huggingface.co/PaddlePaddle/PP-DocLayoutV3
- Exportacion fp32 en el dataset de origen: https://huggingface.co/datasets/embedpdf/embed-pdf-viewer/blob/0833193a430ce271aa434cf1eecfab19412ac6a0/models/PP-DocLayoutV3-ONNX/model.onnx
- Exportacion fp16 en el dataset de origen: https://huggingface.co/datasets/embedpdf/embed-pdf-viewer/blob/0833193a430ce271aa434cf1eecfab19412ac6a0/models/PP-DocLayoutV3-ONNX/model_fp16.onnx
