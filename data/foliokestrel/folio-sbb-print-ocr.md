# foliokestrel/folio-sbb-print-ocr

## Resumen

Folio SBB Print OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de líneas de texto impreso histórico, en particular de obras en letra fraktur y tipos antiguos de la colección de la Biblioteca Estatal de Berlín (Staatsbibliothek zu Berlin, SBB). Lo desarrolla el autor independiente foliokestrel y deriva de su modelo base foliokestrel/folio-fraktur-line, del que se distribuye una versión cuantizada. Con 1.332.847 parámetros (aproximadamente 1,3 millones), es un modelo muy compacto orientado a inferencia en CPU.

El modelo resuelve un problema concreto: la transcripción diplomática de documentos históricos preservando glifos originales, incluidas las ligaduras codificadas en el rango de uso privado de Unicode que emplea el estándar OCR-D de la SBB. Además de la lectura diplomática, genera una copia de búsqueda que expande ligaduras comunes como "ch" y "ct" a letras ordinarias, lo que facilita la recuperación de texto en catálogos y herramientas de búsqueda.

Es relevante porque demuestra que un modelo de apenas 5,34 MB en formato ONNX puede superar a motores OCR consolidados como Tesseract con el modelo Mannheim frak2021 en su conjunto de evaluación: 3,69% de CER estricto frente a 15,72% del mejor ajuste probado de Mannheim sobre 1.393 líneas enmascaradas de doce obras del catálogo berlinés. El modelo se publica bajo licencia CC BY-SA 4.0 y admite entrada tanto de imágenes de línea como de ficheros PAGE XML con polígonos de línea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo image-to-text con decodificación CTC; arquitectura de red concreta no especificada en la información) |
| Parametros totales | 1.332.847 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa líneas de texto individuales; sin ventana de contexto de tokens declarada) |
| Tipos de cuantizacion | Versión cuantizada distribuida en ONNX (5,34 MB); tipos concretos no disponibles |
| Idiomas soportados | No disponibles (entrenado sobre texto impreso histórico en alemán y latín según los ejemplos; no se declara lista de idiomas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La información disponible indica que el modelo emplea decodificación CTC (Connectionist Temporal Classification) para la tarea image-to-text, lo que es coherente con un reconocedor de líneas de texto que alinea secuencias de caracteres con la imagen sin segmentación explícita a nivel de carácter. El modelo base es foliokestrel/folio-fraktur-line, del que esta versión es una cuantización afinada. No se detalla en la información proporcionada la arquitectura interna exacta (número de capas, tipo de extractor visual, dimensiones ocultas) ni el número de tokens de entrenamiento.

El entrenamiento se apoya en el conjunto de datos SBB/OCR-D-GT-VD-SBB, el ground truth de OCR-D de la Biblioteca Estatal de Berlín, y se afinó sobre obras del catálogo berlinés. La evaluación se realizó sobre 1.393 líneas enmascaradas procedentes de doce obras mantenidas fuera del ajuste fino, lo que indica una separación entre datos de entrenamiento y de evaluación. No se especifica en la información si hubo RLHF, DPO u otras fases de alineación, algo poco habitual en un modelo OCR de este tamaño.

La innovación técnica destacable es la doble salida: una transcripción diplomática que conserva glifos históricos y caracteres de uso privado (por ejemplo, U+F502 para la ligadura "ch"), y una copia de búsqueda que aplica un conjunto documentado y pequeño de sustituciones (expansión de ligaduras, plegado de ſ larga a s, conversión de vocal con "e" volada a diéresis) para mejorar la recuperación. El modelo se distribuye como ONNX de 5,34 MB para ejecución en CPU.

## Capacidades

- Reconocimiento de texto impreso histórico en líneas individuales a partir de imágenes raster.
- Transcripción diplomática que preserva glifos históricos y ligaduras del rango de uso privado de Unicode del estándar OCR-D.
- Generación de copia de búsqueda con expansión de ligaduras y plegado de formas históricas para recuperación de texto.
- Procesamiento de páginas segmentadas mediante PAGE XML: lee polígonos horizontales de TextLine dentro de elementos TextRegion y produce un TSV con ruta XML, ID de región, ID de línea, lectura diplomática y copia de búsqueda.
- Verificación de dimensiones del raster antes del reconocimiento y comprobación de coherencia entre XML e imagen.
- Reutilización de una única sesión de modelo para procesar lotes de imágenes de línea recortadas.
- Soporte de entrada de imagen separada mediante el parámetro --image cuando el raster no está referenciado en el XML.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.

## Casos de uso

- Digitalización de fondos históricos en bibliotecas: el modelo transcribe líneas de impresos antiguos en fraktur preservando glifos originales, lo que permite generar transcripciones diplomáticas fieles para proyectos de humanidades digitales con recursos de cómputo limitados, al ejecutarse en CPU.
- Construcción de índices de búsqueda sobre colecciones digitalizadas: la copia de búsqueda expande ligaduras y pliega formas históricas, de modo que un usuario que busque "codicis" encuentra líneas que en la transcripción diplomática aparecen con glifos especiales; en la prueba del autor la búsqueda exacta pasó de 59,0% a 91,2% de pares palabra-línea recuperados.
- Integración en pipelines OCR-D existentes: al aceptar PAGE XML con polígonos de TextLine, el modelo puede insertarse como lector de líneas dentro de flujos de trabajo ya segmentados, sustituyendo o complementando motores como Tesseract en la fase de reconocimiento.
- Enriquecimiento de catálogos bibliográficos: el TSV de salida conserva los ID de región y línea, lo que permite unir las lecturas con anotaciones, registros catalográficos o herramientas de anotación sin perder la trazabilidad.
- Corrección y comparación de transcripciones: las herramientas incluidas permiten exportar muestras desde PAGE XML transcrito, enmascarar las referencias y comparar CER estricto, CER de búsqueda y coincidencias exactas de línea frente a otros lectores como Mannheim frak2021.
- Despliegue en entornos sin GPU: con 5,34 MB en ONNX y ejecución en CPU, es adecuado para estaciones de trabajo de digitalización, servidores modestos o procesamiento por lotes nocturno de grandes volúmenes de páginas.
- Investigación en OCR histórico: sirve como línea base reproducible y de código abierto (CC BY-SA 4.0) para experimentos sobre transcripción diplomática y evaluación de recuperación de texto en corpus históricos.

## Benchmarks y rendimiento

Resultados sobre 1.393 líneas enmascaradas de doce obras del catálogo berlinés mantenidas fuera del ajuste fino. CER estricto = sustituciones, inserciones y borrados divididos entre caracteres de referencia, tras normalización NFC y de espacios. CER de búsqueda aplica expansiones de glifos adicionales a predicciones y referencias. Menor CER es mejor.

| Lector y ajuste | CER estricto | CER de búsqueda | Líneas diplomáticas exactas / 1.393 | Lecturas vacías |
|---|---:|---:|---:|---:|
| Folio SBB Print OCR | 3,69% | 3,50% | 590 | 0 |
| Mannheim frak2021, raw line | 15,72% | 6,19% | 123 | 2 |
| Mannheim, raw line redimensionado a 48 px con márgenes blancos | 25,77% | 19,75% | 88 | 2 |
| Mannheim, single line redimensionado a 48 px con márgenes blancos | 27,00% | 19,00% | 115 | 153 |
| Mannheim, single line a tamaño original | 32,25% | 24,68% | 117 | 201 |
| Folio Early | 39,58% | 32,01% | 31 | 4 |

El modelo realizó 2.429 ediciones sobre 65.800 caracteres de referencia (3,69%). Con glifos comunes expandidos en ambos lados de la comparación, las tasas fueron 3,50% y 6,19% para Folio SBB y Mannheim respectivamente. En los benchmarks separados de libros RIDGES y DTA19, Mannheim y el lector padre Folio Early obtuvieron mejores resultados que este modelo. En la prueba de búsqueda exacta de tokens sobre las doce obras, con 494 palabras de referencia de al menos cuatro caracteres presentes en al menos dos obras, la búsqueda sobre predicciones diplomáticas recuperó 1.533 de 2.600 pares palabra-línea relevantes (59,0%), mientras que la copia expandida recuperó 2.372 (91,2%), con siete pares adicionales ausentes de las referencias transcritas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo documentado; el modelo está pensado para ejecución en CPU. El fichero ONNX ocupa 5,34 MB, por lo que la huella de memoria es mínima (del orden de decenas de MB incluyendo el runtime de ONNX).
- GPU recomendadas: no se especifican; al ser un modelo de 1,3 millones de parámetros, cualquier GPU moderna podría ejecutarlo, pero la documentación se centra en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; no requiere tarjeta gráfica dedicada.
- Opciones de despliegue: runtime de Python propio incluido en el repositorio (folio_fraktur.py, read_page.py) sobre ONNX Runtime; el modelo se descarga con huggingface_hub. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a esta tarea image-to-text.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor indica que la inferencia se realiza en CPU y que el runtime de Python puede reutilizar una única sesión de modelo para lotes de líneas recortadas, lo que reduce la sobrecarga de inicialización.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | CER estricto (conjunto SBB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio SBB Print OCR | 1.332.847 | OCR CTC, ONNX, CPU | 3,69% | CC BY-SA 4.0 | Hugging Face |
| Mannheim frak2021 (Tesseract) | No disponible | OCR Tesseract, traineddata | 15,72% (mejor ajuste) | No disponible en la información | Distribución externa vía Tesseract |
| Folio Early (modelo padre) | No disponible | OCR | 39,58% | No disponible en la información | Hugging Face (folio-fraktur-line) |

En los benchmarks de libros RIDGES y DTA19, tanto Mannheim como Folio Early superaron a Folio SBB Print OCR, lo que indica que la ventaja del modelo está acotada al dominio del catálogo berlinés sobre el que se afinó.

## Limitaciones y advertencias

- El rendimiento superior se limita al conjunto de evaluación de la SBB; en los benchmarks de libros RIDGES y DTA19, Mannheim y el modelo padre Folio Early obtuvieron mejores resultados, por lo que la generalización a otros corpus históricos no está garantizada.
- El modelo puede omitir marcas diacríticas: en el ejemplo documentado no detectó la diéresis de "locïs" presente en la referencia.
- La transcripción diplomática conserva caracteres de uso privado de Unicode, lo que puede romper herramientas de búsqueda o visualización que no los gestionen; para esos casos debe usarse la copia de búsqueda.
- La copia de búsqueda aplica un conjunto pequeño y documentado de sustituciones y preserva caracteres de uso privado no listados y grafías históricas, por lo que no equivale a una normalización lingüística completa.
- En la prueba de búsqueda, la copia expandida devolvió siete pares palabra-línea adicionales ausentes de las referencias transcritas, lo que sugiere posibles falsos positivos en recuperación.
- Requiere páginas segmentadas con polígonos horizontales de TextLine dentro de elementos TextRegion; no realiza segmentación de página por sí mismo.
- No se declaran sesgos conocidos ni lista de idiomas soportados; el entrenamiento se centra en impresos históricos alemanes y latinos del catálogo berlinés.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución, lo que condiciona el uso comercial y la redistribución de adaptaciones.
- No se documentan resultados de benchmarks fuera de los conjuntos indicados ni latencia o throughput medidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-sbb-print-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-fraktur-line
- Dataset de entrenamiento: https://huggingface.co/datasets/SBB/OCR-D-GT-VD-SBB
- Tabla de codificación OCR-D: https://ocr-d.de/en/gt-guidelines/trans/ocr_d_koordinationsgremium_codierung.html
- Puntuaciones por obra y modos probados (evaluation/native-scores.json): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/evaluation/native-scores.json
- Resultados en otros libros (evaluation/transfer-scores.json): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/evaluation/transfer-scores.json
- Puntuaciones de búsqueda (evaluation/search-scores.json): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/evaluation/search-scores.json
- Código de evaluación de búsqueda (evaluation/search_eval.py): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/evaluation/search_eval.py
- Transformaciones de búsqueda (search_text.py): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/search_text.py
- Guía de entrenamiento y descarga de Mannheim (training/README.md): https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/training/README.md
