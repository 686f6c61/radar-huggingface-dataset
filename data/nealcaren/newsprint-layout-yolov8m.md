# NealCaren/newsprint-layout-yolov8m

## Resumen

`NealCaren/newsprint-layout-yolov8m` es un detector de maquetación de página (page layout detection) entrenado específicamente para periódicos históricos estadounidenses escaneados. Está construido sobre la arquitectura YOLOv8m de Ultralytics y se obtiene mediante ajuste fino (fine-tuning) del modelo de layout del proyecto *American Stories*, con el objetivo de sustituirlo en el pipeline [newspaper-ocr](https://github.com/nealcaren/newspaper-ocr). Su función es delimitar con cajas los artículos, anuncios, titulares, tablas, fotografías y demás elementos de una página, de modo que un lector de texto pueda procesarlos elementos por elementos.

El modelo detecta 10 clases: artículo, autor, viñeta o anuncio, titular, pie de foto, cabecera de periódico, encabezado de página, número de página, fotografía y tabla. Se distribuye en dos formatos con los mismos pesos: un checkpoint `.pt` de Ultralytics (versión 8.4.265) para reentrenamiento y un `.onnx` (opset 17, entrada 1280 × 1280) para inferencia. El repositorio ocupa 0,2 GB y no registra descargas ni valoraciones en el momento de la consulta.

Es relevante porque mejora de forma medible la precisión de las cajas frente al modelo base en el pipeline `newspaper-ocr`: eleva el AP50 medio de artículo, anuncio y titular de 0,382 a 0,591 en el conjunto de test, y reduce del 38,7 % al 15,0 % la proporción de elementos que comparten caja con otro elemento. Tiene licencia AGPL-3.0, lo que condiciona su uso en productos cerrados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), detector de objetos de una etapa, ajustado desde el modelo de layout de American Stories |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 1280 × 1280 px) |
| Tipos de cuantizacion | no disponible (se publican pesos completos en .pt y .onnx; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión; no procesa texto de forma nativa) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors no disponible; se ofrecen Ultralytics `.pt` (8.4.265) y ONNX opset 17 |
| Clases detectadas | 10: article, author, cartoon_or_advertisement, headline, image_caption, masthead, newspaper_header, page_number, photograph, table |
| Entrada | 1 imagen RGB escalada a 1280 px de lado mayor y rellenada en gris hasta 1280 × 1280 (`[1, 3, 1280, 1280]`, valores 0–1) |
| Salida | Tensor `[1, 14, 33600]` con caja centrada y diez puntuaciones de clase por candidato, antes de NMS |
| Tamaño del repositorio | 0,2 GB |
| Librería | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLOv8m de una etapa, basado en un backbone convolucional con cuello de agregación de características y cabecera de detección sin anchor. Se inicializa desde los pesos del modelo de layout de **American Stories** (también YOLOv8m) y se reentrena sobre anotaciones específicas de maquetación periodística. El tamaño de entrada en entrenamiento es 1280 px, coherente con la resolución de inferencia.

Los datos de entrenamiento son 332 páginas para entrenamiento y 55 páginas para selección de ajustes, todas procedentes de la colección *Chronicling America* de la Biblioteca del Congreso, con periódicos estadounidenses de 1865 a 1919: aproximadamente dos tercios de 1865–1879, un tercio de 1905–1919 y solo unas pocas de los años intermedios. Ningún periódico aparece simultáneamente en entrenamiento y test (dos de los 47 periódicos de las páginas de ajuste sí están en entrenamiento). Las etiquetas fueron generadas por agentes de IA que corrigieron o dibujaron las cajas siguiendo reglas escritas: se considera anuncio cualquier elemento que venda algo independientemente de su aspecto, cada elemento local separado tiene su propia caja y el titular de un anuncio queda dentro de la caja del anuncio.

La configuración de entrenamiento es: todas las capas ajustadas, AdamW, tasa de aprendizaje 5e-5, 16 épocas, batch 8, tamaño de imagen 1280, sin mosaic ni volteos. El fichero publicado corresponde a la semilla 0 de tres ejecuciones; fue la intermedia en las páginas de desarrollo (AP50 medio de 0,766 frente a 0,765 y 0,767). No se documenta el uso de RLHF o DPO, algo esperable en un detector.

Los ficheros publicados tienen hash verificable: `newsprint-layout-yolov8m.onnx` (sha256 `fedb2db16da758b7f71c2c32ee9e48566f467323bf40780678ea2b0a852b529d`) y `newsprint-layout-yolov8m.pt` (sha256 `d83a6a9a5f028b5698cd02deb6377712c8ef33019dca2a0d1a30cd0aebdb05ed`). Sobre 8 páginas de desarrollo ambos ficheros produjeron las mismas 508 cajas y clases, con una diferencia máxima de 0,0002 px.

## Capacidades

