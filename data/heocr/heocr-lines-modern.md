# HeOCR/heocr-lines-modern

## Resumen

heocr-reader-modern v1.1 es un modelo OCR de reconocimiento de líneas que lee una línea impresa de hebreo moderno, incluyendo números, puntuación y texto en inglés que aparezca en ella. Lo desarrolla HeOCR y se distribuye como un fichero ONNX de 16,9 MB que forma parte del paquete `heocr` (por defecto para escaneos ordinarios desde la versión 0.4.25). El modelo resuelve un problema acotado: Tesseract localiza las líneas en la página y este modelo las transcribe, de modo que cuando la confianza de la lectura cae por debajo de un umbral (0,932) se conserva el texto de Tesseract.

La arquitectura combina capas convolucionales con un codificador transformer de 6 capas y salida CTC, con 8,4 millones de parámetros almacenados en 16 bits. Se entrenó desde cero en diciembre de 2026 con 14 millones de muestras derivadas de 594.255 líneas. La versión 1.1 se entrenó sin ninguna de las 1.087 imágenes del benchmark de Rivok Labs, a diferencia de la v1.0, que había usado 500 de ellas.

Es relevante porque cubre un nicho poco servido (OCR de documentos hebreos modernos escaneados) con un modelo muy pequeño que corre en CPU con ONNX Runtime, licencia Apache 2.0 para los pesos y una documentación explícita de las fuentes de entrenamiento y de sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Convoluciones + codificador transformer de 6 capas con salida CTC |
| Parametros totales | 8,4 millones (almacenados en 16 bits) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: entrada de una línea de imagen de 48 px de alto y ancho variable; salida de secuencia de caracteres |
| Tipos de cuantizacion | Pesos en 16 bits en el fichero ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | Hebreo (`he`), con números, puntuación y texto en inglés presente en la línea |
| Licencia | Apache 2.0 (pesos); las líneas de entrenamiento conservan sus propias licencias |
| Formato de pesos | ONNX (`heocr-reader-modern-v1.1.onnx`, 16.933.302 bytes, SHA-256 `e046c16fda0c3e34742eb8c97c26761621a1771e260a321ff3771068a0fe0a87`) |

## Arquitectura y entrenamiento

El modelo es una red de reconocimiento de líneas tipo CRNN con atención: bloques convolucionales que extraen rasgos de la imagen de la línea (gris, 48 píxeles de alto, valores normalizados como `1 - pixel/255`) seguidos de un codificador transformer de 6 capas y una cabeza CTC que emite caracteres en el orden en que aparecen en la página, de izquierda a derecha. El alfabeto (`heocr.crnn.alphabet`) y el umbral de confianza (`heocr.crnn.min_confidence`, 0,932) se guardan en los metadatos del fichero ONNX. Se entrenó desde cero y no continúa ningún otro modelo.

El entrenamiento de la v1.1 se realizó en diciembre de 2026 con 14 millones de muestras a partir de 594.255 líneas: 333.672 líneas de documentos inventados por el generador de HeOCR con aspecto de fotos de móvil; 123.858 de tablas estadísticas impresas y escaneadas (Oficina Central de Estadística, 58.728; Instituto Nacional de Seguros, 62.417; Banco de Israel, 2.713); 93.378 pares de líneas de impresión hebrea de dominio público (CC BY-SA 4.0); 26.903 de actas plenarias de la Kneset (23.410) y boletines oficiales (3.493); 6.125 de 109 documentos públicos; 4.422 hojas propias fotografiadas y escaneadas; 4.417 formularios, cartas y avisos inventados; y 1.480 de 17 páginas impresas de documentos públicos. Varias de esas fuentes no tienen licencia abierta y se usaron solo para entrenamiento al amparo del uso legítimo israelí (sección 19 de la ley de derechos de autor de 2007); un sitio con 100 líneas (0,02 %) permite únicamente uso no comercial.

## Capacidades

- Reconocimiento de texto (OCR) sobre una línea impresa de hebreo moderno, con números, puntuación y texto en inglés incrustado.
- Lectura de escaneos y copias limpias de documentos modernos: cartas, formularios, tablas, informes y boletines oficiales.
- Salida de caracteres en orden de página (izquierda a derecha); el orden de lectura lo reconstruye la herramienta `heocr`.
- Procesamiento por lotes de líneas e imágenes de ancho arbitrario.
- Ejecución en CPU con ONNX Runtime, sin GPU.
- Integración con un umbral de confianza configurable (0,932) para delegar en Tesseract las líneas dudosas.
- No soporta visión general, tool calling, agentes ni razonamiento multimodal: es un modelo de imagen a texto de una sola tarea.

## Casos de uso

