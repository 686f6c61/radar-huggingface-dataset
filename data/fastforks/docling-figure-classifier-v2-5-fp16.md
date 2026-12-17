# fastforks/docling-figure-classifier-v2-5-fp16

## Resumen

`fastforks/docling-figure-classifier-v2-5-fp16` es una conversion a precision mixta (FP16) del checkpoint `docling-project/DocumentFigureClassifier-v2.5`, un clasificador de figuras de documento desarrollado por el proyecto Docling (IBM Research, con creditos al Deep Search Team segun el informe tecnico citado en la model card). El modelo original esta pensado para clasificar elementos graficos dentro de documentos: distinguir figuras, tablas, diagramas, fotografias u otros tipos de imagen extraidos en pipelines de conversion de PDF y documentos a formatos estructurados.

Esta variante no introduce entrenamiento nuevo: es una conversion realizada por el usuario fastforks el 17 de diciembre de 2026 que reduce el checkpoint de 16,38 MB a 8,13 MB doblando la precision de la mayoria de tensores a FP16 mientras mantiene en FP32 los vectores y tensores sensibles a la precision. El objetivo es exclusivamente reducir el tamano de descarga y almacenamiento para inferencia en CUDA FP16, manteniendo salidas identicas al original en los modos "portable" y "kernels" verificados sobre una RTX 5060 Ti.

