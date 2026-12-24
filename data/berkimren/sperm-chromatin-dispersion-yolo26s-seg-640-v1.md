# berkimren/sperm-chromatin-dispersion-yolo26s-seg-640-v1

## Resumen

El modelo `sperm-chromatin-dispersion-yolo26s-seg-640-v1`, publicado por el usuario berkimren, es una red de segmentación de instancias basada en Ultralytics YOLO26S-SEG, entrenada para detectar y segmentar espermatozoides clasificados como con ADN fragmentado o no fragmentado en imágenes de microscopía del test de dispersión de la cromatina espermática (SCD). Resuelve un problema de análisis automatizado en andrología: la evaluación visual convencional del ensayo SCD requiere contar cientos de células por muestra y clasificarlas manualmente, una tarea lenta y dependiente del operador.

El modelo se ha entrenado a partir de pesos preentrenados en COCO con entradas de 640 píxeles durante hasta 100 épocas en una única GPU, y alcanza un mAP@50 de caja del 86,4 % y de máscara del 90,6 % sobre el conjunto de validación. El conjunto de datos de origen contiene 1.098 imágenes de 1920x1080 píxeles con 1.985 polígonos etiquetados, procedente de un dataset público con licencia CC BY 4.0 depositado en Zenodo.

La relevancia actual del modelo es doble: por un lado, es un ejemplo de segmentación de instancias aplicada a microscopía médica con un coste de inferencia bajo (familia YOLO pequeña), y por otro, su licencia AGPL-3.0 lo convierte en una herramienta útil para investigación, pero con restricciones claras para despliegues comerciales sin licencia Enterprise de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26S-SEG (Ultralytics), segmentación de instancias basada en CNN de una sola etapa con rama de máscaras |
| Parametros totales | No disponible (variante "S" de la familia YOLO26; el autor no publica el conteo de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; tamaño de entrada de inferencia de 640 px) |
| Tipos de cuantizacion | No disponible (solo se publican pesos `best.pt`; no se han subido checkpoints GGUF/ONNX cuantizados) |
| Idiomas soportados | No aplica (visión por computador; no procesa texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`) compatible con Ultralytics |

## Arquitectura y entrenamiento

La arquitectura corresponde a YOLO26S-SEG, un detector-segmentador de una sola etapa (single-stage) de Ultralytics que combina un backbone convolucional con una cabeza de predicción de cajas delimitadoras y máscaras de instancia. Se trata de la variante pequeña ("S") de la familia YOLO26, diseñada para un compromiso entre precisión y coste computacional; el modelo se ha entrenado con entradas de 640x640 píxeles. No hay innovaciones técnicas adicionales documentadas en la información disponible.

El entrenamiento partió de pesos preentrenados en COCO y se prolongó hasta 100 épocas en una sola GPU, con el dataset `berkimren/sperm-chromatin-dispersion-yoloseg`. Ese conjunto contiene 1.098 imágenes de 1920x1080 px con 1.985 polígonos: 689 de la clase `fragmented` y 1.296 de `non_fragmented`. El split se mantuvo por portaobjetos (710/200/188) y se eliminaron cuatro copias idénticas byte a byte; 21 imágenes quedan sin etiquetar. Los nombres de clase se tradujeron del español. No se documentan detalles sobre aumentos de datos, hiperparámetros, optimizador ni si hubo fases de ajuste fino o regularización específica.

## Capacidades

- Segmentación de instancias en imágenes de microscopía, con cajas delimitadoras y máscaras por objeto.
- Clasificación binaria por instancia: `fragmented` frente a `non_fragmented`.
- Detección de múltiples objetos simultáneos en una misma imagen a 640 px de entrada.
- Inferencia por lotes y en imagen individual mediante la librería `ultralytics`.
- Exportación potencial a formatos alternativos (ONNX, TensorRT, OpenVINO) a través del ecosistema Ultralytics, aunque no se han publicado artefactos ya exportados.
- No dispone de capacidades de texto, tool calling, agentes, visión generalista ni razonamiento multimodal: es un modelo especializado de visión, no un modelo de lenguaje.

## Casos de uso

- Análisis automatizado del ensayo SCD en laboratorios de andrología: el modelo segmenta cada espermatozoide y clasifica su núcleo como fragmentado o no fragmentado, reduciendo el tiempo de recuento manual por muestra.
- Investigación sobre infertilidad: permite procesar lotes de imágenes de microscopía recogidas en estudios y obtener índices de fragmentación de ADN de forma reproducible, con un coste de inferencia de milisegundos por imagen en GPU.
- Control de calidad en bases de datos de microscopía: el modelo puede usarse para pre-etiquetar imágenes nuevas antes de la revisión humana, acelerando la creación de conjuntos de datos anotados.
- Herramienta de formación para técnicos de laboratorio: la salida de máscaras y etiquetas sirve como referencia visual sobre la clasificación de núcleos fragmentados frente a intactos.
- Integración en aplicaciones clínicas piloto: al ser un modelo pequeño (familia S) que cabe en GPUs de consumo, puede desplegarse localmente en equipos de laboratorio sin infraestructura de centro de datos.
- Pipelines de investigación con `ultralytics`: el checkpoint `best.pt` se puede cargar directamente con `YOLO(...)` y ejecutar sobre lotes de imágenes, lo que facilita su incorporación a scripts de análisis o a interfaces de anotación.
- Evaluación comparativa de métodos de tinción: el modelo ofrece una línea base objetiva para medir la concordancia entre diferentes protocolos de preparación de muestras SCD.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Caja (box) | Mascara (mask) |
|---|---|---|
| mAP@50 | 86,4 % | 90,6 % |
| mAP@50-95 | 60,3 % | 57,1 % |
| Precision | 82,9 % | 85,4 % |
| Recall | 82,1 % | 85,9 % |

Desglose por clase:

| Clase | AP@50 | Precision | Recall |
|---|---|---|---|
| non_fragmented | 92,3 % | 82,6 % | 89,7 % |
| fragmented | 80,7 % | 83,2 % | 74,6 % |

Los resultados oficiales del `model-index` publicados en la model card son `box mAP@50 = 0,86437` y `box mAP@50-95 = 0,60268`, concordantes con la tabla anterior. Todos los valores están marcados como no verificados (`verified: false`). No se han publicado resultados de benchmarks frente a otros modelos en la información disponible.

## Requisitos de hardware

- Los parámetros totales no están disponibles, pero se trata de la variante S de YOLO26, un modelo de segmentación de instancias de tamaño pequeño; el autor documenta entrenamiento e inferencia en una única GPU.
- VRAM estimada para inferencia: no documentada. Por el tamaño de la familia y la resolución de entrada (640 px), cabe previsiblemente en GPUs de consumo (RTX 3060 o superiores) en precisión FP32/FP16, así como en GPUs de centro de datos (A100, H100) sin necesidad de paralelismo.
- No se ha publicado un listado concreto de GPU recomendadas ni requisitos mínimos.
- Opciones de despliegue: inferencia con la librería `ultralytics` en Python (vía `YOLO(hf_hub_download(...))`), y exportación a ONNX, TensorRT, OpenVINO o TFLite mediante la API de Ultralytics; no se ofrece `llama.cpp`, Ollama ni TGI porque el modelo no es de lenguaje.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No se han identificado en la información proporcionada modelos comparables entrenados específicamente para segmentación de instancias en el ensayo SCD. De forma genérica, cabría compararlo con otras variantes de la familia YOLO (por ejemplo, YOLO11-seg o YOLOv8-seg de Ultralytics), pero no hay datos de rendimiento de esas variantes en este dataset concreto en la información disponible.

| Modelo | Arquitectura | Tamaño | Contexto/entrada | Licencia | Datos de SCD |
|---|---|---|---|---|---|
| sperm-chromatin-dispersion-yolo26s-seg-640-v1 | YOLO26S-SEG | no disponible (variante S) | 640 px | AGPL-3.0 | Sí (mAP@50 86,4 % caja) |
| YOLO11-seg (variante S) | Ultralytics YOLO11 | no disponible | configurable | AGPL-3.0 / Enterprise | No |
| YOLOv8-seg (variante S) | Ultralytics YOLOv8 | no disponible | configurable | AGPL-3.0 / Enterprise | No |
| SAM 2 (segmentación general) | Transformer de segmentación | no disponible | 1024 px típico | Apache 2.0 (según variante) | No |

Los datos de YOLO11-seg, YOLOv8-seg y SAM 2 son orientativos; no se ofrecen resultados de benchmark de estos modelos sobre el dataset SCD en la información disponible.

## Limitaciones y advertencias

- Los resultados de validación están marcados como no verificados (`verified: false`); se basan en el `model-index` y la model card del autor.
- La clase `fragmented` tiene un recall del 74,6 % frente al 89,7 % de `non_fragmented`, lo que implica una tasa no despreciable de fragmentados no detectados; en aplicaciones clínicas esto puede ser crítico.
- El modelo es un baseline entrenado desde pesos COCO en una sola GPU y hasta 100 épocas; no se documenta una búsqueda exhaustiva de hiperparámetros ni una evaluación externa.
- El conjunto de datos tiene 1.098 imágenes usadas de un supuesto de 2.000; el autor indica que el archivo de origen solo contiene 1.102 en las carpetas de split y se eliminaron 4 duplicados. La cobertura y representatividad pueden ser limitadas.
- Licencia AGPL-3.0: los pesos se produjeron con Ultralytics YOLO; cualquier uso comercial requiere una licencia Enterprise de Ultralytics. Esto es especialmente relevante para aplicaciones de diagnóstico clínico.
- Los datos de entrenamiento son CC BY 4.0 y requieren atribución a los autores del dataset (Ornelas Nande et al., 2026, Zenodo DOI 10.5281/zenodo.21628868).
- No hay información sobre sesgos de dominio (tipo de microscopio, protocolo de tinción, población de muestras) ni sobre generalización a otros equipos o resoluciones.
- El modelo no procesa texto ni incorpora ninguna capacidad de razonamiento simbólico; su uso debe limitarse a la segmentación y clasificación visual para la que fue entrenado.
- No se han publicado guías de calibración ni una evaluación de robustez frente a artefactos de microscopía, cambios de iluminación o residuos de tinción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/sperm-chromatin-dispersion-yolo26s-seg-640-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/berkimren/sperm-chromatin-dispersion-yoloseg
- DOI del dataset en Zenodo: https://doi.org/10.5281/zenodo.21628868
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/sperm-kromatin-dagilim-testi-bolutleme-dna-ha-yolo26s-seg
- Documentación de Ultralytics YOLO: repositorio y documentación oficial de la librería `ultralytics` (no enlazados explícitamente en la model card).
