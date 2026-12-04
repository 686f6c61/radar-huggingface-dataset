# kindlingai/Nemotron-3.5-Parse-exlr8-k4

## Resumen

Nemotron-3.5-Parse (exlr8 K4) es una cuantización de 4 bits calibrada del modelo multimodal nvidia/Nemotron-3.5-Parse, publicada por el usuario kindlingai bajo el formato propietario exlr8-v2. El modelo original es un VLM especializado en parsing de documentos: extrae texto, tablas, gráficos y estructura semántica de páginas escaneadas. Esta versión comprime el checkpoint FP32 de 2,52 GB hasta 645,92 MB, una reducción de 3,91 veces, manteniendo una paridad funcional muy alta frente a la referencia BF16.

La arquitectura combina un encoder visual NVIDIA C-RADIOv4-SO400M (27 bloques ViT, hidden size 1152, patch size 16, preprocesado NaViT rectangular dinámico de hasta 1664x2048) con un decoder causal mBART de 10 capas (d_model 1024, FFN 4096, GQA con 16 cabezas Q y 8 KV, vocabulario 72512, longitud máxima de secuencia 16384). Incluye una cabeza auxiliar MTP (multi-token prediction) de un paso que se conserva en FP32.

La relevancia de esta ficha radica en que demuestra una cuantización agresiva pero calibrada con Hessians reales sobre datos de documentos, con métricas de error held-out publicadas y verificación de paridad en tareas de OCR LaTeX, layout DocLayNet y ChartQA. Es un caso útil para quien necesite desplegar parsing documental en hardware modesto sin renunciar a la estructura semántica de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM: encoder ViT C-RADIOv4-SO400M + decoder causal mBART de 10 capas; cuantizacion trellis K4 con excepciones int4_g32 y FP8_ROW |
| Parametros totales | 630.800.504 parametros almacenados en el checkpoint base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens de secuencia maxima en el decoder; imagenes de hasta 1664x2048 px |
| Tipos de cuantizacion | exlr8-v2 (trellis K4 4-bit, int4_g32, FP8_ROW, FP32 verbatim); bitrate efectivo 8,19 bpw en disco (7,38 bpw de payload) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (39 archivos alineados a 64 KiB, con checksums XXH64 y SHA-256) |

## Arquitectura y entrenamiento

El modelo base es un VLM de parsing documental compuesto por un encoder visual C-RADIOv4-SO400M con 27 bloques ViT (hidden 1152, intermediate 4304, 16 cabezas, patch 16) que procesa imágenes con preprocesado NaViT rectangular dinámico hasta 1664x2048. El cuello adaptador incluye convoluciones 1D/2D y una proyección resumen de 2304 a 1024. El decoder es un mBART causal de 10 capas con d_model 1024, FFN 4096, GQA (16 Q / 8 KV), activación GELU y vocabulario de 72512 tokens, más una cabeza auxiliar MTP de un paso entrenada para predicción multi-token.

La cuantización exlr8-v2 se calibró con Hessians (H = suma de x^T x, acumulados en FP64 con TF32 desactivado) obtenidos mediante pases forward completos de visión a decoder sobre 2960 páginas de cinco datasets Parquet abiertos y fijados por SHA (DocLayNet-v1.2, DocumentVQA, LaTeX_OCR, ChartQA e invoices-donut-data-v1). El split held-out disjunto contiene 194 páginas completas particionadas por sha256 % 16 == 0. La asignación de formato por tensor combina 114 matrices trellis K4 (259.981.312 parámetros), 2 excepciones int4_g32 seleccionadas por menor error held-out, 55 matrices FP8_ROW (54 MLP del ViT con ancho 4304 no divisible por 128, más el embedding de vocabulario atado) y 2 matrices FP32 verbatim para la cabeza MTP. Los 337 tensores no registrados (LayerNorms, biases, convoluciones del adaptador, pos_embed, cls_token) se copian verbatim en FP32.

## Capacidades

- Parsing estructurado de documentos: extracción de texto con clases de layout semántico y bounding boxes normalizadas por contenido.
- Extracción de tablas y gráficos con salida estructurada.
- OCR de fórmulas LaTeX y texto impreso o manuscrito en páginas escaneadas.
- Procesamiento multimodal imagen-texto con preprocesado NaViT rectangular dinámico (resoluciones hasta 1664x2048).
- Predicción multi-token de un paso mediante cabeza MTP auxiliar para acelerar la generación.
- Conversacional multi-turno sobre documentos (pipeline image-text-to-text).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo extrae campos estructurados y bounding boxes normalizadas, adecuado para pipelines contables que necesitan localizar cada campo en la página además de su valor.
- Procesamiento de artículos científicos: conversión de PDFs con fórmulas a LaTeX estructurado, aprovechando la paridad del 99,22% en top-1 sobre LaTeX_OCR frente a la referencia BF16.
- Análisis de documentos financieros con gráficos: extracción de series y ejes de ChartQA con paridad del 100% en top-1 (96/96 exactos) frente a BF16, útil para informes trimestrales y dashboards escaneados.
- Comprensión de layout para RAG documental: las clases semánticas de layout y las bounding boxes permiten trocear documentos respetando secciones, tablas y figuras antes de indexar en un sistema de recuperación.
- Digitalización de formularios y documentos administrativos: el preprocesado NaViT rectangular admite páginas de proporciones variables sin recortes, útil en archivos con mezcla de A4 y formatos apaisados.
- Despliegue en edge o en CPU: con 645,92 MB en disco y bitrate efectivo de 8,19 bpw, cabe en entornos con poca VRAM o incluso en servidores sin GPU dedicada para tareas de parsing por lotes.
- Extracción de tablas en informes regulatorios: la salida estructurada con bounding boxes permite reconstruir tablas complejas y verificar su posición en la página para auditoría.

