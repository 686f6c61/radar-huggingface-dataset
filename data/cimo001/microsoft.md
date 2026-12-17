# cimo001/microsoft

## Resumen
`cimo001/microsoft` es un repositorio de Hugging Face que empaqueta en formato ONNX el modelo `table-transformer-structure-recognition-v1.1-all`, orientado a la deteccion de estructura de tablas (filas, columnas y celdas combinadas) a partir de una imagen recortada de una tabla. El autor del repositorio es `cimo001`, mientras que el modelo base procede de Microsoft (la model card solo indica `base_model: microsoft`, sin identificador completo del repositorio original). El pipeline declarado es `object-detection` y la libreria es `onnx`, con licencia MIT e idioma etiquetado como multilingue.

La relevancia practica del repositorio es que ofrece los pesos ya convertidos a ONNX junto con scripts de ejemplo (`src/helper.py` y `src/example.py`) para construir la sesion con `onnxruntime`, preprocesar la imagen, ejecutar la inferencia y postprocesar las cajas. El tamano del repositorio es de 0,2 GB y el modelo se distribuye como `model.onnx` mas `model.onnx_data`, que deben mantenerse en la misma carpeta. No se dispone de informacion sobre arquitectura interna, numero de parametros ni datos de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo distribuye el grafo ONNX exportado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible; la model card menciona FP32 como precision del modelo exportado |
| Idiomas soportados | multilingue (etiqueta declarada en la model card) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx` + `model.onnx_data`) |
| Tarea (pipeline) | object-detection / reconocimiento de estructura de tablas |
| Libreria | onnx (onnxruntime) |
| Tamano del repositorio | 0,2 GB |
| Entrada | `pixel_values`, forma dinamica; imagen RGB redimensionada a lado mayor 800, normalizada con media y desviacion de ImageNet, formato CHW con dimension de batch |
| Salida | `logits` `[1, 125, 7]` (aplicar softmax) y `pred_boxes` `[1, 125, 4]` en formato `[centerX, centerY, width, height]` normalizado 0..1 |
| Clases | `table`, `table column`, `table row`, `table column header`, `table projected row header`, `table spanning cell`, `no object` (descartada) |
| Queries por imagen | 125, sin NMS en el modelo; filtrar por puntuacion (0,5 en el ejemplo) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo. El nombre del checkpoint (`table-transformer-structure-recognition-v1.1-all`) corresponde a un modelo de reconocimiento de estructura de tablas de la familia Table Transformer, pero la model card del repositorio no describe capas, mecanismos de atencion, numero de parametros ni proceso de entrenamiento. Tampoco se indican el volumen de tokens, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO, algo por otra parte poco habitual en un modelo de deteccion de objetos.

Lo unico documentado a nivel tecnico es el contrato de entrada y salida del grafo ONNX: una unica entrada `pixel_values` de forma dinamica, y dos salidas (`logits` y `pred_boxes`) con 125 consultas por imagen, sin supresion de no maximos integrada. Las filas y columnas se devuelven como bandas de ancho completo y alto completo respectivamente; las celdas son sus intersecciones y las cajas de clase `table spanning cell` marcan las celdas que deben fusionarse. El repositorio incluye utilidades para seleccionar el proveedor de ejecucion (CPU/GPU), numero de hilos y opciones de memoria en `src/helper.py`.

## Capacidades
- Reconocimiento de estructura de tablas en imagenes: detecta filas, columnas, cabeceras de columna, cabeceras de fila proyectadas y celdas combinadas.
- Deteccion de objetos con 7 clases definidas, con puntuaciones por consulta y cajas normalizadas en el rango 0..1.
- Inferencia sobre recortes de una sola tabla (no sobre paginas completas), con redimensionado a lado mayor 800 manteniendo la relacion de aspecto.
- Ejecucion mediante ONNX Runtime, con soporte de proveedor GPU si se instala `onnxruntime-gpu`.
- Etiqueta de idioma multilingue declarada por el autor, aunque no se especifica que idiomas ni como afecta al rendimiento.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni vision general fuera del ambito de tablas.

## Casos de uso
- Extraccion de tablas de documentos escaneados: se recorta cada tabla detectada en una pagina y se pasa al modelo para obtener filas, columnas y celdas combinadas, que despues se usan para reconstruir la rejilla y exportar a CSV o Excel.
- Digitalizacion de informes financieros y estados contables: las cabeceras de columna y de fila proyectada permiten identificar la semantica de cada banda y mapear valores a sus etiquetas.
- Procesamiento de facturas y albaranes con tablas de lineas: la deteccion de filas y columnas a puntuaciones superiores a 0,5 (como en el ejemplo, donde varias columnas superan 0,999) facilita segmentar cada linea de detalle antes de aplicar OCR.
- Integracion en pipelines de ingestion documental: al distribuirse en ONNX, el modelo se puede servir con ONNX Runtime en un microservicio o dentro de un flujo batch sin depender de PyTorch.
- Extraccion de tablas en documentos multilingues: la etiqueta multilingue del autor permite plantear su uso sobre documentos en varios idiomas, aunque conviene validar el rendimiento en cada idioma.
- Analisis de formularios y cuestionarios tabulares: las celdas combinadas detectadas como `table spanning cell` sirven para reconstruir agrupaciones de campos antes de extraer el texto con OCR.
- Evaluacion rapida de calidad de tablas en corpus: el modelo puede usarse para anotar automaticamente la estructura de tablas en conjuntos de imagenes y revisar manualmente solo las detecciones con baja confianza.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una salida de ejemplo sobre una imagen de prueba (`Table_1.jpg`) con cinco detecciones de clase `table column` y puntuaciones entre 0,999050 y 0,999784, sin metricas agregadas como precision, recall, mAP ni comparacion con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 0,2 GB, por lo que los pesos en FP32 caben holgadamente en cualquier GPU consumer; el consumo real depende del tamano de la imagen de entrada (lado mayor 800) y del backend.
- GPU recomendadas: no se indican. Al ser un modelo pequeno en ONNX, cualquier GPU con soporte de `onnxruntime-gpu` (por ejemplo, RTX 3060 o superiores) deberia ser suficiente; tambien es viable en CPU.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna, dado el tamano del repositorio (0,2 GB).
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con los scripts `src/helper.py` y `src/example.py` incluidos; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponibles. La model card no aporta tiempos de inferencia ni mediciones de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cimo001/microsoft` (este repositorio) | no disponible | no disponible | Estructura de tablas (object-detection) | MIT | ONNX en Hugging Face |
| `microsoft/table-transformer-structure-recognition-v1.1-all` | no disponible en la informacion proporcionada | no disponible | Estructura de tablas | no disponible en la informacion proporcionada | Repositorio original de Microsoft (referenciado como `base_model`) |
| Alternativas de deteccion de estructura de tablas | no disponible | no disponible | Estructura de tablas | no disponible | no disponible |

