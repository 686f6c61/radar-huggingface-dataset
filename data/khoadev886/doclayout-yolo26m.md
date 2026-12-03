# Khoadev886/DocLayout-YOLO26m

## Resumen

DocLayout-YOLO26m es un modelo de deteccion de objetos especializado en analisis de maquetacion de documentos (document layout analysis), desarrollado por el usuario Khoadev886 y publicado bajo licencia Apache 2.0. Se trata de un detector YOLO26m de la familia Ultralytics, sin supresion no maxima (NMS-free), entrenado sobre 20.000 paginas del dataset DocLayNet-v1.1 a una resolucion de 800x800 pixeles. Su proposito es identificar y localizar los elementos estructurales de una pagina (texto, tablas, figuras, titulos, cabeceras, pies de pagina, formulas, listas, leyendas y notas al pie) para alimentar pipelines de RAG y extraccion estructurada de PDF.

El modelo resuelve un problema concreto en el preprocesado de documentos: antes de trocear un PDF para un sistema de recuperacion aumentada, es necesario saber que regiones contienen tablas, imagenes o formulas, de modo que cada fragmento se trate con el parser adecuado. DocLayout-YOLO26m ofrece ese etiquetado con una mAP50 global del 81,2% sobre 2.000 paginas de validacion, con especial solidez en tablas (95,4%) y texto (95,7%).

Es relevante por su formato de distribucion: incluye pesos PyTorch de Ultralytics (44,08 MB), ONNX FP32 (81,83 MB) e ONNX INT8 dinamico (21,0 MB), lo que permite desplegarlo tanto en GPU como en CPU o entornos edge. No es un modelo de lenguaje: no genera texto ni razona, es exclusivamente un detector de objetos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m (Ultralytics), detector de objetos NMS-free |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 800x800) |
| Tipos de cuantizacion | FP32 (ONNX), INT8 dinamico (ONNX) |
| Idiomas soportados | no disponible (no procesa texto; el etiquetado es independiente del idioma del documento) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt), ONNX (FP32 e INT8, opset 17) |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26m, un detector de una sola etapa de la familia Ultralytics. La variante "m" (medium) se caracteriza por un diseno NMS-free, es decir, que elimina la necesidad de aplicar supresion no maxima como postproceso, lo que simplifica el despliegue y reduce la latencia en inferencia. El modelo opera sobre imagenes redimensionadas a 800x800 pixeles, resolucion superior a la habitual en deteccion general (640) y adecuada para capturar elementos pequenos de pagina como notas al pie o formulas.

El entrenamiento se realizo sobre 20.000 paginas del dataset DocLayNet-v1.1, un corpus de documentos con anotaciones de maquetacion en once clases. La model card no detalla el numero de epocas, la composicion exacta del dataset, el uso de aumentacion de datos ni si se aplicaron tecnicas de destilacion o ajuste fino adicional. Tampoco se especifica el numero de parametros del modelo ni el coste computacional del entrenamiento.

## Capacidades

