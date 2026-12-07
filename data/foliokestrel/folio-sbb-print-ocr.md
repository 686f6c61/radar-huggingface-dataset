# foliokestrel/folio-sbb-print-ocr

## Resumen

Folio SBB Print OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en la transcripción de líneas de texto impreso histórico procedente de la Biblioteca Estatal de Berlín (Staatsbibliothek zu Berlin, SBB). Lo desarrolla el usuario foliokestrel y se distribuye con licencia CC-BY-SA-4.0. Resuelve un problema muy concreto: la transcripción diplomática de textos impresos antiguos que contienen grafías históricas, ligaduras y caracteres de uso privado del conjunto de referencia OCR-D, preservando la forma original del texto en lugar de normalizarla.

Técnicamente es un modelo pequeño: 1.332.847 parámetros, empaquetado como un lector ONNX de 5,34 MB que funciona en CPU. Deriva del modelo base foliokestrel/folio-fraktur-line mediante cuantización, y emplea una arquitectura de reconocimiento de líneas con decodificación CTC. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable localmente para digitalización de fondos históricos, con métricas publicadas sobre conjuntos de evaluación reales de la SBB.

El modelo se acompaña de herramientas de inferencia (lectura de líneas sueltas, páginas en PAGE XML y páginas en ALTO XML) y de un kit de revisión offline. En sus propios benchmarks sobre doce obras del catálogo berlinés logra una tasa de edición del 3,69% sobre caracteres de referencia, frente al 15,72% de Mannheim frak2021 en su mejor configuración probada.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reconocimiento de líneas de texto con decodificación CTC (image-to-text), exportado a ONNX |
| Parametros totales | 1.332.847 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de línea, no de secuencia larga) |
| Tipos de cuantizacion | Modelo ya cuantizado en ONNX (5,34 MB); no se detallan otros formatos |
| Idiomas soportados | No disponible (orientado a impresos históricos alemanes y latinos de la SBB) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

El modelo es un reconocedor de líneas de imagen a texto con decodificación CTC, pensado para procesar recortes de línea individuales y no secuencias largas. Se distribuye como un lector ONNX de 5,34 MB derivado por cuantización del modelo base foliokestrel/folio-fraktur-line, lo que permite ejecución en CPU sin GPU. La inferencia se organiza en torno a líneas: el runtime acepta una imagen de línea o bien una página segmentada en PAGE XML o ALTO XML, de la que extrae los polígonos horizontales de `TextLine` dentro de `TextRegion` y reconoce cada línea por separado.

El ajuste fino se realizó sobre el conjunto de referencia SBB/OCR-D-GT-VD-SBB, y la evaluación publicada se hizo sobre 1.393 líneas enmascaradas de doce obras del catálogo berlinés mantenidas fuera del ajuste. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en un modelo OCR de este tamaño). La innovación destacable es la doble salida: una transcripción diplomática que conserva glifos históricos y caracteres de uso privado (por ejemplo, U+F502 para la ligadura *ch*), y una copia de búsqueda que expande ligaduras conocidas, pliega la ſ larga a *s* y convierte vocales con *e* volada en diéresis, mediante un conjunto documentado y acotado de sustituciones.

## Capacidades

- Transcripción diplomática de líneas de impreso histórico, preservando grafías y ligaduras originales, incluidos caracteres de uso privado del conjunto OCR-D.
- Generación de una copia de búsqueda normalizada que expande ligaduras frecuentes (*ch*, *ct*), pliega la ſ larga y representa diéresis.
- Lectura de líneas sueltas a partir de una imagen recortada.
- Lectura de páginas segmentadas en PAGE XML, respetando el orden de regiones y líneas y conservando los identificadores para unirlos a catálogos o herramientas de anotación.
- Lectura de páginas en ALTO XML con cajas de línea horizontales, comparando la lectura del archivo con la del modelo.
- Integración en flujos OCR-D: transcripción a un nuevo grupo METS y puntuación contra líneas PAGE corregidas.
- Ejecución en navegador para la demostración ALTO y kit de revisión offline en HTML para corrección sin instalar Python.
- No dispone de tool calling, razonamiento multi-paso, agentes, visión general ni audio: es un OCR de líneas especializado.

## Casos de uso

- Digitalización de fondos históricos impresos: el modelo transcribe líneas de escaneos de la SBB preservando la forma diplomática, lo que permite generar transcripciones fieles para investigadores que necesitan la grafía original.
- Búsqueda de texto completo en catálogos digitalizados: la copia de búsqueda expande ligaduras y pliega la ſ, lo que eleva la recuperación de pares palabra-línea relevantes del 59,0% (búsqueda diplomática) al 91,2% en la prueba exacta de tokens sobre doce obras.
- Integración en pipelines OCR-D: se puede transcribir a un nuevo grupo METS y puntuar dos grupos contra las mismas líneas PAGE corregidas, encajando en flujos de digitalización institucional existentes.
- Revisión y corrección de OCR heredado en archivos con ALTO XML: el lector ALTO coloca la lectura del modelo junto al texto OCR existente con los identificadores y coordenadas originales, facilitando la comparación línea a línea.
- Corrección sin instalación: el kit de revisión offline (`review.html`) permite comparar archivo, modelo e impreso, introducir correcciones y exportar un TSV reabrible, útil para equipos de humanidades sin perfil técnico.
- Procesamiento en CPU a bajo coste: al ser un ONNX de 5,34 MB, puede desplegarse en servidores sin GPU o en estaciones de trabajo modestas para lotes de digitalización.
- Evaluación ciega de colecciones propias: la hoja de trabajo offline permite transcribir líneas antes de ver las salidas del modelo, útil para medir su calidad en un fondo concreto antes de adoptarlo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.393 líneas enmascaradas de doce obras del catálogo berlinés, mantenidas fuera del ajuste fino:

