# byte-ai-sa/ByteAI-OCR-NANO

## Resumen

ByteAI-OCR-NANO es un modelo de OCR documental especializado en arabe y en documentos bilingues arabe-ingles, desarrollado por ByteAI (byte-ai-sa) como un fine-tune de LlamaIndex OCRia-nano 1.5.0. La version 3.1 se presenta como un sistema "CPU-first": un reconocedor ONNX servido con LiteParse y ONNX Runtime que no necesita GPU (0 GB de VRAM) y que, segun el autor, procesa una factura en unos 386-486 ms en caliente sobre CPU.

El modelo resuelve la extraccion de texto y estructura de documentos arabes complejos —facturas, tablas, formularios, escritura manuscrita y documentos historicos o escaneados— devolviendo Markdown semantico con tablas HTML y JSON estructurado con cajas de pixeles, regiones de layout y traza de auditoria. Incluye modulos ONNX adicionales en CPU para analisis de layout (PP-DocLayoutV4), recuperacion de estructura de tablas (SLANet_plus) y un especialista enroutado de escritura manuscrita arabe (handwriting.onnx).

Su relevancia actual radica en que la mayoria de los OCR arabes comparables requieren omodelos de vision-lenguaje de 7B o mas con 12-16 GB de VRAM o APIs en la nube, mientras que este modelo opera completamente offline en Linux x86-64 con 6 vCPU y 8 GB de RAM, algo critico para entornos de documento sensible o despliegue en produccion con restricciones de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocedor composite ONNX fine-tuned desde llamaindex/OCRia-nano 1.5.0 (Model Soup de 110 tensores); pipeline LiteParse + ONNX Runtime con modulos de layout (PP-DocLayoutV4), tablas (SLANet_plus) y handwriting |
| Parametros totales | Pesos: 202 MiB (Full ONNX), 78 MiB (Compact INT8), 164 MiB (modulos layout/table/handwriting) + 86 MiB base; numero de parametros no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (variante Compact) y Full en precision completa ONNX |
| Idiomas soportados | Arabe (impreso, con diacriticos y manuscrito cursivo; digitos occidentales y arabico-indicos ٠–٩) e ingles |
| Licencia | Other (custom: ocria-nano-1, ver LICENSE del repositorio) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

ByteAI-OCR-NANO v3.1 es un fine-tune de llamaindex/OCRia-nano 1.5.0 (el enlace apunta al paper arXiv:2502.14949), construido como un Model Soup de espacio de pesos de 110 tensores que fusiona dos reconocedores arabe entrenados sobre A100 por el autor: uno general de documentos y otro de documentos comerciales y financieros. Sobre el reconocedor RTL se anaden seis especialistas arabes y un conjunto "Plan B" de modulos ONNX ejecutables en CPU pura para layout, tablas y handwriting.

El pipeline usa LiteParse (run-llama/liteparse) y ONNX Runtime. La inferencia acepta PDF, PNG, JPG y TIFF y produce Markdown semantico con tablas HTML y un JSON estructurado con cajas de pixeles, regiones de layout, estilos visuales (negrita/subrayado detectados) y traza de auditoria. Segun el autor, v3.1 mejora ArabicDocBench de 52.1 a 59.7 (63.7 en paginas Hard) respecto a la iteracion anterior.

## Capacidades

- OCR de documentos arabes impresos, con diacriticos y manuscritos cursivos; soporte de digitos arabico-indicos.
- OCR bilingue arabe-ingles en un mismo documento.
- Recuperacion de estructura de tablas en HTML (medicion TEDS en KITAB).
- Analisis de layout documental (PP-DocLayoutV4) en ONNX puro CPU.
- Salida dual: Markdown semantico + JSON estructurado con cajas de pixeles y traza de auditoria.
- Deteccion visual de negrita y subrayado.
- Parseo de facturas (numero, fechas, vendedor, comprador, IVA, IBAN, line items, validaciones aritmeticas).
- Entrada de PDF, PNG, JPG y TIFF.
- Ejecucion 100% offline en CPU (sin GPU, 0 GB de VRAM).
- No disponible: tool calling, agentes, razonamiento multi-paso, vision generativa, audio.

## Casos de uso

- Automatizacion de cuentas a pagar en empresas del Golfo: el modelo extrae de facturas arabes numero, fechas, vendedor, comprador, IBAN, desglose de line items e IVA a JSON estructurado con `amount_checks`, integrable directamente en ERPs sin necesidad de GPU.
- Digitalizacion de facturas historicas regionales: el autor reporta resultados de referencia en Historical invoices (49p) y Moroccan Official Gazette (1,212 lineas), lo que permite digitalizar archivos de documentos regulados en CPU.
- Extraccion de tablas financieras: con TEDS de 86.75% en KITAB Arabic Tables, es adecuado para pipelines que necesiten convertir tablas impresas a HTML o CSV para analitica.
- Procesamiento de formularios y documentos escaneados de Bayanat (Arabia Saudi): el modelo se evalua en Bayanat Saudi forms y en 3,617 numerales arabico-indicos escaneados, util para entidades que manejen formularios oficiales.
- Reconocimiento de manuscritos arabes: el modulo `handwriting.onnx` enruta paginas con escritura cursiva, permitiendo transcripcion de notas o documentos historicos sin servidor GPU.
- Despliegue en entornos con restricciones de privacidad: al ejecutarse offline en Linux x86-64 con 6 vCPU y 8 GB de RAM, encaja en despachos legales, sanidad o banca donde los documentos no pueden salir a una API en la nube.
- Extraccion de line items de recibos en TPV: latencias de ~386 ms (Compact INT8) en caliente permiten procesar recibos en tiempo real en un servidor modesto.

