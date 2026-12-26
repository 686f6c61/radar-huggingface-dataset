# berkimren/diif-log-end-yolo11s-640-v1

## Resumen

`diif-log-end-yolo11s-640-v1` es un detector de objetos basado en Ultralytics YOLO11S, entrenado por el usuario `berkimren` para una tarea muy concreta: detectar las caras de los extremos de troncos apilados en pilas de madera (clase única `logend`), con el objetivo de contar y localizar troncos en industria forestal y de procesado de madera. El modelo parte de pesos preentrenados en COCO y se ajusta a 640 px durante hasta 100 épocas en una sola GPU.

La relevancia es de nicho pero directa: sustituye el conteo manual de troncos por detección automática sobre imagen, con un mAP@50 declarado del 91,2 %. El conjunto de datos asociado, `berkimren/diif-log-end-yolo` (CC BY 4.0, DOI 10.5281/zenodo.22894169), procede del proyecto DIIF y se divide en 130 imágenes de entrenamiento, 12 de validación y 4 de test, un tamaño muy reducido que condiciona la fiabilidad de las métricas.

El modelo se distribuye como pesos `best.pt` de Ultralytics bajo licencia AGPL-3.0, lo que implica obligaciones de copyleft para uso en producción y requiere licencia Enterprise de Ultralytics para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11S (Ultralytics, detección de objetos de una etapa, familia YOLO11) |
| Parametros totales | no disponible (variante "s", tamaño exacto no publicado en la model card) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32/FP16 según exportación de Ultralytics; INT8/ONNX/TensorRT no disponibles de forma oficial |
| Idiomas soportados | no disponibles (no aplica; modelo de detección visual) |
| Licencia | AGPL-3.0 (pesos); datos de entrenamiento CC BY 4.0 |
| Formato de pesos | `best.pt` (PyTorch/Ultralytics); exportable a ONNX, TensorRT, etc. mediante Ultralytics |

## Arquitectura y entrenamiento

El modelo corresponde a la familia YOLO11 de Ultralytics en su variante S, una red de detección de una etapa con backbone y cuello convolucionales y una cabeza de detección ancor-free. Se entrenó a partir de pesos preentrenados en COCO, ajustando a 640 px durante un máximo de 100 épocas en una única GPU, según la model card. No se documentan detalles sobre optimizador, aumentos de datos, batch size ni resolución nativa de las imágenes originales.

Los datos de entrenamiento provienen del conjunto DIIF (`berkimren/diif-log-end-yolo`), publicado con licencia CC BY 4.0 y DOI 10.5281/zenodo.22894169, con 130 imágenes de entrenamiento, 12 de validación y 4 de test y una única clase `logend`. El entrenamiento se realizó en la plataforma EVREN (`evren.ssyz.org.tr`). No se menciona uso de RLHF, DPO ni técnicas de destilación o decodificación especulativa; son procedimientos ajenos a un detector de objetos.

## Capacidades

- Detección de objetos de una sola clase: caras de extremos de troncos (`logend`) en pilas de madera.
- Salida de cajas delimitadoras con puntuaciones de confianza (formato estándar de Ultralytics).
- Inferencia sobre imagen individual a 640 px mediante `model.predict(..., imgsz=640)`.
- Integración con el ecosistema Ultralytics: exportación a ONNX, TensorRT, OpenVINO, etc.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo "thinking", visión generativa, audio ni otras capacidades multimodales más allá de la detección visual.

## Casos de uso

