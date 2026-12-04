# flintglass/PrismParse-8B

## Resumen

PrismParse-8B es un modelo de lenguaje y visión (VLM) especializado en el parseo estructurado de documentos, desarrollado por flintglass. Se trata de un ajuste fino de parámetros completos (full-parameter fine-tuning) del modelo base Qwen/Qwen3-VL-8B-Instruct, orientado a la extracción de información estructurada de recibos, facturas, tablas científicas, fórmulas LaTeX y documentos escaneados en general. El modelo resuelve el problema de convertir imágenes de documentos en salidas estructuradas estrictas (JSON, HTML, LaTeX) con alta fidelidad.

El modelo cuenta con 8.767.123.696 parámetros totales y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones. Su entrenamiento se realizó sobre un corpus de 43.895 muestras de seis dominios de parseo documental, con evaluación sobre 2.244 imágenes estrictamente reservadas (sin solapamiento con el entrenamiento).

La relevancia de este modelo radica en la mejora sustancial que introduce frente a su base: un incremento medio de +38,05 puntos en cinco benchmarks de parseo documental, con mejoras especialmente marcadas en extracción de recibos (+86,97 puntos de Field F1) y facturas (+87,73 puntos). Está pensado para pipelines de automatización documental, RAG sobre documentos y digitalización de archivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-language model |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M, Q6_K, Q8_0 con mmproj-F16 (repositorio separado) |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3-VL, un transformer multimodal que procesa entradas de imagen y texto para generar texto. El ajuste fino se realizó con parámetros completos en precisión BF16 mediante ZeRO-1 DDP, durante 2 épocas, con enmascaramiento de pérdida exclusivo en el turno del asistente (assistant-only loss masking). La mejor pérdida de validación alcanzada fue de 0,0662.

