# NeelContractor/doclaynet-dfine-nano

## Resumen

`NeelContractor/doclaynet-dfine-nano` es un detector de objetos especializado en análisis de maquetación de documentos (document layout analysis), obtenido mediante fine-tuning de `ustc-community/dfine-nano-coco` sobre el conjunto de datos DocLayNet v1.2. Lo desarrolla el usuario NeelContractor y está pensado para un caso de uso muy concreto: detectar y clasificar los bloques estructurales de páginas PDF (texto, títulos, tablas, figuras, encabezados, pies de página, listas, fórmulas, notas al pie, leyendas y títulos de sección) dentro de un pipeline de parseo de PDF ejecutado en el navegador.

El modelo emplea la arquitectura D-FINE (DETR con distribución refinada) en su variante nano, con aproximadamente 3,75 millones de parámetros, lo que lo sitúa en el rango de detectores ultraligeros. La entrada es una imagen RGB de 1024x1024 con píxeles en rango 0-1 sin normalización, condición que permite exportar el checkpoint a ONNX en fp16 (alrededor de 8 MB) para su ejecución con WebGPU o WASM. Esta combinación de tamaño reducido, formato de entrada sencillo y exportabilidad a ONNX lo hace relevante para escenarios donde el análisis de documentos debe ejecutarse en cliente o en entornos con recursos muy limitados.

La licencia es Apache 2.0 y el modelo se publica en formato safetensors y ONNX, con 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de una publicación reciente y poco difundida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en DETR con refinamiento de distribución), variante nano |
| Parametros totales | 3.754.557 (aproximadamente 3,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | ONNX fp16 (8 MB); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en D-FINE, una familia de detectores de objetos derivada de DETR que introduce refinamiento de la distribución de las predicciones de cajas delimitadoras. La variante nano parte del checkpoint preentrenado en COCO `ustc-community/dfine-nano-coco`, con unos 3,7 millones de parámetros, y se ajusta posteriormente sobre DocLayNet v1.2, un conjunto de datos de maquetación de documentos con anotaciones de 11 clases estructurales.

La información disponible no detalla el número de tokens ni el número de épocas de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de refuerzo o destilación durante el fine-tuning. Sí se especifica que la entrada es una imagen RGB de 1024x1024 en rango 0-1 sin normalización, lo que permite exportar el modelo a ONNX fp16 con un script propio (`pdf_parser/web/export_onnx.py`) para ejecución en WebGPU/WASM.

## Capacidades

- Detección de objetos sobre páginas de documento con 11 clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Salida de cajas delimitadoras con sus etiquetas de clase correspondientes (pipeline `object-detection`).
- Entrada de imagen RGB 1024x1024 en rango 0-1 sin normalización.
- Exportación a ONNX fp16 (8 MB) para inferencia en navegador con WebGPU o WASM.
- Integración con la librería `transformers` mediante `DFineForObjectDetection`.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo, al ser un detector de objetos puro.

## Casos de uso

- Parseo de PDF en el navegador: el modelo detecta bloques de texto, títulos, tablas y figuras en una página renderizada a 1024x1024 y permite reconstruir la estructura del documento en cliente sin enviar el PDF a un servidor, gracias a su exportación ONNX fp16 de 8 MB ejecutable con WebGPU/WASM.
- Extracción de tablas en pipelines documentales: la clase Table obtiene un mAP50-95 de 0,577, lo que permite localizar regiones tabulares antes de aplicar un extractor específico de tablas (por ejemplo, un modelo de reconocimiento de tablas o un parser de celdas).
- Segmentación de documentos para OCR: al localizar regiones de Text, Title, Section-header y List-item, el modelo permite recortar cada bloque y enviarlo por separado a un motor de OCR o a un modelo de visión-lenguaje, reduciendo el coste computacional frente a procesar la página completa.
- Indexación y búsqueda de documentos escaneados: la detección de Page-header, Page-footer, Caption y Footnote permite filtrar elementos no relevantes (pies, cabeceras, leyendas) antes de construir un índice de texto o un sistema RAG sobre documentos.
- Preprocesado en aplicaciones de escritorio o móviles con recursos limitados: con 3,7 M de parámetros y 8 MB en ONNX fp16, el modelo puede ejecutarse en CPU o en GPU integrada sin necesidad de aceleradores dedicados, lo que resulta adecuado para herramientas de gestión documental en equipos de usuario.
- Detección de fórmulas y figuras en artículos científicos: las clases Formula (mAP50-95 0,295) y Picture (0,341) permiten identificar y aislar estos elementos para su posterior procesamiento con modelos especializados (reconocimiento de fórmulas o descripción de figuras).
- Análisis de maquetación en sistemas de digitalización masiva: el modelo puede formar parte de un pipeline por lotes que clasifique la estructura de miles de páginas antes de aplicar extracción de contenido, aprovechando su bajo coste de inferencia.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al conjunto de test de DocLayNet (2500 páginas):

| Metrica | Valor |
|---|---|
| mAP50-95 | 0.374 |
| mAP50 | 0.520 |

Desglose por clase (mAP50-95):

| Clase | mAP50-95 |
|---|---|
| Caption | 0.200 |
| Footnote | 0.065 |
| Formula | 0.295 |
| List-item | 0.302 |
| Page-footer | 0.593 |
| Page-header | 0.504 |
| Picture | 0.341 |
| Section-header | 0.436 |
| Table | 0.577 |
| Text | 0.649 |
| Title | 0.150 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 y del orden de unos pocos cientos de MB en fp16, dado que el modelo tiene 3,7 M de parámetros y procesa una única imagen de 1024x1024.
- GPU recomendadas: no se especifican; por su tamaño, cualquier GPU consumer es suficiente, incluidas RTX 3060, RTX 4060 o RTX 4090, así como GPU integradas.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: `transformers` con `DFineForObjectDetection`, ONNX Runtime (WebGPU/WASM en navegador o en servidor) y, en general, cualquier runtime compatible con ONNX. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, el modelo parte de `ustc-community/dfine-nano-coco` (misma arquitectura y tamaño, preentrenado en COCO) y se especializa en DocLayNet v1.2; otros detectores de maquetación de documentos de la familia D-FINE o DETR con tamaños superiores (small, medium, large) no están documentados en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeelContractor/doclaynet-dfine-nano | 3,7 M | no aplica | mAP50-95 0.374 en DocLayNet test | Apache 2.0 | Hugging Face |
| ustc-community/dfine-nano-coco | 3,7 M | no aplica | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros detectores de layout | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento es muy desigual entre clases: Footnote (0,065) y Title (0,150) presentan valores muy bajos, lo que limita su uso fiable para detectar notas al pie y títulos.
- Riesgo de alucinación en detección: como todo detector, puede producir cajas falsas positivas o etiquetas incorrectas, especialmente en clases con bajo mAP.
- El modelo está entrenado específicamente sobre DocLayNet v1.2; su generalización a otros dominios documentales (formularios, facturas, documentos manuscritos) no está documentada.
- No se documentan sesgos conocidos ni evaluación por subgrupos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `ustc-community/dfine-nano-coco` tiene una licencia no especificada en la información proporcionada; conviene verificar la licencia del modelo base antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia de validación por parte de la comunidad.
- No se documentan requisitos de normalización de entrada más allá de la escala 0-1 sin normalización; usar otra escala puede degradar el rendimiento.
- No se documenta soporte multilingüe ni de texto, al ser un modelo de visión puro.

## Enlaces

- Hugging Face: https://huggingface.co/NeelContractor/doclaynet-dfine-nano
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Dataset: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
