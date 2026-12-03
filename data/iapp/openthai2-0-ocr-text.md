# iapp/OpenThai2.0-OCR-Text

## Resumen

OpenThai2.2-OCR-Text es un sistema OCR especializado en texto impreso en tailandés e inglés, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT) y lanzado junto con AIEAT. Es el motor que hay detrás de iApp Document OCR v3.0 y resuelve la digitalización de documentos administrativos, boletines oficiales y libros antiguos tailandeses con un coste computacional mínimo: 2,02 millones de parámetros (0,002B) en unos 8 MB de ficheros ONNX.

Su relevancia radica en que no necesita GPU. Frente a alternativas como Typhoon OCR V2 0.8B, que requiere una NVIDIA H100, este modelo procesa una página en 0,39 segundos en CPU y alcanza unas 57.000 páginas por hora con 8 núcleos, con una precisión media de caracteres de 88,2 frente a 85,1 del competidor en 12 conjuntos de prueba impresos en tailandés e inglés.

La arquitectura no es un transformer generativo monolítico, sino un pipeline de detección y reconocimiento de líneas basado en PaddlePaddle PP-OCRv6-tiny, empaquetado como ONNX y ejecutable con OpenVINO u ONNX Runtime. Devuelve el texto de una página en orden de lectura, con caja delimitadora y confianza por línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de deteccion + reconocimiento de lineas basado en PaddlePaddle PP-OCRv6-tiny (detector, dos reconocedores y clasificador auxiliar) |
| Parametros totales | 2,02M (detector 428K, reconocedor 587K, segundo reconocedor para fuentes sin bucle 587K, clasificador de ๙ 422K) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa por lineas y paginas, no por ventana de tokens) |
| Tipos de cuantizacion | bfloat16 en CPUs con AMX via OpenVINO; ejecucion estandar en ONNX Runtime |
| Idiomas soportados | Tailandes (th) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (det.onnx, rec.onnx, rec2.onnx, judge9.onnx), aproximadamente 8 MB en total |

## Arquitectura y entrenamiento

El sistema combina un detector de texto (PP-OCRv6-tiny, 428K parametros) con dos reconocedores de lineas de 587K parametros cada uno: uno general y otro especifico para fuentes sin bucle (loopless fonts). Un clasificador adicional de 422K parametros (judge9.onnx) corrige la confusion entre el nueve tailandes antiguo ๙ y el cinco ๕ en tipografias de maquina de escribir y letterpress antiguo. El runtime Python incluido en el repositorio gestiona la orientacion de paginas giradas o invertidas, el enderezado (deskew), la lectura de paginas a dos y tres columnas columna a columna manteniendo tablas y listas en orden de fila, texto claro sobre fondo oscuro, texto coloreado y la recolocacion de marcas tonales flotantes del letterpress antiguo.

El entrenamiento uso 410.270 lineas de texto reales (escaneos judiciales, PDFs de presupuestos parlamentarios y libros antiguos de Wikisource) junto con lineas sinteticas. No se menciona RLHF ni DPO, al no ser un modelo generativo. La version 2.2.0 anade un enderezado opcional de fotografias de movil (desactivado por defecto, solo afecta a fotos, no a escaneos ni PDFs), que eleva la precision de 86,7 a 90,5 en 200 fotos simuladas. La version 2.2.1 reduce los errores de lectura de ๙ como ๕ de 19 a 6 sobre 918 paginas antiguas no vistas. El entrenamiento se realizo en GPUs NVIDIA H100 proporcionadas por Siam AI, y la mascara de pagina para el dewarping es una exportacion ONNX propia del preprocesador de MonkeyOCRv2 (zenosai/MonkeyOCRv2-S-Parsing, Apache-2.0).

## Capacidades

- Reconocimiento de texto impreso en tailandes e ingles con salida en orden de lectura, incluyendo paginas multicolumna.
- Deteccion de lineas con caja delimitadora y puntuacion de confianza por linea.
- Manejo automatico de paginas giradas lateralmente o invertidas, enderezado y deskew.
- Lectura de texto claro sobre fondo oscuro y texto coloreado.
- Recolocacion de marcas tonales flotantes en letterpress antiguo.
- Clasificacion auxiliar para distinguir ๙ de ๕ en tipografias antiguas.
- Enderezado opcional de fotografias de movil mediante un modelo de dewarping externo (UVDoc), desactivado por defecto.
- Salida estructurada por lineas (texto, confianza, fila, caja) apta para postprocesado.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es exclusivamente un motor OCR.

## Casos de uso

- Digitalizacion de sentencias judiciales: el modelo obtiene 97,0 de precision de caracteres en resoluciones del Tribunal Administrativo, por lo que puede alimentar repositorios de jurisprudencia con texto buscable a partir de escaneos.
- Procesamiento del Royal Gazette: con 97,8 de precision, permite indexar y buscar en el boletin oficial tailandes sin intervencion manual.
- Extraccion de documentos presupuestarios parlamentarios: alcanza 99,6 de precision, adecuado para pipelines de contabilidad publica y auditoria que necesitan texto fiable de PDFs escaneados.
- Digitalizacion de libros antiguos de Wikisource: con 78,8 de precision y el clasificador de ๙, sirve para proyectos de preservacion cultural donde la tipografia es de maquina de escribir o letterpress.
- Procesamiento masivo en servidores sin GPU: con 57.000 paginas por hora en 8 nucleos de CPU y unos 450 MB de RAM por proceso trabajador, es viable para lotes de decenas de miles de documentos en infraestructura convencional.
- Digitalizacion de formularios y documentos administrativos bilingues tailandes-ingles: el runtime lee columnas y mantiene tablas y listas en orden de fila, lo que facilita la extraccion de campos en documentos estructurados.
- Preprocesado para pipelines RAG sobre corpus tailandeses: la salida por lineas con confianza permite filtrar lineas de baja calidad antes de indexar en un sistema de recuperacion.
- Integracion en aplicaciones de escaneo movil: con el dewarping opcional activado, la precision en fotos de movil sube a 90,5, lo que permite capturar documentos con el telefono y obtener texto util.

