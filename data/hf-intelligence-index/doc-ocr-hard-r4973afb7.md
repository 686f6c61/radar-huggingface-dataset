# hf-intelligence-index/doc-ocr-hard-r4973afb7

## Resumen

`hf-intelligence-index/doc-ocr-hard-r4973afb7` es un paquete de OCR offline para archivística literaria, publicado por el autor `hf-intelligence-index`. No es un modelo generativo al uso, sino un pipeline completo de reconocimiento de texto sobre escaneos JPEG: incluye preprocesado de imagen, detección de líneas y *layout*, reconocedores CTC convolucionales y un decodificador de canal ruidoso multilingüe. Se distribuye con pesos ONNX y PyTorch, librería nativa `language.so` y ruedas de dependencias para instalar sin red.

La relevancia práctica viene de tres restricciones de diseño explícitas: funciona en CPU, no realiza ninguna llamada de red y no requiere claves de API ni paquetes de idioma adicionales. Está orientado a material de archivo en inglés, francés y alemán, con tipografía degradada y páginas escaneadas en orientación vertical, incluidas rotaciones de 90 grados. El vocabulario y las estadísticas n-gram se derivan de textos de dominio público de Project Gutenberg.

El modelo base de reconocimiento es el reconocedor móvil latino PP-OCRv5 de PaddlePaddle (Apache 2.0). El resto de componentes locales son pequeños diccionarios de estado PyTorch entrenados específicamente para esta tarea. El repositorio figura con tamaño 0.0 GB, 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: deteccion y layout por componentes conexas y proyeccion, reconocimiento CTC convolucional, decodificador estadistico de canal ruidoso |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (formato ONNX y diccionarios PyTorch `.pt`) |
| Idiomas soportados | Ingles, frances, aleman (en, fr, de) |
| Licencia | No disponible (el componente PP-OCRv5 es Apache 2.0; RapidFuzz y las fuentes simuladas tienen licencias propias) |
| Formato de pesos | ONNX (`inference.onnx`), diccionarios PyTorch (`.pt`), libreria nativa Linux x86-64 (`language.so`) y `books.txt` en Windows-1252 |
| Entrada | Imagenes JPEG, una por pagina |
| Salida | JSON Lines UTF-8 con campos `id` y `text` |
| Entorno | Python 3.12 en CPU, instalacion offline desde `wheels/*.whl` |

## Arquitectura y entrenamiento

El preprocesado combina estimacion local de brillo del papel, rotacion basada en proyeccion, componentes conexas y analisis de layout. Las columnas se procesan de forma independiente entre encabezados y pies a ancho completo, y los registros se recorren por filas sin necesidad de rejilla. El reconocimiento usa el modelo latino PP-OCRv5 mobile en ONNX junto con reconocedores CTC convolucionales compactos entrenados en CPU sobre tipografia simulada y degradada: se aplican varias escalas en líneas difíciles y se combinan las hipótesis de caracteres por evidencia.

