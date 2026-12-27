# byte-ai-sa/ByteAI-OCR-NANO

## Resumen

ByteAI-OCR-NANO es un modelo compacto de OCR documental para arabe y arabe-ingles desarrollado por ByteAI (byte-ai-sa), afinado a partir de llamaindex/OCRia-nano 1.5.0 y distribuido en formato ONNX para ejecucion en CPU. Resuelve el problema de la extraccion estructurada de documentos arabes (facturas, tablas, formularios, manuscritos y prensa historica) sin depender de API en la nube ni de GPU, un nicho tradicionalmente cubierto por modelos de 3 a 32 mil millones de parametros o servicios cerrados.

La version v3.1 (identificador interno `arabic-documents-4`) incorpora analisis de layout en CPU pura (`PP-DocLayoutV4`), recuperacion de estructura de tablas HTML (`SLANet_plus`) y un especialista enrutado de escritura manuscrita arabe (`handwriting.onnx`). Ademas aplica un Model Soup de 110 tensores en el espacio de pesos que fusiona reconocedores generales y financieros. El resultado es una mejora de ArabicDocBench de 52,1 a 59,7 (63,7 en paginas dificiles) manteniendo inferencia completamente offline.

El modelo se distribuye en perfiles Full (202 MiB) y Compact (78 MiB, INT8/hibrido), acepta PDF, PNG, JPG y TIFF, y produce Markdown semantico, tablas HTML y JSON estructurado con cajas en pixeles y trazas de auditoria. Los datos de parametros totales y activos no estan disponibles en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (capas ONNX sobre el modelo base OCRia-nano 1.5.0; componentes especializados de layout, tablas y handwriting) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX FP32/hibrido (Full, 202 MiB) e INT8/hibrido (Compact, 78 MiB) |
| Idiomas soportados | Arabe (impreso, diacritizado y manuscrito cursivo, con digitos arabigo-occidentales y arabes orientales ٠–٩) e ingles |
| Licencia | ocria-nano-1 (licencia personalizada; consultar LICENSE del repositorio) |
| Formato de pesos | ONNX (incluye `layout_models/` y `handwriting.onnx`) |
| Modelo base | llamaindex/OCRia-nano 1.5.0 |
| Version | byteai-ocr-nano-v3.1 (`arabic-documents-4`) |
| Entradas | PDF, PNG, JPG, TIFF |
| Salidas | Markdown semantico, tablas HTML y JSON estructurado |
| Tamano del repositorio | 0,6 GB |
| Hardware recomendado | Linux x86-64 con CPU (6 vCPU y 8 GB de RAM recomendados; 0 GB de VRAM) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo parte de llamaindex/OCRia-nano 1.5.0 y se distribuye como grafo ONNX ejecutable en CPU. La version v3.1 combina tres piezas: un reconocedor principal afinado (con un Model Soup de 110 tensores en espacio de pesos que fusiona un modelo orientado a documentos generales entrenado en A100 con un modelo de dominio financiero y empresarial arabe), un especialista enrutado de escritura manuscrita y un bloque Plan B de layout, tablas y handwriting en ONNX puro (`PP-DocLayoutV4` y `SLANet_plus`). El numero de parametros, la arquitectura interna exacta y la composicion del dataset de entrenamiento no estan disponibles.

El autor menciona haberse apoyado en LiteParse y ONNX Runtime y haber entrenado componentes en A100, pero no se han publicado cifras de tokens de entrenamiento, procedimiento de RLHF/DPO ni detalles de preprocesado. La innovacion tecnica destacable es la deteccion visual de negrita y subrayado, la recuperacion de tablas como HTML con direccion RTL y LTR (`dir="rtl"`, `dir="ltr"`) y el enrutado automatico entre el modelo general y el especialista manuscrito.

## Capacidades

- Reconocimiento de texto impreso en arabe e ingles, incluyendo digitos arabigo-occidentales y arabes orientales (٠–٩).
- Reconocimiento de escritura manuscrita cursiva arabe mediante el especialista `handwriting.onnx`.
- Analisis de layout documental en CPU (`PP-DocLayoutV4`).
- Recuperacion de estructura de tablas como HTML (`SLANet_plus`) con soporte de RTL y LTR.
- Parsing de facturas, formularios, recibos, extratos bancarios y prensa historica.
- Deteccion visual de negrita y subrayado.
- Salida dual: Markdown semantico y JSON estructurado con cajas en pixeles, regiones de layout, estilos visuales y traza de auditoria.
- Procesado offline en CPU sin GPU ni conexion a la nube.

## Casos de uso