## Benchmarks y rendimiento

| Conjunto de prueba | OpenThai2.2-OCR-Text 0.002B | Typhoon OCR V2 0.8B | Resultado |
|---|---|---|---|
| Media de 12 conjuntos impresos (th+en) | 88,2 | 85,1 | Victoria (+3,1) |
| Sentencias del Tribunal Administrativo | 97,0 | 95,6 | Victoria |
| Royal Gazette | 97,8 | 96,0 | Victoria |
| Documentos presupuestarios del Parlamento | 99,6 | 85,9 | Victoria |
| Libros antiguos (Wikisource tailandes) | 78,8 | 76,3 | Victoria |
| Recortes OCR104 th+en | 87,9 | 82,1 | Victoria |
| Paginas completas ThaiOCRBench | 83,8 | 86,1 | Derrota |
| Manuscrito | 10,3 | 69,8 | Derrota |
| Recibos | 68,3 | 77,8 | Derrota |
| Hardware | CPU | GPU NVIDIA | Sin GPU necesaria |
| Segundos por pagina | 0,39 en CPU | 1,71 en H100 | No comparable directamente |
| Throughput | ~57.000 paginas/hora en 8 nucleos | Requiere GPU | Sin GPU necesaria |

La metrica es precision de caracteres (mayor es mejor). La ventaja media se mantiene en el limite inferior del intervalo de confianza del 95% (+1,4 a +4,9). Los tiempos no se midieron sobre las mismas paginas (24 paginas impresas en Intel Xeon frente a paginas de documentos tailandeses en H100), por lo que deben leerse como orientativos.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU. Consume unos 450 MB de RAM por proceso trabajador.
- GPU: no requiere GPU; opcionalmente puede ejecutarse con ONNX Runtime en GPU, aunque no es el escenario objetivo.
- CPU: funciona en cualquier CPU moderna; OpenVINO usa bfloat16 en CPUs con AMX para mayor rendimiento.
- Cabe en cualquier equipo de consumo: los ficheros ONNX ocupan unos 8 MB.
- Despliegue: OpenVINO u ONNX Runtime con el runtime Python incluido en `runtime/`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Throughput: aproximadamente 57.000 paginas por hora con 8 nucleos; se recomienda un proceso trabajador por nucleo con `threads=1`, ya que los hilos dentro de un proceso dejan de escalar a partir de unos 2 nucleos.
- Latencia: 0,39 segundos por pagina en CPU (medido en 24 paginas impresas sobre Intel Xeon).

## Comparativa con modelos similares

| Modelo | Parametros | Hardware | Precision media (12 conjuntos) | Manuscrito | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenThai2.2-OCR-Text | 2,02M | CPU | 88,2 | 10,3 | Apache-2.0 | Hugging Face |
| Typhoon OCR V2 0.8B | 800M | GPU NVIDIA (H100) | 85,1 | 69,8 | No disponible en la informacion | Hugging Face |
| OpenThai2.2-OCR-Markdown | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face (mismo autor) |

Typhoon OCR V2 0.8B supera a este modelo en manuscrito (69,8 frente a 10,3), recibos (77,8 frente a 68,3), texto de escena y paginas completas de ThaiOCRBench (86,1 frente a 83,8). OpenThai2.2-OCR-Text gana en texto impreso administrativo, boletines oficiales, presupuestos y libros antiguos, y lo hace sin GPU. Para tablas y Markdown, el propio autor remite a OpenThai2.2-OCR-Markdown-20261127.

## Limitaciones y advertencias

- Solo texto impreso: la escritura manuscrita, los recibos fotografiados en angulo y el texto de escena se leen mal (manuscrito con 10,3 de precision).
- No genera tablas ni Markdown; para eso hay que usar el modelo OpenThai2.2-OCR-Markdown.
- Un ๙ que el detector o el reconocedor pierden no lo recupera el clasificador judge9.
- Solo soporta tailandes e ingles; otros idiomas no estan cubiertos.
- El dewarping de fotos de movil esta desactivado por defecto y requiere descargar un modelo externo (UVDoc) y ONNX Runtime.
- El rendimiento por hilos no escala mas alla de unos 2 nucleos por proceso; hay que usar varios procesos para aprovechar CPUs multinucleo.
- Riesgo de alucinacion bajo en el sentido generativo, pero puede producir errores de sustitucion de caracteres en tipografias degradadas o antiguas.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar los terminos de los modelos de terceros incluidos (PP-OCRv6-tiny y la mascara de MonkeyOCRv2), ambos Apache-2.0 segun la model card.
- Los datos de latencia comparativa con Typhoon no se midieron sobre las mismas paginas, por lo que no deben interpretarse como una ratio directa.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai2.0-OCR-Text
- Modelo Markdown complementario: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Guia de ejecucion (ingles): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion (tailandes): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guia de ejecucion (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- API Document OCR de iApp: https://iapp.co.th/docs/ocr/document
- Modelo de dewarping UVDoc: https://huggingface.co/PaddlePaddle/UVDoc_onnx
- MonkeyOCRv2 (mascara de pagina): https://huggingface.co/zenosai/MonkeyOCRv2-S-Parsing
