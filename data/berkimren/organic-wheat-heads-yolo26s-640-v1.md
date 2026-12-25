# berkimren/organic-wheat-heads-yolo26s-640-v1

## Resumen

El modelo `organic-wheat-heads-yolo26s-640-v1` es un detector de objetos de una sola clase (espigas de trigo, "wheat head") desarrollado por el usuario berkimren, entrenado con la librería Ultralytics sobre la arquitectura YOLO26S a resolución de 640 px. Está pensado para la detección y el conteo automático de espigas en cultivos de trigo ecológico, con imágen cenital ("nadir") de parcelas experimentales en Brandeburgo (Alemania).

El modelo se entrenó a partir de pesos preentrenados en COCO y se ajustó durante un máximo de 100 épocas en una única GPU sobre un conjunto de solo 104 imágenes de 1000x1000 px (7.722 cajas, 0,25 m² por imagen) capturadas en floración plena (BBCH 65). Todo el proceso se realizó sobre la plataforma EVREN.

Su relevancia práctica radica en que demuestra que con un ajuste fino ligero de un detector moderno (familia YOLO26) se obtiene un mAP@50 de 0,884 y un mAP@50-95 de 0,573 en una tarea agronómica concreta con datos de un solo dominio. El uso comercial está condicionado por la licencia AGPL-3.0 que arrastra Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics, detector one-stage tipo YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 640 px) |
| Tipos de cuantizacion | no disponible (pesos en `best.pt`, formato Ultralytics; exportable a otros formatos vía exportación de Ultralytics) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics), descargable como `best.pt` desde el repo |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de una sola etapa de la familia YOLO26 en su variante "S" (small), desarrollado por Ultralytics. El modelo parte de pesos preentrenados en el conjunto COCO y se ajusta mediante transferencia de aprendizaje a la tarea específica de detección de espigas de trigo. La tarea se plantea como detección de objetos de una única clase ("wheat head") a una resolución de entrada de 640 px, y el entrenamiento se realizó durante un máximo de 100 épocas en una sola GPU sobre la plataforma EVREN. No se han publicado detalles adicionales sobre la composición interna de los bloques, el número de parámetros, funciones de pérdida o técnicas de aumento de datos en la información disponible.

El conjunto de datos empleado (`berkimren/organic-wheat-heads-yolo`, CC BY 4.0, DOI 10.5281/zenodo.23503648) consta de 104 imágenes nadir de 1000x1000 px tomadas en floración plena (BBCH 65), con 7.722 cajas anotadas y una cobertura de 0,25 m² por imagen. Las etiquetas originales proceden de un software de detección con anotación manual añadida. No existe una partición original en el conjunto fuente: la división se hizo de forma aleatoria por punto de muestreo, manteniendo juntas las fotos de un mismo punto, con 73 imágenes para entrenamiento, 16 para validación y 15 para test. No se documenta el uso de RLHF/DPO (no aplicable a un detector) ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Detección de objetos de una única clase: espigas de trigo (wheat head) en imágenes de cultivo.
- Conteo indirecto de espigas a partir de las cajas detectadas en cada imagen.
- Funciona sobre imágenes cenitales ("nadir") de parcelas a 0,25 m² por imagen.
- Resolución de inferencia configurable; el ajuste se realizó a 640 px.
- Integración nativa con Ultralytics (API de Python, predicción, visualización con `results[0].show()`).
- Exportación a otros formatos habituales de Ultralytics (no documentado en la información disponible).
- No dispone de capacidades de texto, código, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Conteo de espigas por parcela experimental: el modelo puede procesar las imágenes nadir de cada punto de muestreo y devolver el número de espigas detectadas (cajas sobre una superficie conocida de 0,25 m²), lo que permite estimar densidad de espigas por metro cuadrado de forma automatizada.
- Monitorización fenológica en ensayos agronómicos: al estar entrenado en floración plena (BBCH 65) sobre cultivo ecológico en Brandeburgo, es adecuado para campañas de seguimiento en condiciones comparables, detectando diferencias de densidad entre parcelas o tratamientos.
- Fenotipado de alto rendimiento con drones: combinado con un flujo de captura nadir, el detector puede integrarse en pipelines de análisis de imágenes para caracterizar variedades o líneas de trigo ecológico.
- Investigación agronómica y publicación de estimaciones de rendimiento: las cajas detectadas se pueden correlacionar con datos posteriores de cosecha para construir modelos de predicción de rendimiento por parcela.
- Automatización de conteo manual: sustituir el recuento manual de espigas en fotografías de campo, reduciendo el tiempo y la subjetividad del anotador, con precisión y recall publicados de ~85,6 % y ~82,9 %.
- Docencia y prototipado en visión por computador agrícola: por su tamaño "s" y su resolución 640 px, es un punto de partida reproducible para ajustar el mismo pipeline a otros cultivos o condiciones.
- Detección en campo para estimación de biomasa/cobertura: usar las detecciones como entrada de modelos posteriores que estimen variables agronómicas a partir de la densidad de espigas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de validación (model-index de la model card; no verificados):

