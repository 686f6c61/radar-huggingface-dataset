# LibreYOLO/LibreDFINEn-sem

## Resumen

LibreDFINEn-sem es un modelo de segmentación semántica de imágenes derivado de D-FINE-seg, empaquetado por el proyecto LibreYOLO para su uso dentro de su propia librería. Se trata de la variante "nano" (n) del modelo D-FINE-seg entrenada sobre el dataset Cityscapes con 19 clases, y redistribuida con el esquema de metadatos propietario de LibreYOLO (schema v1.0) para que pueda cargarse mediante la API unificada `LibreYOLO(...)`. El modelo original fue desarrollado por los autores de D-FINE-seg, una extensión de D-FINE que añade una cabeza de segmentación semántica sin consultas (query-free).

El modelo resuelve la tarea de segmentación semántica densa en escenas urbanas, asignando a cada píxel una de las 19 clases de Cityscapes (carretera, acera, coche, peatón, etc.). Su principal atractivo es el reducido tamaño: 3,36 millones de parámetros, lo que lo hace extremadamente ligero para despliegue en entornos con recursos limitados. El contexto de entrada es de 1024x2048 píxeles, la resolución nativa de las imágenes de Cityscapes.

Es relevante ahora porque forma parte de la próxima release 1.8.0 de LibreYOLO (actualmente en la rama `dev`), que amplía la librería más allá de la detección de objetos hacia la segmentación semántica. Las versiones anteriores de PyPI no pueden cargar este archivo. La licencia es mixta: el código es Apache 2.0, pero los pesos son derivados de Cityscapes y heredan sus términos de uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-seg (extensión de D-FINE con cabeza de segmentación semántica query-free) |
| Parametros totales | 3,36 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; resolución de entrada 1024x2048 píxeles |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componente lingüístico) |
| Licencia | Código Apache 2.0; pesos derivados de Cityscapes con términos no comerciales |
| Formato de pesos | `.pt` (PyTorch state dict envuelto en esquema LibreYOLO v1.0) |

## Arquitectura y entrenamiento

El modelo se basa en D-FINE-seg, que a su vez extiende la arquitectura D-FINE (Copyright 2024 The D-FINE Authors, Apache 2.0). D-FINE es un detector de objetos basado en transformers con refinamiento iterativo de cajas; D-FINE-seg le añade una cabeza de segmentación semántica sin consultas (query-free), lo que permite producir un mapa denso de clases por píxel sin necesidad de mecanismos de attention basados en queries por objeto. La variante empaquetada aquí es la "n" (nano), con 3,36 millones de parámetros totales.

El entrenamiento se realizó sobre el dataset Cityscapes, un corpus de imágenes de escenas urbanas con anotaciones densas a nivel de píxel para 19 clases. La resolución de entrenamiento es de 1024x2048 píxeles, que corresponde a la resolución nativa de los fotogramas de Cityscapes. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en un modelo de segmentación). La conversión a LibreYOLO no modifica las claves del state dict ni los parámetros aprendidos: solo envuelve el checkpoint original en metadatos del esquema v1.0 (`model_family="dfine"`, `size="n"`, `task="semantic"`, `nc=19`). La validación en CPU confirma que los pesos convertidos producen los mismos logits que el código upstream (diferencia absoluta máxima 0.0) y el mismo mapa de etiquetas en un fotograma de 1024x2048. En fotogramas de otros tamaños, LibreYOLO redimensiona los logits al tamaño original antes del argmax, mientras que upstream redimensiona el mapa de etiquetas, lo que produce diferencias en menos del 1% de los píxeles en los fotogramas probados.

## Capacidades

- Segmentación semántica densa de escenas urbanas en 19 clases de Cityscapes.
- Producción de un mapa de máscaras `(H, W)` con los IDs de entrenamiento de Cityscapes (`result.semantic_mask.data`).
- Manejo de entrada a resolución 1024x2048; las imágenes de Cityscapes se procesan sin redimensionar.
- Redimensionado automático de logits al tamaño del fotograma original antes del argmax para entradas de otros tamaños.
- Integración con la API unificada de LibreYOLO (`LibreYOLO("LibreDFINEn-sem.pt")`).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente visual).
- No dispone de capacidades multilingües ni de modo thinking.

## Casos de uso

- Segmentación de escenas urbanas en investigación: el modelo permite obtener mapas densos de 19 clases sobre fotogramas de Cityscapes a resolución nativa, útil para experimentos académicos de percepción semántica con un coste computacional mínimo gracias a sus 3,36 M de parámetros.
- Prototipado rápido de pipelines de conducción autónoma: se puede integrar en un bucle de inferencia para etiquetar carretera, acera, vehículos y peatones en fotogramas de cámara, sirviendo como línea base ligera antes de escalar a variantes mayores (s, m, l, x).
- Análisis de imágenes de vigilancia urbana: segmentación de vías, aceras y elementos de mobiliario para tareas de monitorización, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Docencia y experimentación personal: al ser un modelo nano con licencia de pesos no comercial, es adecuado para prácticas de segmentación semántica y para comparar arquitecturas D-FINE frente a SegFormer u otras alternativas.
- Evaluación comparativa de cabezas de segmentación: sirve como referencia ligera para medir el impacto de la cabeza query-free de D-FINE-seg frente a enfoques basados en queries o en decodificadores tipo SegFormer.
- Generación de máscaras para preprocesado de datasets: se puede usar para pre-etiquetar imágenes urbanas y acelerar la anotación manual, siempre que el uso final sea no comercial según los términos de Cityscapes.
- Despliegue en dispositivos de borde: con 3,36 M de parámetros y entrada de 1024x2048, es candidato para sistemas embebidos con aceleración moderada, aunque la latencia real en GPU no ha sido re-medida por LibreYOLO.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de la release original de D-FINE-seg y no han sido re-medidos por LibreYOLO.

