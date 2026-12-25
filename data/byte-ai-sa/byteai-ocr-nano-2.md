# byte-ai-sa/byteai-ocr-nano

## Resumen

ByteAI-OCR-NANO es un modelo de OCR documental para arabe e ingles desarrollado por ByteAI, afinado a partir de LlamaIndex OCRia-nano 1.5.0 y empaquetado en ONNX Runtime con el motor LiteParse. Su objetivo es la extraccion fiable de contenido estructurado (Markdown semantico, tablas HTML y JSON con cajas de pixeles y regiones de layout) de PDF, PNG, JPG y TIFF, con especial enfasis en documentos arabes impresos, diacritizados y manuscritos cursivos.

La version v3.1 anade analisis de layout en CPU pura (PP-DocLayoutV4), recuperacion de estructura de tablas HTML (SLANet_plus), un especialista enrutado de escritura manuscrita arabe (handwriting.onnx), deteccion visual de negrita y subrayado, y un Model Soup de 110 tensores que fusiona los reconocedores de documentos generales y de documentos financieros/empresariales arabes, elevando ArabicDocBench de 52,1 a 59,7. Todo el pipeline funciona sin GPU, con 0 GB de VRAM.

Su relevancia actual radica en que la mayoria de los modelos de OCR arabe competitivos exigen APIs cerradas en la nube o GPU NVIDIA de 12 a 16 GB o mas, mientras este modelo resuelve el caso de uso en CPU x86-64 con latencias de cientos de milisegundos por factura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ONNX derivado de OCRia-nano 1.5.0; pipeline de layout, tabla y reconocimiento) |
| Parametros totales | No disponible (perfiles ONNX: Full de 202 MiB, Compact INT8 de 78 MiB, layout/tabla/handwriting de 164 MiB, base de 86 MiB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (perfil Compact) y Full (precision no especificada en la model card) |
| Idiomas soportados | Arabe (impreso, diacritizado y manuscrito cursivo; digitos occidentales y arabigo-indicos ٠–٩) e ingles |
| Licencia | ocria-nano-1 (campo license: other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de LlamaIndex OCRia-nano 1.5.0 y se distribuye en dos perfiles ONNX: Full (202 MiB, recomendado) y Compact (78 MiB, INT8/hibrido). El pipeline v3.1 incorpora ademas modelos auxiliares ONNX de layout (PP-DocLayoutV4), recuperacion de estructura de tablas (SLANet_plus) y un especialista de escritura manuscrita enrutado (handwriting.onnx), lo que suma 164 MiB adicionales junto a los 86 MiB de base.

El entrenamiento del autor incluye un Model Soup en espacio de pesos de 110 tensores que combina reconocedores afinados en A100 para documentos generales y documentos financieros/empresariales arabes. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El modelo base cuenta con referencia a arXiv 2502.14949.

## Capacidades

- Extraccion de texto de PDF, PNG, JPG y TIFF con salida en Markdown semantico y tablas HTML.
- Recuperacion de estructura de tablas HTML, incluyendo tablas RTL y LTR.
- Analisis de layout documental completo en CPU pura (regiones, cajas de pixeles).
- Salida JSON estructurada con cajas de pixeles, regiones de layout, estilos visuales y traza de auditoria.
- Reconocimiento de escritura manuscrita arabe cursiva mediante especialista enrutado.
- Reconocimiento de documentos diacritizados.
- Manejo de digitos arabigo-indicos (٠–٩) y occidentales.
- Deteccion visual de negrita y subrayado.
- Soporte bilingue arabe-ingles.
- Procesamiento 100% offline.
- No se documenta soporte de tool calling, function calling ni razonamiento agente.

## Casos de uso

- Procesamiento por lotes de facturas arabes: extraccion de tus datos fiscales, IBAN, fechas, lineas de detalle e impuestos a JSON con verificacion de totales (subtotal + impuesto), tal y como muestra el ejemplo de la model card, en unos 386–486 ms por factura en CPU.
- Digitalizacion de documentacion financiera y contable: el Model Soup combina reconocedores financieros que obtienen resultados en maximo historico en tablas financieras y facturas historicas, adecuado para libros y estados de cuenta escaneados.
- Extraccion de tablas KITAB y tablas de documentos arabes: el modelo alcanza 86,75% TEDS en tablas arabes KITAB sobre CPU, lo que permite reconstruir tablas HTML sin GPU.
- Tramitacion de formularios administrativos saudies: el modelo ha sido evaluado en Bayanat Saudi forms, por lo que encaja en flujos de gestion documental y registro de formularios oficiales.
- Digitalizacion de boletines oficiales (Gazette marroqui): evaluado sobre 1.212 lineas del Moroccan Official Gazette, util para extraccion de texto de publicaciones oficiales densas.
- Lectura de manuscritos y documentos historicos: con el especialista handwriting.onnx y evaluacion en facturas regionales historicas, sirve para archivos historicos con escritura cursiva y diacriticos.
- Despliegue en entornos sin GPU o infraestructura limitada: al requerir solo CPU Linux x86-64 (6 vCPU / 8 GB RAM recomendados), permite pipelines de OCR en servidores sin aceleradores o en edge.

## Benchmarks y rendimiento

Evaluado integramente en CPU (0 GPU). La model card reporta los siguientes datos agregados:

| Conjunto de evaluacion | Resultado / observacion |
|---|---|
| ArabicDocBench (105 paginas reales + 17 duras) | Mejora de 52,1 a 59,7 en v3.1; 63,7 en paginas Hard |
| KITAB tablas arabes (361 crops) | 86,75% TEDS (Full); 57,5 en ArabicDocBench (Compact INT8) |
| Facturas, recibos y formularios saudies | Mejoras en Financial tables, Historical invoices y Bayanat |
| MDPBench (64p) | Referido como nuevo mejor resultado |
| CORU (4.492 lineas) | Referido como nuevo mejor resultado |
| Moroccan Official Gazette (1.212 lineas) | Referido como nuevo mejor resultado |
| Numerales arabigo-indicos escaneados (3.617, Jahfali) | Resultado reportado sin valor numerico en el texto proporcionado |
| Misraj-DocOCR (400p) y tablas financieras (200p) | Evaluado; valores no disponibles en el extracto |

Comparativa de tier recogida en la model card:

| Modelo | Tier | Peso | Hardware | CPU pura | Velocidad tipica | KITAB TEDS |
|---|---|---|---|---|---|---|
| ByteAI-OCR-NANO v3.1 Full | Small ONNX | 202 MiB (+164 layout, +86 base) | CPU (0 GB VRAM) | Si, offline | ~486 ms/factura | 86,75% |
| ByteAI-OCR-NANO v3.1 Compact INT8 | Small ONNX | 78 MiB | CPU (0 GB VRAM) | Si, offline | ~386 ms/factura | 57,5 (ArabicDocBench) |
| GPT-4o | Cloud VLM | No disponible | Nube | No | No disponible | No disponible |

## Requisitos de hardware

- VRAM: 0 GB (inferencia en CPU).
- CPU recomendada: Linux x86-64 con 6 vCPU y 8 GB de RAM.
- GPU: no necesaria; el modelo esta disenado para no usar GPU.
- Opciones de despliegue: ONNX Runtime junto con LiteParse (run-llama/liteparse); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~486 ms mediana por factura (perfil Full) y ~386 ms (Compact INT8) en caliente sobre CPU; ~2,0 s/pagina en paginas densas de ArabicDocBench con Compact INT8.
- Almacenamiento: tamano de repo de 0,6 GB; perfiles ONNX sumados (~550 MiB) mas modelos base.

## Comparativa con modelos similares

| Modelo | Tamano | Hardware | CPU pura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ByteAI-OCR-NANO v3.1 | 202 MiB Full / 78 MiB Compact | CPU | Si | ocria-nano-1 | Hugging Face, ONNX |
| Qwen2.5-VL-7B / 32B | Modelos de 7B y 32B | GPU 12–16+ GB | No | No disponible en la informacion | No disponible en la informacion |
| AIN-7B | 7B | GPU 12–16+ GB | No | No disponible en la informacion | No disponible en la informacion |
| Baseer-3B | 3B | GPU 12–16+ GB | No | No disponible en la informacion | No disponible en la informacion |
| Jata-OCR-Mini | No disponible | GPU 12–16+ GB | No | No disponible en la informacion | No disponible en la informacion |
| GPT-4o (API) | No disponible | Nube | No | Propietaria | API cerrada |

La model card situa a ByteAI-OCR-NANO como unico modelo de tier pequeno con ejecucion offline en CPU entre los comparados, con 86,75% TEDS en tablas arabes KITAB frente a modelos de 3B a 32B que exigen GPU.

## Limitaciones y advertencias

- Solo cubre dos idiomas: arabe e ingles; no se documenta soporte de otros idiomas.
- El reconocimiento de manuscrito depende de un especialista enrutado (handwriting.onnx), por lo que la robustez en escritura mixta o de baja calidad no se detalla en la informacion disponible.
- La licencia es ocria-nano-1 (campo license: other); las restricciones comerciales concretas deben consultarse en el archivo LICENSE del repositorio, no disponibles en el extracto proporcionado.
- Los valores numericos exactos de varios benchmarks mencionados (MDPBench, CORU, Moroccan Gazette, Jahfali, Misraj) no aparecen en el texto de la model card proporcionado.
- Se indica que los perfiles Compact tienen menor precision (57,5 en ArabicDocBench frente a 86,75 TEDS Full en KITAB), por lo que la eleccion Compact debe validarse por tarea.
- No hay datos sobre sesgos, tasa de alucinacion ni comportamiento fuera de dominio arabe-ingles.
- El modelo tiene 0 descargas y 3 likes en el momento de la recogida de datos, lo que refleja una validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/byte-ai-sa/byteai-ocr-nano
- Modelo base: https://huggingface.co/llamaindex/OCRia-nano
- LiteParse (repositorio): https://github.com/run-llama/liteparse
- Paper de referencia: arXiv:2502.14949
- Licencia: LICENSE en el repositorio de Hugging Face
- Bytes: modelo alojado por byte-ai-sa; no se indican otros blogs, demos o papers en la informacion disponible.
