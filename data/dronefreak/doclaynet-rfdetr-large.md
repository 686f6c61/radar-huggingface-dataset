# dronefreak/doclaynet-rfdetr-large

## Resumen

`dronefreak/doclaynet-rfdetr-large` es un modelo de deteccion de objetos especializado en analisis de maquetacion de documentos (document layout analysis), obtenido al afinar el detector en tiempo real RF-DETR Large de Roboflow sobre el conjunto de datos DocLayNet v1.2. Lo publica el usuario de Hugging Face dronefreak junto con la receta de entrenamiento y evaluacion de su repositorio DetectionBench, de modo que todos los modelos de su zoo comparten el mismo procedimiento y la misma metodologia de medida.

El modelo resuelve la tarea de localizar y clasificar los bloques estructurales de una pagina (texto, titulos, tablas, figuras, notas al pie, formulas, cabeceras, pies de pagina, listas y leyendas) en once clases, lo que lo hace directamente util como primera etapa de pipelines de document AI sobre PDF. Con 33,9 millones de parametros alcanza 91,54 de mAP@50 y 76,5 de mAP@50-95 en el split de test de DocLayNet, cifras cercanas al acuerdo entre anotadores humanos del propio conjunto (82-83 mAP@50-95 segun el articulo original).

Su relevancia actual radica en la combinacion de precision y latencia: 3,01 ms por imagen (332 FPS) con TensorRT en bf16 sobre una RTX 4070 SUPER, sin necesidad de NMS, lo que permite procesar documentos a gran escala en hardware de consumo. La licencia Apache 2.0 del modelo y la CDLA-Permissive-1.0 del conjunto de datos facilitan su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), basada en DINOv2 como backbone |
| Parametros totales | 33,9 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision); resolucion de entrada 704 px en evaluacion, entrenado sobre imagenes de 1025x1025 |
| Tipos de cuantizacion | no se documentan cuantizaciones explicitas; el autor reporta ejecucion con TensorRT en bf16 |
| Idiomas soportados | no disponible (modelo de vision; aproximadamente el 95 % de los documentos de DocLayNet estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio) y checkpoint `checkpoint_best_total.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de `Roboflow/rf-detr-large`, un detector de la familia RF-DETR (Real-Time Detection Transformer) que combina un backbone de representaciones visuales auto-supervisadas DINOv2 con un decodificador transformer de deteccion, y que prescinde de supresion de no maximos (NMS) en la inferencia. El ajuste fino se realizo sobre DocLayNet v1.2 con la receta de DetectionBench: 15 epocas, paciencia de 5, tamano de lote 9, resolucion de entrenamiento de 704 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42.

Un detalle de entrenamiento relevante es que se desactivaron los volteos horizontales, ya que el texto espejado no aparece en documentos reales. Las paginas se redimensionaron a un cuadrado de 1025x1025 y se garantizo que las paginas de un mismo documento no se repartan entre entrenamiento y test, evitando fuga de datos. El conjunto DocLayNet contiene once clases de maquetacion anotadas manualmente; el modelo las detecta directamente como tarea de object detection, sin etapa generativa ni LLM asociado.

## Capacidades

- Deteccion de objetos de maquetacion documental en once clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localizacion con cajas delimitadoras con precision y recall altos a IoU 0,5 (92,1 % y 87,29 % respectivamente en el test split).
- Inferencia en tiempo real: 3,01 ms por imagen (332 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER.
- No requiere NMS, lo que simplifica el postprocesado en pipelines de produccion.
- Integracion directa con la libreria `rfdetr` y `huggingface_hub` para descargar los pesos.
- Capacidad de umbralado por confianza (`threshold=0.25` en el ejemplo de la model card) para ajustar precision y recall.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision general ni audio: es exclusivamente un detector de maquetacion.

## Casos de uso

- Conversion de PDF a estructura semantica: el modelo localiza titulos, parrafos, tablas y figuras en cada pagina; la salida de cajas y clases se usa como entrada a un OCR o a un layout parser que reconstruye la lectura del documento. Es adecuado porque el modelo alcanza 91,54 mAP@50 en DocLayNet, cerca del acuerdo interanotador.
- Extraccion de tablas de informes financieros: con 92,21 mAP@50 y 86,83 mAP@50-95 en la clase Table, las cajas detectadas se recortan y se envian a un extractor de tablas especializado, reduciendo el coste frente a procesar la pagina completa.
- Digitalizacion masiva de archivos administrativos: a 332 FPS en una RTX 4070 SUPER, un nodo puede procesar decenas de miles de paginas por hora; el modelo puede ejecutarse sobre lotes grandes sin cuello de botella de deteccion.
- Clasificacion y purgado de documentos: los conteos y la distribucion de clases detectadas por pagina permiten filtrar escaneos sin contenido, detectar paginas en blanco o marcar documentos con muchas tablas o formulas para revision.
- Segmentacion de secciones para motores RAG: las detecciones de Section-header y Title marcan los limites de seccion; el texto de cada bloque se asocia a su encabezado para construir chunks con jerarquia, mejorando la recuperacion en bases de conocimiento de documentos tecnicos.
- Extraccion de formulas en articulos cientificos: la clase Formula alcanza 66,65 mAP@50-95, suficiente para localizar regiones de formula y derivarlas a un convertidor especializado (por ejemplo, LaTeX-OCR).
- Preprocesado de documentos legales y facturas: la combinacion de Page-header, Page-footer y Footnote permite separar elementos auxiliares del cuerpo, lo que ayuda a limpiar el texto antes de enviarlo a tareas posteriores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de DocLayNet v1.2 (Supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5; no verificados por terceros):

| Metrica | Valor |
|---|---:|
| mAP@50 | 91,54 |
| mAP@50-95 | 76,5 |
| Precision | 92,1 |
| Recall | 87,29 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER) | 3,01 ms (332 FPS) |
| Parametros | 33,9 M |
| FLOPs | no disponible |

Comparativa interna del zoo de DetectionBench sobre DocLayNet (test split):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Large | 91,54 | 76,5 | 92,1 | 87,29 | 3,01 |
| RF-DETR Medium | 91,1 | 75,94 | 91,44 | 87,33 | 2,47 |
| RF-DETR Small | 91,03 | 75,38 | 91,93 | 87,01 | 2,39 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| Caption | 86,62 | 73,74 |
| Footnote | 88,19 | 74,95 |
| Formula | 94,5 | 66,65 |
| List-item | 94,33 | 83,06 |
| Page-footer | 92,2 | 63,16 |
| Page-header | 93,43 | 74,51 |
| Picture | 86,29 | 77,76 |
| Section-header | 93,17 | 72,8 |
| Table | 92,21 | 86,83 |
| Text | 95,48 | 87,05 |
| Title | 90,54 | 80,99 |

El autor senala que los anotadores humanos de DocLayNet coinciden entre si en 82-83 mAP@50-95, por lo que el 76,5 del modelo se situa cerca de ese techo humano. Las latencias de Small y Medium corresponden a 640 px, mientras que Large se midio a 704 px.

## Requisitos de hardware

- Inferencia en bf16 sobre GPU: el autor reporta 3,01 ms por imagen con TensorRT bf16 y batch 1 en una RTX 4070 SUPER, lo que confirma que cabe y se ejecuta con holgura en GPU de consumo.
- VRAM estimada: no disponible en la informacion proporcionada; el tamano del repositorio es de 0,3 GB y el modelo tiene 33,9 M de parametros, lo que sugiere un consumo de memoria bajo pero sin cifra oficial.
- GPU recomendadas: RTX 4070 SUPER (medicion oficial); cualquier GPU consumer reciente con soporte bf16 deberia ser suficiente, aunque no hay mediciones publicadas para otras tarjetas.
- Opciones de despliegue: libreria `rfdetr` con PyTorch (ejemplo oficial) y exportacion a TensorRT bf16 (medicion oficial). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un detector de este tipo.
- Latencia y throughput: 3,01 ms por imagen, 332 FPS con batch 1 en TensorRT bf16 sobre RTX 4070 SUPER; la precision se midio en PyTorch y no sobre el motor bf16.
- Escalado en produccion: al no requerir NMS, el postprocesado es minimo y el batching en TensorRT puede aumentar el throughput, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| doclaynet-rfdetr-large (este modelo) | 33,9 M | 91,54 | 76,5 | 3,01 | Apache 2.0 |
| RF-DETR Medium (mismo zoo) | no disponible | 91,1 | 75,94 | 2,47 | Apache 2.0 (hereda del modelo base) |
| RF-DETR Small (mismo zoo) | no disponible | 91,03 | 75,38 | 2,39 | Apache 2.0 (hereda del modelo base) |

No se dispone de datos de otros detectores especializados en DocLayNet comparados con este modelo, ni de los parametros de las variantes Small y Medium, por lo que la comparativa externa queda como no disponible. La diferencia de rendimiento entre Large y Medium es de apenas 0,56 de mAP@50-95 a cambio de una latencia un 22 % mayor, por lo que para despliegues con restricciones de latencia las variantes menores son alternativa directa.

## Limitaciones y advertencias

- Entrenado y evaluado sobre paginas de DocLayNet, aproximadamente el 95 % en ingles; su rendimiento en otras lenguas o alfabetos no esta documentado.
- No probado en fotografias ni en escaneos de papel, segun declara el autor; la entrada esperada son imagenes de pagina de PDF.
- Las paginas se redimensionaron a un cuadrado de 1025x1025, lo que puede distorsionar documentos con relaciones de aspecto muy extremas.
- Se desactivaron los volteos horizontales en el entrenamiento, por lo que el modelo no deberia usarse con imagenes espejadas.
- Clases con rendimiento menor: Page-footer (63,16 mAP@50-95 y baja precision relativa), Formula (66,65) y Section-header (72,8); los errores se concentran en estas categorias.
- Riesgo de falsos positivos en paginas con maquetacion atipica (por ejemplo, hojas de portada o formularios) no cubierta por la distribucion de DocLayNet.
- Las metricas del model-index estan marcadas como no verificadas; los resultados proceden del propio autor.
- La licencia Apache 2.0 del modelo es permisiva para uso comercial, pero conviene revisar los terminos del conjunto DocLayNet (CDLA-Permissive-1.0) si se redistribuyen derivados de los datos.
- Sin informacion publicada sobre sesgos, cuantizaciones validadas ni comportamiento en produccion bajo carga, por lo que cualquier despliegue requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/doclaynet-rfdetr-large
- Codigo de la receta DetectionBench: https://github.com/dronefreak/DetectionBench
- Conjunto de datos DocLayNet v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Modelo base RF-DETR Large: https://huggingface.co/Roboflow/rf-detr-large
- Paper de DocLayNet (KDD 2022): https://arxiv.org/abs/2206.01062
- Paper de RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper de DINOv2: https://arxiv.org/abs/2304.07193
