# foliokestrel/folio-sbb-print-ocr

## Resumen

Folio SBB Print OCR es un modelo especializado en reconocimiento óptico de caracteres (OCR) para documentos históricos impresos, desarrollado por el usuario foliokestrel. Se trata de un lector CTC (Connectionist Temporal Classification) de tipo image-to-text que transcribe líneas de texto de escaneos históricos y produce una transcripción diplomática que preserva los glifos originales, incluidas las ligaduras de uso privado presentes en el ground truth OCR-D de la Biblioteca Estatal de Berlín (SBB). El modelo se distribuye principalmente como un archivo ONNX de 5,34 MB y está pensado para ejecutarse en CPU.

El modelo deriva de foliokestrel/folio-fraktur-line (lector Folio Early) mediante ajuste fino sobre el dataset SBB/OCR-D-GT-VD-SBB. Su relevancia radica en que aborda la transcripción de impresos históricos —incluida tipografía fraktur— con una tasa de error muy inferior a la de herramientas genéricas como el modelo frak2021 de Mannheim en el conjunto de evaluación propio: 3,69 % de edición frente a 15,72 %. Incorpora además utilidades para leer páginas PAGE XML, ALTO XML, bloques delimitados por Tesseract y rectángulos sobre escaneos completos.

El repositorio incluye scripts de inferencia (folio_fraktur.py, read_page.py, read_block.py, read_alto.py), ejemplos y datos de evaluación por obra. Los pesos completos declarados en los metadatos del Hub suman 1.332.847 parámetros. La licencia es CC BY-SA 4.0 y el modelo está marcado con inference: false en la model card, por lo que debe ejecutarse mediante los scripts provistos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC image-to-text (lector de líneas OCR), exportado a ONNX; arquitectura base no detallada en la información disponible |
| Parametros totales | 1.332.847 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa líneas de texto individuales, no secuencias de contexto) |
| Tipos de cuantizacion | no disponible (se distribuye un ONNX de 5,34 MB; no se detallan variantes de cuantización) |
| Idiomas soportados | no disponible (entrenado sobre impresos históricos alemanes y latinos del corpus SBB; la model card no declara lista de idiomas) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es un lector OCR basado en CTC que mapea una imagen de línea de texto a una secuencia de caracteres, sin mecanismo de atención autorregresiva. Se deriva del modelo foliokestrel/folio-fraktur-line mediante ajuste fino sobre el dataset SBB/OCR-D-GT-VD-SBB, el ground truth de OCR-D de la Biblioteca Estatal de Berlín. El entrenamiento se orienta a la transcripción diplomática, es decir, a reproducir fielmente los glifos históricos, incluidas las ligaduras codificadas en el área de uso privado de Unicode que emplea el corpus de referencia. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de su procedencia.

Una innovación destacable es la doble salida: además de la transcripción diplomática, el comando de lectura de páginas PAGE genera una copia de búsqueda que expande ligaduras habituales como *ch* y *ct* a letras ordinarias, facilitando la indexación y búsqueda. El paquete incluye además integración con OCR-D (escritura en un nuevo grupo METS y puntuación contra líneas PAGE corregidas), lectura de ALTO XML con comparación entre el OCR de archivo y la nueva lectura, y un lector de bloques que combina la detección de líneas de Tesseract con el reconocimiento de este modelo.

## Capacidades

