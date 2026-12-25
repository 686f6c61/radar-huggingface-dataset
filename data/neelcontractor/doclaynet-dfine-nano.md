# NeelContractor/doclaynet-dfine-nano

## Resumen

`NeelContractor/doclaynet-dfine-nano` es un detector de objetos especializado en análisis de maquetación de documentos (document layout analysis), desarrollado por el usuario NeelContractor a partir del modelo base `ustc-community/dfine-nano-coco`, que pertenece a la familia D-FINE (Distributed Fine-grained Distribution Refinement) del grupo USTC. El modelo se ha reentrenado sobre el conjunto de datos DocLayNet v1.2 para detectar once categorías de elementos estructurales en páginas de documentos, como tablas, texto, títulos, encabezados, imágenes o notas al pie.

Con 3,75 millones de parámetros y un tamaño de repositorio de 0,1 GB, el modelo está pensado para escenarios de inferencia en el navegador mediante exportación a ONNX en fp16 (8 MB, compatible con WebGPU y WASM). Esta combinación de tamaño reducido y licencia Apache 2.0 lo hace relevante para pipelines de extracción de documentos en producción, por ejemplo en parsers de PDF que necesitan identificar bloques de contenido sin depender de GPU dedicada.

El punto de partida declarado es una demostración de parser de PDF en navegador, y el modelo se publica con los pesos en safetensors y una exportación ONNX documentada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector de objetos basado en DETR con refinado distribuido de distribuciones de cajas); backbone y detalles exactos no disponibles |
| Parametros totales | 3.754.557 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión para detección de objetos); resolución de entrada 1024x1024 RGB en rango 0-1 sin normalización |
| Tipos de cuantizacion | FP16 en la exportación ONNX indicada (`layout_fp16.onnx`); no se documentan otras cuantizaciones (INT8, etc.) |
| Idiomas soportados | no disponibles (las etiquetas son en inglés y elmodelo no procesa texto de forma directa, sino maquetación visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (transformers, onnx) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia D-FINE, una arquitectura de detección de objetos derivada de la línea DETR que introduce refinado fino de las distribuciones de localización de las cajas delimitadoras en lugar de las regresiones directas habituales. El punto de partida es `ustc-community/dfine-nano-coco`, un modelo nano preentrenado en COCO con aproximadamente 3,7 millones de parámetros.

El ajuste fino se ha realizado sobre el conjunto `docling-project/DocLayNet-v1.2`, un corpus de páginas de documentos anotadas con once clases de maquetación. El autor no detalla el número de épocas, el régimen de datos de aumento, la composición exacta del dataset ni si hubo técnicas de alineación adicionales; no se documenta RLHF ni DPO, ya que se trata de un modelo de detección y no de un modelo generativo. La innovación técnica destacable en este caso es la exportación a ONNX en fp16 (8 MB) para inferencia en navegador con WebGPU y WASM, documentada en el repositorio del autor.

## Capacidades

- Detección de maquetación de documentos en once clases: Caption, Footnote, Formula, List-item, Page-footer, Page-header, Picture, Section-header, Table, Text y Title.
- Localización con cajas delimitadoras sobre imágenes de página completa a resolución 1024x1024.
- Inferencia en navegador mediante exportación ONNX fp16 con WebGPU/WASM.
- Integración con la librería `transformers` mediante la clase `DFineForObjectDetection`.
- No dispone de generación de texto, razonamiento conversacional, tool calling, capacidades de agentes ni procesamiento de audio. No se documentan capacidades multilingües específicas.
- Soporte de entrada en rango [0,1] sin normalización de RGB, lo que simplifica la integración preliminar.

## Casos de uso

- Análisis de maquetación en parsers de PDF: el modelo segmenta cada página en bloques de texto, tablas, imágenes, títulos y encabezados antes de extraer contenido. Es adecuado por sus once clases específicas de DocLayNet y su tamaño reducido.
- Extracción de tablas en facturas y estados financieros: la clase Table obtiene un mAP50-95 de 0,659, la segunda más alta del modelo, por lo que puede localizarse de forma fiable antes de aplicar un OCR estructural.
- Extracción de contenido de artículos científicos: las clases Title, Section-header y Caption permiten reconstruir la jerarquía del documento para indización.
- Procesamiento en cliente (navegador) de documentos confidenciales: la exportación ONNX de 8 MB funciona con WebGPU/WASM, de modo que el análisis se realiza en el dispositivo del usuario sin enviar el PDF a un servidor.
- Preprocesado en pipelines de digitalización masiva: el modelo sirve como primera etapa para separar bloques antes de aplicar OCR y clasificación, con coste computacional bajo.
- Indexación de archivos documentales: la detección de Page-header, Page-footer y Text permite eliminar elementos repetitivos y quedarse con el cuerpo de cada documento.
- Clasificación previa a RAG documental: los bloques detectados pueden etiquetarse y almacenarse como fragmentos independientes con su tipo, lo que mejora la recuperación.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de DocLayNet (2500 páginas):

| Metrica | Valor |
|---|---|
| mAP50-95 | 0.463 |
| mAP50 | 0.625 |

Desglose por clase (mAP50-95):

| Clase | mAP50-95 |
|---|---|
| Text | 0.703 |
| Table | 0.659 |
| Page-footer | 0.589 |
| Page-header | 0.577 |
| Section-header | 0.496 |
| List-item | 0.445 |
| Picture | 0.415 |
| Formula | 0.399 |
| Title | 0.337 |
| Caption | 0.281 |
| Footnote | 0.190 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 3,75 millones de parámetros, la inferencia en fp32 requiere aproximadamente 15 MB de pesos más el buffer de activaciones; en fp16 el peso es inferior a 10 MB.
- GPU recomendadas: funciona en cualquier GPU, incluida la integrada. Para lotes grandes en servidor se pueden usar A100, H100 o RTX 4090, aunque no son necesarias.
- Compatible con GPU de consumo: sí, desde GPUs integradas hasta RTX 3060 en adelante funcionan sin problema. El modelo está diseñado también para ejecutarse en CPU y en navegador.
- Opciones de despliegue: `transformers` con `DFineForObjectDetection`, ONNX Runtime (incluido WebGPU/WASM), y exportación a ONNX documentada en el repositorio del autor. No se menciona soporte específico con vLLM, llama.cpp o TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que la exportación ONNX de 8 MB está pensada para WebGPU/WASM sin ofrecer cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeelContractor/doclaynet-dfine-nano | 3,75 M | 1024x1024 RGB | mAP50-95 0.463 en DocLayNet | Apache 2.0 | Hugging Face |
| ustc-community/dfine-nano-coco | ~3,7 M | imagen RGB (COCO) | orientado a objetos COCO, no maquetación documental | no disponible en la información | Hugging Face |
| Modelos de maquetación de DocLayNet (p. ej. layout-detection de docling) | no disponible en la información proporcionada | imagen de página | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para una comparativa cuantitativa con alternativas específicas de análisis de maquetación.

## Limitaciones y advertencias

- El autor no documenta sesgos ni análisis de errores raciales, de género o de dominio. Al tratarse de un modelo entrenado sobre DocLayNet, su sesgo estará condicionado por los tipos de documentos y la distribución del corpus de origen.
- Riesgo de alucinación en el sentido de detecciones espurias: el mAP50-95 de 0,463 y el mAP50 de 0,625 indican una precisión moderada; las clases Footnote (0,190), Caption (0,281) y Title (0,337) muestran un rendimiento bajo y son propensas a fallos.
- No se documenta el idioma de los documentos de entrenamiento ni la cobertura geográfica; aplica solo la resolución de entrada 1024x1024 y el preprocesado 0-1 sin normalización.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación, con las obligaciones habituales de preservar avisos de copyright y licencia.
- El modelo está orientado a maquetación de documentos en inglés por las etiquetas de DocLayNet, pero no procesa texto de forma directa; la calidad del análisis de idioma dependerá de las herramientas de OCR posteriores.
- No hay evidencia de que el modelo soporte otro tipo de imágenes (fotografías, escaneados con alto grado de curvatura o degradación) fuera de las páginas de DocLayNet.
- Para producción conviene validar el modelo en un conjunto de documentos propio antes de desplegarlo, especialmente en clases con rendimiento por debajo de 0,3.

## Enlaces

- Hugging Face: https://huggingface.co/NeelContractor/doclaynet-dfine-nano
- Modelo base: https://huggingface.co/ustc-community/dfine-nano-coco
- Dataset: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Repositorio de documentación del autor (parsers y scripts de exportación): no disponible en la información proporcionada como URL absoluta; el README menciona las rutas `pdf_parser/web/export_onnx.py` y `pdf_parser/web/check_onnx.py`.
