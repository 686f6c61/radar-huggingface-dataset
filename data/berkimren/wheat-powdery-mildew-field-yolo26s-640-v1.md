# berkimren/wheat-powdery-mildew-field-yolo26s-640-v1

## Resumen

El modelo `wheat-powdery-mildew-field-yolo26s-640-v1`, publicado por el usuario de Hugging Face `berkimren`, es un detector de objetos basado en Ultralytics YOLO26S entrenado específicamente para localizar focos de oídio (powdery mildew) en hojas de trigo en condiciones de campo. Se trata de un modelo de una sola clase (`powdery_mildew`) pensado para aplicaciones de agricultura de precisión, como la monitorización fitosanitaria mediante imágenes captadas con teléfono móvil o cámaras de campo.

El modelo parte de pesos preentrenados en COCO y se ajusta a 640 píxeles de resolución durante un máximo de 100 épocas en una única GPU. El conjunto de datos utilizado consta de 149 fotografías originales tomadas con teléfono, con 742 cajas anotadas, y se ha dividido en bloques de cinco fotos consecutivas (109/20/20) para evitar fugas entre particiones. El modelo se entrenó en la plataforma EVREN.

Es relevante ahora porque proporciona una línea base reproducible y de código abierto para la detección de una enfermedad fúngica de gran impacto en el cultivo del trigo, con métricas de validación publicadas y un procedimiento de división de datos documentado que evita el sesgo típico de las aumentaciones de imágenes. Sus métricas, no obstante, son modestas (mAP@50 de 51,5 %), lo que lo sitúa como punto de partida más que como solución lista para producción sin ajuste adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLO26S (detector de objetos de una etapa) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible (pesos en `.pt` de Ultralytics; no se documentan exportaciones a ONNX, TensorRT o GGUF) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `.pt` (Ultralytics) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos YOLO26S de la librería Ultralytics, es decir, una arquitectura de una etapa con extractor de características convolucional, cabeza de detección densa y asignación de etiquetas de tipo YOLO. El entrenamiento se realizó a partir de pesos preentrenados en COCO, con resolución de entrada de 640 píxeles, un máximo de 100 épocas y una única GPU. No se documentan innovaciones adicionales como decodificación especulativa, atención lineal ni mecanismos híbridos, ya que el modelo no incorpora componentes de lenguaje.

El conjunto de entrenamiento proviene del dataset `berkimren/wheat-powdery-mildew-field-yolo` (CC BY 4.0, DOI 10.5281/zenodo.13137587), compuesto por 149 fotos de teléfono con 742 cajas anotadas. De las 445 imágenes fuente, 296 son versiones aumentadas de esas fotos, y muchas aparecen en particiones distintas de sus originales; para evitar fugas, el autor conservó solo las fotos originales y dividió por bloques de cinco fotos consecutivas en 109/20/20. Las imágenes de más de 2048 píxeles se redujeron. No se indica el número de tokens ni la composición detallada del dataset más allá de esa descripción, y no se menciona RLHF ni DPO (no aplican a un detector).

## Capacidades

- Detección de objetos de una sola clase: localiza focos de oídio (`powdery_mildew`) en hojas de trigo con cajas delimitadoras.
- Inferencia sobre imágenes de campo a resolución de 640 píxeles, adecuada para fotos de teléfono móvil.
- Integración con la librería Ultralytics (`YOLO(...).predict(...)`), con soporte para `imgsz=640`.
- No se documentan capacidades de segmentación, clasificación, estimación de poses, OCR, visión-lenguaje, tool calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni procesamiento de texto o audio.
- Soporte de anotaciones y visualización mediante `results[0].show()` de Ultralytics.

## Casos de uso

