# foliokestrel/haarlem-1677-1683-line-ocr

## Resumen

Haarlem 1677-1683 line OCR es un modelo de reconocimiento óptico de caracteres para líneas de periódicos históricos neerlandeses impresos, concretamente ejemplares del *Oprechte Haerlemsche courant* de los años 1677, 1678 y 1683. Lo desarrolla el usuario foliokestrel y se distribuye como modelo ONNX de 5,3 MB para inferencia en CPU, sin conexión, orientado a digitalización de prensa antigua.

El modelo resuelve el problema de transcribir tipografía histórica neerlandesa conservando la ortografía de época y normalizando la s larga y ligaduras habituales a caracteres buscables. Se deriva del modelo base foliokestrel/haarlem-1675-line-ocr y, según el autor, reduce el error medio de caracteres del 11,76% al 8,57% sobre 54 números posteriores de los tres años de entrenamiento.

Su relevancia actual radica en que combina un tamaño muy reducido (1.315.513 parámetros de pesos completos) con un ecosistema de herramientas offline: corrección en navegador, lectura de páginas completas con Python, extracción de líneas mediante ALTO XML, búsqueda en colecciones y kits de evaluación. El repo ocupa 0,4 GB e incluye documentación y datasets de ejemplo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta CTC, pipeline image-to-text) |
| Parámetros totales | 1.315.513 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto por líneas) |
| Tipos de cuantización | ONNX (modelo de 5,3 MB); cuantización específica no disponible |
| Idiomas soportados | neerlandés (nl) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX y safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la etiqueta CTC (Connectionist Temporal Classification) y del pipeline image-to-text. El modelo se presenta como un lector de líneas que recibe una línea recortada, un escaneo con ALTO XML o una página completa con detección automática de líneas. Está cuantizado y empaquetado en ONNX para ejecutarse con onnxruntime en CPU.

El entrenamiento se realizó sobre números de prensa de los años 1677, 1678 y 1683 del *Oprechte Haerlemsche courant*, partiendo del modelo foliokestrel/haarlem-1675-line-ocr. La evaluación reportada se hizo sobre 54 números posteriores de los tres años de entrenamiento, comparando ambos lectores sobre los mismos 19.141 rectángulos en copias WebP en escala de grises. No se especifican número de tokens, composición del dataset ni técnicas de RLHF o DPO.

## Capacidades

- Reconocimiento óptico de caracteres sobre líneas de periódicos impresos históricos neerlandeses.
- Conservación de la ortografía histórica y conversión de la s larga y ligaduras comunes a letras buscables.
- Extracción de líneas a partir de páginas completas mediante detección automática de cajas.
- Compatibilidad con escaneos acompañados de ALTO XML para reutilizar las cajas de referencia.
- Ordenación en dos columnas: en 184 páginas de 1676 mantuvo el 83,30% de pares adyacentes de referencia juntos, frente al 4,17% en orden del detector.
- Sugerencias de líneas posiblemente perdidas mediante un segundo detector y un pequeño modelo de ranking: 385 de 920 cajas sugeridas coincidieron con líneas de referencia omitidas por el primer detector en 184 páginas.
- Búsqueda en colecciones de escaneos y exportación de resultados con texto y coordenadas.
- Corrección interactiva en navegador con exportación a JSONL y compatibilidad con PAGE XML.
- Búsqueda aproximada de nombres con sugerencias de una letra.

## Casos de uso

- Digitalización de prensa histórica en bibliotecas: el modelo transcribe líneas de ejemplares del siglo XVII en CPU y sin conexión, lo que permite procesar grandes lotes en equipos modestos y revisar después las lecturas en el corrector del navegador.
- Construcción de índices de búsqueda sobre colecciones antiguas: con un kit de 7,5 MB y Python se leen páginas completas y se generan JSONL con texto y coordenadas utilizables para motores de búsqueda.
- Comparación de dos escaneos de la misma página: el flujo documentado permite detectar discrepancias, como una fecha de despacho de Berlín leída como 13 de enero en una copia y 28 de enero en otra.
- Extracción de entidades y lugares en archivos periodísticos: el autor reporta que añadir este lector a un archivo con correcciones de biblioteca y OCR neerlandés general elevó la coincidencia de lugares-página de 598 a 763 de 906 en 12 búsquedas sobre 184 páginas.
- Revisión human-in-the-loop de transcripciones: el corrector offline de 14,6 MB permite buscar términos (por ejemplo, *heeft*), saltar de la línea al recorte original y exportar las correcciones en orden de lista.
- Edición en PAGE XML: las correcciones exportadas como JSONL pueden reimportarse y trasladarse a un editor PAGE XML para integrarlas en flujos de catalogación existentes.
- Recuperación de líneas omitidas en escaneos sin XML: el kit de recuperación sugiere cinco cajas por página para revisar, útil cuando los archivos carecen de ALTO y las cajas automáticas pierden texto.
- Investigación lingüística diacrónica: al conservar ortografía histórica se pueden estudiar variantes y evoluciones léxicas del neerlandés del XVII.

## Benchmarks y rendimiento

