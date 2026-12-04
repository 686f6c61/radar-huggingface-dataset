# foliokestrel/dutch-newspaper-ocr-hit-ranker

## Resumen

El modelo `dutch-newspaper-ocr-hit-ranker` es un clasificador de regresión logística desarrollado por el usuario foliokestrel para una tarea muy concreta dentro del procesamiento de documentos históricos: priorizar qué lecturas OCR adicionales conviene revisar primero en escaneos de periódicos neerlandeses antiguos. No es un modelo generativo ni una red neuronal profunda, sino un ranker lineal de 16 características que combina la confianza nativa del OCR con la forma de las palabras y el acuerdo entre dos lecturas (Tesseract en neerlandés y Tesseract en Fraktur) sobre la misma región de imagen.

El problema que resuelve es el de la revisión humana en proyectos de digitalización masiva. Cuando se ejecutan dos motores OCR sobre una página, el número de cajas candidatas es enorme y el revisor humano no puede examinarlas todas. Este modelo ordena esas cajas por probabilidad de que la lectura adicional aporte una transcripción correcta, de modo que las primeras posiciones concentran más aciertos que la confianza nativa del OCR. En la evaluación publicada, el top 20% de candidatos ordenado por el modelo contiene un 51,7% de lecturas con soporte en la referencia, frente al 47,7% que obtiene la confianza nativa.

Es relevante por su enfoque minimalista y reproducible: corre en CPU con la biblioteca estándar de Python para la puntuación, no requiere transcripción fuente ni metadatos de página en inferencia, y publica tanto los vectores de entrenamiento como el script de reajuste de pesos. Su alcance está limitado al neerlandés y a la colección concreta sobre la que se calibró, por lo que debe tratarse como una herramienta especializada y no como un componente general de OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística con 16 características estandarizadas y regularización L2 |
| Parametros totales | 17 coeficientes (16 características más término independiente); el tamaño del repositorio es de 0,0 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de ranking por caja de palabra, no secuencial) |
| Tipos de cuantizacion | No disponible (coeficientes en coma flotante; no se documentan variantes) |
| Idiomas soportados | Neerlandés (nl) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`config.json` con coeficientes congelados); vectores de entrenamiento y scripts en Python |

## Arquitectura y entrenamiento

El modelo es una regresión logística lineal con 16 características numéricas estandarizadas y penalización L2. Cada característica resume propiedades de una caja de palabra candidata: geometría de la caja, resúmenes de forma de los caracteres, confianzas nativas del OCR y comparación con la palabra neerlandesa con mayor solapamiento. Los coeficientes publicados incorporan el escalado dentro de la puntuación lineal, de modo que la inferencia solo necesita los valores brutos de las características. La salida es una puntuación lineal de ranking, no una probabilidad calibrada.

Los datos de desarrollo provienen de una colección de periódicos históricos. Las páginas se asignaron por orden hash dentro de cada siglo: 36 páginas para ajuste y 12 para calibración. Las 35 páginas de ajuste aportaron 15.275 candidatos, de los cuales 3.255 tenían cadena soportada en la referencia; las 12 páginas de calibración aportaron 5.159 candidatos. La selección de test usó ocho páginas adicionales por siglo de la misma colección, con verificación SHA-256 de las imágenes para excluir duplicados. El modelo se congeló antes de ejecutar el OCR de test. La etiqueta de soporte regional se define como la aparición de la cadena normalizada en la única región anotada que contiene el centro de la caja predicha; se excluyen cajas con cero o múltiples regiones contenedoras. No se documenta uso de RLHF ni de DPO, algo esperable en un clasificador de este tipo.

## Capacidades

