# BUT-FIT/metakat-page-number-yolo

## Resumen

MetaKat Page Number YOLO es un detector de objetos basado en YOLO26m, desarrollado por el grupo BUT-FIT, especializado en localizar números de página en documentos escaneados. El modelo no transcribe los numerales: devuelve cajas delimitadoras (bounding boxes) alrededor de cada número de página detectado, de modo que un paso posterior de OCR se encarga de leer el contenido. Resuelve un problema concreto de los pipelines de digitalización masiva: separar la paginación impresa del resto del contenido de la página para poder indexar, citar o validar la estructura del documento.

El entrenamiento se centró en documentos checos, tanto impresos modernos como material histórico, e incluye la detección de números de página manuscritos en manuscritos antiguos. En documentos impresos modernos, en cambio, el modelo fue entrenado para suprimir los números manuscritos. Se trata de un checkpoint de un proyecto mayor (MetaKat) orientado al procesamiento de documentos históricos, y su relevancia actual reside en que aborda una tarea de nicho mal cubierta por los detectores genéricos.

La información publicada es muy escasa: el repositorio de Hugging Face tiene 0 descargas y 0 likes, un tamaño de 0.0 GB (lo que sugiere que los pesos no están subidos o que el repositorio solo contiene metadatos) y no se han publicado benchmarks ni especificaciones detalladas de entrenamiento en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics), detector de objetos de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado principalmente con documentos checos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible (repo de 0.0 GB) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26m (versión de referencia v8.4.210 del repositorio de Ultralytics) y se afina para una única clase de objeto: el número de página. YOLO26m es un detector de una etapa con backbone convolucional y cabecera de predicción densa, que devuelve cajas delimitadoras con puntuaciones de confianza. No hay información publicada sobre el número de imágenes de entrenamiento, la composición exacta del dataset ni la configuración de aumentos de datos.

La model card indica que el entrenamiento se centró en documentos checos e incluye libros, revistas y periódicos, con material histórico impreso. Un detalle técnico destacable es el tratamiento diferencial del manuscrito: en manuscritos históricos el modelo aprende a detectar números de página escritos a mano (incluida numeración añadida posteriormente), mientras que en documentos impresos modernos aprende a ignorarlos. El código y la receta de entrenamiento están publicados en el repositorio de GitHub del proyecto MetaKat, en la ruta `metakat/page_number/training`.

## Capacidades

- Detección de números de página en numerales arábigos y romanos en libros, revistas y periódicos, incluido material impreso histórico.
- Manejo de páginas con alta densidad de números, como índices y tablas de contenido, donde el número de página impreso convive con muchas referencias.
- Detección de numeración manuscrita en manuscritos históricos, incluida la añadida con posterioridad.
- Supresión de numeración manuscrita en documentos impresos modernos.
- Salida en forma de cajas delimitadoras con confianza; la lectura de los numerales requiere un OCR externo.
- Intento de ignorar las marcas de signatura (signature marks) usadas en la encuadernación.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un detector visual.

## Casos de uso

- Digitalización masiva de fondos bibliográficos: el detector localiza la paginación impresa en cada imagen escaneada y permite recortar esa región antes de pasarla a OCR, reduciendo falsos positivos del OCR que confundiría números de página con texto del cuerpo.
- Indexación y citación académica: al conocer la posición del número de página, un pipeline puede asociar cada imagen con su folio real y generar referencias correctas en repositorios digitales.
- Procesamiento de manuscritos históricos: en fondos de archivo con numeración manuscrita, el modelo detecta los folios añadidos a mano, lo que facilita la ordenación y el inventariado de legajos.
- Validación de integridad de escaneos: comparar la secuencia de números de página detectados con el orden de los ficheros permite detectar páginas faltantes, duplicadas o desordenadas en un lote de digitalización.
- Preprocesado para OCR de índices y tablas de contenido: en páginas con muchas referencias numéricas, el detector aísla el número de página propio de la página frente a las referencias del índice, mejorando la extracción estructurada.
- Segmentación de layout en pipelines de documentos históricos dentro del proyecto MetaKat: el checkpoint se integra como un componente más del procesamiento de libros y prensa antigua, junto con otros detectores y etapas de OCR.
- Análisis de prensa histórica: en periódicos digitalizados, la detección del número de página permite reconstruir la paginación original y enlazar noticias con su ubicación física en el ejemplar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información publicada. Al tratarse de un YOLO26m, es previsible que quepa en GPUs de consumo, pero no hay cifras confirmadas.
- GPU recomendadas: no disponible. Por la familia del modelo, una GPU de consumo tipo RTX 3060 o superior sería suficiente en principio, pero es una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, sin datos confirmados.
- Opciones de despliegue: el ecosistema Ultralytics permite exportar a ONNX, TensorRT y otros formatos, y ejecutar con la librería `ultralytics`; no se detallan en la model card.
- Latencia y throughput: no disponibles.
- Nota importante: el repositorio de Hugging Face reporta un tamaño de 0.0 GB, por lo que los pesos pueden no estar disponibles para descarga directa; conviene verificar el repositorio de GitHub del proyecto.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MetaKat Page Number YOLO | Detección de números de página | no disponible | no aplica | AGPL-3.0 | Hugging Face (repo de 0.0 GB) |
| YOLO26m (Ultralytics, base) | Detección de objetos genérica | no disponible | no aplica | AGPL-3.0 | Repositorio Ultralytics |
| Detectores de layout documental genéricos (p. ej. familias tipo LayoutLM/DiT) | Segmentación de layout | no disponible | no aplica | variable | variable |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación relevante es cualitativa: frente a un YOLO genérico, este checkpoint está especializado en una clase única (número de página) y en dominios concretos (documentos checos, impresos históricos y manuscritos), lo que reduce la necesidad de postprocesado específico.

## Limitaciones y advertencias

- El modelo confunde marcas de signatura (signature marks) de encuadernación con números de página cuando su apariencia es similar.
- En material impreso histórico, los numerales romanos de los encabezados de capítulo pueden confundirse con números de página romanos, especialmente al evaluar una página aislada sin contexto del documento.
- El entrenamiento se centró en documentos checos; el rendimiento en otros idiomas y tradiciones tipográficas no está documentado.
- No transcribe los numerales: requiere un OCR posterior para obtener el valor del número de página.
- Licencia AGPL-3.0: el uso en servicios en red puede obligar a liberar el código fuente derivado; es una restricción relevante para uso comercial propietario.
- No hay benchmarks publicados ni métricas de precisión/recall, por lo que no es posible estimar su calidad objetiva antes de probarlo.
- El repositorio de Hugging Face muestra 0.0 GB y 0 descargas; la disponibilidad real de los pesos debe verificarse en el repositorio de GitHub.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos y falsos negativos en la detección.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/metakat-page-number-yolo
- Código y receta de entrenamiento: https://github.com/DCGM/MetaKat/tree/31b360707b556e680c1d2c183b7895d4858feee9/metakat/page_number/training
- Repositorio Ultralytics (implementación base): https://github.com/ultralytics/ultralytics/tree/v8.4.210