- Detección de maquetación de página en periódicos históricos escaneados: artículos, anuncios o viñetas, titulares, tablas, fotografías, pies de foto, cabeceras, encabezados y números de página.
- Localización precisa de elementos mediante cajas delimitadoras (bounding boxes) con puntuación de confianza por clase.
- Integración directa con el pipeline `newspaper-ocr` mediante el argumento `--layout-model`, lo que permite segmentar la página antes de aplicar OCR.
- Soporte de umbrales de confianza por clase y de NMS agnóstico de clase (overlap 0,7) para controlar el número de cajas débiles que se conservan.
- Exportación a ONNX (opset 17) para inferencia desacoplada de Ultralytics.
- Checkpoint `.pt` reentrenable para ajustar el modelo a otras colecciones o dominios.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni visión generativa: es exclusivamente un detector.
- No hay capacidades multilingües declaradas; el modelo trabaja sobre píxeles y las etiquetas están entrenadas sobre prensa estadounidense en inglés.

## Casos de uso

- Digitalización de hemerotecas históricas: segmentar cada página escaneada en artículos, anuncios y titulares antes de pasar el OCR, de modo que el texto extraído quede estructurado por elemento y sea buscable e indexable por artículo y no por página completa.
- Enriquecimiento de archivos de *Chronicling America*: aplicar el detector sobre fondos ya digitalizados de 1865–1919 para añadir capas de estructura de página y facilitar la navegación y el recorte de contenidos.
- Extracción de anuncios para análisis histórico: aislar la clase `cartoon_or_advertisement` para estudiar publicidad histórica, marcas y productos sin revisar manualmente cada página.
- Recuento y localización de fotografías y pies de foto: detectar la clase `photograph` y `image_caption` para construir corpus de imagen histórica emparejada con su leyenda.
- Detección de tablas para extracción estructurada: localizar la clase `table` y dirigir solo esas regiones a un motor de reconocimiento de tablas, reduciendo coste computacional frente al OCR completo de página.
- Análisis de métricas de titulares y autores: las clases `headline` y `author` permiten medir tamaño, posición y frecuencia de titulares y firmas como indicadores de estilo editorial entre periódicos y épocas.
- Enriquecimiento de corpus para humanidades digitales: usar las cajas como metadatos para tareas de búsqueda, análisis de discurso y estadística de ocupación de espacio publicitario frente a editorial en cada década.
- Preprocesado en pipelines de investigación reproducibles: al publicarse pesos con hash y un checkpoint reentrenable, encaja en flujos wetenschíficos donde se requiere fijar versión y verificar integridad.

## Benchmarks y rendimiento

Los resultados publicados se miden sobre 30 páginas de test de periódicos no utilizados en el entrenamiento (1865–1879 y 1905–1915), anotadas por agentes que no vieron la salida de ningún modelo y evaluadas tras congelar los ajustes. "Anterior" es el ajuste previo del mismo modelo base.

Cajas finales en `newspaper-ocr` (tras pasos propios del pipeline, con `join_boxes`, `gaps_first`, `mask_owned` y `read_mastheads` activos y los umbrales específicos de este modelo):

| Metrica | American Stories | Anterior | Este modelo | Ganancia vs. American Stories | Ganancia vs. anterior |
|---|---|---|---|---|---|
| Article AP50 | 0,354 | 0,493 | **0,592** | +0,238 (0,079 a 0,401) | +0,099 (−0,040 a 0,263) |
| Ad AP50 | 0,322 | 0,466 | **0,579** | +0,256 (0,174 a 0,320) | +0,113 (0,057 a 0,157) |
| Headline AP50 | 0,469 | 0,484 | **0,603** | +0,135 (0,041 a 0,205) | +0,120 (0,041 a 0,178) |
| Media de las tres | 0,382 | 0,481 | **0,591** | +0,210 (0,129 a 0,280) | +0,111 (0,047 a 0,172) |
| Anuncios etiquetados como artículos | 24,5 % | 25,8 % | 21,9 % (12,7 a 33,1) | −2,7 puntos (−10,9 a 9,1) | −3,9 puntos (−9,9 a 3,4) |
| Artículos etiquetados como anuncios | 0,3 % | 0,5 % | 2,7 % (1,2 a 4,8) | +2,3 puntos (0,9 a 4,3) | +2,2 puntos (0,8 a 4,2) |
| Elementos que comparten caja con otro elemento | 38,7 % | 26,3 % | **15,0 %** | −23,7 puntos (−35,4 a −11,9) | −11,3 puntos (−21,4 a −2,7) |

