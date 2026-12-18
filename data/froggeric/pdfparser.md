# froggeric/pdfparser

## Resumen

`froggeric/pdfparser` es un repositorio de pesos fijados y verificados por checksum que agrupa los modelos necesarios para PDFParser, una aplicación nativa de macOS e iOS que convierte PDFs y artículos científicos en EPUB 3 reflowable (con MathML de presentación W3C), EPUB para Kindle, KEPUB, EPUB de maquetación fija, Markdown para LLM y JSONL para RAG. No es un modelo único entrenado por el autor: es un empaquetado reproducible de tres modelos de terceros redistribuidos sin modificar bajo Apache 2.0.

El componente principal es MinerU2.5-Pro (1,2B parámetros, backbone Qwen2-VL) cuantizado a 8 bits en formato MLX, orientado a la lectura de artículos académicos y STEM: orden de lectura en columnas múltiples, ecuaciones LaTeX densas y multilínea, matemáticas en línea, tablas OTSL que abarcan varias columnas, reparación de espaciado entre palabras roto en PDFs y eliminación limpia de cabeceras y avisos de copyright. El segundo componente es un paquete Core ML con PP-FormulaNet+ L y PP-DocLayoutV3 para OCR matemático rápido y refinamiento de maquetación en 25 clases, ejecutado sobre Apple Neural Engine.

Su relevancia radica en el despliegue 100 % local: toda la inferencia ocurre en Apple Silicon (GPU vía `mlx-swift-lm` o ANE vía Core ML), sin telemetría ni subida de documentos a la nube, lo que lo hace adecuado para flujos con documentos sensibles y para pipelines de conversión documental sin coste por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MinerU2.5-Pro con backbone Qwen2-VL (transformer multimodal); PP-FormulaNet+ L y PP-DocLayoutV3 como modelos auxiliares de OCR y layout |
| Parametros totales | 1,2B (MinerU2.5-Pro); no disponible para PP-FormulaNet+ L y PP-DocLayoutV3 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); Core ML `.mlpackage` para el paquete de OCR y layout |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 8-bit), `.mlpackage` (Core ML) |

## Arquitectura y entrenamiento

MinerU2.5-Pro emplea un backbone Qwen2-VL de 1,2B parámetros, es decir, un transformer multimodal con codificador visual y decodificador de lenguaje, especializado en comprensión de documentos. En este repositorio se distribuye la versión cuantizada a 8 bits en MLX, una conversión realizada por OpenGryd a partir de los pesos originales de OpenDataLab. El modelo se ejecuta mediante `mlx-swift-lm` sobre la GPU de Apple Silicon.

El paquete Core ML contiene PP-FormulaNet+ L, un modelo de reconocimiento de fórmulas matemáticas, y PP-DocLayoutV3, un modelo de análisis de maquetación documental con 25 clases, ambos desarrollados por Baidu PaddleOCR y convertidos a Core ML por MoraxCheng para ejecutarse en Apple Neural Engine. El repositorio no documenta detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni innovaciones de decodificación; únicamente indica que los pesos se redistribuyen sin modificar y que todos los archivos están fijados en `SHA256SUMS.txt` para verificación de integridad antes de su activación.

## Capacidades

- Conversión de PDF a EPUB 3 reflowable con MathML de presentación W3C.
- Generación de EPUB para Kindle, KEPUB, EPUB de maquetación fija, Markdown para LLM y JSONL para RAG.
- OCR matemático: transcripción de ecuaciones LaTeX densas y multilínea, y matemáticas en línea.
- Análisis de maquetación documental con 25 clases (PP-DocLayoutV3).
- Orden de lectura correcto en documentos de varias columnas.
- Extracción de tablas OTSL que abarcan varias columnas.
- Reparación de espaciado entre palabras roto en PDFs.
- Eliminación de cabeceras y avisos de copyright.
- Procesamiento de artículos académicos y documentos STEM.
- Inferencia 100 % local en Apple Silicon (GPU o Neural Engine), sin conexión a la nube.
- Soporte de macOS e iOS mediante la aplicación PDFParser.