- Transcripción diplomática de líneas de impresos históricos, preservando glifos y ligaduras de uso privado del corpus SBB.
- Generación de una copia de búsqueda con ligaduras comunes expandidas para indexación.
- Lectura de páginas segmentadas en PAGE XML con polígonos horizontales de TextLine dentro de elementos TextRegion, respetando el orden de regiones y líneas y conservando los identificadores.
- Lectura de páginas ALTO XML, comparando el texto de archivo con la nueva lectura y marcando rectángulos de línea inválidos.
- Lectura de rectángulos arbitrarios sobre escaneos completos (incluidos TIFF multipágina) mediante coordenadas en píxeles.
- Lectura de bloques delimitados manualmente, con detección de líneas delegada a Tesseract y reconocimiento en orden.
- Salida en TSV con ruta XML, ID de región, ID de línea, lectura diplomática y copia de búsqueda; opción JSONL con coordenadas.
- Ejecución en CPU y en navegador (demostraciones estáticas para párrafo de Berlín y lector ALTO).
- Integración con flujos OCR-D y exportación de lecturas agrupadas en ZIP con PAGE XML para revisión.
- No se documentan capacidades de razonamiento, código, matemáticas, visión general, tool calling ni agentes; el modelo es exclusivamente OCR de líneas.

## Casos de uso

- Digitalización de fondos históricos en bibliotecas: transcribir líneas de impresos alemanes y latinos con tipografía fraktur a partir de escaneos, obteniendo texto diplomático apto para investigación filológica y una copia de búsqueda para el catálogo.
- Enriquecimiento de catálogos y repositorios: procesar PAGE XML ya segmentado y unir las lecturas a metadatos mediante los IDs de región y línea conservados en el TSV.
- Indexación y búsqueda full-text de colecciones digitalizadas: usar la copia de búsqueda con ligaduras expandidas para que los motores de búsqueda encuentren términos que en la transcripción diplomática aparecen con glifos especiales.
- Flujos OCR-D en producción: transcribir un workspace OCR-D en un nuevo grupo METS y puntuar automáticamente contra líneas PAGE corregidas, como muestra el ejemplo incluido.
- Corrección y proofreading asistido: agrupar lecturas de párrafos con su página original en un ZIP con orden de lectura, coordenadas, texto diplomático y ortografía de búsqueda, para revisarlas en un editor PAGE XML.
- Procesamiento de archivos con ALTO existente: comparar el OCR de archivo con la nueva lectura línea a línea en el lector ALTO, priorizando la revisión humana donde discrepan.
- Extracción de fragmentos concretos de un escaneo: leer un rectángulo delimitado por el usuario (por ejemplo, un título o una línea citada) sin segmentar la página completa, útil en herramientas de consulta interactiva.
- Despliegue ligero en estaciones de trabajo sin GPU: al ejecutarse en CPU con un ONNX de 5,34 MB, puede integrarse en scripts de digitalización locales o en el navegador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre líneas enmascaradas de obras de catálogo de Berlín excluidas del ajuste fino:

| Conjunto de evaluación | Métrica | Folio SBB Print OCR | Mannheim frak2021 (mejor ajuste probado) |
|---|---|---|---|
| 1.393 líneas enmascaradas, 12 obras de Berlín (65.800 caracteres de referencia) | Tasa de edición (diplomática) | 3,69 % (2.429 ediciones) | 15,72 % |
| Misma evaluación, glifos comunes expandidos en ambos lados | Tasa de edición | 3,50 % | 6,19 % |
| 22 bloques de 12 obras de Berlín (14.045 caracteres de referencia) | Tasa de edición (flujo con Tesseract) | 7,94 % (1.115 ediciones; 261 de 269 cajas de línea coincidentes) | no disponible |