La unica comparacion documentada es con el modelo base de Microsoft del que deriva este export ONNX; no se dispone de datos de parametros, contexto, rendimiento ni licencia del original en la informacion proporcionada. No se identifican en la informacion disponible otros modelos comparables con datos verificables.

## Limitaciones y advertencias
- La entrada debe ser un recorte de una sola tabla, no una pagina completa; pasar una pagina entera puede degradar la deteccion.
- El modelo no aplica NMS: hay que filtrar las 125 consultas por puntuacion (0,5 en el ejemplo) y gestionar posibles duplicados en el postprocesado.
- Las cajas se devuelven normalizadas en 0..1 y en formato `[centerX, centerY, width, height]`; es necesario convertirlas y escalarlas al tamano del recorte.
- Los ficheros `model.onnx` y `model.onnx_data` deben permanecer juntos en la misma carpeta o la carga fallara.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones por idioma; la etiqueta multilingue no viene acompanada de evaluacion por idioma.
- La licencia MIT permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base original de Microsoft antes de desplegarlo en produccion.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la model card no incluye informacion de mantenimiento ni versionado; el identificador `base_model: microsoft` es generico y no apunta a un repositorio concreto.
- No hay informacion sobre calibracion de confianza ni sobre el rendimiento en tablas con estructuras complejas (anidamientos, celdas combinadas multiples, tablas sin bordes).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/cimo001/microsoft
- Imagen de prueba citada en la model card: https://github.com/cimo/One_workspace/blob/main/file/test/table/1.jpg
- Repositorio GitHub del autor (referenciado en la model card): https://github.com/cimo/One_workspace