## Casos de uso

- Digitalización de artículos científicos: el modelo convierte papers con columnas múltiples y ecuaciones complejas en EPUB 3 reflowable con MathML, preservando la notación matemática para lectura en e-readers y dispositivos móviles.
- Preparación de corpus para RAG: la salida en JSONL permite alimentar bases vectoriales con texto estructurado y limpio, sin cabeceras ni avisos de copyright, a partir de PDFs técnicos.
- Conversión de libros técnicos a Kindle: la generación de KEPUB y EPUB para Kindle hace que manuales y libros de matemáticas mantengan fórmulas y tablas legibles en dispositivos con pantalla pequeña.
- Extracción de tablas de informes: el soporte de tablas OTSL que abarcan varias columnas permite recuperar datos tabulares de informes financieros o técnicos para su posterior análisis.
- Flujos con documentos confidenciales: al ejecutarse íntegramente en el dispositivo sin telemetría ni subida a la nube, es adecuado para contratos, expedientes médicos o propiedad intelectual que no pueden salir del equipo.
- Generación de Markdown para LLM: la salida en Markdown permite alimentar asistentes o agentes con el contenido de documentos extensos manteniendo la estructura de secciones y fórmulas.
- Aplicaciones de lectura accesible en iOS: el paquete Core ML preintegrado en las compilaciones Release permite transcribir ecuaciones y refinar la maquetación sin descargas adicionales, útil en apps de estudio y lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 1,86 GB para MinerU2.5-Pro en MLX 8-bit, más unos 216 MB para el paquete Core ML de OCR matemático y layout; el tamaño total del repositorio es de 2,1 GB.
- GPU recomendadas: Apple Silicon (GPU vía `mlx-swift-lm` o Apple Neural Engine vía Core ML); no se documenta soporte para GPU NVIDIA.
- Cabe en equipos consumer: sí, en Mac y dispositivos iOS con Apple Silicon, dado el tamaño reducido de los pesos.
- Opciones de despliegue: `mlx-swift-lm` (MLX) y Core ML; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| `froggeric/pdfparser` (MinerU2.5-Pro 8-bit + PP-FormulaNet+ L + PP-DocLayoutV3) | 1,2B (principal) | no disponible | MLX safetensors, Core ML | Apache 2.0 | Conversión PDF a EPUB/Markdown/JSONL en Apple Silicon |
| `opendatalab/MinerU2.5-Pro-2605-1.2B` | 1,2B | no disponible | safetensors | Apache 2.0 | Modelo base original de MinerU2.5-Pro |
| `OpenGryd/MinerU2.5-Pro-2605-1.2B-MLX-8bit` | 1,2B | no disponible | MLX safetensors | Apache 2.0 | Cuantización MLX 8-bit del modelo base |
| `PaddlePaddle/PP-FormulaNet_plus-L` | no disponible | no disponible | Paddle | Apache 2.0 | OCR de fórmulas matemáticas |
| `PaddlePaddle/PP-DocLayoutV3` | no disponible | no disponible | Paddle | Apache 2.0 | Análisis de maquetación documental (25 clases) |

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por el autor, sino un empaquetado de pesos de terceros; las capacidades y limitaciones reales dependen de MinerU2.5-Pro, PP-FormulaNet+ L y PP-DocLayoutV3.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un pipeline de OCR y extracción, los errores se manifiestan como transcripciones incorrectas de texto o fórmulas, especialmente en documentos escaneados de baja calidad.
- No se especifican idiomas soportados ni longitud de contexto, por lo que el rendimiento multilingüe y con documentos muy extensos no está garantizado por la documentación disponible.
- La ejecución está restringida a Apple Silicon (MLX y Core ML); no hay soporte documentado para GPU NVIDIA ni para despliegue en servidores Linux.
- El paquete Core ML de OCR matemático y layout está orientado a macOS e iOS; su uso fuera de esas plataformas no está documentado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los modelos base originales (OpenDataLab y Baidu PaddleOCR) antes de redistribuir o comercializar derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria publicada.
