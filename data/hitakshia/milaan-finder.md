# hitakshiA/Milaan-Finder

## Resumen

Milaan Finder es un modelo de detección de objetos basado en RF-DETR Small de Roboflow, afinado por hitakshiA para analizar páginas de libros de medición manuscritos de origen indio. Su función no es leer texto, sino localizar y clasificar marcas sobre la página: filas de tabla, longitudes, anchuras, profundidades, cantidades, totales, tarifas, importes, números de tubería, marcas de verificación, tachones, sellos y firmas.

El modelo forma parte de un pipeline de dos etapas: Milaan Finder entrega las cajas delimitadoras con su clase y confianza, y Milaan Reader 7B se encarga de la lectura posterior. De este modo se evita que una marca de verificación se confunda con un dígito o que se omita una cifra.

Es relevante porque aborda un dominio muy específico y poco cubierto: la digitalización de libros de medición manuscritos con tablas regladas y anotaciones de inspección. Se distribuye con licencia Apache 2.0, en un único archivo de pesos de 135 MB (`finder.pth`), y requiere Python 3.10 o superior y la librería `rfdetr==1.14.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small (detector de objetos basado en transformer, familia RF-DETR de Roboflow) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada de 1024 x 1024) |
| Tipos de cuantizacion | no disponible (pesos en `finder.pth`, 135 MB) |
| Idiomas soportados | no disponible (el modelo no procesa texto; detecta regiones) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pth` (PyTorch); el repo ocupa 0,1 GB |

## Arquitectura y entrenamiento

Milaan Finder es un ajuste fino (finetune) de RF-DETR Small, el detector de objetos de Roboflow, configurado con 16 clases (`num_classes=16`), resolución de 1024 píxeles y 500 consultas (`num_queries=500`, `num_select=500`). Clasifica cada caja como una de estas 16 categorías: `row`, `number`, `length`, `breadth`, `depth`, `quantity`, `total`, `carry`, `rate`, `amount`, `pipe_no`, `tick`, `struck_out`, `stamp`, `signature` y `table`.

El entrenamiento se realizó sobre 4.000 páginas generadas artificialmente con 276.052 cajas etiquetadas, a resolución de 1.024 puntos, durante 5 rondas y con una tasa de aprendizaje de 1e-4. Las páginas sintéticas incluyen tablas regladas, escritura generada con trazos reales de bolígrafo, marcas de verificación, filas tachadas, sellos, firmas, papel curvado e iluminación deficiente. Los trazos de escritura proceden de NIST Special Database 19 (dominio público) y de UCI Pen-Based Recognition of Handwritten Digits (CC BY 4.0). No se empleó ninguna página real durante el entrenamiento.

## Capacidades

- Detección de objetos sobre páginas de libros de medición manuscritos, con hasta 500 cajas por página.
- Clasificación de cada caja en 16 tipos de marcas (filas, cifras, medidas, totales, tarifas, sellos, firmas, etc.).
- Salida con coordenadas, clase y puntuación de confianza por detección.
- Resolución de entrada de 1024 x 1024, redimensionada automáticamente.
- Ejecución en GPU NVIDIA o, más lenta, en CPU.
- Integración con los scripts `find.py` y la librería `rfdetr`.
- No realiza lectura de texto ni reconocimiento óptico de caracteres: esa tarea corresponde a Milaan Reader 7B.
- No dispone de soporte de tool calling, agentes, visión generalista, audio ni razonamiento multimodal más allá de la detección.

## Casos de uso

- Digitalización de libros de medición de obra pública: el modelo localiza cada fila y cada cifra manuscrita para que el lector posterior extraiga los valores sin omitir ninguna anotación.
- Extracción de tablas de medición: al detectar `table`, `row`, `length`, `breadth`, `depth` y `quantity`, permite reconstruir la estructura tabular antes de aplicar OCR.
- Control de calidad de anotaciones manuscritas: identifica marcas de verificación (`tick`), tachones (`struck_out`), sellos y firmas para verificar que las páginas han sido revisadas por el oficial de control.
- Localización de totales y arrastres: detecta `total`, `carry`, `rate` y `amount` para cuadrar sumas y precios por partida.
- Identificación de números de tubería (`pipe_no`) en descripciones de obra donde aparecen referencias como "Ch 30 to 45".
- Preprocesamiento para pipelines de OCR: al segmentar regiones de cifras y descartar las que no contienen números, reduce los errores del reconocedor posterior.
- Auditoría de documentación histórica: permite catalogar automáticamente sellos y firmas en archivos de mediciones de distintas épocas.

