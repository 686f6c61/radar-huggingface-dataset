# foliokestrel/folio-finnish-newspaper-ocr

## Resumen

Folio Finnish Newspaper OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas de texto de periódicos históricos finlandeses, desarrollado por el usuario foliokestrel. Resuelve un problema concreto: la transcripción de prensa histórica impresa en tipos fraktur y grabados finlandeses de principios del siglo XX, un dominio donde los OCR genéricos fallan con frecuencia. El modelo deriva de foliokestrel/folio-newspaper-fraktur mediante un proceso de ajuste específico para el idioma finés.

Se trata de un modelo muy compacto, con 1.309.093 parámetros totales y un repositorio de apenas 0,1 GB, diseñado para ejecutarse en CPU sin necesidad de GPU. A pesar de su tamaño reducido, reporta un CER del 0,65% sobre 1.639 líneas de 18 publicaciones reservadas para evaluación, frente al 2,68% de su modelo padre. Incluye además un detector de líneas opcional y utilidades para trabajar con PAGE XML, ALTO y PDFs con capa de texto buscable.

Su relevancia actual radica en la digitalización de archivos de prensa histórica: ofrece una alternativa local, ligera y sin dependencia de servicios en la nube para proyectos de humanidades digitales que necesitan transcribir grandes volúmenes de escaneos finlandeses con precisión a nivel de carácter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de image-to-text para OCR de líneas; incluye lector visual y lector asistido por caracteres) |
| Parametros totales | 1.309.093 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, int8 (grafo ONNX de 2,63 MB en la versión compacta); acepta escaneos en escala de grises de 8 y 16 bits sin signo |
| Idiomas soportados | finés (fi) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un modelo de image-to-text para OCR de líneas, con un lector visual principal y un lector opcional asistido por secuencias de caracteres finlandeses que elige entre transcripciones plausibles. El modelo base es foliokestrel/folio-newspaper-fraktur, sobre el que se realizó un ajuste específico para prensa finlandesa. El repositorio incluye además un detector de líneas opcional y una variante "small-print" para recortes de baja resolución.

No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. El modelo se distribuye como grafo ONNX cuantizado (float16 e int8) para inferencia en CPU, y el paquete compacto incluye un grafo de 2,63 MB. La evaluación se realizó sobre 26 páginas de 18 identificadores de publicación reservados antes del entrenamiento, con métrica CER tras normalización NFC y colapso de espacios en blanco.

## Capacidades

- Transcripción de líneas de texto impreso histórico finlandés, incluyendo tipos fraktur.
- Procesamiento de recortes de línea individuales mediante `folio-finnish-line`.
- Lectura de escaneos completos con detector de líneas integrado (`read_scan.py`), devolviendo texto y rectángulo de píxeles por detección.
- Procesamiento de PAGE XML con polígonos de línea (`read_page.py`), enmascarando impresión adyacente y preservando identificadores de línea.
- Trabajo con ALTO XML para revisión de transcripciones de archivo.
- Generación de PDFs con capa de texto buscable a partir de escaneos.
- Lector asistido por caracteres que reduce errores en recortes de línea (de 402 a 356 ediciones en el conjunto de prueba).
- Variante "small-print" para recortes de baja resolución redimensionados a 16 píxeles de alto.
- Ejecución local en CPU, sin necesidad de GPU.
- Comparación de transcripciones en navegador para verificación manual.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni razonamiento multi-paso.

## Casos de uso

- Digitalización de archivos de prensa histórica finlandesa: el modelo transcribe líneas de periódicos de principios del siglo XX con un CER del 0,65%, adecuado para proyectos de humanidades digitales que necesitan texto de alta fidelidad a partir de escaneos.
- Generación de PDFs buscables: a partir de un escaneo y su ALTO asociado, el modelo produce un PDF con capa de texto que permite buscar palabras impresas (por ejemplo, "Länsi-Euroo" en el ejemplo de 1910) siguiendo la posición real en la página.
- Revisión y corrección de transcripciones de archivo: el kit de revisión ALTO permite comparar la lectura del modelo con el texto existente del archivo y guardar correcciones verificadas con sus identificadores de línea; en 16 páginas de biblioteca, el OCR visual redujo los errores de 5.056 a 809 caracteres frente al texto de archivo.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con un grafo ONNX de 2,63 MB, puede integrarse en pipelines de digitalización masiva en infraestructura modesta.
- Extracción de texto de recortes de línea para investigación: investigadores pueden pasar recortes individuales y obtener transcripciones para análisis lingüístico o histórico sin depender de servicios externos.
- Lectura de páginas con layout PAGE XML ya existente: cuando el archivo dispone de polígonos de línea, `read_page.py` produce transcripciones TSV con región de origen e identificadores, facilitando la integración con sistemas de gestión de archivos.
- Detección y lectura de escaneos sin coordenadas de layout: `read_scan.py` detecta líneas horizontales y devuelve texto más rectángulos de píxeles, útil para digitalizar páginas sin metadatos de estructura.
- Verificación interactiva en navegador: la demo permite comparar las lecturas del lector estándar y el asistido sobre una línea propia del usuario, útil para control de calidad antes de procesar un lote completo.

## Benchmarks y rendimiento