- Digitalizacion de facturas arabes en produccion: el modelo extrae numero de factura, fechas, vendedor, comprador, NIF y lineas de pedido a JSON estructurado con validacion aritmetica de totales (`subtotal_plus_tax: "matched"`), lo que permite integrarlo en pipelines de ERP sin GPU.
- Contabilidad y cumplimiento fiscal en la peninsula arabiga: parsers de facturas con IVA y numeros IBAN, procesando lotes de PDFs escaneados en infraestructura basica de 6 vCPU.
- Extraccion de tablas de publicaciones historicas y gazetas oficiales: la recuperacion HTML con direccion RTL y el modelo especialista de dominio financiero encajan con conjuntos como Moroccan Official Gazette y KITAB.
- Traduccion y archivo de prensa historica arabe: los reconocedores especializados y el Model Soup mejoran el reconocimiento de documentos envejecidos frente a OCR genrico.
- Automatizacion de clasificacion documental: la salida JSON con regiones de layout y estilos visuales permite indexar y clasificar documentos en un buscador interno.
- Procesamiento en entornos con restricciones de hardware: al funcionar en CPU pura, permite desplegar OCR arabe en servidores modestos o entornos air-gapped, algo viable pero costoso con modelos de 3B+ parametros.
- Extraccion de formulas y correspondencia manuscrita de archivo: el enrutado de handwriting permite procesar colecciones historicas que los OCR convencionales suelen fallir.
- Desk de atencion al cliente con documentos adjuntos: el modelo devuelve un JSON estructurado apto para rellenar formularios internos sin necesidad de un VLM en la nube.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion completados en CPU sobre ArabicDocBench-public (105 paginas reales y 17 dificiles), KITAB Arabic tables (361 recortes), Bayanat Saudi forms, facturas y recibos, 3.617 numerales escaneados (Jahfali), Misraj-DocOCR (400p), tablas financieras (200p), MDPBench (64p), CORU (4.492 lineas) y Moroccan Official Gazette (1.212 lineas).

| Metrica | Resultado |
|---|---|
| ArabicDocBench (paginas reales) | 59,7 (frente a 52,1 en la version anterior) |
| ArabicDocBench paginas dificiles | 63,7 |
| KITAB Arabic Tables (TEDS) | 86,75 % (Full); 57,5 en ArabicDocBench para Compact INT8 |
| Latencia factura (Full, CPU en caliente) | ~486 ms |
| Latencia factura (Compact INT8, CPU en caliente) | ~386 ms |
| Latencia pagina densa ArabicDocBench (Compact INT8) | ~2,0 s |

Comparativa publicada por el autor:

| Modelo | Tipo | Pesos | Hardware | CPU pura | Velocidad tipica | KITAB TEDS |
|---|---|---:|---|---|---|---|
| ByteAI-OCR-NANO v3.1 (Full) | ONNX pequeno | 202 MiB (+164 MiB layout, +86 MiB base) | CPU (0 GB VRAM) | Si (offline) | ~486 ms/factura | 86,75 % |
| ByteAI-OCR-NANO v3.1 (Compact INT8) | ONNX pequeno | 78 MiB | CPU (0 GB VRAM) | Si (offline) | ~386 ms/factura | 57,5 ArabicDocBench |
| GPT-4o | VLM cerrado en nube | No disponible | API | No | No disponible | No disponible |

No se han publicado resultados de benchmarks para el resto de modelos comparados (Qwen2.5-VL-7B/32B, AIN-7B, Baseer-3B, Jata-OCR-Mini) en la informacion disponible.

## Requisitos de hardware

- VRAM: 0 GB en todos los perfiles; el modelo se disena para ejecucion offline en CPU.
- CPU recomendada: Linux x86-64 con 6 vCPU y 8 GB de RAM.
- GPU: no es necesaria; la ficha no indica compatibilidad ni aceleracion en GPU/ROCm ([no disponible]).
- Perfiles: Full 202 MiB (+164 MiB layout +86 MiB base) y Compact 78 MiB en INT8/hibrido.
- Despliegue: ONNX Runtime con LiteParse; integracion via pipeline `image-to-text`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~486 ms por factura (Full), ~386 ms (Compact INT8) y ~2,0 s por pagina densa en ArabicDocBench; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Hardware | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| ByteAI-OCR-NANO v3.1 | No disponible | CPU (0 GB VRAM) | No disponible | ocria-nano-1 | Hugging Face (byte-ai-sa/ByteAI-OCR-NANO) |
| llamaindex/OCRia-nano 1.5.0 (base) | No disponible | CPU/GPU segun ONNX | No disponible | No disponible | Hugging Face |
| GPT-4o | No disponible | API en la nube | No disponible | Propietaria | API comercial |
| Qwen2.5-VL-7B | ~7B | GPU 16 GB o mayor | No disponible | No disponible | Hugging Face |

No se dispone de resultados comparativos de estos modelos en ArabicDocBench ni en KITAB dentro de la informacion proporcionada, por lo que la comparativa se limita a tipo de despliegue y disponibilidad.

## Limitaciones y advertencias

- Solo cubre arabe e ingles; no se documenta soporte para otros idiomas.
- Licencia personalizada `ocria-nano-1`; antes de un uso comercial hay que revisar el archivo LICENSE del repositorio, ya que las condiciones de redistribucion no estan detalladas en la ficha.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones fuera de los conjuntos citados (predominantemente arabes y financieros).
- El rendimiento en paginas densas degrada la latencia (~2,0 s/pagina en Compact INT8), lo que condiciona el throughput en lotes grandes.
- Depende de ONNX Runtime y LiteParse; no esta integrado en los servidores de inferencia mas comunes (vLLM, TGI, Ollama).
- No se publican cifras de parametros ni de contexto, lo que dificulta la reproducion y la comparacion formal.
- El repositorio se creo en diciembre de 2026 y tiene 0 descargas verificadas al momento de redactar esta ficha; la comunidad de usuarios es muy pequena.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/byte-ai-sa/ByteAI-OCR-NANO
- Modelo base: https://huggingface.co/llamaindex/OCRia-nano
- LiteParse: https://github.com/run-llama/liteparse
- Referencia arXiv citada en las etiquetas: https://arxiv.org/abs/2502.14949
