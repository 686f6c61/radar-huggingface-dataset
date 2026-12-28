# foliokestrel/folio-dutch-newspaper-ocr

## Resumen

folio-dutch-newspaper-ocr es un modelo de reconocimiento óptico de caracteres (OCR) especializado en líneas y párrafos de periódicos históricos neerlandeses impresos entre los siglos XVII y XIX. Lo desarrolla el usuario foliokestrel y se distribuye en Hugging Face con la etiqueta de pipeline image-to-text, un tamaño de pesos de 1.315.513 parámetros (metadatos del Hub) y un repositorio de 0,7 GB.

El modelo deriva por cuantización del modelo base foliokestrel/folio-swedish-newspaper-ocr y se ha ajustado con el conjunto de datos foliokestrel/kb-impact-dutch-newspaper-ocr-lines. Su función principal es transcribir texto impreso antiguo preservando la ortografía histórica, las mayúsculas y la puntuación, además de expandir la s larga y las ligaduras tipográficas habituales. Acepta imágenes en escala de grises y en color y está pensado para ejecutarse en CPU mediante ONNX Runtime.

Su relevancia actual radica en que ofrece una alternativa ligera y ejecutable localmente para digitalizar y hacer buscable el patrimonio periodístico neerlandés, con flujos de trabajo que incluyen lectores en navegador, búsqueda por palabras sobre ediciones completas y comparación con OCR de archivo. El modelo se complementa con un lector específico para el *Oprechte Haerlemsche courant* de 1675 y con varios conjuntos de datos y herramientas de evaluación publicados por el mismo autor.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 1.315.513 (pesos completos según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX (cuantizado desde el modelo base folio-swedish-newspaper-ocr); no se detallan otros formatos |
| Idiomas soportados | neerlandés (nl) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo (tipo de red, mecanismo de atención, número de capas, etc.). Se sabe que es un modelo cuantizado derivado de foliokestrel/folio-swedish-newspaper-ocr, con 1.315.513 parámetros en los pesos completos y un repositorio de 0,7 GB que incluye artefactos ONNX para ejecución con ONNX Runtime en CPU.

El ajuste se realizó sobre el conjunto de datos foliokestrel/kb-impact-dutch-newspaper-ocr-lines, orientado a líneas de periódicos históricos neerlandeses. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Sí se documentan prácticas de evaluación y ajuste fino específicas, como el uso de recortes de línea con márgenes verticales ajustados: en una comparación de 200 líneas, los márgenes verticales amplios aumentaron los errores de carácter en los cinco títulos evaluados. También se ofrecen variantes de lectura con márgenes amplios y un lector específico para Haarlem 1675.

## Capacidades

- Transcripción de líneas y párrafos de periódicos impresos entre los siglos XVII y XIX en neerlandés.
- Acepta imágenes en escala de grises y en color.
- Preserva la ortografía histórica, las mayúsculas y la puntuación cuando se reconocen.
- Expande la s larga y las ligaduras tipográficas comunes.
- Ejecución en CPU mediante ONNX Runtime, con lectores de navegador y herramientas offline descargables.
- Búsqueda de palabras y frases sobre ediciones completas, con enlaces a la página original escaneada.
- Comparación entre OCR de archivo y OCR nuevo línea a línea.
- Lector de líneas en navegador con edición y descarga de la transcripción.
- Variante de lectura con márgenes amplios para selecciones que incluyen texto vecino.
- Lectura asistida por idioma en las variantes Standard y Wide margins.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa, visión general, audio ni modo de razonamiento.

## Casos de uso

- Digitalización de fondos periodísticos neerlandeses: el modelo transcribe líneas y párrafos de periódicos de los siglos XVII a XIX preservando la ortografía histórica, lo que permite generar texto buscable a partir de escaneos de archivo sin depender de servicios en la nube.
- Búsqueda histórica por palabras o frases: integrado en los lectores publicados, permite localizar términos como «Londen» en ediciones completas y enlazar cada resultado con su página escaneada, facilitando la investigación en prensa antigua.
- Comparación de OCR de archivo frente a OCR nuevo: el modelo se ha usado para contrastar lecturas de archivo y lecturas frescas sobre las mismas líneas (por ejemplo, 7.274 líneas en 72 páginas de la *Utrechtse courant*), lo que ayuda a detectar errores sistemáticos en corpus ya digitalizados.
- Procesamiento local sin conexión: al ejecutarse en CPU con ONNX Runtime y ofrecer lectores offline descargables, es adecuado para instituciones con restricciones de privacidad o conectividad que necesiten transcribir TIFF locales.
- Evaluación de calidad de recortes de línea: el modelo sirve para medir cómo afectan los márgenes y los límites de selección al error de carácter, con comparativas documentadas sobre 200 líneas de cinco títulos y 37 líneas de cuatro títulos adicionales.
- Análisis de corpus para humanidades digitales: los conjuntos alineados y las transcripciones permiten estudiar evolución ortográfica, tipográfica y léxica en prensa neerlandesa de forma reproducible.
- Lectura asistida en navegador para usuarios finales: el lector de líneas permite seleccionar una línea impresa, obtener la transcripción, editarla y descargarla, útil para consultas puntuales de investigadores o archivistas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye métricas de evaluación específicas del dominio:

| Evaluación | Resultado |
|---|---|
| 200 líneas de cinco títulos (comparación con lector Haarlem 1675) | CER agrupado de 5,33 % para este lector frente a 6,26 % del lector Haarlem |
| 14 números de *Oprechte Haerlemsche courant* de 1675 (retenidos) | Error medio por número de 17,76 % para este lector frente a 10,49 % del lector Haarlem |
| 37 líneas de cuatro títulos adicionales con márgenes amplios | Errores reducidos de 229 a 185 con el lector wide-margin |
| 112 números de Haarlem, sustitución por OCR de archivo cuando la lectura tiene la mitad o menos de longitud | CER aumentó de 18,21 % a 20,11 % |
| 200 líneas de comparación con márgenes verticales amplios | Aumento de errores de carácter en los cinco títulos evaluados |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 1.315.513 parámetros, el modelo es muy pequeño y está pensado para ejecución en CPU.
- GPU recomendadas: no se especifican; el diseño está orientado a ONNX Runtime en CPU, por lo que no requiere GPU.
- Cabe en GPU de consumo: sí, y también en CPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime; lectores de navegador; lector offline descargable (ZIP) que abre TIFF locales e incluye los modelos Standard, Wide margins y Haarlem 1675.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| folio-dutch-newspaper-ocr | 1.315.513 (pesos completos, metadatos Hub) | no disponible | CER 5,33 % en 200 líneas de cinco títulos; error medio 17,76 % en 14 números de Haarlem 1675 | cc-by-sa-4.0 | Hugging Face, ONNX y safetensors, lectores en navegador |
| foliokestrel/haarlem-1675-line-ocr | no disponible | no disponible | Error medio 10,49 % en 14 números de Haarlem 1675; CER 6,26 % en 200 líneas de cinco títulos | no disponible en la información | Hugging Face |
| foliokestrel/folio-swedish-newspaper-ocr | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face (modelo base) |

No se dispone de datos sobre otros modelos comparables de OCR histórico neerlandés en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; al tratarse de un modelo entrenado con prensa neerlandesa histórica, su comportamiento fuera de ese dominio y periodo no está garantizado.
- Riesgo de alucinación: no se cuantifica; el modelo puede producir lecturas incorrectas cuando el recorte no contiene la línea completa o incluye texto vecino.
- Sensibilidad al recorte: los márgenes verticales amplios aumentaron los errores de carácter en los cinco títulos evaluados; cuando la lectura es muy corta conviene revisar cuánto de la línea impresa queda dentro del recorte.
- Limitaciones de contexto e idioma: solo se declara soporte de neerlandés (nl); no hay información sobre otros idiomas ni sobre longitud de contexto.
- Restricciones de licencia: cc-by-sa-4.0 exige atribución y compartir bajo la misma licencia las obras derivadas; conviene revisar las implicaciones para uso comercial y para productos derivados.
- Caveat de producción: las métricas publicadas son específicas del dominio (periódicos históricos neerlandeses) y de conjuntos concretos; el error medio por número en Haarlem 1675 (17,76 %) es notablemente más alto que en la evaluación de 200 líneas de otros títulos (5,33 % CER).
- No se documentan requisitos de hardware, latencia ni throughput, por lo que el dimensionamiento en producción debe validarse con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr
- Modelo base: https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr
- Lector Haarlem 1675: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Dataset de líneas de entrenamiento: https://huggingface.co/datasets/foliokestrel/kb-impact-dutch-newspaper-ocr-lines
- Dataset Utrechtse courant: https://huggingface.co/datasets/foliokestrel/utrechtse-courant-ocr
- Dataset Haarlem 1675: https://huggingface.co/datasets/foliokestrel/haarlem-1675-newspaper-ocr
- Dataset de concordancias Delpher: https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance
- Catálogo de números Delpher: https://foliokestrel-haarlem-newspaper-search.static.hf.space/delpher/index.html
- Búsqueda de palabras en Utrechtse courant: https://foliokestrel-haarlem-newspaper-search.static.hf.space/delpher/010728187.html
- Comparación de periódicos de 1677: https://foliokestrel-haarlem-newspaper-search.static.hf.space/compare-1677/index.html
- Lector de líneas en navegador: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html
- Ejemplo de cabecera de Leipzig de 1643: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/read-line/index.html?example=1643
- Búsqueda de Haarlem en 1675: https://foliokestrel-folio-find.static.hf.space/newspapers-nl/haarlem-1675/index.html
- Lector offline (ZIP): https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/main/browser/dutch-newspaper-reader.zip?download=true
- Guía del lector offline: browser/README.md (en el repositorio del modelo)
- Instrucciones en neerlandés: browser/nederlands.md (en el repositorio del modelo)
- Evaluación de selecciones de línea: evaluation/line-selections/README.md (en el repositorio del modelo)
- Evaluación de márgenes amplios: evaluation/wide-line-selections/README.md (en el repositorio del modelo)
- Evaluación de límites de línea: evaluation/line-boundaries/README.md (en el repositorio del modelo)
- Resultados por título del lector Haarlem: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr/blob/cce6d1033521ff374691ef3e02b7017299d8b81a/evaluation/other-titles/README.md
- Kit de OCR para preparar un número: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/blob/2ee34e669e7cab71fdfd5a13b71b305b9ad724f2/examples/delpher-index/archive-input/README.md
- Búsqueda de dos periódicos de 1677 (ZIP): https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/464a470e7b1b716c76c736deccb37dfaf9e2bb7c/examples/haegse-1677/haegse-1677.zip?download=true
- Hoja de trabajo de recortes de dos líneas: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/resolve/68e9a44ba8fb4df7c1dab65509e0395fc92a693e/examples/delpher-index/offline-print/reference/short-readings/worksheet/jan-03-example.html?download=true
- Comparativa de lecturas cortas: https://huggingface.co/foliokestrel/folio-dutch-newspaper-ocr/blob/68e9a44ba8fb4df7c1dab65509e0395fc92a693e/examples/delpher-index/offline-print/reference/short-readings/README.md
- Lector de concordancias (ZIP): https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance/resolve/d718c342130c79fedc5ea616aa340a1331f5a17c/browser/concordance.zip?download=true
- Número del 14 de marzo de 1665 (ZIP): https://huggingface.co/datasets/foliokestrel/delpher-dutch-newspaper-concordance/resolve/d718c342130c79fedc5ea616aa340a1331f5a17c/browser/print/010901207.zip?download=true
