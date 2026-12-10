# mradermacher/PrismParse-35B-A3B-i1-GGUF

## Resumen

PrismParse-35B-A3B es un modelo de lenguaje y visión (VLM) especializado en OCR y parseo de documentos, desarrollado por el usuario flintglass. La versión aquí descrita es una conversión a formato GGUF realizada por mradermacher, que aplica cuantizaciones con imatrix para facilitar su despliegue en entornos con recursos limitados. El modelo resuelve el problema de extraer información estructurada de documentos complejos: tablas, facturas, fórmulas LaTeX y preguntas sobre documentos (DocVQA).

La arquitectura es un transformer de tipo mezcla de expertos (MoE), con 34.660.610.688 parámetros totales y una designación A3B que sugiere aproximadamente 3.000 millones de parámetros activos por token. Está construido sobre la base Qwen3.5, según las etiquetas del repositorio, y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia actual radica en dos factores: por un lado, la especialización vertical en parsing documental, una de las tareas con mayor demanda empresarial; por otro, la disponibilidad de cuantizaciones GGUF desde 7,6 GB hasta 28,6 GB, que permiten ejecutar un modelo de 35B en hardware de consumo con pérdida de calidad controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), base Qwen3.5 |
| Parametros totales | 34.660.610.688 (~34,7B) |
| Parametros activos | ~3B (designacion A3B, dato no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | Ingles y multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado con imatrix) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE). La nomenclatura 35B-A3B indica 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. La etiqueta `qwen3.5` en el repositorio sugiere que la arquitectura deriva de la familia Qwen3.5, aunque la model card no detalla la configuración interna de expertos, el número de capas ni la dimensión de los embeddings.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Las etiquetas del repositorio (`ocr`, `document-parsing`, `table-extraction`, `invoice-extraction`, `latex-ocr`, `docvqa`) indican un ajuste específico orientado a tareas de visión y extracción documental. La cuantización se ha realizado con imatrix, un método que calcula una matriz de importancia para preservar los pesos más relevantes en cuantizaciones agresivas.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos.
- Parseo de documentos estructurados: extracción de campos y secciones.
- Extracción de tablas a partir de imágenes o PDFs.
- Extracción de datos de facturas (invoice extraction).
- OCR de fórmulas matemáticas y conversión a LaTeX.
- Respuesta a preguntas sobre documentos (DocVQA).
- Procesamiento de entrada visual (VLM), combinando imagen y texto.
- Conversación multi-turno (etiqueta `conversational`).
- Soporte multilingüe, con ingles como idioma principal.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).

## Casos de uso

- Digitalización de facturas en un ERP: el modelo recibe la imagen de la factura y devuelve los campos estructurados (emisor, CIF, base imponible, IVA, total), eliminando plantillas de OCR posicional específicas por proveedor.
- Extracción de tablas de informes financieros: convierte tablas en imágenes de PDF a CSV o Markdown, adecuado para pipelines de análisis de datos donde el formato de origen varía entre trimestres.
- Conversión de apuntes científicos a LaTeX: el modelo reconoce fórmulas manuscritas o impresas y las transcribe a LaTeX, útil para digitalizar material académico y publicaciones.
- Atención al cliente sobre documentación: con la etiqueta `conversational`, puede responder preguntas multi-turno sobre un contrato o póliza aportada como imagen, integrado en un chatbot de soporte.
- Automatización de DocVQA en seguros: responder preguntas del tipo "¿cuál es la fecha de vencimiento de esta póliza?" directamente sobre el escaneo, reduciendo la revisión manual.
- Procesamiento por lotes en local: con la cuantización Q4_K_M (21,3 GB) puede desplegarse en una estación de trabajo con una sola GPU de 24 GB para digitalizar archivos documentales sin enviar datos a la nube.
- Preprocesado para RAG documental: extraer texto y estructura de PDFs escaneados antes de indexarlos en un sistema de recuperación aumentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia según cuantización: IQ1_S ~7,6 GB, IQ2_M ~11,8 GB, IQ3_M ~15,5 GB, IQ4_XS ~18,8 GB, Q4_K_M ~21,3 GB, Q5_K_M ~24,8 GB, Q6_K ~28,6 GB. Añadir margen para el contexto KV cache y el proyector visual.
- GPU recomendadas: A100 40/80 GB o H100 para la versión Q6_K con contexto largo; RTX 4090 (24 GB) para Q4_K_M o Q5_K_S; RTX 3090 (24 GB) equivalente.
- GPU de consumo: sí, cabe en RTX 4090/3090 con Q4_K_M; en GPUs de 16 GB solo con cuantizaciones IQ3 o inferiores, con pérdida de calidad notable.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el repo original (no cuantizado) usa transformers.
- Latencia y throughput: no disponible. Al ser MoE con ~3B activos, la velocidad por token debería ser superior a la de un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| PrismParse-35B-A3B (este) | ~34,7B (MoE, ~3B activos) | no disponible | OCR, parseo documental, DocVQA | Apache 2.0 |
| Qwen2.5-VL-32B | 32B denso | 128K (según familia) | VLM generalista | Apache 2.0 |
| InternVL2.5-38B | 38B denso | no disponible | VLM generalista | MIT |
| Pixtral-12B | 12B denso | 128K | VLM generalista | Apache 2.0 |

Los datos de los modelos comparables corresponden a sus familias publicadas; no se dispone de comparaciones directas de rendimiento con PrismParse en la información proporcionada. La ventaja diferencial de PrismParse es la especialización en parsing documental y su eficiencia MoE, que reduce el coste de inferencia frente a los VLM densos de tamaño similar.

## Limitaciones y advertencias

- No se han publicado evaluaciones independientes de sesgo ni de tasas de alucinación; en tareas de extracción documental, un campo inventado puede tener consecuencias directas en facturación o contabilidad.
- El idioma principal es el inglés; el soporte multilingüe está declarado pero no cuantificado, por lo que el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada, lo que impide planificar el procesamiento de documentos de muchas páginas sin pruebas previas.
- Las cuantizaciones por debajo de Q4 pierden calidad de forma apreciable; el propio autor advierte que IQ1 e IQ2 son "para desesperados" y que Q2_K_S es de muy baja calidad.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los datos de entrenamiento del modelo base, no detallada en la model card.
- El repositorio ocupa 371,2 GB por incluir todas las cuantizaciones; la descarga debe hacerse archivo por archivo.
- El modelo no incluye información sobre el proyector visual en las cuantizaciones (etiqueta `skip_mmproj` vacía), por lo que la capacidad de visión debe validarse con el runtime elegido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/PrismParse-35B-A3B-i1-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismParse-35B-A3B
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/PrismParse-35B-A3B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#PrismParse-35B-A3B-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Notas sobre tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
