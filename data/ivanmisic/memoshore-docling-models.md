# ivanmisic/memoshore-docling-models

## Resumen

`memoshore-docling-models` es un repositorio de artefactos de inferencia (no un modelo de lenguaje generativo) publicado por el usuario ivanmisic en Hugging Face. Contiene una copia sin modificar de los assets del release `models-v1` del proyecto docling.rs: el modelo de layout documental Heron en cuantización INT8 y los modelos TableFormer en fp16 e INT8, junto con sus metadatos. El objetivo declarado es permitir la descarga de estos ficheros exactos mediante un commit fijo, ya que un asset de release de GitHub puede ser reemplazado en la misma URL.

El repositorio no entrena ni ajusta nada: es un espejo de distribución de pesos ONNX orientados a tareas de análisis de documentos (detección de layout y reconocimiento de estructura de tablas). Ocupa 0,2 GB y no incluye pesos en safetensors ni un tokenizador de lenguaje, por lo que no debe confundirse con un LLM.

Su relevancia es operativa: fija la procedencia y la reproducibilidad de los modelos que consume el pipeline de Docling en su implementación en Rust, evitando que una actualización silenciosa de un asset de GitHub rompa builds o altere resultados en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes ONNX para layout documental (Heron) y estructura de tablas (TableFormer); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión/layout, no de texto) |
| Tipos de cuantizacion | INT8 (Heron layout y TableFormer int8) y fp16 (TableFormer fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 y CDLA-Permissive-2.0 (dual, según MODELS_NOTICE.md) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El repositorio agrupa dos componentes diferenciados. Por un lado, Heron, un modelo de análisis de layout de página que en este release se distribuye en INT8; por otro, TableFormer, orientado a la detección de estructura de tablas, disponible en fp16 e INT8. Ambos se empaquetan en formato ONNX para su ejecución con runtimes compatibles, lo que facilita el despliegue en entornos sin dependencia de PyTorch.

No se proporciona en la información disponible ningún dato sobre el dataset de entrenamiento, el número de tokens o imágenes procesadas, la composición de los datos ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card indica explícitamente que ningún fichero ha sido modificado respecto al release upstream, por lo que cualquier detalle de entrenamiento habría que consultarlo en el repositorio original de docling.rs.

## Capacidades

- Detección de layout documental: identificación de regiones de página (texto, títulos, tablas, figuras) mediante el modelo Heron.
- Reconocimiento de estructura de tablas: extracción de filas, columnas y celdas con TableFormer.
- Ejecución vía ONNX Runtime, sin requerir PyTorch en el entorno de inferencia.
- Integración en pipelines de conversión de documentos a formatos estructurados (Markdown, JSON) a través de Docling.
- No soporta generación de texto, razonamiento, código, matemáticas ni tool calling: no es un modelo de lenguaje.
- No dispone de capacidades multimodales generativas ni de modo de razonamiento.

## Casos de uso

- Digitalización de facturas y albaranes: uso de TableFormer para reconstruir la estructura de tablas en documentos financieros escaneados y volcar los datos a un ERP.
- Extracción de contenido de artículos científicos: Heron segmenta secciones, figuras y tablas para generar representaciones estructuradas de PDFs académicos.
- Pipeline OCR con estructura: combinación de un motor OCR con estos modelos para preservar el orden de lectura y la jerarquía de encabezados en la conversión a Markdown.
- Procesamiento por lotes en servidores sin GPU: la variante INT8 permite ejecutar la inferencia en CPU con ONNX Runtime, adecuada para colas de conversión masiva.
- Archivística y gestión documental: clasificación y segmentación automática de expedientes escaneados antes de indexarlos en un sistema de búsqueda.
- Reproducibilidad en CI/CD: fijar el commit de este repositorio para garantizar que los tests de un pipeline de documentos usan exactamente los mismos pesos en cada ejecución.
- Despliegue en el edge: el tamaño reducido del repositorio (0,2 GB) y el formato ONNX facilitan su empaquetado en contenedores ligeros o dispositivos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de modelos de layout y tablas en INT8/fp16, el consumo es muy inferior al de un LLM y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); una RTX 3060 o superior es más que suficiente para lotes pequeños.
- CPU: la variante INT8 está pensada para ejecución en CPU; se recomienda un procesador con soporte de instrucciones AVX2 o superior.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), TensorRT y el propio pipeline de Docling en Rust.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| memoshore-docling-models (este repo) | Layout + tablas | ONNX | INT8, fp16 | Apache-2.0 + CDLA-Permissive-2.0 | Espejo con commit fijo del release de docling.rs |
| docling models-v1 (upstream) | Layout + tablas | ONNX | INT8, fp16 | Apache-2.0 + CDLA-Permissive-2.0 | Origen de los mismos ficheros; asset de GitHub reemplazable |
| LayoutLMv3 | Layout + texto | PyTorch/safetensors | fp32/fp16 | MIT | Requiere PyTorch; orientado a comprensión de documentos |
| Table Transformer (DETR) | Detección de tablas | PyTorch | fp32/fp16 | MIT | Específico de estructura de tablas, sin pipeline Rust |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a instrucciones; cualquier expectativa de chatbot o razonamiento es incorrecta.
- La model card no documenta sesgos, cobertura idiomática ni dominios de entrenamiento, por lo que no puede evaluarse su robustez fuera de documentos convencionales.
- Al ser una copia de un release upstream, la responsabilidad de mantenimiento y corrección de errores recae en el proyecto docling.rs, no en este repositorio.
- La licencia es dual (Apache-2.0 y CDLA-Permissive-2.0) y remite a MODELS_NOTICE.md; es imprescindible revisar ese aviso antes de un uso comercial, especialmente por las condiciones de la CDLA.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día: no hay evidencia de uso en producción ni de validación comunitaria.
- La atribución a los autores originales no implica su respaldo de este espejo.
- No se especifican versiones mínimas de ONNX Runtime ni compatibilidad con versiones futuras del pipeline de Docling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ivanmisic/memoshore-docling-models
- Aviso de licencias: https://huggingface.co/ivanmisic/memoshore-docling-models/blob/main/MODELS_NOTICE.md
- Release upstream de docling.rs: https://github.com/docling-project/docling.rs/releases/tag/models-v1
- Proyecto Docling: https://github.com/docling-project/docling