## Benchmarks y rendimiento

| Metrica | Referencia FP32 | exlr8 K4 calibrado | Delta / ratio |
|---|---:|---:|---:|
| Tamano en disco (safetensors) | 2,52 GB (2,35 GiB) | 645,92 MB (616,00 MiB) | 3,91x menor |
| Bitrate efectivo (disco / payload) | 32,00 bpw | 8,19 bpw (7,38 bpw payload) | 4,02 bpw en lineales trellis |
| Error Hessian held-out (n=170) | 0,0000 | 2,661e-4 mediana (2,654e-4 gmean) | maximo 1,932e-3 |
| Paridad LaTeX_OCR vs BF16 (top-1) | 1,0000 | 0,9922 | 94,6% top-1 |
| Paridad DocLayNet vs BF16 (top-1) | 1,0000 | 0,9961 | 99,0% top-1 |
| Paridad ChartQA vs BF16 (top-1) | 1,0000 | 0,9938 | 100,0% top-1 (96/96 exactos) |

Desglose de error held-out por grupo: vision (108 matrices, 54 trellis + 54 fp8_row) con mediana 2,011e-4 y maximo 8,726e-4; text (60 matrices, 59 trellis + 1 int4_g32) con mediana no disponible en el extracto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 645,92 MB en disco; en carga completa con activaciones y decoder a 16384 tokens se estima un rango de 2 a 4 GB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 8 GB o superior) puede alojar el modelo; para lotes grandes o contextos largos conviene RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en cualquier GPU con 6-8 GB o más; también en CPU para inferencia por lotes.
- Opciones de despliegue: la librería exlr8 es específica de este formato; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI. Para usar el modelo en esos runtimes habría que reconvertir el checkpoint o usar el modelo base nvidia/Nemotron-3.5-Parse.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Parse (exlr8 K4) | 630,8 M | 16384 tokens, imágenes 1664x2048 | openmdw-1.1 | Hugging Face (kindlingai) | Cuantización 4-bit calibrada, 645,92 MB, paridad 99-100% en tareas de referencia |
| nvidia/Nemotron-3.5-Parse (FP32) | 630,8 M | 16384 tokens, imágenes 1664x2048 | openmdw-1.1 | Hugging Face (nvidia) | Referencia completa, 2,52 GB en disco, sin pérdida de cuantización |
| Alternativas de parsing documental de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

## Limitaciones y advertencias

- La cuantización introduce un error Hessian mediano de 2,661e-4 y un máximo de 1,932e-3; en dominios muy distintos a los de calibración (documentos médicos, legales o manuscritos no vistos) la degradación puede ser mayor que la reportada.
- La calibración se hizo sobre cinco datasets concretos (DocLayNet, DocumentVQA, LaTeX_OCR, ChartQA, invoices-donut); documentos con layouts atípicos o idiomas no representados pueden sufrir pérdida de precisión.
- La licencia openmdw-1.1 impone condiciones específicas para uso comercial; conviene revisar el texto completo antes de desplegar en producción.
- El formato exlr8-v2 es propietario y requiere la librería exlr8; no hay soporte declarado en vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad.
- Los idiomas soportados no están documentados en la información disponible; no se puede garantizar cobertura multilingüe.
- No se han publicado datos de sesgos, tasas de alucinación ni evaluaciones de robustez frente a documentos adversariales.
- El repositorio tiene 24 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-02) sin validación comunitaria amplia.
- El modelo base está fijado al commit ea2e1fe486bea3e7d0d505df9bafa4ad562407a0; cambios posteriores en el upstream no están reflejados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kindlingai/Nemotron-3.5-Parse-exlr8-k4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
- Dataset DocLayNet-v1.2: https://huggingface.co/datasets/docling-project/DocLayNet-v1.2
- Dataset DocumentVQA: https://huggingface.co/datasets/HuggingFaceM4/DocumentVQA
- Dataset LaTeX_OCR: https://huggingface.co/datasets/unsloth/LaTeX_OCR
- Dataset ChartQA: https://huggingface.co/datasets/HuggingFaceM4/ChartQA
- Dataset invoices-donut-data-v1: https://huggingface.co/datasets/katanaml-org/invoices-donut-data-v1
