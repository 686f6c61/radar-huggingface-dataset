# byte-ai-sa/ByteAI-OCR-NANO

## Resumen

ByteAI-OCR-NANO es un modelo OCR compacto orientado a documentos arabes y bilingues (arabe-ingles) desarrollado por ByteAI. Se trata de un fine-tuning de LlamaIndex OCRia-nano 1.5.0, empaquetado en formato ONNX y disenado para ejecutarse integramente en CPU sin necesidad de GPU. Su proposito es convertir PDFs, facturas escaneadas, recibos, formularios y documentos empresariales en Markdown con tablas HTML y JSON estructurado y auditable, incluyendo bounding boxes, lineas de detalle y marcas de revision.

El modelo se distribuye en dos perfiles: Full (202 MiB en ONNX) y Compact (79 MiB en ONNX INT8/hibrido), ambos sobre una base de 86 MiB. Soporta digitos arabes occidentales y arabigo-indu (0-9) y esta optimizado para documentos de la region (Arabia Saudi, Egipto, EAU). Su relevancia radica en que ofrece un rendimiento competitivo en tablas arabes impresas (86,86 % TEDS en KITAB) frente a modelos mucho mayores que requieren GPU o APIs en la nube, con una latencia mediana de 429-498 ms por pagina en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tuning de OCRia-nano 1.5.0, empaquetado en ONNX Runtime) |
| Parametros totales | No disponible (pesos: 202 MiB Full, 79 MiB Compact, 86 MiB base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP (Full) y ONNX INT8/hibrido (Compact) |
| Idiomas soportados | Arabe (digitos occidentales y arabigo-indu) e ingles |
| Licencia | Otra (ocria-nano-1) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

ByteAI-OCR-NANO parte de LlamaIndex OCRia-nano 1.5.0, un reconocedor OCR compacto que ya incluia un reconocedor RTL afinado y seis especialistas arabes. Sobre esa base, ByteAI ha realizado un fine-tuning orientado a documentos empresariales arabes y bilingues, con enfasis en facturas, formularios y tablas. El modelo se ejecuta mediante LiteParse + ONNX Runtime, lo que permite inferencia offline en CPU x86-64 Linux.

La evaluacion publicada se ha realizado integramente en CPU (cero GPU) sobre KITAB (tablas arabes), 2.010 facturas regionales no vistas (Arabia Saudi, Egipto, EAU), Bayanat (formularios y facturas saudies), 3.617 numerales arabigo-indu escaneados reales, Misraj DocOCR, tablas financieras y MDPBench. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- OCR de documentos arabes y bilingues (arabe-ingles) sobre PDF, PNG, JPG y TIFF.
- Conversion a Markdown con tablas HTML (con atributos `dir="rtl"` y `dir="ltr"`).
- Salida JSON estructurada y auditable: bounding boxes en pixeles, lineas de detalle, totales, comprobaciones aritmeticas y marcas de revision.
- Reconocimiento de digitos arabes occidentales y arabigo-indu (0-9).
- Extraccion de campos de factura: numero, fechas de emision y vencimiento, vendedor, comprador, NIF, IBAN, subtotal, impuestos y total.
- Procesamiento offline sin GPU ni conexion a la nube.
- No se documentan capacidades de tool calling, agentes, vision general, audio ni modo de razonamiento.

## Casos de uso

- Digitalizacion de facturas arabes en papel o PDF: el modelo extrae vendedor, comprador, NIF, IBAN, lineas de detalle y totales a JSON estructurado, lo que permite alimentar directamente sistemas contables sin intervencion manual.
- Automatizacion de cuentas por pagar: al generar JSON con `amount_checks` y marcas de revision, el modelo puede integrarse en flujos de aprobacion donde se validen subtotal + impuesto = total antes de registrar el asiento.
- Procesamiento de formularios y documentos saudies (Bayanat): la salida Markdown con tablas HTML facilita la revision humana y la conversion posterior a otros formatos.
- Extraccion de tablas financieras en documentos arabes: con 86,86 % TEDS en KITAB, es adecuado para pipelines que necesiten reconstruir tablas de varias columnas con alineacion RTL.
- Despliegue en entornos sin GPU: al ejecutarse en CPU x86-64 con 6 vCPU y 8 GB de RAM recomendados, encaja en servidores modestos, sucursales o entornos air-gapped donde no se permite enviar documentos a la nube.
- OCR de estados de cuenta con numerales arabigo-indu: el modelo se ha evaluado sobre 3.617 numerales reales escaneados, por lo que es util en banca y tesoreria regional.
- Revision documental con trazabilidad: los bounding boxes en pixeles del JSON permiten resaltar en la imagen original cada campo extraido, lo que sirve para auditoria y correccion asistida.

## Benchmarks y rendimiento

Evaluacion en CPU (cero GPU) sobre KITAB Arabic Tables (TEDS, mayor es mejor):

| Modelo | Tier | Tamano / pesos | Hardware | CPU pura | Velocidad tipica | KITAB TEDS |
|---|---|---|---|---|---|---|
| ByteAI-OCR-NANO (Compact) | ONNX pequeno | 79 MiB (+86 MiB base) | CPU (0 GB VRAM) | Si (offline) | 429 ms/pagina | 86,86 % |
| ByteAI-OCR-NANO (Full) | ONNX pequeno | 202 MiB (+86 MiB base) | CPU (0 GB VRAM) | Si (offline) | 498 ms/pagina | 86,63 % |
| GPT-4o | VLM frontera cerrado | Cerrado | API en la nube | No | Latencia API | 85,76 % |
| Gemini-2.0-Flash | VLM frontera cerrado | Cerrado | API en la nube | No | Latencia API | 83,08 % |
| AIN-7B | VLM abierto grande | ~14 GB (7B) | GPU >=16 GB VRAM | No | GPU | 75,94 % |
| GPT-4o-mini | VLM en la nube | Cerrado | API en la nube | No | Latencia API | 69,32 % |
| OCRia-nano 1.5.0 (stock) | ONNX pequeno | 86 MiB | CPU (0 GB VRAM) | Si (offline) | 246 ms/pagina | 68,33 % |
| Qwen2.5-VL-7B | VLM abierto grande | ~15 GB (7B) | GPU >=16 GB VRAM | No | GPU | 59,31 % |
| Qwen2-VL-7B | VLM abierto grande | ~15 GB (7B) | GPU >=16 GB VRAM | No | GPU | 57,83 % |
| Marker (Surya) | Pipeline OCR abierto | ~1,5 GB | GPU recomendada | Lento en CPU | No disponible | 50,15 % |
| Docling (EasyOCR) | Pipeline tradicional | ~200+ MB | CPU / GPU | Si | No disponible | 49,10 % |
| Img2Table (Tesseract) | OCR CPU tradicional | ~50 MB | CPU | Si | Rapido en CPU | 38,64 % |

Nota: los valores marcados con asterisco o daga en la model card corresponden a mediciones propias y a cifras de terceros respectivamente; la informacion disponible no detalla la metodologia completa de cada columna.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (ejecucion en CPU).
- GPU recomendadas: no requiere GPU; el modelo esta disenado para CPU x86-64 Linux.
- Cabe en cualquier equipo consumer: basta con 6 vCPU y 8 GB de RAM recomendados.
- Opciones de despliegue: ONNX Runtime con LiteParse; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 498 ms por factura (Full) y 429 ms por factura (Compact) en caliente sobre CPU; OCRia-nano stock reporta 246 ms por pagina.
- Almacenamiento: repositorio de 0,3 GB; pesos de 79-202 MiB segun perfil.

## Comparativa con modelos similares

| Modelo | Parametros / pesos | Contexto | Rendimiento KITAB TEDS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteAI-OCR-NANO | 79-202 MiB ONNX | No disponible | 86,86 % (Compact) / 86,63 % (Full) | ocria-nano-1 | Hugging Face, ONNX |
| OCRia-nano 1.5.0 | 86 MiB ONNX | No disponible | 68,33 % | No disponible | Hugging Face |
| Qwen2.5-VL-7B | ~15 GB | No disponible | 59,31 % | No disponible | Hugging Face |
| AIN-7B | ~14 GB | No disponible | 75,94 % | No disponible | No disponible |
| GPT-4o | Cerrado | No disponible | 85,76 % | Propietaria | API en la nube |

ByteAI-OCR-NANO supera en TEDS a OCRia-nano stock (+18,5 puntos en Compact), a Qwen2.5-VL-7B (+27,5 puntos) y a AIN-7B (+10,9 puntos), y se situa al nivel de GPT-4o (86,86 % frente a 85,76 %) sin requerir GPU ni conexion a la nube.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: como modelo OCR generativo, puede producir texto o campos inexistentes en documentos degradados; la salida JSON incluye marcas de revision y comprobaciones aritmeticas, pero se recomienda validacion humana en documentos criticos.
- Limitaciones de contexto o idioma: solo arabe e ingles; no se documentan otros idiomas. La longitud de contexto no esta disponible.
- Restricciones de licencia: la licencia es `ocria-nano-1` (categoria "other"); el uso comercial y las condiciones exactas no se detallan en la informacion disponible, por lo que deben revisarse en el archivo LICENSE del repositorio.
- Caveats para produccion: la evaluacion se ha hecho en CPU x86-64 Linux; no se documenta soporte para otros sistemas operativos o arquitecturas. El modelo esta orientado a documentos impresos arabes empresariales; su rendimiento en manuscritos o documentos fuera de dominio no esta documentado.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byte-ai-sa/ByteAI-OCR-NANO
- Modelo base: https://huggingface.co/llamaindex/OCRia-nano
- LiteParse (repositorio): https://github.com/run-llama/liteparse
- Paper de referencia citado en tags: https://arxiv.org/abs/2502.14949