## Benchmarks y rendimiento

El autor reporta las siguientes cifras (evaluadas en CPU, sin GPU):

| Modelo | Tier | Tamano / pesos | Hardware | CPU pura | Velocidad tipica | KITAB Arabic Tables (TEDS) |
|---|---|---:|---|---|---|---:|
| ByteAI-OCR-NANO v3.1 (Full) | ONNX pequeno | 202 MiB (+164 MiB layout, +86 MiB base) | Solo CPU (0 GB VRAM) | Si, offline | ~486 ms/factura | 86.75% |
| ByteAI-OCR-NANO v3.1 (Compact INT8) | ONNX pequeno | 78 MiB (+164 MiB layout, +86 MiB base) | Solo CPU (0 GB VRAM) | Si, offline | ~386 ms/factura | 57.5 (ArabicDocBench) |
| GPT-4o | Cloud frontier VLM | No publico | Nube | No | No disponible | No disponible |

Otras metricas mencionadas por el autor (sin cifras numericas completas en la informacion proporcionada): ArabicDocBench 52.1 -> 59.7 (63.7 en Hard pages), resultados en KITAB tables, Financial tables, Historical invoices, MDPBench, CORU, Moroccan Gazette y routed Diacritics con "nuevos mejores o iguales a los mejores hasta la fecha". El autor no proporciona la tabla numerica completa con el resto de comparativas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecucion solo CPU, ONNX Runtime).
- CPU recomendada: Linux x86-64 con 6 vCPU y 8 GB de RAM.
- GPU: no necesaria; sin dependencia de A100, H100 ni RTX 4090.
- Opciones de despliegue: LiteParse (run-llama/liteparse) + ONNX Runtime; el paquete ONNX es importable en cualquier runtime ONNX compatible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato).
- Latencia: ~486 ms mediana por factura (Full), ~386 ms (Compact INT8) en caliente sobre CPU; ~2.0 s/pagina (Compact INT8) en paginas densas de ArabicDocBench.
- Throughput: no disponible; el autor solo cita latencias por documento.

## Comparativa con modelos similares

| Modelo | Tamano | Hardware | Ejecucion CPU offline | TEDS KITAB | Licencia |
|---|---|---|---:|---:|---|
| ByteAI-OCR-NANO v3.1 | 202 MiB ONNX (+ modulos) | CPU x86-64 | Si | 86.75% | other (ocria-nano-1) |
| GPT-4o | Cloud | Nube | No | No disponible | propietaria |
| Qwen2.5-VL-7B | 7B | 12-16+ GB GPU | No | No disponible | Apache 2.0 / segun variante |
| Baseer-3B | 3B | 12-16+ GB GPU | No | No disponible | no disponible |
| Jata-OCR-Mini | no disponible | GPU | No | No disponible | no disponible |

El autor cita en el README como competidores a GPT-4o, Gemini, Qwen2.5-VL-7B/32B, AIN-7B, Baseer-3B y Jata-OCR-Mini, pero solo documenta cifras comparativas para KITAB tables (86.75% para ByteAI) y deja el resto sin numeros en la informacion disponible.

## Limitaciones y advertencias

- Licencia custom (ocria-nano-1): antes de uso comercial hay que revisar el archivo LICENSE del repositorio; la ficha no confirma si permite uso comercial.
- Idioma limitado a arabe e ingles; el rendimiento en otros idiomas o en arabe dialectal no esta documentado.
- La evaluacion se hace con varios conjuntos en arabe, pero el autor no publica cifras completas en el README, lo que dificulta reproducir el rendimiento.
- OCR: riesgo inherente de alucinacion en campos numericos y de tablas, especialmente en paginas de baja calidad o manuscritos; el propio autor menciona el uso de "amount_checks" para mitigarlo en facturas.
- Sesgos geograficos: los benchmarks se centran en documentos del Golfo (Bayanat, Maroc, KITAB), por lo que el rendimiento en documentos arabes fuera de esa region no esta documentado.
- Cero descargas y tres likes en el momento de la ficha; el modelo es muy reciente (creado el 2026-12-16) y su adopcion en produccion aun no esta validada por terceros.
- Deprecaciones y soporte: no se documentan politicas de mantenimiento ni changelog publico fuera de la model card.
- Riesgo de cuello de botella en paginas densas: ~2.0 s/pagina (Compact INT8) en ArabicDocBench, lo que limita el uso en volumen alto sin paralelizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/byte-ai-sa/ByteAI-OCR-NANO
- Modelo base: https://huggingface.co/llamaindex/OCRia-nano
- LiteParse: https://github.com/run-llama/liteparse
- Paper asociado (arXiv): https://arxiv.org/abs/2502.14949
- Licencia: archivo LICENSE dentro del repositorio Hugging Face (no se proporciona enlace directo en la informacion disponible).
- Demo: no disponible en la informacion proporcionada.