| Benchmark | Metrica | Valor | Resolucion |
|---|---|---|---|
| Cityscapes val | mIoU | 77,99 | 1024x2048 |
| Cityscapes val | Pixel accuracy | 96,03 | 1024x2048 |

No se han publicado resultados de latencia, throughput ni paridad CUDA en la información disponible. La validación realizada por LibreYOLO se limita a paridad de logits en CPU (diferencia máxima 0.0) y a comparación de mapas de etiquetas end-to-end.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 3,36 M de parámetros, el peso de los pesos en FP32 ronda los 13 MB, por lo que la VRAM necesaria es mínima (dominada por las activaciones a 1024x2048).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería ser suficiente; se espera compatibilidad con A100, H100, RTX 4090, RTX 3090 y GPUs de gama media.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la vía oficial es la librería LibreYOLO (rama `dev` o release 1.8.0 en adelante); no se documentan exportaciones a ONNX, TensorRT, vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no medidos por LibreYOLO; la model card indica explícitamente que la latencia en GPU no fue re-medida.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | mIoU Cityscapes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LibreDFINEn-sem | 3,36 M | 1024x2048 | 77,99 (reportado por upstream) | Código Apache 2.0; pesos no comerciales | Hugging Face (LibreYOLO) |
| D-FINE-seg (n, Cityscapes) | 3,36 M | 1024x2048 | 77,99 | Código Apache 2.0; pesos no comerciales | Hugging Face (ArgoSA) |
| LibreSegformerb2-sem | no disponible | no disponible | no disponible | no disponible | Hugging Face (LibreYOLO) |
| LibrePIDNets-sem | no disponible | no disponible | no disponible | no disponible | Hugging Face (LibreYOLO) |

No se dispone de datos de benchmarks de los modelos comparables de LibreYOLO (SegFormer b2, PIDNet) en la información proporcionada. La comparación con alternativas de la misma categoría (por ejemplo, SegFormer-B0 o PIDNet-S) no puede completarse con cifras verificadas a partir de las fuentes disponibles.

## Limitaciones y advertencias

- Los pesos son derivados de Cityscapes y heredan sus términos de uso: solo se permite su distribución para fines no comerciales (investigación académica, docencia, publicaciones científicas o experimentación personal). El uso comercial está prohibido.
- El código es Apache 2.0, pero la licencia de los pesos es distinta; hay que revisar `NOTICE` y el enlace de licencia del repositorio upstream antes de cualquier redistribución.
- El modelo está entrenado exclusivamente sobre Cityscapes (escenas urbanas europeas), por lo que su generalización a otros dominios (interiores, imágenes aéreas, escenas no urbanas) es limitada y no está evaluada.
- Solo cubre 19 clases; cualquier objeto fuera de ese conjunto se asignará a una clase existente o a la clase de fondo, con el consiguiente riesgo de etiquetado erróneo.
- En entradas de tamaño distinto a 1024x2048, la estrategia de redimensionado de logits difiere de la de upstream y puede producir discrepancias en menos del 1% de los píxeles.
- Los valores de mIoU y pixel accuracy son citados de la release original y no han sido re-medidos por LibreYOLO; deben tomarse como referencia, no como validación independiente.
- Requiere la rama `dev` de LibreYOLO o la release 1.8.0 en adelante; las versiones anteriores de PyPI no pueden cargar el archivo.
- No se han publicado datos de latencia, throughput ni paridad CUDA, por lo que el rendimiento en producción no está caracterizado.
- Al ser un modelo puramente visual, no tiene capacidades de texto, tool calling ni razonamiento; no debe confundirse con un modelo multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LibreYOLO/LibreDFINEn-sem
- Repositorio fuente D-FINE-seg: https://github.com/ArgoHA/D-FINE-seg/tree/87169a0170aefc81f26d06251759692cc84daee2
- Checkpoint original publicado: https://huggingface.co/ArgoSA/D-FINE-seg/blob/79572c466448db97aa2b2f029c907d8e6b2a42fc/dfine_sem_n_cityscapes.pt
- D-FINE (proyecto base): https://github.com/Peterande/D-FINE
- Repositorio de LibreYOLO: https://github.com/LibreYOLO/libreyolo
- Documentación LibreYOLO v1.4.0: https://www.libreyolo.com/docs/v1.4.0
- Documentación LibreYOLO v1.3.0: https://www.libreyolo.com/docs/v1.3.0
- Licencia de Cityscapes: https://www.cityscapes-dataset.com/license/
- Enlace de licencia indicado en la model card: https://github.com/ArgoHA/D-FINE-seg#license