| Conjunto de prueba | Métrica | Resultado del modelo | Referencia |
|---|---|---|---|
| 1.639 líneas de 18 publicaciones reservadas | CER | 0,65% (402 ediciones en 62.145 caracteres) | Modelo padre: 2,68% (1.666 ediciones) |
| 1.639 líneas redimensionadas a 16 px de alto | Errores de carácter | 551 (variante small-print) | Lector estándar: 872 |
| 16 páginas de biblioteca alineadas de títulos finlandeses | Errores de carácter | 708 (lectura asistida) | Texto de archivo: 5.056; OCR visual: 809 |
| Recortes de línea con lector asistido | Ediciones de carácter | 356 | Lector visual: 402 |

Los resultados por publicación y las mediciones de escaneo completo están disponibles en los archivos de evaluación del repositorio. Una página empeoró en la comparación con el texto de archivo, sobre 3.327 líneas emparejadas.

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado explícitamente para ejecutarse en CPU; no requiere VRAM de GPU.
- Tamaño del grafo: 2,63 MB en la versión compacta float16; el repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no aplica; no se documenta soporte GPU ni requisitos de VRAM.
- Cabe en cualquier equipo de consumo: al ser un modelo de 1,3 millones de parámetros y ejecutarse en CPU, funciona en portátiles y servidores modestos.
- Opciones de despliegue: scripts Python incluidos (`folio_fraktur.py`, `read_page.py`, `read_scan.py`), paquete wheel con lector compacto (`folio-finnish-line`, `folio-finnish-alto`), ONNX Runtime, y versión en navegador.
- Requisitos de software: Python 3.10 o superior, `huggingface_hub` y las dependencias de `requirements.txt`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-finnish-newspaper-ocr | 1.309.093 | no disponible | 0,65% (líneas finlandesas) | CC BY-SA 4.0 | Hugging Face, local en CPU |
| folio-newspaper-fraktur (modelo padre) | no disponible | no disponible | 2,68% (mismas líneas) | no disponible | Hugging Face |
| OCR genéricos (Tesseract, etc.) | no disponible | no aplica | no disponible | variable | amplia |

La información disponible solo permite comparar con el modelo padre, que obtiene un CER cuatro veces mayor en el mismo conjunto de líneas. No se proporcionan datos de benchmarks frente a OCR genéricos ni frente a otros modelos especializados en prensa histórica.

## Limitaciones y advertencias

- El modelo solo soporta finés; no está entrenado para otros idiomas, aunque el ecosistema relacionado incluye un modelo bilingüe finés-sueco separado.
- La lectura de escaneos completos introduce errores adicionales derivados de la detección de líneas, respecto a la lectura de recortes ya alineados.
- El detector de líneas solo maneja impresión horizontal; los artículos multicolumna pueden requerir reconstrucción manual del orden de lectura.
- En la comparación con texto de archivo en 16 páginas de biblioteca, una página empeoró respecto a la transcripción existente.
- El lector estándar es menos preciso que la variante small-print en recortes de baja resolución, pero más preciso a resolución original; la elección depende del caso.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de texto, puede producir caracteres o palabras plausibles pero incorrectos, especialmente en escaneos degradados.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar productos propietarios.
- No se documentan sesgos específicos más allá de los derivados del corpus de entrenamiento (prensa finlandesa histórica), que puede reflejar el lenguaje y las perspectivas de la época.
- No hay información sobre latencia, throughput ni comportamiento en producciones de gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-finnish-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-newspaper-fraktur
- Modelo bilingüe finés-sueco: https://huggingface.co/foliokestrel/folio-finland-swedish-newspaper-ocr
- Demo en navegador: https://foliokestrel-folio-fraktur-reader.static.hf.space/finnish.html
- Puntuaciones por publicación: evaluation/heldout-scores.json (en el repositorio)
- Mediciones de escaneo completo: evaluation/field/README.md (en el repositorio)
- Descarga del lector compacto con ejemplo de 1910: compact/float16/finnish-line-reader.zip (en el repositorio)
- Comparación de transcripciones: compact/float16/README.md (en el repositorio)
- Instalación del lector compacto Python: compact/int8/README.md (en el repositorio)
- Guía en finés: compact/int8/ohje.md (en el repositorio)
- Reconocedor small-print: small-print/README.md (en el repositorio)
- Lector de línea en navegador: compact/browser/finnish-line-reader-browser.zip (en el repositorio)
- Revisión de layout OCR: evaluation/scan-quality/proofreading/README.md (en el repositorio)
- Revisión de ALTO de archivo: alto/archive-review/README.md (en el repositorio)
- Alternativas por palabra: alto/word-alternatives/README.md (en el repositorio)
- PDF buscable: alto/searchable-pdf/README.md (en el repositorio)
- Ejemplo de PDF buscable de 1910: alto/searchable-pdf/finnish-1910.pdf (en el repositorio)
- Kit offline de revisión ALTO: alto/offline-kit/README.md (en el repositorio)
- Lector asistido por caracteres: decoding/README.md (en el repositorio)
- Resultados por título en biblioteca: decoding/evaluation/held-out-library/README.md (en el repositorio)
- Prueba ciega con muestra propia: alto/trial/README.md (en el repositorio)