- Ranking de cajas de palabras OCR: ordena candidatos según la probabilidad de que una lectura adicional de Fraktur aporte una transcripción correcta.
- Combinación de señales: integra confianza nativa del OCR, forma de la palabra y acuerdo entre lecturas neerlandesa y Fraktur.
- Filtrado de candidatos: considera una palabra suplementaria cuando la lectura Fraktur contiene una secuencia alfabética de al menos tres letras y el OCR neerlandés no ofrece una coincidencia con intersección sobre unión (IoU) de caja de al menos 0,30.
- Puntuación en cualquier posición de la página, no limitada a una región concreta.
- Generación de hojas de revisión HTML offline con recortes marcados y transcripciones editables.
- Exportación JSON con digests de imagen y modelo, índices nativos de palabra, cajas en píxeles, lecturas automáticas y transcripciones humanas.
- Ejecución en CPU con la biblioteca estándar de Python para la puntuación (Pillow y tesserocr solo para generar índices y hojas de revisión).
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni modo thinking; es un componente especializado de un pipeline de OCR.

## Casos de uso

- Revisión asistida de digitalizaciones de prensa histórica: el modelo ordena las cajas candidatas para que el revisor humano empiece por las que tienen más probabilidad de contener una lectura correcta, concentrando el esfuerzo en el primer 20% de candidatos.
- Control de calidad de pipelines OCR de doble motor: tras ejecutar Tesseract neerlandés y Tesseract Fraktur sobre el mismo escaneo, el ranker decide qué discrepancias merecen inspección y cuáles pueden descartarse.
- Generación de hojas de revisión para proyectos de crowdsourcing: la salida HTML con recortes marcados y campos editables permite distribuir la verificación entre voluntarios sin exponerles el pipeline completo.
- Auditoría de colecciones con presupuesto limitado: con `--start` y `--limit` se pueden ilustrar rangos concretos de ranking (por ejemplo, posiciones 41 a 80) para estimar la calidad del orden en tramos intermedios.
- Investigación sobre métodos de ranking en OCR histórico: al publicar vectores de entrenamiento, coeficientes y scripts de reproducción (`replay_metrics.py`, `refit.py`), sirve como línea base reproducible para comparar nuevos rankers.
- Integración en flujos de preservación digital: el JSON de exportación incluye digests de imagen y modelo, lo que facilita la trazabilidad y la reproducibilidad de las revisiones en archivos institucionales.
- Detección de lecturas Fraktur complementarias: el filtro de IoU inferior a 0,30 identifica cajas donde el OCR neerlandés no cubre la misma región, útil para localizar texto en tipografía gótica que el motor principal pasa por alto.

## Benchmarks y rendimiento

Evaluación sobre 24 páginas de test no vistas, con 11.200 cajas etiquetadas elegibles y 2.498 cadenas predichas presentes en sus regiones de referencia. El presupuesto de revisión por página fue el primer 20% de candidatos, redondeado hacia arriba.

| Métrica ponderada por página | Confianza nativa | Orden aprendido |
|---|---:|---:|
| Precisión media promedio (24 páginas con palabras soportadas) | 0,470 | 0,543 |
| Soporte de referencia en el primer quinto | 47,7% | 51,7% |

Entre todos los candidatos, el soporte medio por página fue del 22,1%. La diferencia pareada en soporte del primer quinto fue de +4,0 puntos porcentuales, con un intervalo bootstrap descriptivo del 95% de +2,1 a +5,8 puntos entre páginas; 19 páginas mejoraron y 0 empataron. Para los 24 grupos repetidos página/término que contenían una ocurrencia soportada y otra no soportada, la precisión media promedio fue de 0,743 con confianza y 0,790 con el ranker; esta comparación más pequeña se refiere al orden de ocurrencias de un mismo término.

Auditoría ciega de impresión sobre recortes anonimizados, transcritos por un único lector antes de ver las palabras ni las asignaciones del modelo:

| Grupo de selección | Cajas muestreadas | Confirmaciones exactas de impresión |
|---|---:|---:|
| Solo primer quinto aprendido | 24 | 8 |
| Solo primer quinto por confianza | 24 | 8 |
| Ambos primeros quintos | 24 | 17 |

Los dos grupos exclusivos empataron con ocho confirmaciones cada uno. Cinco páginas pareadas favorecieron el orden aprendido, cinco la confianza nativa y catorce empataron. La pertenencia a grupo afectó al muestreo, por lo que estas fracciones no deben leerse como precisión global.