- Monitorización fitosanitaria en campo con teléfono móvil: el modelo detecta focos de oídio en fotos captadas por agricultores o técnicos, con un coste de inferencia bajo al ejecutarse en 640 px sobre YOLO26S.
- Priorización de inspecciones en parcelas: procesar lotes de imágenes para localizar las zonas con mayor densidad de detecciones y dirigir la revisión humana a esas áreas.
- Etiquetado asistido para ampliar datasets: usar las predicciones como preanotaciones y corregirlas manualmente, reduciendo el tiempo de anotación de nuevas parcelas y campañas.
- Integración en pipelines de visión agrícola: cargar `best.pt` con Ultralytics y encadenar la detección con lógica de conteo, alertas o generación de informes por parcela.
- Investigación agronómica reproducible: servir como línea base con métricas publicadas (mAP@50 51,5 %) para comparar variantes de arquitectura, resolución o aumentaciones en el mismo conjunto de datos.
- Sistemas de alerta temprana en invernaderos o parcelas experimentales: desplegar el detector en un equipo con GPU de consumo y emitir avisos cuando el número de detecciones supere un umbral configurable.
- Filtrado previo en plataformas de teledetección cercana: descartar imágenes sin síntomas antes de pasarlas a un modelo más costoso de segmentación o clasificación.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| object-detection | Powdery mildew detection on wheat leaves in the field (1 class) (`berkimren/wheat-powdery-mildew-field-yolo`) | box mAP@50 | 0,51519 |
| object-detection | Powdery mildew detection on wheat leaves in the field (1 class) (`berkimren/wheat-powdery-mildew-field-yolo`) | box mAP@50-95 | 0,2261 |

Métricas adicionales declaradas en la model card (no incluidas en el `model-index`):

| Métrica | Valor |
|---|---|
| Precision (box, global) | 63,1 % |
| Recall (box, global) | 49,4 % |
| AP@50 clase `powdery_mildew` | 51,5 % |
| Precision clase `powdery_mildew` | 63,0 % |
| Recall clase `powdery_mildew` | 49,4 % |

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 0,0 GB, lo que indica que los pesos no están presentes o son muy pequeños; no se documenta el número de parámetros de YOLO26S.
- GPU recomendadas: no disponible. El entrenamiento se realizó en una única GPU en la plataforma EVREN, sin especificar el modelo.
- GPU de consumo: no disponible de forma explícita; por la resolución (640 px) y la familia YOLO26S, es probable que quepa en GPU de consumo, pero no hay datos que lo confirmen.
- Opciones de despliegue: Ultralytics Python (`YOLO(...).predict(...)`); no se documentan exportaciones a ONNX, TensorRT, OpenVINO, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Categoría | Parámetros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `berkimren/wheat-powdery-mildew-field-yolo26s-640-v1` | Detector YOLO26S, 1 clase, 640 px | no disponible | no aplica | mAP@50 0,51519; mAP@50-95 0,2261 | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables de la misma categoría (detección de oídio en trigo en campo) con métricas publicadas.

## Limitaciones y advertencias

- Métricas bajas para producción: mAP@50-95 de 0,2261 y recall de 49,4 % implican que aproximadamente la mitad de los focos anotados no se recuperan a los umbrales evaluados; requiere ajuste de umbrales o reentrenamiento antes de uso crítico.
- Dataset muy pequeño: 149 fotos originales y 742 cajas, lo que limita la generalización a nuevas variedades, condiciones de iluminación, cámaras y regiones geográficas.
- Clase única: no distingue entre otros síntomas foliares ni entre niveles de severidad; solo devuelve cajas de `powdery_mildew`.
- Sesgo potencial por las imágenes de origen (fotos de teléfono tomadas en condiciones de campo concretas) y por la división por bloques de cinco fotos, que puede hacer que el conjunto de validación no represente la variabilidad real de campo.
- Riesgo de falsos positivos y negativos: precision de 63,1 % y recall de 49,4 %; no se documenta una calibración de umbrales de confianza para casos de uso concretos.
- Licencia AGPL-3.0 para los pesos: el uso comercial requiere una licencia enterprise de Ultralytics; el uso de los datos de entrenamiento exige atribución bajo CC BY 4.0 a Önler y Köycü (2024).
- Limitaciones de idioma: no aplica, pero la model card no documenta idiomas porque no es un modelo de lenguaje.
- No se documentan pruebas de robustez frente a oclusiones, desenfoque de movimiento, cambios de escala o condiciones nocturnas.
- No se documenta el número de parámetros ni las exportaciones a formatos de despliegue, lo que dificulta la estimación de coste de despliegue.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/berkimren/wheat-powdery-mildew-field-yolo26s-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/wheat-powdery-mildew-field-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.13137587
- Página del modelo en la plataforma EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/bugday-yapraginda-kulleme-tespiti-tarla-kosul-yolo26s
- Librería Ultralytics: https://github.com/ultralytics/ultralytics
- Referencia del dataset: Önler, E., & Köycü, N. D. (2024). Wheat Powdery Mildew Image Dataset. Zenodo.
