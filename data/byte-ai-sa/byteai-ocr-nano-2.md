# byte-ai-sa/byteai-ocr-nano

## Resumen

ByteAI-OCR-NANO es un modelo OCR compacto orientado a CPU, desarrollado por ByteAI como un fine-tuning de LlamaIndex OCRia-nano 1.5.0 y distribuido en formato ONNX. Su proposito principal es convertir documentos empresariales arabes y bilingues (arabe-ingles) —facturas, recibos, formularios y PDFs escaneados— en Markdown con tablas HTML y JSON estructurado y auditable, incluyendo cajas delimitadoras (bounding boxes) y trazas de revision.

El modelo resuelve un problema concreto: la mayoria de los OCR arabes de alto rendimiento requieren APIs en la nube (GPT-4o, Gemini) o GPUs NVIDIA de 12-16 GB o superiores (Qwen2.5-VL-7B, AIN-7B). ByteAI-OCR-NANO funciona completamente en local sobre CPU x86-64 sin GPU, con un peso de 202 MiB en perfil Full o 79 MiB en perfil Compact (INT8/hibrido), y una latencia mediana de 429-498 ms por factura en caliente.

Es relevante ahora porque cubre el nicho de procesamiento documental arabe offline en entornos con recursos limitados (servidores sin GPU, edge computing, cumplimiento de privacidad de datos) con una calidad competitiva frente a modelos mucho mayores: alcanza un 86,86% de TEDS en tablas arabes de KITAB, por encima de GPT-4o (85,76%) y muy por encima de Qwen2.5-VL-7B (59,31%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de OCRia-nano 1.5.0, exportado a ONNX Runtime) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Full (ONNX) y Compact (INT8/hibrido ONNX) |
| Idiomas soportados | Arabe (digitos occidentales y arabigo-indu ٠–٩) e ingles |
| Licencia | ocria-nano-1 (licencia personalizada, "other") |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,3 GB |
| Entrada | PDF, PNG, JPG, TIFF |
| Salida | Markdown con tablas HTML (*.md) y JSON estructurado con cajas de pixeles y traza de auditoria (*.json) |
| Hardware minimo | CPU Linux x86-64 (recomendado 6 vCPU / 8 GB RAM, 0 GB VRAM) |
| Version | byteai-ocr-nano-v1 (arabic-documents-2) |

## Arquitectura y entrenamiento

ByteAI-OCR-NANO es un fine-tuning de LlamaIndex OCRia-nano 1.5.0, un modelo OCR pequeno (86 MiB de pesos base) que ejecuta sobre ONNX Runtime y se integra con el pipeline LiteParse de LlamaIndex. El autor indica que el fine-tuning incluye un reconocedor RTL ajustado y seis especialistas arabes, aunque no se detalla la arquitectura interna del backbone ni el numero exacto de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona evaluaciones sobre KITAB (tablas arabes), 2.010 facturas regionales no vistas (Arabia Saudi, Egipto, EAU), formularios y facturas Bayanat de Arabia Saudi, 3.617 numerales arabigo-indu escaneados reales, Misraj DocOCR y tablas financieras, y MDPBench, lo que sugiere un entrenamiento orientado a documentos empresariales arabes regionales. No se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- OCR de documentos en arabe e ingles: PDFs, facturas, recibos, formularios y documentos empresariales escaneados.
- Conversion a Markdown con tablas HTML (etiquetas `dir="rtl"` y `dir="ltr"` segun corresponda).
- Generacion de JSON estructurado y auditable con campos como numero de factura, fechas, vendedor, comprador, totales y line_items.
- Extraccion de cajas delimitadoras (bounding boxes) en pixeles y traza de auditoria con flags de revision.
- Manejo de digitos arabigo-indu (٠–٩) y occidentales.
- Verificacion aritmetica basica: el JSON incluye comprobaciones como `amount_checks.subtotal_plus_tax: "matched"`.
- Ejecucion completamente offline en CPU, sin GPU ni API en la nube.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking mode).