El decodificador multilingüe de canal ruidoso incorpora variantes ortográficas, secuencias de palabras y puntuaciones OCR. El vocabulario está ajustado al material literario del archivo y las celdas contables usan una lógica de formateo separada. Los datos de entrenamiento y estadísticas n-gram provienen de textos de Project Gutenberg (ebooks 1661, 345, 98, 84, 2701, 1260, 768, 120, 36, 174, 22367, 2229, 5323, 17989, 17489 y 14155). La simulación tipográfica emplea fuentes abiertas DejaVu, Liberation y Noto, además de familias manuscritas como Caveat, Patrick Hand, Reenie Beanie, Indie Flower, Homemade Apple y Shadows Into Light, que no se necesitan en tiempo de ejecución. No se documenta el número de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- OCR de página completa sobre imágenes JPEG, una por página.
- Detección de layout con columnas independientes entre encabezados y pies de página, y lectura por filas sin rejilla.
- Rotaciones de cuarto de giro mediante proyecciones.
- Reconocimiento multilingüe en inglés, francés y alemán con un decodificador estadístico que corrige varianzas ortográficas.
- Tratamiento diferenciado de celdas contables con lógica de formateo propia.
- Ejecución totalmente offline: sin llamadas de red, sin GPU, sin claves de API y sin paquetes de idioma adicionales.
- Salida estructurada en JSON Lines (campos `id` y `text`).
- No dispone de *tool calling*, agentes, visión generativa, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de fondos archivísticos: ejecutar `ocr.py --input scans --output transcripts.jsonl` sobre carpetas de escaneos produce transcripciones indexables sin salida a Internet, adecuado para entornos con requisitos de confidencialidad.
- Procesamiento de escaneos mal orientados: la rotación basada en proyección permite procesar lotes con cuartos de giro sin intervención manual.
- Documentos con maquetación en columnas: la separación de columnas entre encabezados y pies facilita la lectura de revistas, periódicos o actas con encabezado y pie a ancho completo.
- Libros de contabilidad y tablas sin rejilla: la lógica específica para celdas contables permite extraer registros por fila aunque no haya líneas de rejilla.
- Archivos con tipografía degradada o manuscrita simulada: los reconocedores CTC entrenados con fuentes como Caveat o Patrick Hand cubren ciertos manuscritos y degradaciones.
- Despliegue en máquinas sin GPU: la instalación desde `wheels/*.whl` en Python 3.12 CPU permite ejecutar en servidores modestos o equipos de campo.
- Normalización ortográfica de transcripciones históricas: el decodificador de canal ruidoso con variantes ortográficas y vocabulario literario corrige errores de reconocimiento antes de la publicación del texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU; el autor indica explícitamente que no requiere GPU.
- Entorno de ejecución: Python 3.12 con dependencias de `wheels/*.whl` y librería nativa `language.so` compilada para Linux x86-64.
- VRAM: no aplica (inferencia en CPU).
- RAM y latencia por página: no disponibles.
- Opciones de despliegue: script `ocr.py` del propio repositorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Reconstrucción de la librería nativa: `g++ -std=c++17 -O3 -fPIC -shared -static-libstdc++ -static-libgcc -o language.so language.cpp`.

## Comparativa con modelos similares

No disponible: no se han proporcionado modelos comparables en la información de la búsqueda. El componente de reconocimiento base, `latin_PP-OCRv5_mobile_rec_onnx`, puede considerarse la referencia directa para comparar capacidades de OCR latino.

## Limitaciones y advertencias

- Optimizado para texto oscuro sobre hojas en orientación vertical; los fondos complejos pueden degradar el resultado.
- Pueden producirse omisiones o sustituciones en texto muy pequeño, borroso, solapado, en cursiva desconocida o con diseños atípicos.
- El modelo de lenguaje puede corregir erróneamente palabras o nombres desconocidos; se recomienda conservar las imágenes originales y verificar datos sensibles, especialmente números.
- Licencia del paquete no disponible; el repositorio no declara una licencia propia, aunque el componente PP-OCRv5 es Apache 2.0 y otras dependencias tienen licencias propias.
- Está restringido a inglés, francés y alemán; no cubre otros idiomas.
- Solo acepta JPEG en orientación vertical (con rotaciones de cuarto de giro compatibles); otros formatos no están documentados.
- Sin datos de parámetros, contexto, cuantización ni benchmarks públicos en la información disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/hf-intelligence-index/doc-ocr-hard-r4973afb7
- Componente PP-OCRv5 mobile reconocimiento latino ONNX: https://huggingface.co/PaddlePaddle/latin_PP-OCRv5_mobile_rec_onnx
- Project Gutenberg (fuente de los textos de vocabulario): https://www.gutenberg.org
- RapidFuzz (rueda offline incluida en `wheels`): no disponible en la información proporcionada.