El corpus de entrenamiento consta de 43.895 muestras repartidas en seis dominios: recibos (CORD), facturas, tablas HTML científicas (PubTabNet), fórmulas LaTeX impresas y manuscritas, VQA documental y OCR de página completa. Todas las fuentes son estrictamente permisivas y compatibles con uso comercial, y no existe solapamiento con las 2.244 imágenes de evaluación reservadas. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Extracción de información estructurada en JSON estricto a partir de imágenes de recibos y facturas.
- Parseo de tablas a HTML con alta fidelidad de celdas (Cell F1 y 1-NED).
- Reconocimiento de fórmulas matemáticas en LaTeX, tanto impresas como manuscritas.
- VQA documental (respuesta a preguntas sobre el contenido de documentos).
- OCR de página completa.
- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Capacidades multilingües (etiqueta multilingual, aunque el entrenamiento se centra en inglés).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo de razonamiento (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Automatización de cuentas por pagar: el modelo extrae líneas de detalle, subtotales, impuestos y totales de facturas en JSON estricto (90,70% Field F1), integrándose en flujos de ERP para registro contable sin intervención manual.
- Digitalización de tickets y recibos: procesa imágenes de recibos (CORD) con 90,19% Field F1 y 100% de JSON válido, apto para sistemas de reembolso de gastos o conciliación de tarjetas.
- Extracción de tablas de artículos científicos: convierte tablas de PDFs a HTML (85,37% Cell F1, 93,09% 1-NED), útil para bases de datos de literatura científica y revisiones sistemáticas.
- Conversión de fórmulas a LaTeX: transcribe fórmulas impresas y manuscritas (94,95% 1-NED, 56,51% Exact Match) para digitalización de apuntes, libros de texto o artículos matemáticos.
- Pipelines RAG sobre documentos escaneados: al producir salidas estructuradas y JSON válido, el modelo alimenta índices vectoriales con metadatos limpios, mejorando la recuperación en asistentes documentales.
- VQA documental para atención al cliente: responde preguntas sobre el contenido de documentos (91,60% ANLS en DocVQA), adecuado para chatbots que resuelven dudas sobre facturas o contratos.
- Auditoría y validación de documentos: la alta tasa de JSON válido (100%) permite validación automática de esquemas en producción sin post-procesado complejo.

## Benchmarks y rendimiento

Evaluación determinista (do_sample=False) sobre 2.244 imágenes reservadas:

| Modelo | CORD Receipts (Field F1) | Invoices (Field F1) | PubTabNet (Cell F1 / 1-NED) | LaTeX OCR (1-NED / Exact) | DocVQA (ANLS) | Media 5 benchmarks |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3-VL-8B-Instruct (base) | 3,22% | 2,97% | 76,42% / 73,00% | 86,36% / 27,64% | 93,56% | 52,51% |
| PrismParse-8B | 90,19% | 90,70% | 85,37% / 93,09% | 94,95% / 56,51% | 91,60% | 90,56% |
| Delta vs base | +86,97 | +87,73 | +8,95 / +20,09 | +8,59 / +28,87 | -1,96 | +38,05 |

Desglose LaTeX:
- Fórmulas impresas (500 imágenes): 95,42% 1-NED, Exact Match 55,20% (desde 24,00%).
- Fórmulas manuscritas (68 imágenes): 91,48% 1-NED, Exact Match 66,18% (desde 54,41%).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para pesos, más memoria para activaciones y caché KV; se recomienda al menos 24 GB.
- En cuantización GGUF Q4_K_M: aproximadamente 5-6 GB de pesos, más el proyector multimodal (mmproj-F16); cabe en GPUs de consumo de 8-12 GB.
- GPUs recomendadas: A100 (40/80 GB), H100, L40S para BF16; RTX 4090 (24 GB) para BF16 ajustado; RTX 3090/4080 o superiores para cuantizaciones GGUF.
- Cabe en GPU de consumo: sí, mediante GGUF Q4_K_M, Q6_K o Q8_0 en GPUs con 8-16 GB de VRAM.
- Opciones de despliegue: transformers (código de ejemplo incluido), llama.cpp/Ollama mediante los GGUF publicados; vLLM y TGI no confirmados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Media 5 benchmarks | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| PrismParse-8B | 8,77B | No disponible | 90,56% | Apache-2.0 | Hugging Face + GGUF |
| PrismParse-9B | No disponible | No disponible | 91,16% | No disponible | Hugging Face |
| PrismParse-4B | No disponible | No disponible | 90,05% | No disponible | Hugging Face |
| PrismParse-2B | No disponible | No disponible | 88,44% | No disponible | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | No disponible | No disponible | 52,51% | Apache-2.0 | Hugging Face |

La familia PrismParse ofrece variantes de 2B, 4B, 8B y 9B con rendimiento creciente (88,44% a 91,16% de media). El salto de 8B a 9B es de solo +0,60 puntos, mientras que 8B supera a 4B en +0,51 puntos. No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3-VL, puede heredar sesgos del modelo base.
- Riesgo de alucinación: presente en cualquier VLM; en extracción estructurada puede inventar campos o valores si la imagen es de baja calidad, aunque la tasa de JSON válido reportada es del 100% en los benchmarks.
- DocVQA empeora ligeramente frente al base (-1,96 puntos ANLS), por lo que para VQA documental general podría ser preferible el modelo original.
- Limitaciones de idioma: el entrenamiento se centra en inglés; el soporte multilingüe no está cuantificado.
- Longitud de contexto no especificada: conviene verificar en la documentación de Qwen3-VL antes de desplegar con documentos muy extensos.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, pero se recomienda revisar las condiciones de los datasets de entrenamiento citados (CORD, PubTabNet) por si imponen obligaciones de atribución.
- El modelo está especializado en parseo documental; su rendimiento en tareas generales de conversación o razonamiento no se ha evaluado en la información disponible.
- Fecha de creación del repositorio (2026-12-02) y bajo número de descargas (7) sugieren un modelo reciente con validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismParse-8B
- GGUF cuantizado: https://huggingface.co/flintglass/PrismParse-8B-GGUF
- Variante 2B: https://huggingface.co/flintglass/PrismParse-2B
- Variante 4B: https://huggingface.co/flintglass/PrismParse-4B
- Variante 9B: https://huggingface.co/flintglass/PrismParse-9B
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