- Conteo automático de troncos en pilas: el modelo detecta cada cara de extremo visible y, contando las cajas resultantes, se obtiene un recuento aproximado de troncos en una pila, sustituyendo el conteo manual.
- Control de inventario en aserraderos: integrado en una cámara fija sobre la línea de apilado, permite registrar el número de troncos por lote y compararlo con la orden de producción.
- Estimación de volumen y trazabilidad forestal: combinando la detección con el diámetro de cada cara, se puede aproximar el volumen de madera y asociarlo a un lote o albarán.
- Monitorización de cargas de camión: una imagen de la carga permite verificar el número de troncos transportados antes de la salida de la explotación.
- Automatización de auditorías de inventario: procesado por lotes de fotografías de campo para generar informes de recuento, reduciendo el tiempo de revisión manual.
- Prototipado de líneas de clasificación: como base para sistemas que, tras detectar cada extremo, recortan la región y aplican un segundo modelo de clasificación de especie o calidad de la madera.
- Investigación en visión por computador forestal: punto de partida reproducible (con DOI de datos) para comparar variantes de YOLO u otros detectores en esta tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y la model card (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| box mAP@50 | 0,91176 (91,2 %) |
| box mAP@50-95 | 0,70372 (70,4 %) |
| Precision | 82,1 % |
| Recall | 83,0 % |
| AP@50 clase `logend` | 91,2 % |
| Precision clase `logend` | 82,2 % |
| Recall clase `logend` | 83,0 % |

Dataset de evaluación: "Log-end face detection on stacked timber (DIIF, 1 class)", `berkimren/diif-log-end-yolo`. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de la variante "s" de YOLO11 (unos pocos millones de parámetros, según conocimiento general no incluido en la model card) es apta para GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; la model card indica que el entrenamiento se hizo en una sola GPU sin especificar modelo.
- Cabe en GPU consumer (p. ej. RTX 3060, RTX 4090) con margen amplio para inferencia a 640 px; confirmación concreta no disponible.
- Opciones de despliegue: Ultralytics (PyTorch, `best.pt`), exportación a ONNX, TensorRT, OpenVINO y TFLite mediante la propia librería. Soporte de vLLM, llama.cpp, Ollama o TGI no aplica (no es un modelo de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `diif-log-end-yolo11s-640-v1` | Detección de extremos de troncos (1 clase) | no disponible (variante S de YOLO11) | no aplica | 91,2 % (dataset propio) | AGPL-3.0 | Hugging Face |
| YOLO11S COCO (Ultralytics) | Detección general (80 clases) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics |
| YOLOv8S COCO (Ultralytics) | Detección general (80 clases) | no disponible | no aplica | no disponible en la información | AGPL-3.0 | Ultralytics |

No se han encontrado en la información proporcionada modelos comparables entrenados específicamente para detección de extremos de troncos.

## Limitaciones y advertencias

- Conjunto de validación muy pequeño (12 imágenes) y de test aún menor (4 imágenes): las métricas declaradas tienen alta varianza y pueden no generalizar a imágenes nuevas, iluminación distinta o especies de madera diferentes.
- Un único modelo de una sola clase: no distingue especies, calidad ni estado de la madera, ni detecta troncos muy cubiertos u ocultos en la pila.
- Riesgo de falsos positivos y negativos en escenas con oclusión parcial, apilado irregular o iluminación adversa; no hay estudios publicados de robustez.
- Licencia AGPL-3.0: el uso comercial en producción requiere licencia Enterprise de Ultralytics; el uso bajo AGPL obliga a liberar el código que integre el modelo.
- Los datos de entrenamiento son CC BY 4.0 y exigen citar a Adopticum, Bomark y Holmlund (2026) al reutilizar el modelo o derivados.
- No se indica la composición geográfica ni las condiciones de captura del dataset, lo que limita evaluar su sesgo; no hay métricas por subgrupo.
- Al ser un detector de objetos, no ofrece razonamiento ni explicabilidad: las cajas producidas no van acompañadas de justificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/berkimren/diif-log-end-yolo11s-640-v1
- Dataset: https://huggingface.co/datasets/berkimren/diif-log-end-yolo
- DOI del dataset (Zenodo): https://doi.org/10.5281/zenodo.22894169
- Plataforma de entrenamiento EVREN: https://evren.ssyz.org.tr/models/u9f8927a84422/diif-kutuk-alni-tespiti-ormancilik-yolo11s
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
