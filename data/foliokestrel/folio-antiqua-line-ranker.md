# foliokestrel/folio-antiqua-line-ranker

## Resumen

Folio Antiqua line ranker es un modelo convolucional ligero (403 KB) desarrollado por Folio Kestrel que puntúa recortes de líneas de texto de libros suecos antiguos para identificar candidatas a contener tipografía Antiqua (romana) dentro de obras predominantemente impresas en Fraktur (gótica). No es un modelo generativo ni un OCR: recibe una imagen de línea en escala de grises y devuelve una puntuación que ordena las líneas por probabilidad de contener un cambio de tipografía relevante para investigadores de humanidades digitales.

El modelo se distribuye en formato ONNX y está diseñado para ejecutarse en CPU, lo que facilita su integración en flujos de revisión de colecciones digitalizadas sin necesidad de GPU. Se entrenó desde cero sobre 3.582 líneas alineadas de 26 obras del corpus *Swedish fraktur 1626–1816*, distribuido por Språkbanken y digitalizado por la Biblioteca de la Universidad de Gotemburgo.

Su relevancia radica en un caso de uso muy específico: reducir el esfuerzo de revisión manual en proyectos de análisis tipográfico histórico. Según la evaluación del autor, revisar el quinto superior de líneas mejor puntuadas por obra permitió encontrar 178 de 333 líneas marcadas como Antiqua, frente a 83 con la heurística de relación ancho-altura.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (CNN) entrenada desde cero |
| Parámetros totales | no disponible (pesos ONNX de 403 KB) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: una imagen de línea recortada) |
| Tipos de cuantización | no disponible (exportación ONNX para CPU) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY 4.0 (pesos y datos); código Apache-2.0 |
| Formato de pesos | ONNX (model.onnx) |

## Arquitectura y entrenamiento

El modelo es una red convolucional entrenada desde cero, no un transformer. Consume únicamente píxeles en escala de grises de un recorte de línea y produce una puntuación escalar. El entrenamiento se realizó sobre 3.582 líneas alineadas procedentes de 26 obras, con un conjunto de validación de 850 líneas de seis obras; se seleccionó la época 16. Una línea se etiqueta como positiva si contiene al menos dos caracteres alfabéticos marcados explícitamente como Antiqua; se excluyeron asignaciones tipográficas ambiguas y casos de una sola letra en Antiqua.

El OCR del lector de periódicos de Folio se utilizó para emparejar las líneas de texto con las cajas detectadas en los escaneos. La inferencia en CPU concuerda con la inferencia en PyTorch para una sola línea con una diferencia máxima de 0,000014 en todas las imágenes de prueba. El modelo no procesa texto ni contexto lingüístico: solo píxeles.

## Capacidades

- Puntuación de recortes de línea de imagen en escala de grises para detectar presencia de tipografía Antiqua.
- Ordenación (ranking) de líneas por probabilidad de contener un cambio de tipografía, agrupando por obra.
- Emparejamiento de escaneos completos por SHA-256 y verificación de dimensiones, devolviendo número de línea original (base 1) y rectángulo en píxeles.
- Integración con el lector de libros suecos de Folio mediante JSONL comprimido de lecturas por página.
- Uso embebido en Python pasando una imagen Pillow al puntuador CPU.
- Ejecución offline tras la descarga de los archivos de inferencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.

## Casos de uso

- Revisión de colecciones digitalizadas de libros suecos antiguos: el modelo ordena las líneas de cada obra para que el investigador inspeccione primero las más probables de contener Antiqua, reduciendo el número de recortes a revisar manualmente.
- Análisis de transición tipográfica Fraktur-Antiqua: permite localizar líneas mixtas o con palabras romanas aisladas (por ejemplo, *atmospher* o *vasa mortifera*) dentro de páginas predominantemente góticas.
- Integración en pipelines de humanidades digitales: se puede encadenar tras el OCR y la detección de líneas para priorizar la revisión humana en lotes grandes de escaneos.
- Auditoría de calidad de transcripciones: al devolver la caja en píxeles y el número de línea, facilita la verificación cruzada entre transcripción y facsímil.
- Investigación sobre tipografía histórica: permite cuantificar la proporción de líneas con Antiqua por obra o por período dentro del corpus de entrenamiento y colecciones similares.
- Despliegue en entornos sin GPU: al ejecutarse en CPU y pesar 403 KB, es adecuado para servidores modestos, portátiles de investigadores o entornos air-gapped.