## Requisitos de hardware

- Inferencia en CPU: el script `rank_words.py` puntúa con la biblioteca estándar de Python; no requiere GPU.
- Memoria: el modelo son 17 coeficientes en JSON, por lo que el consumo es despreciable; el coste real está en cargar el índice de palabras y, opcionalmente, la imagen del escaneo.
- GPU recomendadas: ninguna; no se documenta soporte GPU ni necesidad de él.
- Cabe en cualquier equipo consumer, incluidos portátiles modestos y entornos sin acelerador.
- Despliegue: ejecución directa con Python 3.10 (probado en Linux x86-64); Pillow 11.3.0 y tesserocr 2.9.2 solo para generar índices y hojas de revisión; numpy 1.26.4 y scikit-learn 1.6.1 para el reajuste (`refit.py`).
- Latencia y throughput: no disponibles en la información proporcionada; al ser un modelo lineal de 16 características, el coste por caja es mínimo y el cuello de botella será el OCR previo y la generación de recortes.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables de ranking de cajas OCR para prensa histórica neerlandesa. La comparación más directa disponible es contra la línea base que el propio autor reporta: la confianza nativa del OCR.

| Criterio | Ranker (este modelo) | Confianza nativa del OCR |
|---|---|---|
| Tipo | Regresión logística, 16 características | Puntuación del motor OCR |
| Coste de cómputo | Muy bajo (CPU, biblioteca estándar) | Nulo adicional (ya calculada) |
| Precisión media promedio (test) | 0,543 | 0,470 |
| Soporte en el primer quinto | 51,7% | 47,7% |
| Licencia | Apache 2.0 | Depende del motor OCR |
| Idiomas | Neerlandés | Según motor |

## Limitaciones y advertencias

- Alcance lingüístico restringido al neerlandés; no se ha validado en otros idiomas ni en otras colecciones de prensa.
- El modelo se calibró y evaluó sobre una única colección; el rendimiento puede degradarse en escaneos con tipografías, resoluciones o calidades distintas.
- La etiqueta de soporte regional puede dar crédito a una ocurrencia mal leída si la misma cadena aparece en otra parte de su región, lo que introduce ruido en las métricas.
- La auditoría de impresión es pequeña (24 cajas por grupo) y su muestreo depende del grupo, por lo que no demuestra una ventaja del orden aprendido sobre la confianza nativa en precisión absoluta; la evidencia principal es la mejora en soporte del primer quinto.
- Los títulos pueden repetirse entre particiones de entrenamiento, calibración y test, lo que puede inflar ligeramente las métricas.
- Riesgo de alucinación no aplica en el sentido generativo, pero el ranker puede priorizar cajas que finalmente resulten ilegibles o fuera de marca; la hoja de revisión incluye esas categorías para su descarte.
- Dependencia de un pipeline OCR previo con Tesseract en neerlandés y Fraktur; sin esas dos lecturas el modelo no tiene entradas que puntuar.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías de rendimiento ni soporte; el autor no ofrece compromisos de mantenimiento.
- El repositorio es de tamaño 0,0 GB y tiene 20 descargas y 0 likes, lo que sugiere un proyecto reciente y de adopción muy limitada; conviene validar su comportamiento en el corpus propio antes de integrarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/foliokestrel/dutch-newspaper-ocr-hit-ranker
- Hoja de revisión de ejemplo: `example-review.html` (referenciada en la model card)
- Resultados por página: `evaluation/results.json`
- Juicios de la auditoría de impresión: `evaluation/print-review/print-judgments.json`
- Protocolo de auditoría ciega: `evaluation/print-review/print-audit.txt`
- Extractor de características: `features.py`
- Modelo congelado: `config.json`
- Asignaciones de página: `evaluation/splits.json`
- Protocolo de evaluación: `evaluation/protocol.txt`
- Scripts de reproducción: `replay_metrics.py`, `refit.py`, `rank_words.py`, `search_scan.py`