## Casos de uso

- **Procesamiento de facturas arabes en produccion**: el modelo extrae numero de factura, partes, lineas de detalle y totales a JSON estructurado con verificacion aritmetica, lo que permite integrarlo en pipelines de contabilidad automatica sin GPU y con latencia subsegundo (429-498 ms por pagina).
- **Digitalizacion de archivos historicos sin GPU**: al ejecutarse en CPU x86-64 con 8 GB de RAM, es adecuado para digitalizar lotes de PDFs escaneados en servidores sin acelerador grafico o en entornos edge.
- **Cumplimiento de privacidad de datos**: al funcionar completamente offline, evita enviar documentos financieros sensibles a APIs en la nube, lo que encaja con requisitos regulatorios de sectores bancarios o gubernamentales en la region arabe.
- **Extraccion de tablas financieras**: su rendimiento en KITAB (86,86% TEDS) lo hace util para convertir estados financieros y tablas de facturas en HTML estructurado que luego se procesa con herramientas de analisis.
- **Automatizacion de cuentas por pagar**: el JSON con line_items, totales y flags de revision permite construir flujos de aprobacion con intervencion humana solo en los casos marcados para revision.
- **Procesamiento de formularios y documentos bilingues**: al soportar arabe e ingles, sirve para documentos comerciales mixtos (facturas de exportacion, contratos bilingues) frecuentes en el Golfo.
- **Integracion en pipelines LiteParse**: al estar disenado para LiteParse + ONNX Runtime, se puede desplegar como componente de un pipeline de parsing documental existente.

## Benchmarks y rendimiento

Evaluado integramente en CPU (sin GPU) segun la model card. La metrica principal es TEDS (↑) en tablas arabes de KITAB.

| Modelo | Categoria | Tamano / pesos | Hardware | Solo CPU | Velocidad tipica | KITAB Arabic Tables (TEDS ↑) |
|---|---|---|---:|---|---|---:|
| ByteAI-OCR-NANO (Compact) | ONNX pequeno | 79 MiB (+86 MiB base) | CPU (0 GB VRAM) | Si (offline) | 429 ms/pagina | 86,86% |
| ByteAI-OCR-NANO (Full) | ONNX pequeno | 202 MiB (+86 MiB base) | CPU (0 GB VRAM) | Si (offline) | 498 ms/pagina | 86,63% |
| GPT-4o | VLM cloud frontier | Cerrado | API cloud | No (cloud) | Latencia API | 85,76% |
| Gemini-2.0-Flash | VLM cloud frontier | Cerrado | API cloud | No (cloud) | Latencia API | 83,08% |
| AIN-7B | VLM abierto grande | ~14 GB (7B) | GPU >=16 GB VRAM | No | GPU | 75,94% |
| GPT-4o-mini | VLM cloud | Cerrado | API cloud | No (cloud) | Latencia API | 69,32% |
| OCRia-nano 1.5.0 (stock) | ONNX pequeno | 86 MiB | CPU (0 GB VRAM) | Si (offline) | 246 ms/pagina | 68,33% |
| Qwen2.5-VL-7B | VLM abierto grande | ~15 GB (7B) | GPU >=16 GB VRAM | No | GPU | 59,31% |
| Qwen2-VL-7B | VLM abierto grande | ~15 GB (7B) | GPU >=16 GB VRAM | No | GPU | 57,83% |
| Marker (Surya) | Pipeline OCR abierto | ~1,5 GB | GPU recomendada | Lento en CPU | No disponible | 50,15% |
| Docling (EasyOCR) | Pipeline tradicional | ~200+ MB | CPU / GPU | Si | No disponible | 49,10% |
| Img2Table (Tesseract) | OCR CPU tradicional | ~50 MB | CPU | Si | Rapido en CPU | 38,64% |

Nota: los valores marcados con asterisco o daga en la model card corresponden a evaluaciones propias del autor y a resultados de terceros respectivamente; la informacion disponible no detalla la metodologia completa de cada medicion.

