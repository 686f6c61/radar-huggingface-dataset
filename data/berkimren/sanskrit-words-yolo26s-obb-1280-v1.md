# berkimren/sanskrit-words-yolo26s-obb-1280-v1

## Resumen

`sanskrit-words-yolo26s-obb-1280-v1` es un modelo de detección de objetos basado en Ultralytics YOLO26S-OBB (Oriented Bounding Boxes, cajas orientadas) especializado en la detección de regiones de palabra en páginas de manuscritos sánscritos y páginas impresas en escrituras devanagari y sharada. Lo publica el usuario berkimren en Hugging Face y está pensado como paso de segmentación de palabras previo a un pipeline de OCR sobre patrimonio documental.

El modelo parte de los pesos preentrenados oficiales de YOLO26S-OBB y se ha afinado durante 200 épocas a una resolución de 1280 píxeles sobre un único GPU. Se entrenó sobre el corpus "An Annotated Sanskrit Manuscript Word-Region Corpus in Devanagari and Sharada (v1.0.0)", compuesto por 575 páginas y 69.533 regiones de palabra anotadas, con una partición canónica agrupada por página (403 / 86 / 86 páginas).

Su relevancia radica en que aborda un cuello de botella concreto de la digitalización de manuscritos: la segmentación fiable de palabras con cajas orientadas (polígonos cuadriláteros) antes de la transcripción OCR, en un dominio con muy pocos modelos públicos disponibles y con métricas declaradas de mAP@50 de 0,91165 y mAP@50-95 de 0,70388.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-OBB (Ultralytics, detección de objetos con cajas orientadas) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo Ultralytics `.pt`) |
| Idiomas soportados | no disponible (no aplica como modelo de lenguaje; trabaja sobre escrituras devanagari y sharada) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics/PyTorch), fichero `best.pt` |

## Arquitectura y entrenamiento

El modelo es un detector YOLO26 en su variante S (small) con cabeza OBB, que predice cajas orientadas en lugar de rectángulos alineados a los ejes. Esta elección responde a que las regiones de palabra anotadas en el corpus son cuadriláteros, por lo que las cajas orientadas se ajustan mejor a la geometría real de las palabras en manuscritos y páginas impresas, incluidas líneas con cierta inclinación o curvatura.

El entrenamiento parte de los pesos preentrenados oficiales de YOLO26S-OBB y se afina durante 200 épocas a 1280 píxeles de resolución de entrada en una sola GPU. El conjunto de datos es el corpus anotado de regiones de palabra en sánscrito (devanagari y sharada) v1.0.0, con 575 páginas y 69.533 regiones de palabra, dividido en 403 páginas de entrenamiento, 86 de validación y 86 de test según la partición canónica agrupada por página del origen. Durante la auditoría del corpus se descartaron 913 anotaciones rechazadas, de modo que algunas palabras quedan sin etiquetar. El entrenamiento y la preparación de datos se realizaron en la plataforma EVREN.

## Capacidades

- Detección de regiones de palabra con cajas orientadas (OBB) sobre páginas de manuscritos y páginas impresas en devanagari y sharada.
- Salida de polígonos cuadriláteros por palabra, adecuada como paso de segmentación previo a OCR.
- Funciona a resolución de entrada de 1280 píxeles, pensada para capturar detalles finos de trazos y ligaduras.
- Clase única detectada: `word`.
- No dispone de capacidades de generación de texto, razonamiento, código ni matemáticas: no es un modelo de lenguaje.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de capacidades multilingües en el sentido de un LLM; su alcance se limita a las dos escrituras del corpus de entrenamiento.
- No dispone de modo de razonamiento (thinking) ni de entrada de audio.

## Casos de uso

