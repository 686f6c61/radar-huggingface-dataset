# goodmai/DeepSeek-OCR-8bit

## Resumen

DeepSeek-OCR-8bit es una conversión al formato MLX del modelo DeepSeek-OCR, un sistema vision-language especializado en reconocimiento óptico de caracteres (OCR) y extracción de texto a partir de imágenes. El modelo original procede de DeepSeek y esta versión concreta ha sido adaptada por el usuario goodmai (a partir de la conversión previa de mlx-community) para su ejecución nativa en Apple Silicon mediante la librería mlx-vlm.

El modelo combina un codificador visual con un decodificador de lenguaje para transformar imágenes de documentos, capturas de pantalla o fotografías de texto en texto estructurado. Con aproximadamente 3.336 millones de parámetros y un tamaño de repositorio de 3,9 GB, está pensado para ejecutarse en hardware de consumo, en particular equipos Mac con chip Apple Silicon, sin necesidad de GPU dedicada.

Su relevancia radica en que democratiza el OCR de alta calidad en el ecosistema Apple: permite procesar documentos en local, con licencia MIT y soporte multilingüe, integrándose en aplicaciones de escritorio y flujos de trabajo que requieren privacidad de datos o funcionamiento sin conexión. La versión de 8 bits reduce el peso del modelo manteniendo una calidad de extracción razonable para tareas de digitalización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (codificador visual + decodificador de lenguaje), formato MLX |
| Parametros totales | 3.336.106.240 (aprox. 3,34 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (cuantizacion del modelo publicada) |
| Idiomas soportados | multilingue |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria transformers; pipeline image-text-to-text |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su naturaleza vision-language y su pipeline de image-text-to-text. Se trata de un modelo que empareja un codificador de imágenes con un decodificador de lenguaje, orientado específicamente a la tarea de OCR y extracción de texto desde imágenes. La versión publicada en este repositorio es una conversión a formato MLX realizada con mlx-vlm 0.3.10, partiendo de la conversión de prince-canuma/DeepSeek-OCR y, en última instancia, del modelo original de DeepSeek.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o mecanismos de atención lineal en la información proporcionada. El rasgo técnico destacable es su empaquetado en 8 bits y su adaptación al runtime MLX para Apple Silicon, lo que permite inferencia local eficiente en hardware de consumo.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes de documentos, capturas y fotografías.
- Extracción de texto estructurado a partir de imágenes (image-text-to-text).
- Procesamiento multilingüe de texto en imágenes.
- Conversión de documentos escaneados a texto digitalizado.
- Generación de descripciones de imágenes (según el ejemplo de uso de mlx-vlm: "Describe this image").
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Integración con pipelines de transformers y con la herramienta Basalt para macOS.

## Casos de uso

- Digitalización de documentos en local: el modelo permite convertir escaneos y fotografías de documentos en texto editable directamente en un Mac con Apple Silicon, sin enviar datos a servidores externos, lo que resulta adecuado para material confidencial.
- Extracción de texto de capturas de pantalla: útil para herramientas de productividad que necesitan capturar y procesar información visible en pantalla, aprovechando la inferencia local y de baja latencia del formato MLX.
- Procesamiento de facturas y recibos: el modelo puede extraer texto de imágenes de documentos financieros para su posterior volcado en sistemas de contabilidad, con la ventaja de mantener los datos en el dispositivo.
- Digitalización de archivos históricos o bibliográficos: para proyectos de preservación que requieren OCR multilingüe y procesamiento por lotes en equipos de sobremesa.
- Asistencia a la accesibilidad: conversión de imágenes con texto en voz o texto legible para usuarios con discapacidad visual, integrándose en aplicaciones de macOS.
- Preprocesamiento en pipelines de datos: uso del modelo como paso de OCR dentro de flujos de extracción de información (por ejemplo, para alimentar sistemas de búsqueda o RAG) ejecutados en hardware Apple.
- Automatización de la entrada de datos en aplicaciones de escritorio: integración mediante Basalt o mlx-vlm para digitalizar formularios y documentos en herramientas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 3,9 GB en formato 8-bit, por lo que se requiere al menos ese espacio de memoria unificada para cargar los pesos, más margen para el contexto y las activaciones.
- Hardware objetivo: Apple Silicon (macOS 27+, Swift 6.4 según la model card de Basalt), con memoria unificada suficiente; el modelo está empaquetado para MLX.
- GPU dedicadas: no se documenta soporte específico para A100, H100 o RTX 4090 en esta versión MLX; el formato está orientado a Apple Silicon.
- ¿Cabe en GPU de consumo? El tamaño de 3,9 GB sugiere que cabría en GPUs de consumo con suficiente VRAM, pero la versión publicada está adaptada a MLX, no a CUDA.
- Opciones de despliegue: mlx-vlm (Python), la aplicación Basalt para macOS (v0.11.0) con modo servidor REST, y potencialmente transformers para el modelo base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-OCR-8bit (este) | ~3,34 mil millones | no disponible | MIT | MLX, safetensors | Versión 8-bit para Apple Silicon |
| DeepSeek-OCR (original) | no disponible | no disponible | no disponible | no disponible | Modelo base de DeepSeek |
| prince-canuma/DeepSeek-OCR | no disponible | no disponible | no disponible | no disponible | Conversión intermedia usada como origen |
| mlx-community/DeepSeek-OCR-8bit | no disponible | no disponible | no disponible | MLX | Conversión previa de referencia |

No se dispone de datos suficientes para comparar rendimiento con alternativas de OCR como PaddleOCR, Tesseract o Donut; la información proporcionada no incluye métricas ni especificaciones de esos modelos.

## Limitaciones y advertencias

- La información sobre sesgos, calidad en distintos idiomas y tasas de alucinación no está documentada en la información disponible.
- Al ser una conversión de un modelo de terceros, puede heredar limitaciones del modelo original DeepSeek-OCR, no detalladas aquí.
- El formato MLX limita su uso a Apple Silicon; no es directamente desplegable en entornos CUDA sin reconversión.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo original de DeepSeek y de las conversiones intermedias.
- El modelo está cuantizado a 8 bits, lo que puede introducir una ligera pérdida de precisión frente a la versión de precisión completa.
- No se documentan límites de contexto ni de resolución de imagen; el rendimiento en documentos de gran tamaño o baja calidad no está verificado.
- El repositorio tiene pocas descargas (198) y ningún "like", por lo que su validación por la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/DeepSeek-OCR-8bit
- Conversión de origen: https://huggingface.co/mlx-community/DeepSeek-OCR-8bit
- Conversión intermedia: https://huggingface.co/prince-canuma/DeepSeek-OCR
- Model card original referenciada: https://huggingface.co/prince-canuma/DeepSeek-OCR
- Basalt (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (web): https://bas-alt.vercel.app
- Demo de ejecución: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FDeepSeek-OCR-8bit&role=ocr