## Requisitos de hardware

- **VRAM**: 0 GB. El modelo se ejecuta exclusivamente en CPU.
- **CPU y RAM recomendados**: Linux x86-64, 6 vCPU y 8 GB de RAM segun la model card.
- **GPU**: no requiere GPU. No se mencionan GPU recomendadas porque el modelo no las usa.
- **Cabe en consumer**: si, en cualquier equipo con CPU x86-64 y 8 GB de RAM; el perfil Compact (79 MiB) reduce aun mas el consumo.
- **Opciones de despliegue**: ONNX Runtime con el pipeline LiteParse de LlamaIndex. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican al formato ONNX de OCR).
- **Latencia y throughput**: mediana de 429 ms por factura (Compact) y 498 ms (Full) en caliente sobre CPU; el stock OCRia-nano 1.5.0 tarda 246 ms por pagina.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Rendimiento KITAB (TEDS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteAI-OCR-NANO | 79-202 MiB ONNX | No disponible | 86,86% (Compact) / 86,63% (Full) | ocria-nano-1 | Hugging Face (ONNX) |
| OCRia-nano 1.5.0 (base) | 86 MiB | No disponible | 68,33% | ocria-nano-1 | Hugging Face |
| Qwen2.5-VL-7B | ~15 GB (7B) | No disponible en la informacion | 59,31% | No disponible en la informacion | Abierto |
| AIN-7B | ~14 GB (7B) | No disponible en la informacion | 75,94% | No disponible en la informacion | Abierto |
| GPT-4o | Cerrado | No disponible en la informacion | 85,76% | Propietaria | API cloud |

La comparativa muestra que ByteAI-OCR-NANO supera en TEDS a modelos 7B abiertos y a GPT-4o en tablas arabes, con un coste de hardware drasticamente menor (CPU frente a GPU de 16 GB o API cloud). Frente a su modelo base OCRia-nano 1.5.0, el fine-tuning mejora el TEDS de 68,33% a 86,86% a costa de aumentar el peso de 86 MiB a 79-202 MiB y la latencia de 246 ms a 429-498 ms.

## Limitaciones y advertencias

- **Licencia personalizada**: la licencia `ocria-nano-1` es una licencia "other" cuyo texto completo esta en el archivo LICENSE del repositorio; es imprescindible revisarla antes de cualquier uso comercial, ya que las condiciones no se detallan en la model card.
- **Idiomas limitados**: solo arabe e ingles; no hay soporte declarado para otros idiomas.
- **Dominio acotado**: el modelo esta especializado en documentos empresariales (facturas, recibos, formularios, tablas); su rendimiento en texto manuscrito, documentos historicos o layouts no empresariales no esta documentado.
- **Riesgo de alucinacion en OCR**: como todo modelo OCR generativo, puede producir texto plausible pero incorrecto en documentos degradados; la model card mitiga esto parcialmente con flags de revision y comprobaciones aritmeticas, pero no elimina el riesgo.
- **Dependencia de LiteParse y ONNX Runtime**: el despliegue esta ligado al pipeline LiteParse y a ONNX Runtime; no se ofrece integracion con otros frameworks de inferencia.
- **Sin datos de parametros ni contexto**: no se publican el numero de parametros ni la longitud de contexto, lo que dificulta estimar limites teoricos.
- **Evaluacion parcialmente propia**: varios resultados de la tabla comparativa proceden del propio autor del modelo; conviene validar en el dominio concreto de uso antes de adoptarlo en produccion.
- **Solo Linux x86-64**: no se menciona soporte para ARM, macOS ni Windows.

## Enlaces

- Hugging Face: https://huggingface.co/byte-ai-sa/byteai-ocr-nano
- Modelo base (LlamaIndex OCRia-nano): https://huggingface.co/llamaindex/OCRia-nano
- LiteParse (repositorio): https://github.com/run-llama/liteparse
- Paper referenciado en los tags (arXiv:2502.14949): https://arxiv.org/abs/2502.14949