| Metrica | Folio SBB Print OCR | Mannheim frak2021 (mejor configuracion) |
|---|---|---|
| Tasa de edicion sobre caracteres de referencia (65.800 caracteres) | 3,69% (2.429 ediciones) | 15,72% |
| Tasa de edicion con glifos comunes expandidos en ambos lados | 3,50% | 6,19% |
| Recuperacion en busqueda exacta de tokens (diplomatica) | 59,0% (1.533 de 2.600 pares) | No disponible |
| Recuperacion en busqueda exacta de tokens (copia expandida) | 91,2% (2.372 de 2.600 pares) | No disponible |

En los benchmarks de libros separados RIDGES y DTA19, tanto Mannheim como el modelo padre Folio Early reader obtuvieron mejores resultados que este modelo. En la muestra del periódico de Wiburg, las dos lecturas difirieron en 36 de 39 líneas, y el archivo presentó menos errores de carácter en las 16 líneas transcritas de forma independiente.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el lector ONNX de 5,34 MB está pensado para ejecutarse en CPU.
- GPU recomendadas: no aplica para el caso de uso previsto; cualquier GPU sería sobredimensionada para este modelo.
- Cabe en cualquier equipo consumer: el tamaño del artefacto (5,34 MB) y el número de parámetros (1,33 M) lo permiten en CPU de portátil.
- Opciones de despliegue: runtime Python incluido (`folio_fraktur.py`, `read_page.py`, `read_alto.py`), ONNX Runtime, y ejecución en navegador para la demostración ALTO.
- Latencia y throughput: no disponibles en la información proporcionada; la ejecución por línea en CPU sugiere un coste por línea bajo, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tasa de edicion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Folio SBB Print OCR | 1,33 M | No aplica (linea) | 3,69% en doce obras SBB | CC-BY-SA-4.0 | Hugging Face, ONNX |
| Mannheim frak2021 | No disponible | No aplica (linea) | 15,72% en el mismo conjunto; mejor en RIDGES y DTA19 | No disponible | No disponible |
| Folio Early reader (modelo padre) | No disponible | No aplica (linea) | Mejor que este modelo en RIDGES y DTA19 | No disponible | Hugging Face (folio-fraktur-line) |

La comparación se limita a los modelos citados en la model card; no se dispone de datos de otros lectores OCR históricos en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en impresos históricos de la SBB y en el conjunto OCR-D; su rendimiento en otros fondos (RIDGES, DTA19) es inferior al de Mannheim y al del modelo padre.
- Puede omitir marcas diacríticas: en la línea de ejemplo no detectó la diéresis de *locïs*.
- La copia de búsqueda introduce sustituciones documentadas pero puede generar pares adicionales ausentes de las referencias (siete en la prueba de búsqueda), por lo que no debe tratarse como transcripción.
- La decodificación es por línea; no modela contexto entre líneas ni entre páginas.
- No se detallan sesgos conocidos ni composición del dataset de entrenamiento, lo que limita la evaluación de riesgos.
- La licencia CC-BY-SA-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas, lo que condiciona el uso comercial.
- Requiere páginas segmentadas con polígonos horizontales de `TextLine` en `TextRegion`; las cajas de línea inválidas se marcan individualmente en el TSV.
- No se publican cifras de latencia ni de throughput, lo que dificulta planificar despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-sbb-print-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-fraktur-line
- Demostración ALTO en navegador: https://foliokestrel-folio-fraktur-reader.static.hf.space/alto.html
- Kit de revisión offline: https://huggingface.co/foliokestrel/folio-sbb-print-ocr/resolve/main/examples/junod/german-alto-review.zip?download=true
- Puntuaciones nativas por obra: evaluation/native-scores.json
- Resultados en otros libros: evaluation/transfer-scores.json
- Definiciones y puntuaciones de búsqueda: evaluation/search-scores.json
- Código de evaluación de búsqueda: evaluation/search_eval.py
- Transformaciones de búsqueda: search_text.py
- Ejemplo OCR-D: ocrd/README.md
- Ejemplo Junod (ALTO): examples/junod/README.md
- Muestra del periódico de Wiburg: https://huggingface.co/foliokestrel/folio-sbb-print-ocr/blob/main/evaluation/wiburg/README.md
- Hoja de transcripción ciega: reader-trial/USAGE.md
- Tabla de codificación OCR-D: https://ocr-d.de/en/gt-guidelines/trans/ocr_d_koordinationsgremium_codierung.html
