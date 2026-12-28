# berkimren/deepbacs-ecoli-growth-stages-yolo11s-640-v1

## Resumen
deepbacs-ecoli-growth-stages-yolo11s-640-v1 es un modelo de detección de objetos basado en YOLO11S de Ultralytics, desarrollado por el usuario berkimren, que identifica y clasifica tres estadios de crecimiento de Escherichia coli (rod, dividing y microcolony) en imágenes de microscopía de campo claro (brightfield). El problema que resuelve es la cuantificación y clasificación automatizada de la morfología bacteriana en estudios de microbiología, una tarea habitualmente manual y costosa en tiempo.

El modelo se entrena desde pesos preentrenados en COCO a resolución de 640 px durante hasta 100 épocas sobre un único GPU, partiendo de un conjunto de 160 imágenes de 256x256 px y 1.985 cajas etiquetadas. Su relevancia radica en que ofrece un baseline reproducible con métricas publicadas (mAP@50 de 90,4%) para segmentar y contar bacterias por estadio de división, acelerando análisis de proliferación y dinámica poblacional en laboratorio.

Es un modelo de visión por computador de tamaño pequeño (variante S de la familia YOLO11), sin capacidades de lenguaje ni de razonamiento generativo, orientado exclusivamente a la detección de cajas en imágenes microscópicas. La información disponible no detalla el número de parámetros ni la longitud de contexto.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics YOLO11, escala small), detector de objetos de una etapa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión sin contexto textual) |
| Tipos de cuantización | no disponible (pesos entrenados en precisión estándar; el repositorio no documenta versiones cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 para los pesos; uso comercial requiere licencia Enterprise de Ultralytics |
| Formato de pesos | PyTorch (best.pt) mediante la librería Ultralytics |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura YOLO11S de Ultralytics, un detector de objetos de una etapa con backbone, neck de fusión multi-escala y cabeza de detección de cajas, configurada para procesar imágenes a 640 px. El entrenamiento parte de pesos preentrenados en COCO y se ejecuta durante hasta 100 épocas en una única GPU sobre la plataforma EVREN.

Los datos de entrenamiento proceden del dataset DeepBacs de detección de estadios de crecimiento de E. coli en microscopía de campo claro (CC BY 4.0, DOI 10.5281/zenodo.5551016). El conjunto consta de 160 imágenes de 256x256 px y 1.985 cajas: 1.129 de la clase rod, 706 de dividing y 150 de microcolony. La conversión fue de Pascal VOC a formato YOLO. El split conserva el conjunto de test original; la validación corresponde a la posición de imagen 7 del conjunto de entrenamiento (80/20/60), de modo que ninguna posición aparece en dos splits. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa, propias de modelos generativos y no aplicables a un detector.

## Capacidades
- Detección de objetos y generación de cajas delimitadoras sobre imágenes de microscopía de campo claro.
- Clasificación en tres clases: rod (bacilo), dividing (en división) y microcolony (microcolonia).
- Inferencia a resolución de 640 px con la librería Ultralytics mediante la API `YOLO`.
- No dispone de tool calling ni de function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No incluye modos especiales como thinking, visión general ni audio; su visión se limita a la detección de cajas.

## Casos de uso
- Cuantificación de proliferación bacteriana: el modelo detecta y cuenta células en cada estadio (rod, dividing, microcolony) sobre series de imágenes de microscopía, permitiendo estimar tasas de división y crecimiento sin conteo manual.
- Análisis de microcolonias en ensayos de biofilm: la clase microcolony permite localizar agregados bacterianos a baja densidad y estudiar su evolución a lo largo del tiempo.
- Monitoreo en tiempo real de cultivos en laboratorio: al procesar imágenes de campo claro capturadas cada minuto, el modelo acelera la obtención de métricas de estadio a lo largo de 80 minutos de observación.
- Filtrado y priorización de imágenes en estudios de alto contenido: integrado en pipelines de visión por computador con Ultralytics, reduce el volumen de imágenes que requieren revisión manual por investigadores.
- Validación de protocolos de microbiología: los estadios detectados sirven para comparar condiciones experimentales (cepa, medio, temperatura) midiendo proporciones de células en división frente a bacilos en reposo.
- Generación de anotaciones asistidas para conjuntos propios: el detector puede preetiquetar imágenes de campo claro similares para acelerar la creación de nuevos datasets etiquetados en YOLO.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el dataset de validación (posición 7 del conjunto de entrenamiento), sin verificación independiente:

| Métrica | Caja |
|---|---|
| mAP@50 | 90,4% |
| mAP@50-95 | 75,2% |
| Precisión | 87,0% |
| Recall | 87,6% |

Rendimiento por clase:

| Clase | AP@50 | Precisión | Recall |
|---|---|---|---|
| dividing | 92,4% | 84,5% | 84,0% |
| rod | 88,9% | 76,2% | 95,4% |
| microcolony | 78,0% | 75,7% | 76,2% |

No se han publicado resultados de benchmarks adicionales ni comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentación; por tratarse de un modelo YOLO11S a 640 px, es esperable un consumo reducido, aunque no hay cifras oficiales.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una única GPU sin identificar el modelo.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; la escala small de YOLO11 suele caber en GPU de consumo, pero no hay datos publicados en la información disponible.
- Opciones de despliegue: librería Ultralytics (PyTorch, `YOLO` + `best.pt`); no se documentan exportaciones a GGUF, ONNX ni TensorRT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos comparativos frente a otros detectores en la información proporcionada. Los modelos de la misma categoría (otras escalas de YOLO11 o detectores de bacterias en microscopía) no aparecen evaluados en esta ficha.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepbacs-ecoli-growth-stages-yolo11s-640-v1 | no disponible | no disponible | mAP@50 0,90364; mAP@50-95 0,75222 | AGPL-3.0 (comercial con licencia Enterprise) | Hugging Face (berkimren) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Riesgo de alucinación y sesgo: como detector, puede producir falsos positivos y falsos negativos; no hay evaluación de sesgo publicada.
- La clase microcolony presenta el rendimiento más bajo (AP@50 de 78,0%), por lo que es menos fiable que rod y dividing.
- Dependencia del dominio: el entrenamiento se realizó sobre imágenes de campo claro de DeepBacs de 256x256 px; el rendimiento en otras modalidades (fluorescencia) o resoluciones no está documentado.
- Posible fuga entre splits: la validación es una posición del conjunto de entrenamiento y las frames de una misma posición son tomadas entre el minuto 1 y 80 y se parecen, por lo que las métricas pueden ser optimistas respecto a datos externos.
- Restricciones de licencia: los pesos están bajo AGPL-3.0; el uso comercial requiere una licencia Enterprise de Ultralytics. El dataset es CC BY 4.0 y obliga a citar a Spahn y Heilemann (2021).
- Uso exclusivo de investigación: la model card indica "Research use only".
- El repositorio tiene un tamaño de 0.0 GB y 0 descargas, sin validación externa de las métricas (marcadas como no verificadas).

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/berkimren/deepbacs-ecoli-growth-stages-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/deepbacs-ecoli-growth-stages-yolo
- DOI del dataset original: https://doi.org/10.5281/zenodo.5551016
- Página de entrenamiento en EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/e-coli-buyume-evresi-tespiti-aydinlik-alan-mi-yolo11s