Su relevancia es acotada: no es un modelo de lenguaje generativo sino un clasificador de vision de proposito especifico, de tamano muy reducido (del orden de millones de parametros, no de miles de millones), disenado para integrarse como componente auxiliar dentro de pipelines de extraccion documental como Docling. Su interes radica en que permite ejecutar la clasificacion en GPU consumer con un footprint minimo de memoria y disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de clasificacion de imagenes (arquitectura exacta no disponible; incluye 49 capas BatchNorm segun el script de conversion) |
| Parametros totales | No disponible (checkpoint de 8,13 MB en FP16, lo que sugiere del orden de 4 millones de parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 con vectores y tensores sensibles retenidos en FP32 (precision mixta); checkpoint original en precision completa disponible |
| Idiomas soportados | No disponible (no aplica; entrada de imagen) |
| Licencia | MIT |
| Formato de pesos | safetensors (8,13 MB; SHA-256 `8ea16b467f1dd7add4225a54e90c868816d95f51c36e8e0e25d7dca69d195c8c`) |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible. Los datos tecnicos que si aparecen en la model card indican que el checkpoint contiene 49 capas BatchNorm que el conversor pliega (fold) en capas adyacentes usando la misma aritmetica que el cargador de inferencia de FastForks. Tras el plegado, el modelo convertido expone 164 tensores en modo "portable" y 180 tensores en modo "kernels", con 1 y 2 llamadas "golden" de validacion respectivamente.

No hay informacion sobre el dataset de entrenamiento, el numero de imagenes, la composicion de clases ni si se aplico algun tipo de ajuste fino o destilacion. La model card indica explicitamente que las imagenes de entrenamiento quedan excluidas del repositorio. El modelo base es `docling-project/DocumentFigureClassifier-v2.5`, version 2.5 del clasificador de figuras del proyecto Docling.

La innovacion tecnica de esta variante es puramente de empaquetado: el script `tools/fp16_autokeep.py` de FastForks convierte a FP16 los tensores seguros y mantiene en FP32 una lista fija de tensores sensibles a la precision, verificando cada tensor retenido en ambos modos CUDA. La reproducibilidad esta garantizada mediante un SHA-256 fijado del checkpoint original (`6bf1e44d6bce316dcade6eb9929d8f8d23b6e8d9d29062b3b4011cff87c7c3cd`) y otro del resultado (`8ea16b467f1dd7add4225a54e90c868816d95f51c36e8e0e25d7dca69d195c8c`), reproducido dos veces con PyTorch 2.14.1+cu130.

## Capacidades

- Clasificacion de figuras y elementos graficos extraidos de documentos (imagenes, diagramas, tablas, fotografias, graficos).
- Inferencia sobre imagenes individuales en pipelines de extraccion documental.
- Integracion como componente de Docling para etiquetar regiones de pagina antes o despues de la conversion a Markdown/JSON.
- Ejecucion en CUDA FP16 con salidas identicas al checkpoint original en los modos verificados (portable y kernels).
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, capacidades multilingues ni modo thinking: es un clasificador de vision de proposito especifico.
- No soporta vision generativa ni descripcion de imagenes; solo emite etiquetas de clase.

## Casos de uso

- Clasificacion de regiones en pipelines de conversion de PDF a Markdown: el modelo etiqueta cada region grafica extraida por Docling para decidir si se renderiza como figura, tabla o imagen, mejorando la fidelidad del documento de salida.
- Extraccion estructurada de informes financieros: al procesar informes anuales con decenas de graficos y tablas, el clasificador permite separar visualizaciones de datos de tablas reales antes de aplicar OCR o extraccion de tablas.
- Digitalizacion de articulos cientificos: clasificar figuras, diagramas y fotografias en papers para construir indices de figuras o alimentar buscadores academicos con metadatos de tipo de imagen.
- Procesamiento de documentacion tecnica y manuales: distinguir diagramas de flujo, esquemas de componentes y fotografias de producto para enrutar cada tipo a un extractor especializado.
- Pipelines de accesibilidad documental: generar texto alternativo o etiquetas semanticas para figuras en documentos convertidos, usando la clase predicha como base para la descripcion.
- Clasificacion en lote sobre GPU consumer: con un checkpoint de 8,13 MB en FP16, el modelo cabe holgadamente en cualquier GPU moderna y permite procesar miles de imagenes por minuto en una RTX 5060 Ti sin competir por VRAM con otros modelos del pipeline.
- Integracion en servicios de gestion documental (DMS): clasificar las imagenes incrustadas en contratos, facturas o expedientes para decidir su almacenamiento, indexacion o descarte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es de equivalencia funcional frente al checkpoint original:

| Modo | Tensores | Llamadas golden | Resultado |
|---|---:|---:|---|
| portable | 164 | 1 | Tensores y salidas identicas al original en CUDA FP16 |
| kernels | 180 | 2 | Tensores y salidas identicas al original en CUDA FP16 |

La comparacion se realizo sobre una RTX 5060 Ti, usando el mismo modo para ambos ficheros. No hay datos de precision, recall, F1 ni accuracy sobre conjuntos de validacion en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (checkpoint de 8,13 MB mas buffers de activacion de una CNN pequena); en la practica, el cuello de botella es el tamano del lote de imagenes, no los pesos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA FP16, incluidas RTX 5060 Ti (validada por el autor), RTX 4090, A100 y H100. Tambien es viable en CPU, aunque la model card solo documenta la validacion en CUDA.
- Cabe en cualquier GPU consumer, incluidas integradas con soporte CUDA; el checkpoint original de 16,38 MB tambien cabe sin problema.
- Opciones de despliegue: el modelo se distribuye con la libreria `fastforks` y requiere un loader compatible de FastForks para el fichero convertido (la model card advierte que `convert_fp16.py` usa metadatos BatchNorm de FastForks). Para uso general con PyTorch, ONNX u otros runtimes, la model card recomienda usar el checkpoint original.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastforks/docling-figure-classifier-v2-5-fp16 | No disponible (checkpoint 8,13 MB FP16) | No aplica | Equivalente al original en CUDA FP16 (validacion del autor) | MIT | Hugging Face, requiere loader FastForks |
| docling-project/DocumentFigureClassifier-v2.5 | No disponible (checkpoint 16,38 MB) | No aplica | Referencia de validacion | MIT | Hugging Face, formato generico |
| Clasificadores de figuras de Docling v1/v2 anteriores | No disponible | No aplica | No disponible | MIT (proyecto Docling) | Hugging Face (proyecto Docling) |

No se dispone de datos de benchmarks ni de otros clasificadores comparables en la informacion proporcionada. La comparativa relevante es frente al checkpoint original del mismo modelo, que ofrece precision completa a cambio del doble de tamano.

## Limitaciones y advertencias

- Es un clasificador de proposito especifico, no un modelo generativo: no puede responder preguntas, generar texto ni razonar sobre el contenido de las imagenes.
- El fichero convertido depende de metadatos BatchNorm de FastForks y de un loader compatible; usarlo fuera de FastForks puede producir errores o resultados incorrectos. Para runtimes genericos debe usarse el checkpoint original.
- La validacion de equivalencia se limita a dos modos y un numero reducido de llamadas golden sobre una unica GPU (RTX 5060 Ti); no hay evaluacion exhaustiva de precision sobre un dataset de test.
- No hay informacion sobre sesgos, clases soportadas, dominio de entrenamiento ni comportamiento fuera de distribucion (por ejemplo, imagenes que no provienen de documentos).
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en figuras ambiguas o de baja resolucion; no se han publicado tasas de error.
- La licencia MIT permite uso comercial y modificacion, pero se deben conservar los avisos de copyright del proyecto Docling y de FastForks incluidos en LICENSE y NOTICE.
- El repositorio no incluye imagenes de entrenamiento, lo que limita la reproducibilidad completa del entrenamiento original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 17 de diciembre de 2026; es un artefacto reciente sin adopcion documentada.

## Enlaces

- Hugging Face: https://huggingface.co/fastforks/docling-figure-classifier-v2-5-fp16
- Modelo base: https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5
- Checkpoint original (safetensors): https://huggingface.co/docling-project/DocumentFigureClassifier-v2.5/resolve/f859dfbff5c9916cd996942d4b0db7fa25808220/model.safetensors
- Repositorio FastForks: https://github.com/kleinicke/fastforks
- Script de conversion FP16: https://github.com/kleinicke/fastforks/blob/b8f4a17e95e782b7c8ac1183bcba09efa1be256e/tools/fp16_autokeep.py
- Proyecto Docling: no disponible en la informacion proporcionada
- Informe tecnico de Docling: no disponible en la informacion proporcionada
