# dronefreak/doclaynet-rfdetr-medium

## Resumen

`dronefreak/doclaynet-rfdetr-medium` es un modelo de deteccion de objetos especializado en analisis de maquetacion documental (document layout analysis), obtenido al afinar el detector RF-DETR Medium de Roboflow sobre el conjunto de datos DocLayNet v1.2. Lo publica el usuario dronefreak dentro de su proyecto DetectionBench, que agrupa una coleccion de modelos entrenados con la misma receta y evaluados de forma homogenea. El modelo resuelve la tarea de localizar y clasificar los elementos estructurales de una pagina (texto, titulos, tablas, figuras, encabezados, pies de pagina, formulas, listas, notas al pie, leyendas y cabeceras de seccion), devolviendo cajas delimitadoras con su etiqueta.

La relevancia practica esta en el rendimiento reportado por el autor: 91,1 % de mAP@50 y 75,94 % de mAP@50-95 en el split de test de DocLayNet a 640 px, con 33,7 M de parametros y una latencia de 2,47 ms por imagen (406 FPS) en una RTX 4070 SUPER con TensorRT en bf16. Se trata de un detector en tiempo real que iguala la precision de variantes mas grandes del mismo zoo (RF-DETR Large alcanza 91,54 % de mAP@50) con una latencia un 18 % menor.

Al ser un modelo puramente de vision, no tiene ventana de contexto de lenguaje ni capacidad generativa: su salida son detecciones. La licencia de los pesos es Apache 2.0 y el conjunto de datos de entrenamiento es CDLA-Permissive-1.0, lo que facilita su uso comercial en pipelines de procesamiento de documentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), detector tipo DETR con backbone DINOv2 |
| Parametros totales | 33,7 M (segun la model card; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrenamiento y evaluacion 640 px) |
| Tipos de cuantizacion | no disponible (la model card reporta exportacion a TensorRT bf16 para medir latencia) |
| Idiomas soportados | no disponible (no aplica; el conjunto de entrenamiento es aproximadamente 95 % en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch), con distribucion en safetensors en el Hub |

Datos adicionales: biblioteca `rfdetr`, pipeline `object-detection`, tarea `computer-vision`, tamano del repositorio 0,3 GB, modelo base `Roboflow/rf-detr-medium`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura RF-DETR, un detector de tipo Transformer (DETR) de la familia presentada por Roboflow en ICLR 2026, que emplea un backbone DINOv2 y una cabeza de deteccion sin necesidad de Non-Maximum Suppression (NMS). La variante Medium es la base utilizada, con 33,7 M de parametros y un coste computacional FLOPs que el autor declara como no disponible. Al no precisar postprocesado NMS, la inferencia es directa y predecible en cuanto a latencia.

El afinado se realizo sobre DocLayNet v1.2 con la receta de DetectionBench: 15 epocas, paciencia de 5, batch de 9, resolucion de 640 px, optimizador AdamW con learning rate 0,0001 y semilla 42. El autor desactiva el flipping horizontal durante el entrenamiento porque el texto espejado no aparece en documentos reales. Las paginas se ajustan a un cuadrado de 1025x1025 durante el preprocesado; aproximadamente el 95 % de los documentos son en ingles y no se ha probado el modelo con fotografias ni escaneos de papel. La particion se construye a nivel de documento, de modo que las paginas de un mismo documento nunca aparecen simultaneamente en train y test. No se reporta informacion sobre tecnicas de RLHF, DPO ni decodificacion especulativa, que no aplican a un detector.

## Capacidades

- Deteccion de objetos en imagenes de paginas de documentos con 11 clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localizacion precisa mediante cajas delimitadoras con sus etiquetas y puntuaciones de confianza, sin paso de NMS.
- Inferencia en tiempo real: 406 FPS en red con TensorRT bf16 sobre RTX 4070 SUPER.
- Entrada de imagenes renderizadas de paginas de PDF a resolucion de entrenamiento de 640 px.
- No dispone de generacion de texto, razonamiento, tool calling, capacidades de agente ni soporte multilingue; no aplica etiquetas think.
- No incorpora vision generativa ni OCR: clasifica regiones, no extrae su contenido textual.

## Casos de uso

- Digitalizacion de archivos PDF empresariales a escala: renderizar cada pagina, pasar el detector y obtener un mapa de regiones (texto, tablas, figuras) para indexar contenido por bloques antes de aplicar OCR selectivo. La latencia de 2,47 ms por imagen permite procesar millones de paginas en una sola GPU de gama alta.
- Extraccion estructurada de informes financieros: identificar tablas y titulos para dirigir luego un extractor especializado solo a las regiones de tabla, reduciendo errores y coste de OCR sobre el resto del documento.
- Enriquecimiento de buscadores documentales: construir un indice por tipo de region (por ejemplo, solo titulos y cabeceras de seccion) para mejorar la recuperacion de fragmentos relevantes en busquedas internas corporativas.
- Preprocesado de documentos legales y regulatorios: detectar encabezados, pies, notas al pie y listas para segmentar articulos y clausulas antes de una etapa de analisis con un modelo de lenguaje.
- Conversion de PDF a formatos editables: usar las detecciones como guia de orden de lectura y jerarquia visual en pipelines de reconstruccion a HTML, Markdown o DOCX.
- Filtrado y control de calidad en procesos de escaneo masivo: marcar paginas con maquetacion atipica (por ejemplo, ausencia de texto o exceso de tablas) para revision manual, gracias a la precision del 91,44 % reportada.
- Procesamiento en el borde (edge): el tamano de 33,7 M de parametros y la ausencia de NMS permiten desplegarlo en GPUs de consumo o integradas para digitalizacion local de documentos sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de DocLayNet v1.2 a 640 px (Supervision mAP; precision y recall a la confianza que maximiza F1 con IoU 0,5). La precision se midio en PyTorch, no sobre el motor bf16.