## Benchmarks y rendimiento

El autor publica resultados de evaluación sobre 1.070 líneas alineadas de ocho obras reservadas, revisando el quinto superior de líneas por obra (218 líneas revisadas en total):

| Obra reservada | Líneas alineadas | Líneas Antiqua | Líneas revisadas | Encontradas por el modelo | Encontradas por relación ancho-altura |
|---|---:|---:|---:|---:|---:|
| 100859 | 102 | 49 | 21 | 20 | 11 |
| 100860 | 134 | 74 | 27 | 27 | 16 |
| 100866 | 143 | 87 | 29 | 29 | 20 |
| 100869 | 149 | 42 | 30 | 30 | 12 |
| 100882 | 107 | 9 | 22 | 9 | 4 |
| 100958 | 146 | 4 | 30 | 4 | 0 |
| 100982 | 148 | 34 | 30 | 30 | 9 |
| 100989 | 141 | 34 | 29 | 29 | 11 |

En total, el modelo encontró 178 de 333 líneas marcadas como Antiqua (frente a 83 con la heurística de relación ancho-altura) y 172 de las 317 líneas de tipo mixto. Revisar solo el quinto superior dejaría sin detectar 155 líneas marcadas. En una auditoría ciega de 32 recortes de ocho páginas, 14 de 16 recortes mejor puntuados tenían Antiqua visible; ambos errores provinieron de la misma página.

## Requisitos de hardware

- Inferencia en CPU: el modelo pesa 403 KB y está exportado a ONNX para ejecución en CPU.
- No requiere GPU; no se han publicado requisitos de VRAM porque no aplica.
- Despliegue mediante el script `rank_lines.py` incluido en el repositorio, con Python 3.10+ y dependencias en `requirements.txt`.
- Uso embebido mediante la clase `AntiquaRanker` de `rank_lines.py` sobre imágenes Pillow.
- Descarga de archivos con la CLI de Hugging Face (`hf download`); funciona offline tras la descarga.
- No se han publicado datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo muy específico de ranking de líneas para análisis tipográfico histórico, sin alternativas directas identificadas en la información disponible.

## Limitaciones y advertencias

- Las puntuaciones no están calibradas y no se ha validado ningún umbral entre libros; se recomienda agrupar las páginas por obra antes de ordenar.
- El rendimiento en otras colecciones, manuscritos, impresión moderna y otros idiomas no se ha medido.
- Las etiquetas de evaluación requieren una coincidencia única entre OCR y una línea fuente con doble codificación; las líneas difíciles, no detectadas o mal segmentadas están infrarrepresentadas.
- Revisar solo el quinto superior de líneas por obra deja sin detectar una parte significativa de las líneas marcadas (155 de 333 en la evaluación).
- El modelo solo procesa píxeles en escala de grises; no interpreta texto, por lo que no puede localizar la palabra concreta ni codificarla.
- El modelo está entrenado únicamente para sueco histórico con tipografía Fraktur/Antiqua; no es un OCR ni un modelo multilingüe.
- Licencia CC BY 4.0 para pesos, ejemplos, asignaciones y datos de evaluación; el código es Apache-2.0. Se debe atribuir el uso conforme a la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/folio-antiqua-line-ranker
- Lector OCR de libros suecos de Folio (batch JSONL): https://huggingface.co/foliokestrel/folio-swedish-newspaper-ocr/tree/main/early-books
- Colección fuente *Svensk fraktur 1626–1816*: https://sprakbanken.se/en/resources/svensk-fraktur-1626-1816
- DOI del dataset: https://doi.org/10.23695/5sme-7437
