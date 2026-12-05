# Medhansh123/docuparse-layoutlmv3-cord

## Resumen

El modelo `Medhansh123/docuparse-layoutlmv3-cord` es un checkpoint de tipo LayoutLMv3 afinado para token classification, orientado a la extraccion de informacion estructurada de documentos. Lo publica el usuario Medhansh123 en Hugging Face y, por el nombre del repositorio, parece derivado del trabajo de DocuParse sobre el dataset CORD (receipts de compras), aunque la model card no confirma ni el dataset ni el procedimiento de entrenamiento. Con 125.964.477 parametros y un peso de repositorio de 0,5 GB en safetensors, es un modelo de escala media pensado para inferencia sobre CPU o GPU de gama baja.

LayoutLMv3 combina texto e imagen en un unico transformer: cada token de texto incorpora embeddings de posicion 2D y de layout (bounding boxes) y se alinean con parches de la imagen del documento. Esta formulacion lo hace especialmente util para tareas de understanding de documentos donde la disposicion espacial importa, como la extraccion de campos en facturas, recibos o formularios. El modelo resuelve, por tanto, el problema de convertir documentos escaneados o en PDF en pares clave-valor explotables.

La relevancia de esta ficha es acotada: se trata de un checkpoint con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la existente es la plantilla autogenerada de transformers). Su interes es principalmente como ejemplo de fine-tuning de LayoutLMv3 sobre CORD y como punto de partida para quien necesite un extractor de recibos, no como un modelo listo para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LayoutLMv3 (transformer multimodal texto-imagen con layout) |
| Parametros totales | 125.964.477 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (LayoutLMv3 base opera con 512 tokens de texto y 512 parches de imagen; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es LayoutLMv3, un transformer multimodal que procesa conjuntamente texto e imagen. Cada token de texto se representa con embeddings de palabra, de posicion 1D y de bounding box normalizado; la imagen se divide en parches que se proyectan linealmente y se concatenan con los tokens de texto. La atencion se aplica sobre la secuencia combinada, de modo que el modelo puede aprender correlaciones entre el contenido textual y su posicion visual en la pagina. La cabeza de salida es de token classification, lo que produce una etiqueta BIO por token (tipicamente para campos como `menu.nm`, `menu.price`, `total.total_price` en el esquema CORD).

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni los hiperparametros utilizados: la model card es la plantilla autogenerada y todos los campos relevantes aparecen como `[More Information Needed]`. Por el identificador `cord` se infiere un fine-tuning sobre el dataset CORD (receipts en indonesio), pero esto no esta confirmado en la documentacion del autor. Tampoco se especifica si se congelaron capas del backbone ni que version base de LayoutLMv3 se uso.

## Capacidades

- Extraccion de entidades a nivel de token sobre documentos con layout (texto + bounding boxes + imagen).
- Etiquetado de campos en recibos y documentos estructurados similares (nombre de comercio, items, precios, totales, fecha), asumiendo el esquema del dataset de fine-tuning.
- Procesamiento multimodal: combina la senal visual de la pagina con el texto para desambiguar campos.
- Compatible con el pipeline `token-classification` de transformers y con `endpoints_compatible`.
- No soporta generacion de texto libre, tool calling, function calling ni razonamiento multi-paso: es un modelo discriminativo de etiquetado.
- Capacidades multilingues: no documentadas; por el dataset de origen probablemente este sesgado al indonesio, pero no hay confirmacion.
- No dispone de modo thinking, vision general, audio ni otras capacidades especiales mas alla del understanding de documentos.

## Casos de uso

- Extraccion de campos en recibos de compra: dado un recibo escaneado, el modelo predice etiquetas por token para comercio, items, precios y total, permitiendo reconstruir la transaccion en un JSON estructurado. Es el caso de uso natural dado el identificador `cord`.
- Digitalizacion de facturas y tickets en pipelines contables: integrado con OCR (Tesseract, PaddleOCR) para obtener texto y bounding boxes, el modelo clasifica cada token y alimenta un ERP o un sistema de conciliacion.
- Automatizacion de gastos de empleados: procesar lotes de recibos para extraer importes y fechas y validar politicas de reembolso sin intervencion manual.
- Indexacion semantica de archivos documentales: extraer metadatos clave de documentos escaneados para enriquecer un motor de busqueda o un repositorio documental.
- Preprocesado para RAG sobre documentos fisicos: convertir PDFs escaneados en pares clave-valor que despues se indexan en una base vectorial.
- Prototipado e investigacion en document AI: servir como baseline afinado sobre CORD para comparar contra otros enfoques (Donut, LayoutLMv2, LiLT) en experimentos academicos.
- Clasificacion de lineas de detalle en tickets de restaurante: el modelo puede distinguir nombre de plato, cantidad y precio por linea, util para analitica de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y no hay cifras de F1, precision o recall sobre CORD ni sobre otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,5 GB de pesos mas activaciones; en la practica, menos de 2 GB para batch pequeno con 512 tokens.
- VRAM estimada en fp16: alrededor de 0,25 GB de pesos; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia por lotes pequenos. Cualquier GPU con 4 GB o mas (GTX 1650, RTX 3060, RTX 4090, A100, H100) es suficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2-4 GB de VRAM.
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`, ONNX Runtime para inferencia optimizada, TorchServe o un endpoint de Hugging Face Inference Endpoints. No hay pesos GGUF publicados, por lo que llama.cpp/Ollama no son opciones directas sin conversion.
- Latencia y throughput: no disponibles. Para un modelo de 126 M de parametros y 512 tokens, se puede esperar del orden de decenas de milisegundos por documento en GPU moderna y unos cientos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Medhansh123/docuparse-layoutlmv3-cord | 125,96 M | no disponible (base 512 tokens) | Token classification en documentos | no disponible | Hugging Face, 0 descargas |
| microsoft/layoutlmv3-base | 125 M aprox. | 512 tokens | Backbone multimodal para document AI | CC BY-NC-SA 4.0 (no comercial) | Hugging Face, ampliamente usado |
| naver-clova-ix/donut-base | 177 M aprox. | 2048 tokens de imagen | Document parsing image-to-JSON | MIT | Hugging Face, muy usado |
| jinho8345/layoutlmv3-cord (referencia) | 125 M aprox. | 512 tokens | Token classification en CORD | no disponible | Hugging Face |

La comparativa es orientativa: no hay datos de rendimiento publicados para este checkpoint, por lo que no se puede afirmar que supere o iguale a los anteriores. Donut-base es una alternativa generativa end-to-end que evita el pipeline OCR + clasificador, con licencia MIT mas permisiva. LayoutLMv3-base de Microsoft tiene licencia no comercial, lo que condiciona su uso en produccion.

## Limitaciones y advertencias

- Model card practicamente vacia: todos los campos relevantes (datos de entrenamiento, metricas, licencia, idiomas) estan sin rellenar, lo que impide auditar el modelo.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor; ademas, si el backbone deriva de `microsoft/layoutlmv3-base`, arrastra la restriccion CC BY-NC-SA 4.0 no comercial.
- Sin benchmarks ni validacion publicada: no hay evidencia de calidad sobre CORD ni sobre datos externos.
- Cero descargas y cero likes: sin senal de uso comunitario ni de que el checkpoint haya sido validado por terceros.
- Especializacion estrecha: afinado probablemente sobre CORD (recibos en indonesio); el rendimiento fuera de ese dominio (facturas espanolas, formularios, contratos) es incierto.
- Dependencia de OCR y de bounding boxes correctos: errores en el OCR o en la deteccion de layout degradan directamente la extraccion.
- Riesgo de alucinacion de etiquetas: como todo modelo de token classification, puede asignar etiquetas a tokens irrelevantes si el documento se sale de la distribucion de entrenamiento.
- Limitacion de contexto: LayoutLMv3 base opera con 512 tokens de texto y 512 parches de imagen; documentos largos requieren troceado y post-procesado.
- Sin garantias de produccion: al no haber model card ni evaluacion, su uso en sistemas reales exige una fase de validacion propia con datos representativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Medhansh123/docuparse-layoutlmv3-cord
- Paper de LayoutLMv3 (referenciado en los tags como arxiv:1910.09700, aunque ese arXiv corresponde a Lacoste et al. sobre impacto ambiental; el paper de LayoutLMv3 es arXiv:2204.08387): https://arxiv.org/abs/2204.08387
- Paper de LayoutLM original: https://arxiv.org/abs/1912.13318
- Dataset CORD en Hugging Face: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Repositorio oficial de LayoutLMv3 (unilm): https://github.com/microsoft/unilm/tree/master/layoutlmv3
- Documentacion de LayoutLMv3 en transformers: https://huggingface.co/docs/transformers/model_doc/layoutlmv3