- Digitalización de boletines oficiales y actas parlamentarias: el modelo transcribe líneas de impresión moderna con números y puntuación, adecuado porque se entrenó con 26.903 líneas de la Kneset y del boletín oficial.
- Extracción de tablas estadísticas escaneadas: 123.858 líneas de tablas de la Oficina Central de Estadística, el Instituto Nacional de Seguros y el Banco de Israel forman parte del entrenamiento, lo que encaja con informes y series numéricas.
- Procesamiento de formularios y cartas administrativas: el modelo lee líneas de formularios inventados y documentos públicos; combinado con el umbral de confianza, las líneas dudosas se resuelven con Tesseract.
- Pipeline de OCR en CPU para servidores sin GPU: al pesar 16,9 MB y ejecutarse con ONNX Runtime, permite procesar lotes de escaneos en hardware modesto.
- Verificación cruzada de importes y cifras: `heocr` marca los números que este modelo y Tesseract leen de forma distinta, útil en facturas y extractos donde un error de coma o punto es crítico.
- Digitalización de archivo de documentos públicos de organismos y universidades: el modelo se entrenó con 109 documentos de entidades públicas y sin ánimo de lucro, por lo que se ajusta a ese tipo de maquetación.
- Normalización de texto hebreo para búsqueda y recuperación: la salida en orden de página alimenta índices de texto completo una vez que `heocr` reordena las líneas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que no existe un resultado de evaluación independiente para este fichero y que HeOCR solo publica cifras de páginas que no participaron en el entrenamiento ni en la selección del modelo, y para sistemas completos en lugar de ficheros individuales; esas cifras están en la página de benchmarks de HeOCR.

El único dato de evaluación publicado es la comprobación de memorización: se dieron 9.416 líneas de entrenamiento con parte de la imagen recortada o tapada y se contaron las palabras escritas que ya no aparecían en la imagen. Quedaron 4 palabras a juzgar (3 en tablas estadísticas sobre 4.581 líneas, 1 en documentos públicos sobre 2.987, 0 en documentos de oficina sobre 958 y 0 en páginas públicas impresas sobre 890); las cuatro se consideraron errores de lectura por caracteres cortados en el borde.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el fichero ONNX ocupa 16,9 MB y 8,4 millones de parámetros en 16 bits, por lo que cabe en memoria RAM de cualquier equipo.
- GPU recomendadas: no aplica; el modelo está pensado para ejecutarse en CPU con ONNX Runtime.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte de ONNX Runtime, aunque no es el escenario previsto.
- Opciones de despliegue: ONNX Runtime directamente, o el paquete `heocr` (descarga con `heocr --download-model heocr_lines_modern`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| heocr-reader-modern v1.1 | 8,4 M | Línea de 48 px de alto, ancho variable | Apache 2.0 | ONNX en Hugging Face, incluido en el paquete `heocr` |
| heocr-reader-modern v1.0 | no disponible | Igual que v1.1 | Apache 2.0 | Permanece en el mismo repositorio |
| Tesseract (hebreo) | no disponible | Línea o página completa | Apache 2.0 (según distribución) | Ampliamente disponible; se usa junto a este modelo en `heocr` |
| Otros OCR de línea en hebreo | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a estos elementos porque la información disponible no incluye datos de parámetros, contexto ni rendimiento de los lectores alternativos. La relación con Tesseract es complementaria: Tesseract detecta las líneas y su texto se conserva cuando la confianza de este modelo baja de 0,932.

## Limitaciones y advertencias

- No está diseñado para fotos, impresión antigua, texto con puntuación vocálica como uso principal ni escritura manuscrita.
- En escaneos tenues y copias malas confunde letras de forma similar (ח, ה y ת; ו y י; ב y כ).
- Puede leer mal un número con aparente seguridad y, en copias pobres, leer la coma de un importe como punto; conviene revisar contra la página las cifras que importen.
- El umbral de confianza de 0,932 delega en Tesseract las líneas dudosas, pero no elimina los errores en líneas que el modelo cree seguras.
- La comprobación de memorización es una muestra y no puede demostrar que el modelo no repita texto de entrenamiento.
- Fuentes de entrenamiento sin licencia abierta: parte de las líneas se usaron solo para entrenamiento al amparo del uso legítimo israelí y no se publican; un sitio con 100 líneas (0,02 %) permite únicamente uso no comercial.
- La licencia Apache 2.0 cubre los pesos, no las líneas de entrenamiento, que mantienen sus licencias respectivas (CC BY-SA 4.0, CC0, CC BY 4.0, licencias abiertas o uso solo para entrenamiento).
- Sesgos conocidos: no disponibles.
- El repositorio figura con 0 descargas y 0 likes y un tamaño de 0,0 GB en la ficha de Hugging Face, coherente con un lanzamiento reciente.

## Enlaces

- Hugging Face: https://huggingface.co/HeOCR/heocr-lines-modern
- Repositorio del proyecto: https://github.com/HeOCR/heocr
- Página de benchmarks de HeOCR: https://heocr.org/en/benchmarks.html
- Incidencias y solicitudes de exclusión de editores: https://github.com/HeOCR/heocr/issues
- Ficheros de licencia y créditos en el repositorio del modelo: `LICENSE`, `NOTICE`, `NOTICE.v1.0`, `CREDITS.heocr_lines_modern.txt`
