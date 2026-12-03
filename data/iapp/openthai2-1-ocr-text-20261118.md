# iapp/OpenThai2.1-OCR-Text-20261118

## Resumen

OpenThai2.1-OCR-Text-20261118 es un motor de OCR (reconocimiento óptico de caracteres) especializado en texto impreso en tailandés e inglés, desarrollado por iApp Technology dentro de la familia OpenThai (anteriormente OpenThaiGPT). El modelo resuelve la transcripción de documentos escaneados, PDF y fotografías de páginas a texto plano en orden de lectura, devolviendo para cada línea su caja delimitadora y una puntuación de confianza. Su relevancia actual radica en que obtiene precisión competitiva frente a modelos de OCR generativos mucho mayores sin necesidad de GPU: todo el pipeline corre en CPU.

Técnicamente es un conjunto de cuatro redes ONNX de muy pequeño tamaño (2,02 M de parámetros en total, unos 8 MB): un detector PP-OCRv6-tiny, dos reconocedores (uno para fuentes convencionales y otro para fuentes sin bucles) y un pequeño clasificador para desambiguar el dígito tailandés ๙ frente al ๕. No es un modelo de lenguaje ni un transformer generativo: es un sistema OCR clásico de detección + reconocimiento, optimizado para despliegue masivo en servidores sin acelerador.

El identificador `OpenThai2.1-OCR-Text-20261118` corresponde a una versión anterior que redirige al repositorio actual OpenThai2.2-OCR-Text-20261127 (etiqueta `v2.2.1`). La model card documenta mejoras incrementales sobre esa base: corrección del ๙ en páginas antiguas y enderezado opcional de fotografías de móvil.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de detección + reconocimiento (PP-OCRv6-tiny como base); detector 428K, reconocedor 587K, segundo reconocedor 587K, clasificador ๙ 422K |
| Parámetros totales | 2,02 M (0,002B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de texto, no secuencias de contexto) |
| Tipos de cuantización | Pesos ONNX en bfloat16 sobre CPU con AMX vía OpenVINO; no se documentan otros formatos cuantizados |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`det.onnx`, `rec.onnx`, `rec2.onnx`, `judge9.onnx`), con runtime Python en `runtime/` |

## Arquitectura y entrenamiento

El sistema combina un detector de cajas de texto basado en PP-OCRv6-tiny (428K parámetros) con dos reconocedores independientes de 587K parámetros cada uno: uno para tipografías convencionales y otro específico para fuentes sin bucles, habituales en documentos tailandeses antiguos. Un cuarto componente, `judge9.onnx` (422K parámetros), es un clasificador binario que solo puede convertir un ๕ mal leído en ๙, sin alterar ninguna otra salida. El runtime Python añade preprocesado geométrico: rotación de páginas giradas o invertidas, corrección de inclinación (deskew), lectura de páginas a dos y tres columnas columna a columna, manejo de texto claro sobre fondo oscuro y reposicionamiento de marcas tonales flotantes en tipografía antigua.

El entrenamiento se realizó sobre 410.270 líneas de texto reales (escaneos judiciales, PDF de presupuestos parlamentarios y libros antiguos de Wikisource) más líneas sintéticas, usando GPUs NVIDIA H100 proporcionadas por Siam AI. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo OCR. La versión 2.2.0 incorpora un módulo opcional de enderezado de fotografías de móvil (desactivado por defecto, basado en la máscara de página del preprocesador de MonkeyOCRv2 exportada a ONNX) que eleva la precisión de 86,7 a 90,5 sobre 200 fotos simuladas; la 2.2.1 reduce los errores de ๙ leído como ๕ de 19 a 6 sobre 918 páginas antiguas no vistas.

## Capacidades

- Reconocimiento de texto impreso en tailandés e inglés con devolución de texto, caja delimitadora y confianza por línea.
- Detección y lectura en orden de lectura, incluyendo páginas a dos y tres columnas, tablas y listas en orden de fila.
- Rotación automática de páginas laterales o invertidas y corrección de inclinación.
- Lectura de texto claro sobre fondo oscuro y texto coloreado.
- Reposicionamiento de marcas tonales flotantes en impresión antigua.
- Desambiguación del dígito tailandés ๙ frente al ๕ mediante clasificador dedicado.
- Enderezado opcional de fotografías de móvil (requiere ONNX Runtime y el modelo UVDoc).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo generativo.
- No soporta escritura manual, texto en escena ni recibos fotografiados en ángulo.

## Casos de uso

- Digitalización masiva de archivos judiciales: el modelo procesa páginas escaneadas de resoluciones administrativas con una precisión del 97,0 % en caracteres y devuelve cajas por línea, lo que permite indexar y buscar sobre corpus históricos sin GPU.
- Extracción de texto de boletines oficiales (Royal Gazette): con un 97,8 % de precisión y lectura en orden de columnas, es adecuado para pipelines de publicación web de normativa tailandesa.
- Procesamiento de presupuestos parlamentarios: alcanza un 99,6 % de precisión en documentos administrativos densos, útil para auditoría y extracción de cifras en sistemas de gestión documental.
- Digitalización de libros antiguos de Wikisource: con un 78,8 % de precisión y el clasificador de ๙, sirve para proyectos de preservación de patrimonio impreso con tipografía de linotipia.
- OCR incrustado en aplicaciones de escaneo en dispositivo: con unos 8 MB de pesos y 450 MB de RAM por proceso, cabe en entornos de escritorio y servidores modestos, procesando unas 57.000 páginas por hora en 8 núcleos.
- Backend de API de documentación: es el motor detrás de iApp Document OCR v3.0, por lo que puede usarse como componente interno de servicios de extracción de texto con facturación por página.
- Preprocesado para pipelines RAG sobre documentos tailandeses: al devolver texto en orden de lectura con confianza por línea, permite filtrar líneas de baja calidad antes de indexarlas en un sistema de recuperación.