En las páginas de desarrollo (55) el AP50 medio de las tres semillas de este ajuste fue de 0,766 (semilla 0), 0,765 y 0,767. La model card indica que la tabla de resultados en bruto ("raw boxes", sin los pasos de `newspaper-ocr`) está incompleta en la información disponible: solo se conserva la fila "Raw boxes | Am..." truncada, por lo que no se reproducen esos valores.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Para un YOLOv8m con entrada de 1280 × 1280 y 10 clases, el tamaño del repositorio (0,2 GB) da una orientación del orden de cientos de MB de pesos, pero no se publica la cifra exacta de memoria pico.
- GPU recomendadas: no especificadas por el autor. El modelo se distribuye para Ultralytics y ONNX (opset 17), lo que permite ejecución en GPU NVIDIA con CUDA o en CPU vía ONNX Runtime.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible. Un YOLOv8m a 1280 px es un tamaño que habitualmente entra en tarjetas de consumo de gama media-alta, pero el autor no publica mediciones de VRAM.
- Opciones de despliegue: el fichero `.onnx` se carga con `newspaper-ocr` (`--layout-model newsprint-layout-yolov8m.onnx --weak-boxes`) o mediante el detector `AsYoloDetector` en Python; el `.pt` se usa con la librería Ultralytics (versión 8.4.265) y permite reentrenamiento.
- Latencia y throughput: no disponibles. La inferencia se plantea por página completa (1280 × 1280), sin cifras de imágenes por segundo publicadas.
- Ajustes de inferencia relevantes para el rendimiento: umbrales recomendados `WeakBoxes(article=0.52, cartoon_or_advertisement=0.40, headline=0.10, other=0.32)`, overlap de NMS agnóstico de clase 0,7 y valores lowest/taken/holds de 0,03/0,25/0,5.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento (AP50 medio artículo+anuncio+titular, cajas finales) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| newsprint-layout-yolov8m (este) | YOLOv8m | no disponible (repo 0,2 GB) | imagen 1280 × 1280 | 0,591 | AGPL-3.0 | Hugging Face: `NealCaren/newsprint-layout-yolov8m` |
| American Stories layout model | YOLOv8m | no disponible | imagen (escala no documentada aquí) | 0,382 | no disponible en esta ficha | Referido en la model card como modelo base; no se da enlace |
| Ajuste anterior del mismo modelo | YOLOv8m | no disponible | imagen 1280 × 1280 | 0,481 | no disponible en esta ficha | Referido en la model card como "Previous"; no se da enlace |

No se han publicado comparaciones con otros detectores de layout documental (por ejemplo, familias basadas en LayoutLM o Detectron) en la información disponible. Cualquier comparativa con ellos requeriría datos externos.

## Limitaciones y advertencias

- Sesgo temporal y de dominio: el entrenamiento cubre 1865–1919, con dos tercios de las páginas de 1865–1879 y solo unas pocas de los años intermedios. El comportamiento sobre prensa posterior a 1919 o sobre maquetación moderna no está validado.
- Sesgo geográfico y de fuente: todas las páginas provienen de *Chronicling America* (periódicos estadounidenses de la Biblioteca del Congreso); no hay datos de prensa de otras regiones ni de otros idiomas.
- Confusión entre anuncios y artículos: aunque la caja mejora, no hay una ganancia clara en distinguir anuncios de artículos; de hecho, la proporción de artículos etiquetados como anuncios sube del 0,3 % (American Stories) al 2,7 % (intervalo 1,2 a 4,8). El propio autor señala que "no hay una ganancia clara en distinguir anuncios de artículos".
- Falsos positivos en anuncios etiquetados como artículos: 21,9 % en el test, un nivel alto que puede contaminar estudios históricos de contenido editorial si no se filtra.
- Elementos compartiendo caja: todavía un 15,0 % de elementos comparten caja con otro elemento, lo que obliga a revisión manual o a pasos posteriores del pipeline.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de detecciones débiles: la model card advierte que sin `--weak-boxes` el pipeline conserva cajas con confianza 0,01, umbral adecuado para el modelo original pero no para este. Los umbrales son críticos para no inundar la salida con cajas espurias.
- Sensibilidad del pipeline: los valores de umbral se fijaron sobre 55 páginas de desarrollo; los ajustes integrados de `newspaper-ocr` proceden de una versión anterior del modelo y difieren ligeramente (anuncio 0,42 vs 0,40; titular 0,14 vs 0,10; otros 0,28 vs 0,32).
- Compatibilidad del pipeline: el modelo está escrito para `newspaper-ocr` v0.15.0; las opciones `--join-boxes`, `--gaps-first` y `--mask-owned` podrían eliminarse en versiones futuras.
- Licencia AGPL-3.0: es copyleft fuerte. Cualquier uso que implique distribuir el modelo o un servicio derivado puede obligar a liberar el código del conjunto bajo la misma licencia; conviene revisión legal antes de uso comercial en productos cerrados. La licencia de Ultralytics (en sus versiones estándar) también obliga a considerar los términos de AGPL.
- Verificación de integridad: los pesos publicados tienen sha256 conocido; si se redistribuyen, conviene fijar los hashes.
- Ausencia de datos sobre parámetros exactos, VRAM y latencia: la información disponible no permite dimensionar recursos de forma rigurosa; habría que medir en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/NealCaren/newsprint-layout-yolov8m
- Repositorio del pipeline: https://github.com/nealcaren/newspaper-ocr
- Pull request con los resultados: commit `9cc4df2`, pull request 178 de `newspaper-ocr`
- Paper referenciado en la model card: arxiv:2308.12477 (correspondiente al modelo base YOLOv8 de Ultralytics; el enlace exacto no se incluye en la información disponible)
- Artículo de referencia de Ultralytics: https://arxiv.org/abs/2308.12477
- Colección *Chronicling America* (Library of Congress): no se proporciona enlace en la model card
- Modelo base American Stories: no se proporciona enlace en la información disponible
