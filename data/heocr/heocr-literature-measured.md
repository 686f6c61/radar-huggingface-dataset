# HeOCR/heocr-literature-measured

## Resumen

heocr-literature-measured (también publicado como heocr-tess-literature v1.1) es un modelo de reconocimiento óptico de caracteres (OCR) basado en Tesseract, desarrollado por HeOCR y especializado en texto literario hebreo moderno sin puntos diacríticos (unpointed). Se obtiene mediante fine-tuning directo de Rivok/tesseract-heb-rivok (Rivok Full), un modelo Tesseract para hebreo, y se distribuye como un archivo de pesos `heocr_literature.traineddata` en cuantización int8 bajo licencia Apache-2.0.

El modelo resuelve la transcripción de líneas escaneadas procedentes de libros de dominio público en hebreo, un caso de uso con demanda específica en digitalización de patrimonio bibliográfico. Su relevancia radica en la combinación de un entrenamiento con datos reales de escaneos (Internet Archive y textos de Project Ben-Yehuda) y un proceso explícito de descontaminación frente a los conjuntos de evaluación retenidos. No es un modelo generativo de lenguaje: es un motor OCR de arquitectura Tesseract, por lo que sus capacidades se limitan a reconocimiento de texto en imagen.

La versión v1.1 se retrenó tras eliminar del conjunto de entrenamiento todas las líneas recortadas de las páginas escaneadas que componen el benchmark de Rivok, además de líneas de un libro cuyo estatus de dominio público en Israel no pudo confirmarse, sustituyéndolas por líneas de las mismas fuentes y cohorte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Tesseract (motor OCR LSTM, no transformer) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR por línea de imagen) |
| Tipos de cuantización | int8 (archivo `.traineddata` empaquetado) |
| Idiomas soportados | hebreo (he), texto literario moderno sin puntos |
| Licencia | Apache-2.0 |
| Formato de pesos | Tesseract `.traineddata` (`heocr_literature.traineddata` / `heocr-tess-literature-v1.1.traineddata`) |

## Arquitectura y entrenamiento

El modelo es un checkpoint Tesseract en formato `.traineddata` derivado por fine-tuning de Rivok/tesseract-heb-rivok. No emplea una arquitectura transformer ni un mecanismo de atención de contexto largo: opera sobre imágenes de línea recortadas y produce la transcripción correspondiente. El archivo distribuido es int8 y procede del checkpoint en el paso 35.000 de entrenamiento.

El conjunto de entrenamiento consta de 36.192 líneas, con la misma mezcla de cohortes que v1.0: imágenes reales de líneas procedentes de libros escaneados de dominio público (escaneos de Internet Archive, textos de Project Ben-Yehuda), más las cohortes de replay y renderizadas de v1.0. Se realizaron 35.000 pasos de entrenamiento. Cada conjunto de entrenamiento superó la comprobación de descontaminación de HeOCR contra todos sus conjuntos de evaluación retenidos sin descartar nada, de modo que ninguna imagen de página de un conjunto retenido está presente en los datos de entrenamiento. Antes de la publicación, el archivo se comparó con v1.0 sobre un conjunto de desarrollo sin resultados peores; las cifras de desarrollo son internas y no se publican.

## Capacidades

- Reconocimiento OCR de texto hebreo moderno sin puntos diacríticos en impresión literaria.
- Procesamiento de imágenes de línea procedentes de escaneos de libros de dominio público.
- Integración en pipelines Tesseract estándar mediante el archivo `.traineddata`.
- No dispone de generación de texto, razonamiento, código, matemáticas ni visión general: es exclusivamente un motor OCR.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al hebreo (`he`); no se declaran otros idiomas.
- No incluye modo de pensamiento ni capacidades de audio.

## Casos de uso

- Digitalización de patrimonio bibliográfico: transcripción por líneas de libros hebreos escaneados de dominio público, usando el `.traineddata` como idioma personalizado en Tesseract para obtener texto plano indexable.
- Construcción de corpus para investigación lingüística: extracción masiva de texto hebreo sin puntos desde escaneos de Internet Archive o Project Ben-Yehuda, aprovechando que el modelo se entrenó con ese tipo de fuentes.
- Pipelines de OCR por lotes en servidores: despliegue con `tesseract --tessdata-dir` sobre directorios de imágenes recortadas por línea, con bajo consumo de memoria al ser un modelo int8.
- Búsqueda full-text sobre archivos históricos: generación de capas de texto para PDF escaneados y posterior indexación en motores de búsqueda.
- Revisión asistida de ediciones literarias: transcripción preliminar que un corrector humano valida, reduciendo el tiempo de tecleo en obras hebreas de imprenta.
- Evaluación comparativa de motores OCR: uso como referencia especializada en hebreo literario frente a modelos Tesseract genéricos o a modelos OCR basados en transformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que las cifras de evaluación retenida están pendientes y que se añadirán cuando la evaluación de HeOCR puntúe el archivo; también advierte de que las cifras de la tarjeta de v1.0 no son trasladables a v1.1. Las cifras de desarrollo son internas y no se reportan.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo Tesseract int8, la inferencia se ejecuta típicamente en CPU con huella de memoria reducida.
- GPU recomendadas: no disponible; no se requiere GPU para el uso estándar de Tesseract.
- Cabe en cualquier equipo consumer: el formato `.traineddata` está pensado para ejecutarse en CPU.
- Opciones de despliegue: Tesseract (CLI o librería) con `--tessdata-dir` apuntando al archivo `heocr_literature.traineddata`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HeOCR/heocr-literature-measured | Tesseract OCR (fine-tune) | he | int8 | Apache-2.0 | Hugging Face |
| Rivok/tesseract-heb-rivok | Tesseract OCR (base) | he | no disponible | no disponible en la información proporcionada | Hugging Face |
| HeOCR/heocr-tess-literature v1.0 | Tesseract OCR (versión previa) | he | no disponible | Apache-2.0 | Hugging Face (rama v1.0) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Ámbito restringido: solo hebreo moderno sin puntos diacríticos en impresión literaria; no se garantiza su comportamiento en hebreo con puntos, manuscritos, prensa o tipografías no literarias.
- Evaluación pendiente: no hay cifras públicas de evaluación retenida para v1.1, por lo que el rendimiento real en producción no está cuantificado.
- Las métricas de v1.0 no son válidas para v1.1 según la propia model card.
- Riesgo de errores de reconocimiento en escaneos de baja calidad, inclinación, ruido o tipografías inusuales; se recomienda validación humana en flujos críticos.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial; deben respetarse las atribuciones del archivo NOTICE del repositorio.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La model card advierte de que se eliminaron líneas de un libro cuyo estatus de dominio público en Israel no pudo confirmarse; conviene revisar el NOTICE antes de redistribuir datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-literature-measured
- Modelo base: https://huggingface.co/Rivok/tesseract-heb-rivok
- Versión v1.0: https://huggingface.co/HeOCR/heocr-tess-literature/tree/v1.0
- Project Ben-Yehuda (fuente de textos citada): no disponible como enlace en la información proporcionada
- Internet Archive (fuente de escaneos citada): no disponible como enlace en la información proporcionada
