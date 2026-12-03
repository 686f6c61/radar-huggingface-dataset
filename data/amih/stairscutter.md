# amih/stairscutter

## Resumen

StairsCutter es un modelo de detección de objetos basado en YOLO11n-OBB (Ultralytics) especializado en localizar lomos de libros en fotografías de estanterías, devolviendo rectángulos orientados que siguen la inclinación real de cada lomo. Lo desarrolla Ami Heines en el laboratorio del proyecto Seferehov, una plataforma de mapas de bibliotecas callejeras donde los lectores fotografían estanterías y modelos de IA locales leen los libros. El modelo resuelve un paso previo crítico del pipeline de OCR: recortar cada lomo de forma recta y aislada antes de pasarlo a un lector.

El modelo principal es un YOLO11n-OBB de 2,7 millones de parámetros y 5,7 MB de pesos, que procesa una foto en aproximadamente 0,05 segundos en CPU. Se acompaña de un segundo modelo, el "fitter", un MobileNetV3-Small de 2,7 millones de parámetros que reajusta cada recorte a los dos bordes largos del libro para evitar que el corte arrastre fragmentos del lomo vecino.

Es relevante por su enfoque pragmático: demuestra que un modelo pequeño y entrenado con datos sintéticos específicos supera a modelos visión-lenguaje de 8.000 millones de parámetros en esta tarea concreta, y lo hace en hardware de consumo (una GTX 1080 de 2016). Está en producción en Seferehov y su licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n-OBB (Ultralytics) para el cortador; MobileNetV3-Small para el fitter |
| Parametros totales | 2,7 M (cortador) + 2,7 M (fitter) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo no lee texto; entrenado sobre todo con libros en hebreo y algo de inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, Ultralytics) |

## Arquitectura y entrenamiento

El cortador es un YOLO11n-OBB, la variante nano de YOLO11 con cabecera de cajas orientadas (oriented bounding boxes), que predice cuatro esquinas por lomo en lugar de un rectángulo alineado a los ejes. El fitter es un MobileNetV3-Small que recibe cada recorte ensanchado un 25% por cada lado junto con franjas superior e inferior, y aprende a desplazar y girar el corte hasta los dos bordes largos reales del libro.

El entrenamiento partió de 36 fotos con 339 lomos anotados a mano, ampliadas después con 64 fotos y 455 lomos aprobados desde la aplicación. Sobre esa base se generaron 3.000 estanterías sintéticas con lomos reales pegados y títulos renderizados (con portadas de libros como distractores), y luego 3.000 estanterías "físicas" donde los libros se inclinan y se presionan entre sí. El modelo final se obtuvo tras 30 rondas adicionales sobre filas inclinadas con techos y bases en escalera y secuencias de lomos casi idénticos. Los datos reales provienen de bibliotecas callejeras públicas fotografiadas por lectores de la aplicación y de las estanterías del propio autor.

## Capacidades

- Detección de lomos de libros como rectángulos orientados que siguen la inclinación del libro.
- Recorte automático de cada lomo en vertical, listo para OCR.
- Reajuste de bordes mediante el fitter para no arrastrar fragmentos de lomos vecinos.
- Deduplicación de cajas detectadas dos veces y filtrado de cajas cortadas por el borde de la foto.
- Salida de recortes individuales (`spine-NN.jpg`), imagen de contornos (`outlines.jpg`) y JSON con esquinas como fracciones de la foto y confianza.
- Ejecución en CPU con latencia muy baja (unos 0,05 s por foto para el cortador, más unos 0,3 s del fitter).
- No incluye lectura de texto: se combina con un lector externo (Qwen3-VL 8B, PaddleOCR Hebrew o ScoutReader 2).

## Casos de uso

