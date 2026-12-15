# asim-alam/ghurni-photo-triage

## Resumen

Ghurni photo triage es un modelo de clasificación de imágenes en formato ONNX desarrollado por el autor asim-alam, orientado a la triage automática de fotografías de campo en contextos de respuesta a desastres. Su función es sugerir una categoría de incidente para una foto enviada por un voluntario, de modo que un operador humano pueda revisarla y priorizar la respuesta. Las clases objetivo son `flooded_area`, `collapsed_house`, `fallen_tree`, `people_need_help` y `other`.

El modelo se publica como un piloto de investigación con licencia `research-only` y no está pensado para decisiones operativas o críticas para la seguridad sin revisión humana. El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta. La entrada esperada es un tensor float32 RGB en rango 0–1 con forma `[1,3,224,224]`, y el grafo ONNX incluye la normalización ImageNet y un softmax con temperatura ajustada.

Aunque la arquitectura base no se detalla en la model card, el pipeline declarado es `image-classification` y la librería es `onnx`. Los resultados publicados en el conjunto de test reservado son modestos: macro F1 de 0,760 y recall de 0,625 para la clase `people_need_help`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imágenes exportado a ONNX; backbone no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada `[1,3,224,224]`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; etiquetas en inglés) |
| Licencia | research-only (license: other) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe el backbone ni los detalles de entrenamiento. Se sabe que el artefacto es un grafo ONNX que acepta imágenes RGB float32 de 224x224 en rango 0–1, aplica normalización ImageNet y produce un softmax con temperatura ajustada (temperatura 1,8261 ajustada sobre validación) en el orden de clases del Hub. El ECE en test fue de 0,1469 antes de la calibración y 0,1695 después.

El conjunto de datos incluye un manifiesto con fuentes originales, derechos, grupos de eventos y etiquetas revisadas. Las fotos de `fallen_tree` no fueron revisadas por humanos en ningún partición (`{'train': 0, 'val': 0, 'test': 0}`) y fueron cribadas visualmente por un agente de código (`{'train': 4, 'val': 1, 'test': 14}`), lo que según la propia model card requiere revisión humana independiente. El recuento de imágenes de test de Bangladesh fue 0. Se referencia el dataset MEDIC bajo términos no comerciales.

## Capacidades

- Clasificación de imágenes de campo en cinco categorías: `flooded_area`, `collapsed_house`, `fallen_tree`, `people_need_help` y `other`.
- Sugerencia de categoría de incidente para revisión por un operador humano.
- Inferencia en CPU mediante ONNX (la model card menciona un informe de paridad con tiempos de CPU).
- Salida con softmax calibrado por temperatura en el orden de clases del Hub.
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multimodalidad más allá de la clasificación de imagen.

## Casos de uso

- Triage de fotos enviadas por voluntarios en catástrofes: el modelo asigna una categoría preliminar (`flooded_area`, `collapsed_house`, `fallen_tree`, `people_need_help`, `other`) para que un operador priorice la revisión manual.
- Priorización de escenas con personas en peligro: la clase `people_need_help` permite elevar a revisión humana las imágenes con recall de 0,625, aunque requiere confirmación con el reportero antes de actuar.
- Filtrado de imágenes irrelevantes: la clase `other` (F1 0,895 en test) permite descartar en primera pasada material no humanitario o sin condición objetivo.
- Detección preliminar de zonas inundadas: la clase `flooded_area` (F1 0,848 en test) sirve para agrupar reportes de inundación antes de la validación humana.
- Identificación de viviendas colapsadas: la clase `collapsed_house` (recall 0,889, precisión 0,444) puede usarse como señal de alerta temprana, sabiendo que genera falsos positivos.
- Investigación y evaluación de pipelines de triage humanitario: el repositorio incluye métricas, matriz de confusión, manifiesto de particiones y notas de licencias, útil para reproducir o auditar el piloto.
- Despliegue en entornos con recursos limitados: al ser un ONNX con entrada 224x224, puede ejecutarse en CPU sin GPU dedicada, según el informe de paridad mencionado.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de test reservado (macro F1 = 0,760):

| Clase | Precision | Recall | F1 | Muestras de test |
|---|---:|---:|---:|---:|
| flooded_area | 0,824 | 0,875 | 0,848 | 16 |
| collapsed_house | 0,444 | 0,889 | 0,593 | 9 |
| fallen_tree | 0,889 | 0,571 | 0,696 | 14 |
| people_need_help | 1,000 | 0,625 | 0,769 | 8 |
| other | 0,944 | 0,850 | 0,895 | 20 |

Calibración: temperatura 1,8261 ajustada en validación; ECE en test de 0,1469 antes y 0,1695 después de la calibración. No se publican comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se distribuye en ONNX y la model card menciona tiempos de CPU en un informe de paridad.
- GPU recomendadas: no disponible; al ser un clasificador de imágenes de 224x224 exportado a ONNX, es plausible su ejecución en CPU y en GPU consumer, pero no hay datos publicados.
- Cabe en GPU consumer: no confirmado explícitamente; el tamaño del repo es 0,0 GB y el formato ONNX sugiere un modelo ligero, aunque no se especifica.
- Opciones de despliegue: runtime ONNX (ONNX Runtime) en CPU o GPU; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles; se referencia un informe de paridad con tiempos de CPU sin cifras en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Como referencia de categoría, el modelo comparte espacio con clasificadores de imágenes de respuesta a desastres y pipelines de triage humanitario, pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas concretas para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Licencia `research-only`: restringe el uso comercial y el despliegue operativo sin autorización expresa.
- El propio autor indica que es un piloto de investigación y no debe usarse para decisiones operativas o críticas para la seguridad sin revisión humana.
- Riesgo de error en escenas con múltiples peligros, poca luz, escenas ambiguas o recortes engañosos.
- Recall de 0,625 para `people_need_help`: puede pasar por alto personas que necesitan ayuda; se recomienda confirmar con el reportero antes de actuar.
- Precisión de 0,444 para `collapsed_house`: alta tasa de falsos positivos en esa clase.
- Las etiquetas de `fallen_tree` fueron asignadas por un agente de código y no revisadas por humanos, lo que exige revisión humana independiente.
- El recuento de imágenes de test de Bangladesh fue 0, por lo que no hay evidencia de rendimiento en ese contexto geográfico.
- El repositorio omite paneles de predicciones de ejemplo y superposiciones de Bangladesh por términos restrictivos o no resueltos de las imágenes fuente.
- Los ejemplos incluyen 3 fallos de clasificación observados; deben seguirse los términos a nivel de imagen antes de compartir muestras con personas.
- El dataset MEDIC tiene términos no comerciales; consultar `licences.md` para atribución y condiciones.
- No se especifican sesgos conocidos, idiomas soportados ni riesgos de alucinación (no aplica a un clasificador).

## Enlaces

- Hugging Face: https://huggingface.co/asim-alam/ghurni-photo-triage
- Dataset MEDIC (términos no comerciales): https://doi.org/10.5281/zenodo.6625120
