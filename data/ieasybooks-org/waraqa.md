# ieasybooks-org/waraqa

## Resumen

Waraqa v1 es un sistema de OCR especializado en árabe impreso, tanto moderno como clásico (*turath*), desarrollado por ieasybooks-org. No es un modelo de lenguaje generativo, sino un pipeline de reconocimiento óptico de caracteres compuesto por varios modelos ONNX pequeños que convierten PDF escaneados e imágenes de líneas de texto en formatos estructurados como EPUB, DOCX, Markdown, HTML, JSONL y PDF con capa de texto. Su propuesta central es ejecutarse completamente offline en CPU, sin GPU, sin PyTorch en inferencia y sin claves de API, con un lector de líneas de solo 24,3 MB (14,4 MB en INT8).

El componente principal es un lector de líneas de 11,78 millones de parámetros con arquitectura CNN asimétrica más Transformer de 6 capas y CTC, que procesa imágenes de líneas a 64 píxeles de alto. Se complementa con modelos auxiliares para detección de líneas (PP-OCRv5 DBNet), detección de maquetación de 20 clases basada en Docling Heron ajustada al dominio *turath*, emparejamiento de versos poéticos, estructura de tablas (SLANet+) y un lector de respaldo para latín/inglés.

Su relevancia actual radica en la preservación fiel de la página impresa: mantiene *tashkeel*, distinciones entre `ي`/`ى` y `ة`/`ه`, numerales árabes orientales frente a occidentales y glifos coránicos u honoríficos, algo que los OCR genéricos suelen perder. Frente a alternativas en la nube o basadas en GPU de mayor tamaño, Waraqa ofrece una relación calidad/tamaño notable en libros impresos árabes, con tiempos de aproximadamente 80 ms por línea en un solo hilo y 2-3 segundos por página con cuatro workers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN asimetrica (8x vertical, 4x horizontal) + positional encoding Conv1d depthwise + Transformer Pre-Norm de 6 capas (d=384, 6 cabezas) + CTC en orden visual (224 clases) + reconstruccion BiDi UAX #9 |
| Parametros totales | 11,78 M (lector de lineas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por linea, no de texto) |
| Tipos de cuantizacion | FP16 (24,3 MB), QInt8 por tensor (14,4 MB), FP32 en safetensors (47,1 MB) |
| Idiomas soportados | arabe (con respaldo latin/ingles via modelo auxiliar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (v1.onnx, v1-int8.onnx, book/*.onnx) y safetensors (pytorch/v1.safetensors) |

## Arquitectura y entrenamiento

El lector de líneas usa una entrada de altura H=64 y una CNN asimétrica que reduce la dimensión vertical 8 veces y la horizontal 4 veces, seguida de un positional encoding basado en Conv1d depthwise. Sobre esa secuencia se aplica un Transformer Pre-Norm de 6 capas con dimensión 384 y 6 cabezas de atención, y la salida se decodifica con CTC sobre 224 clases en orden visual, con reconstrucción bidireccional conforme a UAX #9 para manejar correctamente el texto árabe. El pipeline completo incorpora además un detector de líneas PP-OCRv5 DBNet, un detector de maquetación de 20 clases (Docling Heron ajustado), un emparejador de versos poéticos, un modelo de estructura de tablas SLANet+ y un lector de respaldo latín/inglés con umbral de confianza.

La model card no detalla el volumen de tokens ni la composición exacta del dataset de entrenamiento. Sí indica que el modelo está especializado en tipografía impresa y que se evaluó sobre siete conjuntos de datos árabes impresos reales. El detector de maquetación se describe como un ajuste fino de Docling Heron para el dominio *turath*, orientado a distinguir *matn*, *sharh*, marginalia, notas al pie, encabezados, tablas y figuras. Los scripts de entrenamiento y evaluación están publicados en el repositorio de GitHub del proyecto.

## Capacidades

- Reconocimiento de texto árabe impreso en imágenes de líneas y en páginas completas de PDF escaneado.
- Conversión de libros escaneados a EPUB, DOCX, Markdown, HTML, JSONL por página, TXT y PDF con capa de texto buscable.
- Preservación de *tashkeel*, variantes `ي`/`ى` y `ة`/`ه`, numerales árabes orientales y occidentales, y glifos coránicos u honoríficos.
- Detección de maquetación de 20 clases: encabezados, *matn*, *sharh*, marginalia, notas al pie, tablas y figuras.
- Emparejamiento automático de versos poéticos en pareados.
- Detección y reconstrucción de estructura de tablas.
- Manejo de páginas auto-rotadas.
- Lector de respaldo para texto latino o inglés con umbral de confianza.
- Ejecución offline en CPU, sin GPU ni PyTorch en inferencia.
- No dispone de tool calling, razonamiento multi-paso ni modo de pensamiento; es un modelo de imagen a texto.

## Casos de uso

- Digitalización de bibliotecas *turath*: convertir colecciones de libros clásicos árabes escaneados en EPUB y PDF con capa de texto, preservando *tashkeel* y glifos honoríficos que otros OCR pierden, con un coste de 2-3 segundos por página en CPU.
- Edición y publicación académica: generar DOCX y Markdown con estructura de *matn* y *sharh* separada, útil para editoriales que preparan ediciones críticas de textos árabes.
- Indexación y búsqueda en archivos digitales: producir JSONL por página y PDF buscable para alimentar motores de búsqueda internos o repositorios documentales sin depender de servicios en la nube.
- Despliegue en entornos sin GPU ni conectividad: el modelo de 24,3 MB (o 14,4 MB en INT8) permite ejecutar OCR en servidores modestos, portátiles o dispositivos edge donde no es viable un modelo de miles de millones de parámetros.
- Procesamiento de poesía árabe clásica: el emparejador de pareados permite reconstruir la estructura de versos en antologías y *diwanes* escaneados.
- Extracción de tablas en documentos impresos: el modelo SLANet+ permite recuperar la estructura de celdas en obras de referencia, diccionarios y compendios con tablas.
- Preservación de patrimonio documental: conversión masiva por lotes con `--workers 4` para digitalizar fondos de bibliotecas con recursos de hardware limitados.

## Benchmarks y rendimiento

Evaluado sobre siete conjuntos de datos árabes impresos reales (140 ítems), con CER base (menor es mejor):

| Dataset | Waraqa v1 (24 MB CPU) | Gemini 3.8 Flash (API) | Nuqta-0.8B (1,8 GB GPU) | Qari-0.4.0 (4B GPU) | Tahweel (API) |
|---|---|---|---|---|---|
| Al-Ghayah (clásico, *tashkeel* denso) | 0,48% | 6,49% | 0,48% | 1,26% | 1,10% |
| Hindawi Blind (libros modernos) | 0,94% | 58,00% | 2,13% | 18,81% | 1,21% |
| Seemorg Blind (clásico reservado) | 1,94% | 1,61% | 1,27% | no disponible | no disponible |
| Misraj-DocOCR (escaneos mixtos) | 5,35% | 21,72% | 9,89% | 8,33% | 6,79% |
| KITAB-PDF (tablas y PDF complejos) | 8,80% | 2,79% | 3,17% | 18,03% | 14,17% |
| ArabicOCR (bloques de noticias) | 0,04% | 0,11% | 2,54% | 9,46% | 0,63% |
| ISI-PPT (diapositivas) | 1,92% | 34,44% | 1,70% | 4,88% | 2,29% |

CER estricto (preservando *tashkeel* y puntuación exactos):

| Dataset | Waraqa v1 | Gemini 3.8 Flash (sin rechazos) | Nuqta-0.8B | Qari-0.4.0 | Tahweel |
|---|---|---|---|---|---|
| Al-Ghayah | 2,13% | 3,96% | 1,88% | 4,50% | 8,14% |
| Hindawi Blind | 2,41% | 2,88% | 3,61% | 22,23% | 4,39% |
| Seemorg Blind | 7,86% | 15,96% | 7,29% | no disponible | no disponible |
| Misraj-DocOCR | 13,39% | 15,39% | 18,07% | 16,27% | 15,65% |
| KITAB-PDF | 11,17% | 4,76% | 4,99% | 19,73% | 16,25% |
| ArabicOCR | 0,05% | 0,13% | 2,73% | 13,49% | 0,69% |
| ISI-PPT | 3,79% | 18,71% | 3,58% | 6,87% | 4,88% |

Nota: Gemini 3.8 Flash devolvió rechazos `RECITATION` o `SAFETY` en 15 de 140 ítems; los valores entre paréntesis en la model card excluyen esos rechazos. El modelo destaca especialmente en libros modernos y clásicos con *tashkeel*, y es más débil en tablas complejas (KITAB-PDF).

## Requisitos de hardware

- VRAM: no requiere GPU; el lector de líneas funciona en CPU con 24,3 MB (FP16) o 14,4 MB (INT8) de pesos residentes en memoria.
- Memoria RAM: el pipeline completo de conversión de libros descarga unos 224 MB de modelos ONNX (lector más modelos `book/*.onnx`), que se cachean localmente.
- GPU recomendadas: ninguna necesaria. Cualquier CPU moderna es suficiente; el rendimiento escala con hilos y workers.
- Cabe en cualquier equipo consumer: portátiles, servidores sin GPU y dispositivos edge.
- Opciones de despliegue: paquete Python `waraqa` vía pip, con API `Waraqa.from_hub("v1")` o `"v1-int8"`, y CLI `waraqa book.pdf -o out/ --workers 4`. Los pesos ONNX también pueden ejecutarse con ONNX Runtime directamente.
- Latencia y throughput: aproximadamente 80 ms por línea en un solo hilo y 2-3 segundos por página completa con `--workers 4`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waraqa v1 | 11,78 M | no aplica (visión por línea) | 0,48%-8,80% base; 0,05%-13,39% estricto | Apache-2.0 | Hugging Face, PyPI, GitHub |
| Nuqta-0.8B | 0,8 B | no disponible | 0,48%-9,89% base; 1,88%-18,07% estricto | no disponible | Hugging Face (1,8 GB, GPU) |
| Qari-0.4.0 | 4 B | no disponible | 1,26%-18,81% base; 4,50%-22,23% estricto | no disponible | GPU |
| Gemini 3.8 Flash | no disponible (API) | no disponible | 0,11%-58,00% base; 0,13%-18,71% estricto | propietaria | API en la nube |
| Tahweel | no disponible (API) | no disponible | 0,63%-14,17% base; 0,69%-16,25% estricto | propietaria | API (Google Drive) |

Waraqa v1 compite favorablemente en tamaño (11,78 M frente a cientos de millones o miles de millones de parámetros) y en ejecución en CPU, con una calidad CER comparable o superior en libros impresos árabes, aunque queda por detrás de Nuqta-0.8B en algunos conjuntos clásicos y de Gemini en tablas complejas.

## Limitaciones y advertencias

- Especializado en árabe impreso: no está diseñado para manuscritos históricos ni escritura manual, al haberse entrenado solo con tipografía impresa.
- Rendimiento débil en tablas multicolumna complejas (KITAB-PDF, CER base 8,80%).
- Dificultades con formularios bilingües con marcas de agua densas (por ejemplo, certificados árabe-francés).
- No es un modelo generativo: no ofrece razonamiento, tool calling ni conversación; su uso es exclusivamente OCR.
- El idioma principal es el árabe; el soporte de latín/inglés es un respaldo con umbral de confianza, no un OCR multilingüe completo.
- Riesgo de errores en *tashkeel* y glifos honoríficos en escaneos de baja calidad, aunque el modelo está optimizado para preservarlos.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar el archivo NOTICE por las atribuciones de componentes de terceros (PP-OCRv5, Docling Heron, SLANet+).
- La fecha de creación del repositorio (2026-12-12) y el contador de descargas y likes a cero indican un proyecto muy reciente o de baja adopción pública; conviene validar en producción antes de depender de él.

## Enlaces

- Hugging Face: https://huggingface.co/ieasybooks-org/waraqa
- GitHub: https://github.com/ieasybooks/waraqa
- PyPI: https://pypi.org/project/waraqa/
- Comparativa visual de resultados: https://y22knepl7dg8ocif1z4kr5mliq20ghqo.pastehtml.dev/
- Licencia: https://github.com/ieasybooks/waraqa/blob/main/LICENSE
- NOTICE: https://github.com/ieasybooks/waraqa/blob/main/NOTICE