| Conjunto | Métrica | Haarlem 1677-1683 | Haarlem 1675 (base) |
|---|---|---|---|
| 54 números posteriores (3 años), 19.141 rectángulos | CER medio | 8,57% | 11,76% |
| 110 escaneos originales, cajas automáticas | CER medio | 10,81% | no disponible |
| 110 escaneos originales, cajas suministradas | CER medio | 8,50% | no disponible |
| 184 páginas de 1676, orden de columnas | Pares adyacentes en orden correcto | 83,30% | no disponible (detector: 4,17%) |
| 184 páginas de 1676, recuperación | Cajas sugeridas que coinciden con líneas omitidas | 385 de 920 | no disponible |
| 12 búsquedas de lugares en 184 páginas | Coincidencias lugares-página | 763 de 906 al combinarse con archivo y OCR general | 598 de 906 sin este lector |

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el modelo ONNX pesa 5,3 MB y el autor indica que funciona en un portátil; no requiere GPU.
- VRAM estimada: no disponible; al ejecutarse en CPU no precisa memoria dedicada de GPU.
- GPU recomendadas: no disponibles; no se especifican.
- Cabe en cualquier GPU de consumo, aunque no es necesario utilizarla.
- Despliegue: onnxruntime con modelo ONNX; el repositorio incluye un kit CPU de Python de 7,5 MB, un corrector de navegador de 14,6 MB (HTML y JavaScript) y un dataset de ejemplo para probar 20 páginas sin Python.
- Latencia y throughput: la model card advierte de que el reconocimiento se ejecuta en el dispositivo y puede tardar varios minutos; no se aportan cifras de latencia ni de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haarlem 1677-1683 line OCR | 1.315.513 | no aplica (imagen a texto) | CER 8,57% en 54 números; 10,81% y 8,50% con cajas automáticas o suministradas | CC-BY-SA-4.0 | Hugging Face, ONNX y safetensors |
| Haarlem 1675 line OCR (base) | no disponible | no aplica | CER 11,76% en los mismos 19.141 rectángulos | no disponible | Hugging Face |
| OCR neerlandés general (sin identificar) | no disponible | no disponible | Mejora conjunta de 598 a 763 de 906 coincidencias de lugar al combinarse | no disponible | mencionado en la model card sin referencia |
| Otros OCR para prensa histórica | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgo de dominio: el modelo se ha entrenado con números de los años 1677, 1678 y 1683 del *Oprechte Haerlemsche courant*; su generalización a otras cabeceras, imprentas o años no está evaluada en la información disponible.
- Riesgo de error por línea: el autor advierte de que líneas concretas pueden empeorar, especialmente si el recorte atraviesa una palabra. Recomienda verificar citas, nombres y números contra el escaneo.
- Cajas automáticas: con detección automática el CER medio sube al 10,81% frente al 8,50% con cajas suministradas; las líneas de referencia no detectadas cuentan como eliminaciones y la puntuación excluye 7.165 detecciones sin correspondencia.
- Orden de lectura: aunque la ordenación en dos columnas mejora hasta el 83,30%, sigue habiendo un 16,70% de pares adyacentes mal ordenados; conviene revisar el orden en páginas complejas.
- Recuperación incompleta: el sistema de sugerencias localizó 385 de 920 cajas candidatas que coincidían con líneas omitidas en 184 páginas, de modo que puede quedar texto sin recuperar.
- Idiomas: solo neerlandés; no hay soporte declarado para otros idiomas.
- Licencia: CC-BY-SA-4.0, que exige atribución y compartir obras derivadas bajo la misma licencia; hay que revisarla antes de integrarlo en productos comerciales cerrados.
- Tiempo de proceso: el reconocimiento en dispositivo puede tardar varios minutos, lo que afecta a flujos interactivos.
- No se publican datos de entrenamiento detallados (tokens, composición, alineamiento) ni resultados de benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr
- Modelo base: https://huggingface.co/foliokestrel/haarlem-1675-line-ocr
- Corrector offline para navegador (ZIP, 14,6 MB): https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/resolve/main/page/browser/haarlem-proofreader.zip?download=true
- Guía del corrector: page/browser/README.md
- Explicación en neerlandés del corrector: page/browser/nederlands.md
- Comparación de escaneos en navegador: page/compare/browser/README.md y page/compare/README.md
- Lote y búsqueda de 204 páginas de 1676: batch/README.md
- Hojas de trabajo con ALTO XML: batch/worksheets/README.md
- Dataset de ejemplo de 1676 (20 páginas sin Python): https://huggingface.co/datasets/foliokestrel/haarlem-1676-newspaper-ocr/blob/b92e79a1e2d3cf37cd72c9e98f38633f6a606872/transcribe/README.md
- Recuperación de páginas sin XML: page/recovery/collection/README.md
- Búsqueda aproximada de nombres: page/recovery/collection/near/README.md
- Revisión por lotes de tiras de escaneo: page/recovery/collection/near/batch/README.md
- Búsqueda ampliada con ALTO XML: page/wider/search/README.md
- Ordenación en dos columnas: page/order/README.md
- Edición en PAGE XML: page/pagexml/README.md
- Kit CPU para páginas completas (ZIP, 7,5 MB): https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/resolve/main/page/haarlem-page.zip?download=true
- Ejemplo editable de página: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/resolve/main/page/example.html?download=true
- Instrucciones y resultados de página completa: page/README.md
- Ejemplo de recuperación de líneas: https://huggingface.co/foliokestrel/haarlem-1677-1683-line-ocr/resolve/main/page/recovery/example.html?download=true
- Kit y evaluación de recuperación: page/recovery/README.md