| Metrica | Valor |
|---|---|
| mAP@50 | 91,1 % |
| mAP@50-95 | 75,94 % |
| Precision | 91,44 % |
| Recall | 87,33 % |
| Parametros | 33,7 M |
| FLOPs | no disponible |
| Latencia | 2,47 ms (406 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Comparativa del zoo DocLayNet del mismo autor (misma receta y evaluacion):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| RF-DETR Large (704 px) | 91,54 | 76,5 | 92,1 | 87,29 | 3,01 |
| RF-DETR Medium (640 px) | 91,1 | 75,94 | 91,44 | 87,33 | 2,47 |
| RF-DETR Small (640 px) | 91,03 | 75,38 | 91,93 | 87,01 | 2,39 |

Resultados por clase de RF-DETR Medium en DocLayNet:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| Caption | 85,82 | 72,06 |
| Footnote | 88,11 | 73,98 |
| Formula | 94,79 | 66,57 |
| List-item | 93,82 | 82,48 |
| Page-footer | 92,58 | 63,67 |
| Page-header | 92,69 | 75,13 |
| Picture | 83,89 | 75,56 |
| Section-header | 92,92 | 72,31 |
| Table | 92,0 | 86,86 |
| Text | 95,27 | 86,67 |
| Title | 90,19 | 80,02 |

Como referencia de dificultad, el autor senala que los anotadores humanos coinciden entre si a 82-83 % de mAP@50-95 en este conjunto. Las metricas del model-index figuran como no verificadas por el Hub.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 33,7 M de parametros, la inferencia cabe comodamente en GPUs de consumo; el autor valida latencia en una RTX 4070 SUPER (12 GB) con TensorRT bf16 y batch 1.
- GPU recomendadas: RTX 4070 SUPER o superiores para la latencia reportada de 2,47 ms; A100, H100 o L40S para procesamiento masivo en servidor.
- Cabe en GPU de consumo: si; no se publican pruebas en GPUs integradas ni en CPU.
- Opciones de despliegue: biblioteca `rfdetr` en PyTorch (flujo de inicio rapido de la model card), exportacion a TensorRT bf16 para maxima velocidad. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia y rendimiento: 2,47 ms por imagen (406 FPS) con TensorRT bf16, batch 1, entrada a 640 px, solo red y sin NMS, sobre RTX 4070 SUPER. La precision se midio en PyTorch, no en el motor bf16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | mAP@50 (DocLayNet) | mAP@50-95 (DocLayNet) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| doclaynet-rfdetr-medium | 33,7 M | 640 px | 91,1 % | 75,94 % | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| doclaynet-rfdetr-large (mismo zoo) | no disponible | 704 px | 91,54 % | 76,5 % | no disponible en la informacion | mismo zoo DetectionBench |
| doclaynet-rfdetr-small (mismo zoo) | no disponible | 640 px | 91,03 % | 75,38 % | no disponible en la informacion | mismo zoo DetectionBench |
| Modelos alternativos fuera de este zoo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a las variantes del mismo zoo publicadas por el autor; no hay datos de otros detectores de maquetacion documental en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos y dominio: entrenado sobre paginas renderizadas de DocLayNet, con aproximadamente el 95 % de documentos en ingles; no se ha evaluado en otros idiomas ni en maquetaciones poco representadas.
- No probado con fotografias ni escaneos de papel; el rendimiento en documentos escaneados con ruido, inclinacion o baja calidad puede degradarse.
- Riesgo de alucinacion: como detector no genera texto, pero puede producir detecciones espurias o clasificaciones erroneas de regiones ambiguas, especialmente en clases con menor mAP@50-95 como Formula (66,57), Page-footer (63,67) y Caption (72,06).
- El entrenamiento aplica ajuste de paginas a un cuadrado de 1025x1025, lo que introduce deformacion geometrica en proporciones extremas; la evaluacion se hace a 640 px.
- Preprocesado: se desactiva el flipping horizontal por la ausencia de texto espejado en documentos reales.
- Metricas no verificadas: el model-index marca los valores como `verified: false` y el Hub no confirma el recuento de parametros.
- Latencia medida en red con TensorRT bf16 y sin NMS; la precision se midio en PyTorch, de modo que el motor desplegado puede presentar diferencias menores de exactitud.
- Licencia Apache 2.0 para los pesos, pero el conjunto de datos DocLayNet se distribuye bajo CDLA-Permissive-1.0; conviene revisar obligaciones de atribucion al incorporar el modelo a productos.
- Adopcion practicamente nula en el Hub en el momento de la ficha (0 descargas, 0 likes, creado el 31 de diciembre de 2026), lo que implica poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/doclaynet-rfdetr-medium
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- Paper DocLayNet (KDD 2022): https://arxiv.org/abs/2206.01062
- Paper RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper DINOv2: https://arxiv.org/abs/2304.07193
