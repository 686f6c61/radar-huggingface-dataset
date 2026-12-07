# foliokestrel/tesseract-nld-historical-newspapers

## Resumen

Tesseract-nld-historical-newspapers es un modelo de reconocimiento óptico de caracteres (OCR) especializado en prensa histórica neerlandesa, publicado por el usuario foliokestrel en Hugging Face. No se trata de un modelo neuronal de pesos en el sentido habitual, sino de un fichero de idioma `traineddata` para el motor Tesseract 5 (y compatible con Tesseract 4.1.1), identificado internamente con el código `folio_nld_news`. Su propósito es reducir los errores de transcripción que el modelo neerlandés estándar de Tesseract comete sobre digitalizaciones de periódicos antiguos, con tipografías, manchas y maquetación propias de los siglos XIX y XX.

El modelo se distribuye como un binario de 8,90 MB que se ejecuta íntegramente en CPU, sin necesidad de GPU. El repositorio incluye además perfiles alternativos (expanded, integer, expanded-integer) y utilidades de descarga, configuración de salida y evaluación. Está entrenado sobre el conjunto de datos foliokestrel/kb-impact-dutch-newspaper-ocr-lines, derivado de la hemeroteca de la Koninklijke Bibliotheek (KB) neerlandesa.

Su relevancia actual radica en que demuestra que un ajuste específico de bajo coste sobre Tesseract puede recortar a la mitad las diferencias de caracteres frente al modelo estándar en pasajes de periódicos no vistos durante el entrenamiento, lo que lo hace útil para proyectos de digitalización masiva que necesitan texto buscable fiable sin recurrir a modelos neuronales pesados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LSTM de Tesseract (motor OCR clásico, no transformer) |
| Parámetros totales | no disponible (fichero de idioma de 8,90 MB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada por imagen o línea; sin ventana de tokens) |
| Tipos de cuantización | no disponible; se ofrecen variantes de modelo: original (8,90 MB), integer (6,07 MB), expanded y expanded-integer |
| Idiomas soportados | neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.traineddata` (formato nativo de Tesseract) |

## Arquitectura y entrenamiento

El modelo es un fichero de idioma para Tesseract, cuyo reconocedor se basa en redes LSTM sobre características de imagen, no en un transformer. Se ha entrenado específicamente sobre líneas OCR de periódicos históricos neerlandeses procedentes del dataset foliokestrel/kb-impact-dutch-newspaper-ocr-lines, con títulos de catálogo normalizados distintos para los conjuntos de entrenamiento, validación y confirmación (cuatro títulos en validación y tres en confirmación), de modo que la evaluación se realiza sobre publicaciones no vistas.

La model card detalla tres paneles de evaluación (líneas sueltas, párrafos con líneas fijas y párrafos nativos) y compara el modelo adaptado frente al `tessdata_best` neerlandés estándar. Además del fichero principal, el repositorio ofrece perfiles alternativos: el modelo expanded reduce aún más los errores (2.500 diferencias de caracteres frente a 2.869 en 103 pasajes recortados), y el modelo integer, de 6,07 MB, es 1,24 veces más rápido en un hilo de CPU a costa de un ligero aumento de errores en escaneos completos (4.789 frente a 4.649). No se documentan fases de RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Reconocimiento de texto impreso en neerlandés sobre imágenes de periódicos históricos.
- Lectura de líneas sueltas (`--psm 7`), párrafos recortados (`--psm 6`) y páginas completas con detección automática de maquetación (`--psm 3`).
- Generación de salidas en texto plano, PDF buscable, hOCR y TSV.
- Integración con OCRmyPDF para añadir capa de texto buscable a PDF escaneados existentes.
- Ejecución en CPU sin GPU, con un fichero de 8,90 MB (o 6,07 MB en la variante integer).
- Herramientas auxiliares incluidas: script de descarga con verificación SHA-256, manifiesto de modelo y utilidad offline para revisar rectángulos de palabras en páginas de Delpher.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Digitalización masiva de hemerotecas: aplicar el modelo sobre lotes de escaneos de periódicos neerlandeses para producir texto buscable con una tasa de error aproximadamente la mitad que el modelo estándar, reduciendo la necesidad de corrección manual.
- Creación de PDF buscables en archivos: usar OCRmyPDF junto con el fichero `folio_nld_news` para añadir una capa de texto a PDF históricos preservando la imagen original.
- Investigación histórica y humanidades digitales: extraer texto de páginas concretas para análisis de contenido, búsqueda de términos y minería de datos sobre prensa antigua.
- Verificación de transcripciones de Delpher: emplear la herramienta de revisión incluida para localizar rectángulos de palabras que discrepan con la transcripción corregida del archivo y priorizar la revisión manual.
- Indexación y motores de búsqueda internos: generar hOCR y TSV para alimentar índices de búsqueda con coordenadas de palabras sobre la página.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con un binario pequeño, puede desplegarse en contenedores ligeros o máquinas modestas para pipelines de digitalización continuos.
- Extracción de líneas para reentrenamiento: usar las salidas para construir o ampliar conjuntos de datos de líneas OCR de prensa neerlandesa.

## Benchmarks y rendimiento

La model card proporciona diferencias de caracteres (inserciones, eliminaciones y sustituciones) frente a la transcripción de referencia del archivo; menor es mejor.

| Panel e entrada | Elementos | Neerlandés estándar | Neerlandés adaptado |
|---|---:|---:|---:|
| Validación · líneas sueltas | 550 | 1.714 (13,0 %) | 1.024 (7,7 %) |
| Validación · párrafos con líneas fijas | 73 | 3.473 (13,2 %) | 1.653 (6,3 %) |
| Validación · párrafos nativos | 73 | 1.435 (5,4 %) | 800 (3,0 %) |
| Confirmación · líneas sueltas | 200 | 1.727 (28,7 %) | 679 (11,3 %) |
| Confirmación · párrafos con líneas fijas | 103 | 9.277 (24,5 %) | 4.368 (11,5 %) |
| Confirmación · párrafos nativos | 103 | 5.311 (14,0 %) | 2.869 (7,6 %) |

En los 103 párrafos nativos de confirmación, 102 mejoraron, 1 empató y 0 empeoraron. Sobre escaneos completos, los 103 pasajes marcados arrojaron 6.867 diferencias con el modelo estándar y 4.649 con el adaptado. El modelo expanded logró 2.500 diferencias frente a 2.869 en los pasajes recortados.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; no requiere VRAM.
- Tamaño en disco: 8,90 MB el fichero original y 6,07 MB la variante integer.
- Cualquier CPU moderna es suficiente; el modelo integer corre 1,24 veces más rápido que el original en un solo hilo.
- No necesita GPU (A100, H100, RTX 4090 u otras no son necesarias ni aplicables).
- Despliegue mediante el binario `tesseract` (versiones 4.1.1 y 5.5.1 probadas), con `--tessdata-dir` apuntando al directorio del modelo.
- Integración con OCRmyPDF para PDF escaneados.
- Latencia y throughput: no se publican cifras absolutas de tiempo por página; solo la comparación relativa de velocidad entre variantes.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| foliokestrel/tesseract-nld-historical-newspapers | Fichero de idioma Tesseract | 8,90 MB (6,07 MB integer) | nl | Apache 2.0 | Ajustado a prensa histórica neerlandesa |
| tessdata_best (neerlandés estándar) | Fichero de idioma Tesseract | no disponible | nl | Apache 2.0 | Referencia base; mayor tasa de error en prensa histórica según la model card |
| Modelos OCR neuronales (p. ej. TrOCR, Donut) | Transformer visión-texto | cientos de millones de parámetros | multilingüe según variante | variable | Requieren GPU o CPU potente; no comparados en la información disponible |

No se dispone de comparaciones directas con modelos neuronales de OCR en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta neerlandés; no está pensado para otros idiomas.
- La evaluación cubre el reconocimiento dentro de regiones marcadas; el orden de lectura en escaneos completos con varias columnas debe revisarse manualmente.
- No se documenta el comportamiento con escritura manuscrita ni con texto moderno.
- Riesgo de errores en tipografías muy degradadas, manchas o maquetaciones complejas; la model card recomienda comprobar el orden de lectura en páginas completas.
- En dos páginas de Haarlem, el OCR de página completa con el modelo expanded no encontró como palabras completas los siete términos de prueba que el ALTO corregido de la KB sí localizaba; conviene comprobar si el archivo ya ofrece texto corregido antes de re-OCR.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución.
- Al ser un fichero de idioma y no un modelo generativo, no ofrece razonamiento, tool calling ni generación libre de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/tesseract-nld-historical-newspapers
- Dataset de entrenamiento: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Resultados de evaluación: evaluation/summary.json (en el repositorio)
- Perfil expanded: profiles/expanded/README.md (en el repositorio)
- Perfil integer: profiles/integer/README.md (en el repositorio)
- Perfil expanded-integer: profiles/expanded-integer/README.md (en el repositorio)
- Script de descarga: download_model.py (en el repositorio)
- Manifiesto del modelo: config.json (en el repositorio)
- Compatibilidad entre versiones de Tesseract: compatibility/README.md (en el repositorio)
- Ejemplo con OCRmyPDF: examples/ocrmypdf/README.md (en el repositorio)
- Ejemplo Delpher: examples/delpher/README.md (en el repositorio)
- Revisión de rectángulos de palabras: examples/delpher/review/README.md (en el repositorio)
- Ejemplo de PDF: example/paragraph.pdf (en el repositorio)
- Referencia de archivo y coordenadas: example/source.json (en el repositorio)
