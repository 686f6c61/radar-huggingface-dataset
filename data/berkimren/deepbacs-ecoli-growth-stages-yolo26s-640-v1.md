# berkimren/deepbacs-ecoli-growth-stages-yolo26s-640-v1

## Resumen

deepbacs-ecoli-growth-stages-yolo26s-640-v1 es un modelo de detección de objetos basado en Ultralytics YOLO26S, desarrollado por el usuario berkimren, entrenado para identificar y clasificar tres estadios de crecimiento de *Escherichia coli* en imágenes de microscopía de campo claro (brightfield). El modelo se entrenó desde pesos preentrenados en COCO, a una resolución de 640 px y durante hasta 100 épocas sobre una sola GPU, partiendo del conjunto de datos DeepBacs.

El problema que resuelve es la detección automatizada de bacterias individuales y microcolonias en micrografías, sustituyendo la revisión manual y proporcionando cajas delimitadoras etiquetadas en tres clases: rod (bacilo), dividing (en división) y microcolony (microcolonia). Con un mAP@50 de 0,8828 y un mAP@50-95 de 0,67553 en el conjunto de validación, es un baseline útil para investigación en microbiología cuantitativa y experimentos de crecimiento bacteriano.

Su relevancia radica en que es un modelo pequeño y desplegable en hardware modesto, entrenado específicamente para un dominio científico concreto (microscopía de laboratorio) y publicado con licencia AGPL-3.0, restringiendo el uso comercial sin licencia enterprise de Ultralytics.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S (Ultralytics), detector de objetos de una etapa basado en CNN |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de visión; sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch `best.pt` (empaquetado Ultralytics) |

## Arquitectura y entrenamiento

YOLO26S es la variante small de la familia YOLO26 de Ultralytics, un detector de objetos de una etapa con backbone y cuello convolucionales y cabecera de detección anclada, entrenado con las pérdidas estándar de la librería Ultralytics. El modelo se inicializó desde pesos preentrenados en COCO y se afinó hasta 100 épocas a 640 px sobre una única GPU.

Los datos de entrenamiento proceden del conjunto DeepBacs (CC BY 4.0, DOI 10.5281/zenodo.5551016): 160 imágenes de campo claro de 256x256 px con 1.985 cajas etiquetadas en total — rod (1.129), dividing (706) y microcolony (150). El formato original en Pascal VOC se convirtió a YOLO. El reparto fue 80/20/60 por posición de imagen, de modo que ninguna posición aparece en dos particiones; las imágenes de una misma posición se capturaron entre el minuto 1 y 80 y presentan alta similitud visual. Se conservó el conjunto de test original. No se detalla en la información disponible el uso de datos sintéticos, aumentación específica ni técnicas de RLHF/DPO (no aplicables a detección).

## Capacidades

- Detección de objetos en imágenes de microscopía de campo claro con tres clases: rod, dividing y microcolony.
- Localización precisa mediante cajas delimitadoras y puntuación de confianza por detección.
- Inferencia a 640 px con la API de Ultralytics (`YOLO.predict`).
- Integración directa con `huggingface_hub` para descarga de pesos.
- Ejecución en una sola GPU.
- No soporta tool calling, function calling, agentes, razonamiento multilingüe ni modalidades de texto o audio.

## Casos de uso