## Benchmarks y rendimiento

Precisión por caracteres (mayor es mejor), según la model card del autor; una página fallida cuenta como vacía.

| Conjunto | OpenThai2.2-OCR-Text 0.002B | Typhoon OCR V2 0.8B |
|---|---|---|
| Media de 12 conjuntos impresos th+en | 88,2 | 85,1 |
| Resoluciones del Tribunal Administrativo | 97,0 | 95,6 |
| Royal Gazette | 97,8 | 96,0 |
| Documentos presupuestarios del Parlamento | 99,6 | 85,9 |
| Libros antiguos (Wikisource tailandés) | 78,8 | 76,3 |
| Recortes OCR104 th+en | 87,9 | 82,1 |
| Páginas completas ThaiOCRBench | 83,8 | 86,1 |
| Escritura manual | 10,3 | 69,8 |
| Recibos | 68,3 | 77,8 |

| Métrica operativa | OpenThai2.2-OCR-Text | Typhoon OCR V2 0.8B |
|---|---|---|
| Hardware | CPU | GPU NVIDIA |
| Segundos por página | 0,39 en CPU (Intel Xeon) | 1,71 en H100 (con cabeza EAGLE-3) |
| Throughput | ~57.000 páginas/hora en 8 núcleos | No disponible |

## Requisitos de hardware

- VRAM: no requiere GPU; consume unos 450 MB de RAM por proceso trabajador.
- GPU recomendadas: ninguna necesaria. El modelo está diseñado para CPU.
- Cabe en cualquier CPU de consumo; el rendimiento mejora en procesadores con AMX (bfloat16 vía OpenVINO).
- Opciones de despliegue: OpenVINO (recomendado) u ONNX Runtime; runtime Python propio en `runtime/line_engine.py` con clase `LineOCR`.
- Estrategia de escalado: un proceso trabajador por núcleo con `threads=1`, ya que el multihilo dentro de un proceso deja de escalar a partir de unos 2 núcleos.
- Latencia: 0,39 s por página en CPU Intel Xeon; throughput de ~57.000 páginas/hora en 8 núcleos.

## Comparativa con modelos similares

| Modelo | Parámetros | Hardware | Precisión media (12 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenThai2.2-OCR-Text | 2,02 M | CPU | 88,2 | Apache-2.0 | Hugging Face (ONNX) |
| Typhoon OCR V2 0.8B | 0,8 B | GPU NVIDIA | 85,1 | No disponible en la información proporcionada | No disponible |
| PaddlePaddle PP-OCRv6-tiny | No disponible | CPU/GPU | No disponible | Apache-2.0 | No disponible |

## Limitaciones y advertencias

- Solo texto impreso: la escritura manual (10,3 frente a 69,8 de Typhoon OCR V2) y el texto en escena se leen mal.
- Recibos fotografiados en ángulo: precisión del 68,3, inferior a la de modelos generativos mayores.
- No genera tablas ni Markdown; para eso existe OpenThai2.2-OCR-Markdown-20261127.
- Un ๙ que el detector o el reconocedor pierden no se recupera con el clasificador `judge9.onnx`.
- Solo cubre tailandés e inglés; otros idiomas no están soportados.
- Riesgo de alucinación bajo en sentido estricto (no es generativo), pero puede producir errores de sustitución de caracteres en tipografías antiguas o degradadas.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales documentadas.
- El identificador de este repositorio (`OpenThai2.1-OCR-Text-20261118`) redirige al repositorio actual 2.2; conviene fijar la etiqueta `v2.2.1` en producción.
- El enderezado de fotos requiere descargar aparte el modelo UVDoc (PaddlePaddle/UVDoc_onnx) y ONNX Runtime.

## Enlaces

- Hugging Face: https://huggingface.co/iapp/OpenThai2.1-OCR-Text-20261118
- Repositorio actual (redirección): https://huggingface.co/iapp/OpenThai2.2-OCR-Text-20261127
- Modelo de tablas y Markdown: https://huggingface.co/iapp/OpenThai2.2-OCR-Markdown-20261127
- Guía de ejecución (inglés): https://iapp.co.th/en/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (tailandés): https://iapp.co.th/blog/openthai2p0-ocr-how-to-run
- Guía de ejecución (chino): https://iapp.co.th/zh-CN/blog/openthai2p0-ocr-how-to-run
- API Document OCR de iApp: https://iapp.co.th/docs/ocr/document
- Modelo UVDoc (ONNX): https://huggingface.co/PaddlePaddle/UVDoc_onnx
- MonkeyOCRv2 (preprocesador de máscara de página): https://huggingface.co/zenosai/MonkeyOCRv2-S-Parsing