| Metrica | Valor |
|---|---|
| mAP@50 (box) | 0,88397 (88,4 %) |
| mAP@50-95 (box) | 0,57339 (57,3 %) |
| Precision (global) | 85,6 % |
| Recall (global) | 82,9 % |

Por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| wheat head | 88,4 % | 85,6 % | 83,0 % |

No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información; por la variante "s" de YOLO26 y la entrada 640 px, la inferencia cabe holgadamente en GPU de consumo (estimación orientativa, no proporcionada por el autor).
- GPU recomendadas: no disponibles en la información; el entrenamiento se realizó en una única GPU (modelo no especificado).
- Compatibilidad con GPU de consumo: no documentada explícitamente; por tamaño "s" es esperable que funcione en RTX 30/40 y similares, pero no está confirmado por el autor.
- Opciones de despliegue: carga mediante `huggingface_hub.hf_hub_download` + `ultralytics.YOLO`; no se documentan opciones adicionales como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de objetos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| organic-wheat-heads-yolo26s-640-v1 | Deteccion de espigas de trigo (1 clase) | no disponible | Imagen 640 px | mAP@50 0,884 / mAP@50-95 0,573 | AGPL-3.0 (pesos), CC BY 4.0 (datos) | Hugging Face |
| Alternativas comparables | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (detectores de espigas de trigo) en los datos proporcionados.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo está ajustado a imágenes nadir de trigo ecológico en Brandeburgo (Alemania) en floración plena (BBCH 65), por lo que su rendimiento puede degradarse en otras variedades, condiciones de iluminación, ángulos de cámara, densidades de cultivo u otras regiones.
- Tamaño del conjunto: solo 104 imágenes y una clase; la generalización a dominios no vistos no está garantizada, y la división train/val/test es pequeña (73/16/15).
- Riesgo de alucinación: como detector de objetos, puede producir falsos positivos o falsos negativos en espigas parcialmente ocultas, solapadas o con condiciones de luz adversas; no se proporcionan métricas de calibración ni curvas de error.
- Limitaciones de contexto o idioma: no aplica idioma (no es un modelo de lenguaje); no hay información sobre límites de resolución distintas de 640 px.
- Restricciones de licencia: los pesos están bajo AGPL-3.0 por haberse generado con Ultralytics YOLO; el uso comercial requiere una licencia Enterprise de Ultralytics. Los datos de entrenamiento están bajo CC BY 4.0 y exigen citar a sus autores (Donat, M., 2026, DOI 10.5281/zenodo.23503648).
- Caveats para producción: los resultados de benchmarks son declarados por el autor en el model-index y no están verificados ("verified": false); el repositorio tiene tamaño 0.0 GB y cero descargas/likes en el momento de la consulta; no se documentan requisitos de hardware ni latencia de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/organic-wheat-heads-yolo26s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/organic-wheat-heads-yolo
- DOI del dataset: https://doi.org/10.5281/zenodo.23503648
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/organik-bugdayda-basak-tespiti-ve-sayimi-bran-yolo26s
- Citación del dataset: Donat, M. (2026). Wheat head dataset. Zenodo. https://doi.org/10.5281/zenodo.23503648 (CC BY 4.0)