- Análisis de cinética de crecimiento bacteriano: procesar series temporales de micrografías de campo claro para contar bacilos y detectar eventos de división, cuantificando la tasa de crecimiento con el modelo a 640 px.
- Seguimiento de formación de microcolonias: detectar objetos etiquetados como microcolony para estudiar la agregación y el inicio de la colonia en experimentos de larga duración.
- Automatización de conteo manual en laboratorio: sustituir la anotación manual por inferencia YOLO en lotes de imágenes de 256x256 px, acelerando la revisión de experimentos.
- Cribado fenotípico en microbiología: clasificar poblaciones bacterianas según estadio de crecimiento para comparar cepas o tratamientos mediante las métricas por clase (dividing, rod, microcolony).
- Generación de anotaciones asistidas: usar las cajas del modelo como propuestas iniciales en pipelines de anotación humana, reduciendo el esfuerzo de etiquetado en nuevos conjuntos de microscopía.
- Integración en pipelines de análisis de imagen: como paso de detección dentro de flujos con OpenCV, scikit-image o frameworks de bioinformática, exportando detecciones a CSV para análisis estadístico posterior.
- Validación de protocolos de adquisición: evaluar mediante las métricas por clase si un nuevo protocolo de microscopía produce detecciones fiables antes de escalar el experimento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,8828 (88,3 %) |
| box mAP@50-95 | 0,67553 (67,6 %) |
| Precision (según model card) | 85,2 % |
| Recall (según model card) | 86,6 % |

Rendimiento por clase (según model card):

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| dividing | 95,0 % | 87,5 % | 89,1 % |
| rod | 90,6 % | 82,5 % | 89,5 % |
| microcolony | 83,2 % | 80,9 % | 80,7 % |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño de la arquitectura YOLO26S y la resolución de 640 px, es previsible que quepa en GPUs de consumo con holgura, aunque el dato exacto no consta.
- GPU recomendadas: el entrenamiento se realizó en una sola GPU (modelo no especificado). No se detallan GPU concretas para inferencia.
- Cabe en GPU de consumo: no disponible de forma explícita; por tamaño de modelo (variante S de YOLO) y formato `best.pt`, es esperable que sí en RTX 3060 o superiores, pero no está documentado.
- Opciones de despliegue: librería Ultralytics (`YOLO.predict`), descarga con `huggingface_hub`. No se documentan exportaciones a ONNX, TensorRT, OpenVINO ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos verificables sobre modelos comparables en detección de estadios de crecimiento de *E. coli* en microscopía de campo claro, ni de métricas de alternativas en el mismo conjunto de datos. Por tanto, la comparativa se limita a las características documentadas del modelo.

| Modelo | Tarea | Clases | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepbacs-ecoli-growth-stages-yolo26s-640-v1 | Detección de objetos | 3 (rod, dividing, microcolony) | 0,8828 | AGPL-3.0 | Hugging Face |
| YOLOv2 DeepBacs (dataset original, citado) | Detección de objetos | no disponible | no disponible | CC BY 4.0 (dataset) | Zenodo (10.5281/zenodo.5551016) |
| Otras alternativas (no documentadas) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo se entrenó sobre solo 160 imágenes, por lo que su generalización a nuevas condiciones de microscopía (cambios de iluminación, aumento, cepa o medio de cultivo) no está garantizada.
- Las imágenes de una misma posición se capturaron entre el minuto 1 y 80 y son visualmente muy similares; aunque el reparto evita fugas entre particiones, la variabilidad del conjunto es limitada.
- Uso declarado «research use only» en la model card.
- Licencia AGPL-3.0 en los pesos por haberse generado con Ultralytics YOLO; el uso comercial requiere licencia enterprise de Ultralytics.
- Datos de entrenamiento bajo CC BY 4.0: si se utiliza el modelo, deben citarse los autores del dataset (Spahn & Heilemann, 2021).
- Riesgo de falsos positivos o negativos en microcolonias (AP@50 de 83,2 %, la clase con peor rendimiento), con precisión y recall cercanos al 81 %.
- No se han publicado métricas en el conjunto de test original; las métricas reportadas corresponden a la partición de validación (posición 7).
- El modelo no maneja texto, idioma natural ni contexto conversacional; su uso está estrictamente limitado a detección de objetos en imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/deepbacs-ecoli-growth-stages-yolo26s-640-v1
- Conjunto de datos: https://huggingface.co/datasets/berkimren/deepbacs-ecoli-growth-stages-yolo
- Dataset original (Zenodo, DeepBacs): https://doi.org/10.5281/zenodo.5551016
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/e-coli-buyume-evresi-tespiti-aydinlik-alan-mi-yolo26s
- Perfil del autor: https://huggingface.co/berkimren