En los benchmarks de libros RIDGES y DTA19, la model card indica que tanto Mannheim como el modelo padre Folio Early obtuvieron mejores resultados que este modelo. Los resultados por obra y por modo están en evaluation/native-scores.json y evaluation/transfer-scores.json del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo OCR.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye como ONNX de 5,34 MB y está diseñado para ejecutarse en CPU; no requiere GPU.
- VRAM estimada: no aplica en el modo CPU; no se dispone de estimaciones para ejecución en GPU.
- GPU recomendadas: no disponible; no se documenta despliegue en GPU.
- GPU de consumo: el modelo cabe holgadamente en cualquier equipo por su tamaño (5,34 MB de pesos), aunque la información disponible no detalla requisitos de memoria en ejecución.
- Opciones de despliegue: scripts Python del repositorio (folio_fraktur.py, read_page.py, read_block.py, read_alto.py), runtime ONNX, integración OCR-D y ejecución en navegador en las demos estáticas; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El flujo con Tesseract para detección de líneas añade una dependencia externa (Tesseract con datos de idioma inglés instalados).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento en evaluación de Berlín | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Folio SBB Print OCR | OCR CTC (ONNX) | 1.332.847 | no aplica (líneas) | 3,69 % de edición (diplomática) | CC BY-SA 4.0 | Hugging Face, ejecución en CPU |
| Mannheim frak2021 | OCR fraktur | no disponible | no aplica (líneas) | 15,72 % en su mejor ajuste probado | no disponible en la información | Referenciado en la model card |
| Folio Early (folio-fraktur-line, modelo padre) | OCR CTC | no disponible | no aplica (líneas) | Mejor que este modelo en RIDGES y DTA19 | no disponible en la información | Hugging Face |
| Tesseract | OCR genérico | no aplica | no aplica | Usado solo para detección de líneas en el flujo de bloques | Apache 2.0 (no confirmado en la información) | Ampliamente disponible |

## Limitaciones y advertencias

- En los benchmarks de libros RIDGES y DTA19, Mannheim y el modelo padre Folio Early superaron a este modelo; su ventaja se limita al conjunto de evaluación de obras de Berlín.
- El modelo puede omitir diacríticos: en el ejemplo incluido, la referencia escribe *locïs* con diéresis y el modelo no la reproduce.
- El flujo de bloques con Tesseract obtuvo una tasa de edición del 7,94 %, más del doble que la evaluación por líneas (3,69 %), por lo que los errores de segmentación afectan al resultado final.
- La licencia CC BY-SA 4.0 impone compartir bajo la misma licencia las obras derivadas y exige atribución; conviene revisar las implicaciones para uso comercial y para la combinación con otros contenidos.
- La model card marca inference: false, por lo que la inferencia debe realizarse mediante los scripts del repositorio y no a través del pipeline estándar del Hub.
- No se declara una lista de idiomas soportados; el entrenamiento se centra en impresos históricos alemanes y latinos del corpus SBB, y el rendimiento fuera de ese dominio no está documentado.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un modelo CTC de OCR, los errores se manifiestan como sustituciones, omisiones o inserciones de caracteres, no como texto inventado de forma libre.
- Requiere PAGE XML con polígonos horizontales de TextLine en TextRegion y comprueba las dimensiones del ráster antes del reconocimiento; los rectángulos de línea inválidos se marcan individualmente en el TSV.
- El repositorio figura con un tamaño de 0,0 GB en los metadatos del Hub, dato que no refleja el contenido real y que conviene verificar al descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-sbb-print-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-fraktur-line
- Dataset de entrenamiento: https://huggingface.co/datasets/SBB/OCR-D-GT-VD-SBB
- Demo del párrafo de Berlín: https://foliokestrel-folio-fraktur-reader.static.hf.space/index.html#berlin-paragraph
- Demo del lector ALTO: https://foliokestrel-folio-fraktur-reader.static.hf.space/alto.html
- Resultados por obra: evaluation/native-scores.json (en el repositorio del modelo)
- Resultados en otros libros: evaluation/transfer-scores.json (en el repositorio del modelo)
- Evaluación de bloques impresos: evaluation/printed-blocks/README.md (en el repositorio del modelo)
- Evaluación de rectángulos manuales: evaluation/manual-rectangles/README.md (en el repositorio del modelo)
- Ejemplo OCR-D: ocrd/README.md (en el repositorio del modelo)
- Ejemplo de página de párrafo: examples/paragraph-page/README.md (en el repositorio del modelo)
- Ejemplo ALTO Junod: examples/junod/README.md (en el repositorio del modelo)
- Procedencia del ejemplo: examples/provenance.json (en el repositorio del modelo)