- Segmentación previa a OCR de manuscritos sánscritos: el modelo localiza cada palabra con una caja orientada y entrega recortes o polígonos que se pasan después a un motor OCR especializado en devanagari o sharada, reduciendo errores de transcripción causados por segmentaciones incorrectas.
- Digitalización de patrimonio documental en bibliotecas y archivos: permite procesar lotes de páginas escaneadas para obtener un índice de regiones de palabra y métricas de densidad textual, útil en proyectos de catalogación masiva.
- Análisis de layout en páginas impresas en devanagari: al funcionar también sobre páginas impresas, sirve para extraer regiones de palabra en ediciones tipográficas y alimentar pipelines de indexación y búsqueda full-text.
- Investigación filológica cuantitativa: la detección de regiones de palabra permite medir número de palabras por página, distribución espacial y cambios de layout entre manuscritos, datos útiles para estudios de transmisión textual.
- Control de calidad de anotaciones: el modelo puede ejecutarse sobre páginas ya anotadas para comparar sus detecciones con las etiquetas existentes y detectar palabras sin etiquetar (relevante dado que 913 anotaciones fueron descartadas en la auditoría del corpus).
- Preprocesado en pipelines de visión documental: integrado en un flujo con Ultralytics, se puede encadenar con clasificadores de página o detectores de líneas para construir un pipeline completo de análisis de documentos históricos.
- Prototipado en investigación con recursos limitados: al ser una variante S y ejecutarse a 1280 px, es viable en una sola GPU para experimentos de ajuste fino adicional con nuevos manuscritos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,91165 (91,2 %) |
| box mAP@50-95 | 0,70388 (70,4 %) |
| Precision | 0,862 (86,2 %) |
| Recall | 0,852 (85,2 %) |
| F1 | 0,854 (85,4 %) |

Desglose por clase (validación):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| word | 91,0 % | 86,0 % | 84,8 % |

Evaluado sobre el conjunto de validación de 86 páginas del corpus "An Annotated Sanskrit Manuscript Word-Region Corpus in Devanagari and Sharada (v1.0.0)".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; para una variante S de YOLO a 1280 px se sitúa típicamente en el rango de 2 a 6 GB según lote y precisión, pero el dato no está confirmado por el autor.
- GPU recomendadas: no especificadas por el autor; el entrenamiento se realizó en una sola GPU sin detallar el modelo.
- Compatibilidad con GPU de consumo: no confirmada explícitamente, aunque el tamaño de la variante S y el entrenamiento en una sola GPU sugieren viabilidad en GPU de consumo con suficiente VRAM para 1280 px.
- Opciones de despliegue: Ultralytics (librería `ultralytics`, carga de `best.pt`), exportación a formatos soportados por Ultralytics (ONNX, TensorRT, etc.) no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables públicos de detección de regiones de palabra con cajas orientadas para sánscrito en devanagari y sharada. Como referencia de la misma familia, YOLO26S-OBB preentrenado oficial de Ultralytics sería la línea base sobre la que se afina este modelo, pero no se dispone de sus métricas en este dominio en la información facilitada.

| Modelo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanskrit-words-yolo26s-obb-1280-v1 | Deteccion de regiones de palabra (OBB) | no disponible | no aplica | AGPL-3.0 | Hugging Face |
| YOLO26S-OBB preentrenado (Ultralytics) | Deteccion de objetos (OBB) generica | no disponible | no aplica | AGPL-3.0 | Ultralytics |
| Otros detectores de palabras en manuscritos | no disponible | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se ha entrenado únicamente con dos escrituras (devanagari y sharada) y con el estilo de los manuscritos y páginas impresas del corpus; su generalización a otras escrituras índicas, otras caligrafías o condiciones de captura distintas no está documentada.
- Riesgo de falsos negativos por etiquetas ausentes: 913 anotaciones fueron rechazadas en la auditoría del corpus y eliminadas, de modo que algunas palabras del conjunto de entrenamiento y validación quedan sin etiquetar; esto puede penalizar el recall real y las métricas declaradas.
- Limitación de contexto o idioma: no aplica como modelo de lenguaje; no obstante, no hay información sobre su comportamiento con páginas muy degradadas, con iluminación desigual o con resoluciones distintas de 1280 px.
- Restricción de licencia para uso comercial: los pesos se distribuyen bajo AGPL-3.0 porque se produjeron con Ultralytics YOLO26 (AGPL-3.0); el uso comercial requiere una licencia Ultralytics Enterprise. Los datos de entrenamiento son CC BY 4.0 y exigen atribución a los autores del corpus.
- Caveat para producción: el modelo está pensado como paso de segmentación previo a OCR, no como OCR completo; no debe usarse como sustituto de un motor de transcripción. Las métricas declaradas no están verificadas por el autor en la model card (campo `verified: false`).
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/berkimren/sanskrit-words-yolo26s-obb-1280-v1
- Dataset (DOI Zenodo): https://doi.org/10.5281/zenodo.25291470
- Plataforma EVREN (modelo): https://evren.ssyz.org.tr/models/u9f8927a84422/sanskrit-words-yolo26s-obb-1280-v1
- Ultralytics (librería y familia YOLO26): https://github.com/ultralytics/ultralytics