- Digitalización de bibliotecas callejeras: el modelo recorta cada lomo de una foto de estantería y los pasa a un OCR para construir un catálogo, como hace Seferehov en producción.
- Catalogación de estanterías domésticas o de bibliotecas pequeñas: una foto de móvil basta para segmentar los lomos y alimentar un lector de títulos.
- Preprocesado de OCR en pipelines de escaneo: separar lomos inclinados antes del reconocimiento de texto reduce errores frente a pasar la foto completa al OCR.
- Aplicaciones móviles de inventario de libros: el modelo cabe en dispositivos modestos y procesa en CPU, sin necesidad de GPU en el servidor.
- Investigación en visión artificial: caso de estudio de cómo datos sintéticos específicos superan a modelos VLM grandes en una tarea acotada.
- Automatización de bibliotecas comunitarias o puntos de intercambio de libros: registro rápido de existencias a partir de fotografías de usuarios.

## Benchmarks y rendimiento

Medido sobre el conjunto test v2: 30 fotos de estantería y 338 lomos verificados a mano, nunca usados en entrenamiento. Un corte es "correcto" si contiene el lomo completo y como mucho una franja mínima de los vecinos.

| Cortador | Lomos cortados bien (de 338) |
|---|---|
| Modelo visión-lenguaje (Qwen3-VL 8B) pidiendo cajas, método anterior al 18 nov 2026 | 15 de 55 en un test anterior de 55 lomos |
| AnchorCutter (YOLO11n-OBB, primer cortador, 18 nov 2026) | 293 |
| StairsCutter con las reglas de la aplicación | 303 (27 ganados, 17 perdidos frente a AnchorCutter) |
| StairsCutter + fitter (en la aplicación desde el 28 nov 2026) | 316 (13 corregidos, ninguno roto) |

En filas inclinadas: 4 de 7 lomos inclinados correctos (AnchorCutter: 0) y 7 de 14 lomos que AnchorCutter fusionaba con un vecino. En la aplicación, el cortador llevó el benchmark de lectura de estanterías de 46 a 49 de 58 libros encontrados y de 95 a 62 segundos por libro encontrado (conjunto [fixed-9](https://github.com/amih/seferehov/tree/master/bench/fixed-9), 9 fotos, público).

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el cortador (5,7 MB) y el fitter caben en cualquier GPU con unos pocos cientos de MB libres.
- GPU recomendadas: funciona en CPU; entrenado y medido en una GTX 1080 (8 GB) de 2016.
- Cabe en cualquier GPU de consumo, incluida una GTX 1080 o inferior; también en CPU.
- Opciones de despliegue: Ultralytics (Python), con el script `cut_spines.py` del repositorio; exportación a otros formatos de Ultralytics no documentada en la información disponible.
- Latencia: unos 0,05 s por foto en CPU para el cortador y unos 0,3 s adicionales del fitter.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Tarea | Licencia |
|---|---|---|---|---|
| StairsCutter | YOLO11n-OBB + MobileNetV3-Small | 2,7 M + 2,7 M | Detección de lomos con cajas orientadas | AGPL-3.0 |
| AnchorCutter | YOLO11n-OBB | no disponible | Detección de lomos (versión previa del mismo autor) | no disponible |
| Qwen3-VL 8B | Visión-lenguaje | 8.000 M | Detección genérica vía prompting | no disponible en la información |

No se dispone de datos de otros modelos comparables de detección de lomos en la información proporcionada.

## Limitaciones y advertencias

- Los libros tumbados no se recortan: el modelo aprendió lomos de pie.
- Los lomos cortados por el borde de la foto se descartan cuando se ve demasiado poco.
- Los lomos muy finos y juntos a veces se toman como uno solo.
- Entrenado sobre todo con bibliotecas callejeras israelíes (hebreo y algo de inglés); puede generalizar peor a otras tipografías o disposiciones.
- No lee texto: hay que emparejarlo con un lector de OCR.
- Licencia AGPL-3.0: impone obligaciones de compartir el código fuente en servicios en red; revisar antes de uso comercial propietario.
- Riesgo de alucinación no aplica (no genera texto), pero sí de falsos positivos o cajas mal ajustadas en escenas atípicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amih/stairscutter
- Repositorio Seferehov: https://github.com/amih/seferehov
- Aplicación Seferehov: https://seferehov.com
- Benchmark fixed-9: https://github.com/amih/seferehov/tree/master/bench/fixed-9
- Discusiones: https://github.com/amih/seferehov/discussions
- ScoutReader 2: https://huggingface.co/amih/scoutreader-2