## Benchmarks y rendimiento

Evaluación sobre 160 páginas generadas no utilizadas en entrenamiento, tras cada ronda:

| Ronda | mAP 50-95 | mAP 50 | Precision | Recall |
|---:|---:|---:|---:|---:|
| 1 | 64,9 | 82,8 | 81,5 | 77,3 |
| 2 | 71,1 | 88,0 | 84,7 | 83,9 |
| 3 | 73,4 | 90,1 | 87,0 | 86,4 |
| 5 (versión publicada) | 77,8 | no disponible | no disponible | no disponible |

Prueba cualitativa sobre dos páginas reales no vistas:

| Métrica | Valor |
|---|---:|
| Cifras manuscritas detectadas en una caja cada una | 52 de 57 |
| Cajas que contienen exactamente una cifra | 52 de 83 |

Las 31 cajas restantes corresponden mayoritariamente a palabras situadas en columnas de números (como "RS" o "complete"). También se confundió alguna profundidad con una anchura cuando la columna de anchura estaba vacía.

## Requisitos de hardware

- Modelo de 135 MB en un único archivo `.pth`; la VRAM necesaria para inferencia no se indica en la documentación disponible.
- Ejecución en GPU NVIDIA o en CPU (más lenta, según la propia model card).
- Compatible con `rfdetr==1.14.0` y `huggingface_hub`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, al tratarse de un detector y no de un modelo de lenguaje.
- Puede ejecutarse en GPU de consumo tipo RTX, aunque el autor no especifica modelos concretos ni cifras de latencia o throughput.
- Si el entorno falla con "cuDNN version mismatch", el autor recomienda ejecutar `unset LD_LIBRARY_PATH`.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / resolución | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Milaan Finder | RF-DETR Small finetuneado, 16 clases | 1024 x 1024 | mAP 50-95 de 77,8 (sintético) | Apache 2.0 | Hugging Face |
| RF-DETR Small (Roboflow) | Detector base | 1024 x 1024 | No disponible en esta ficha | Apache 2.0 | GitHub / Hugging Face |
| Milaan Reader 7B | Modelo multimodal de lectura | no disponible | no disponible | no disponible | Hugging Face |

Nota: el modelo base RF-DETR Small no está especializado en libros de medición manuscritos, por lo que sus clases y resultados no son directamente comparables. No se dispone de datos de otros detectores de layout documental en la información suministrada.

## Limitaciones y advertencias

- Las filas tachadas son su punto débil: en la página de ejemplo detecta las cifras de la fila tachada pero no marca la fila como tachada; el pipeline usa procesamiento de imagen para resolverlo.
- Confunde otros números de la descripción (por ejemplo, "Ch 30 to 45") con números de tubería.
- En páginas reales toma palabras situadas en columnas numéricas por cifras y omite muchas marcas de verificación (en una de las dos páginas reales detectó una de más de diez).
- Omite algunos totales arrastrados.
- Está entrenado para libros de medición; en facturas, formularios u otras tablas las clases pierden sentido.
- Las fotos curvadas o inclinadas deben enderezarse antes de la inferencia.
- El mAP de 77,8 corresponde a páginas sintéticas; las páginas reales son considerablemente más difíciles, tal como reconoce el autor.
- El modelo no lee texto: requiere un lector posterior (Milaan Reader 7B) y filtros adicionales (procesamiento de imagen, descarte de cajas sin número).
- Aunque la licencia es Apache 2.0, RF-DETR Small es obra de Roboflow, que no ha creado, revisado ni respaldado este ajuste fino.
- No se han publicado datos de parámetros totales, cuantización, latencia ni throughput.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hitakshiA/Milaan-Finder
- Milaan Reader 7B: https://huggingface.co/hitakshiA/Milaan-Reader-7B
- Demo: https://milanpatram.vercel.app/
- Metodología del proyecto: https://milanpatram.vercel.app/#/research
- Repositorio de RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