- Deteccion de objetos de maquetacion en imagenes de paginas de documento, con once clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localizacion con cajas delimitadoras (bounding boxes) de cada elemento estructural de la pagina.
- Inferencia NMS-free, sin postproceso de supresion no maxima.
- Ejecucion en PyTorch (Ultralytics) o en ONNX Runtime, con variante INT8 para CPU y entornos edge.
- Integracion directa con el ecosistema Ultralytics (`from ultralytics import YOLO`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision general, audio ni generacion de texto: es un detector puro.
- Capacidad multilingue no aplicable; el rendimiento depende de la estructura visual de la pagina, no del idioma.

## Casos de uso

- Parsing de PDF para RAG: el modelo etiqueta cada region de la pagina antes del troceado, de modo que las tablas se envien a un parser de tablas, las figuras a un extractor de imagenes y el texto plano a un chunker convencional. La ventana de 800x800 y la mAP del 95,7% en texto lo hacen adecuado para este paso.
- Extraccion de tablas en pipelines financieros o administrativos: con una mAP50 del 95,4% en la clase Table, permite aislar tablas antes de aplicar OCR estructurado o modelos de table understanding.
- Procesamiento de articulos cientificos: la deteccion de Formula (89,4%) y Picture (87,9%) facilita separar ecuaciones e imagenes del cuerpo de texto para su renderizado o conversion a LaTeX.
- Digitalizacion de documentos escaneados en CPU: la variante ONNX INT8 de 21 MB permite ejecutar el detector en servidores sin GPU o en dispositivos edge dentro de flujos de digitalizacion masiva.
- Preprocesado de facturas y albaranes: la deteccion de Page-header y Page-footer (70,7% y 92,3%) ayuda a localizar datos de emisor, numeracion y totales en documentos administrativos.
- Construccion de indices de recuperacion multimodales: al separar texto, tablas e imagenes, cada modalidad puede indexarse en un almacen vectorial distinto, mejorando la precision de la busqueda.
- Segmentacion de maquetacion para reflow o accesibilidad: la deteccion de Section-header y Title permite reconstruir la jerarquia del documento para lectores de pantalla o conversion a EPUB.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre 2.000 paginas de validacion de DocLayNet-v1.1:

| Metrica global | Valor |
|---|---|
| mAP50 | 81,2% |
| mAP50-95 | 65,5% |
| Precision | 72,8% |
| Recall | 78,0% |

| Clase | mAP50 |
|---|---|
| Text | 95,7% |
| Table | 95,4% |
| List-item | 93,7% |
| Page-footer | 92,3% |
| Formula | 89,4% |
| Picture | 87,9% |
| Section-header | 86,9% |
| Caption | 71,2% |
| Page-header | 70,7% |
| Title | 61,2% |
| Footnote | 48,8% |

No se han publicado comparaciones directas con otros modelos de layout analysis en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos de 44 MB (PyTorch) y 81,83 MB (ONNX FP32), el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque para este tamano las GPU de gama media son mas que suficientes.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas, e incluso en CPU mediante la variante ONNX INT8.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (FP32 o INT8), y cualquier runtime compatible con ONNX (por ejemplo, servidores de inferencia genericos). No se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, la familia DocLayout-YOLO original (desarrollada por el proyecto DocLayout-YOLO) aborda la misma tarea sobre DocLayNet, pero no se han aportado sus metricas en esta ficha para contrastarlas.

## Limitaciones y advertencias

- El modelo solo detecta maquetacion; no extrae texto, no interpreta contenido y no genera respuestas. Cualquier pipeline de RAG requiere un OCR o un parser adicional.
- La clase Footnote presenta un rendimiento notablemente bajo (48,8% mAP50), y Title (61,2%) y Page-header (70,7%) tambien quedan por debajo de la media; conviene validar estos casos en produccion.
- No se documentan sesgos, pero al entrenarse sobre DocLayNet-v1.1 el rendimiento puede degradarse en dominios alejados del corpus (por ejemplo, documentos manuscritos, formularios muy distintos o maquetaciones no occidentales).
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de Ultralytics y de DocLayNet-v1.1 para el uso de los datos subyacentes.
- El repositorio tiene 0 descargas y 1 like, y fue creado en diciembre de 2026; se trata de una publicacion muy reciente y sin validacion independiente conocida.
- No se especifican los parametros del modelo ni el coste de entrenamiento, lo que dificulta reproducir o auditar el resultado.
- La variante INT8 dinamica puede degradar la precision respecto a FP32; no se aportan metricas de la version cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Khoadev886/DocLayout-YOLO26m
- Dataset DocLayNet-v1.1: https://huggingface.co/datasets/ds4sd/DocLayNet-v1.1 (referenciado en la model card)
- Framework Ultralytics: https://github.com/ultralytics/ultralytics (dependencia de inferencia)
