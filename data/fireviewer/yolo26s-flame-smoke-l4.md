# fireviewer/yolo26s-flame-smoke-l4

## Resumen
YOLO26s · L4 · Flame / Smoke es un detector de objetos compacto de dos clases (llama y humo) desarrollado por fireviewer, pensado para delimitar visualmente regiones de fuego y humo en imágenes RGB. El modelo parte de la inicialización `yolo26s.pt` y se entrena sobre el dataset propio `fireviewer_fire_smoke_flame_v3_native` con resolución de entrada de 928 px y letterboxing de Ultralytics. Su relevancia actual reside en la detección temprana de incendios en imágenes de vigilancia, aunque el propio autor advierte de que no constituye un sistema de alarma autónomo.

El checkpoint publicado (`best.pt`) ocupa aproximadamente 60,2 MB, frente a los 201,3 MB de YOLO11M, lo que lo sitúa en la gama de modelos pequeños orientados a despliegue con recursos limitados. El entrenamiento se realizó en una GPU NVIDIA L4 con optimizador MuSGD y precisión AMP. La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

La información disponible no incluye detalles sobre la arquitectura interna más allá de la librería Ultralytics ni sobre la composición exacta del dataset más allá del número de imágenes. Los datos de validación publicados corresponden al mejor checkpoint registrado (época 20) y no deben interpretarse como resultados de un test held-out independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (librería Ultralytics, inicialización `yolo26s.pt`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento
El modelo es un detector de objetos de la familia YOLO implementado sobre la librería Ultralytics, inicializado desde `yolo26s.pt`. No se dispone de información detallada sobre el número de parámetros, la estructura exacta de la red ni innovaciones arquitectónicas específicas más allá de lo que implica la serie YOLO26s. La entrada es RGB con letterboxing a 928 px y produce cajas delimitadoras para dos clases: 0 = llama, 1 = humo.

El entrenamiento se realizó en una GPU NVIDIA L4 con resolución de 928 px, batch físico de 9 con acumulación de 7 (batch nominal 64), precisión AMP, optimizador MuSGD y ocho grupos de learning rate con valores alternos de 0,03 y 0,01. Se configuró un límite de 67 épocas con paciencia de 7. El dataset de entrenamiento contiene 89.832 imágenes, con 11.266 para validación y 13.523 para test. El snapshot registrado corresponde a la época 20 con estado `phase=saving_checkpoint`, por lo que no se establece que el entrenamiento haya completado su ciclo. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión.

## Capacidades
- Detección de objetos de dos clases: llama (clase 0) y humo (clase 1) en imágenes RGB.
- Localización mediante cajas delimitadoras en formato `[x1, y1, x2, y2]` en píxeles de la imagen fuente.
- Inferencia a resolución de 928 px con letterboxing de Ultralytics.
- Umbral de confianza configurable (el ejemplo de la model card usa `conf=0.25`).
- Integración con el ecosistema Ultralytics (`YOLO(path).predict(...)`).
- Descarga del checkpoint vía `huggingface_hub` con revisión fijada.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües por tratarse de un modelo de visión.

## Casos de uso
- Vigilancia forestal con cámaras fijas: el modelo detecta regiones de llama y humo en imágenes de 928 px, adecuado para monitorización periódica de áreas boscosas donde se requiere localización espacial de posibles focos.
- Detección temprana de humo en entornos industriales: permite identificar columnas de humo en plantas o almacenes mediante cámaras RGB, con la advertencia de que no sustituye a sistemas certificados de alarma.
- Análisis forense de imágenes: localización de llamas y humo en material fotográfico para documentación de incidentes, aprovechando la salida de cajas delimitadoras en píxeles.
- Preprocesado para pipelines de emergencia: el detector puede actuar como primer filtro que marque regiones candidatas para revisión humana o para modelos de segmentación posteriores.
- Monitorización de quemas controladas: verificación visual de presencia de llama y humo en parcelas agrícolas durante quemas autorizadas.
- Investigación en visión artificial aplicada a incendios: el checkpoint y el dataset asociado permiten reproducir experimentos y comparar con otras variantes de la familia YOLO.
- Despliegue en dispositivos con recursos limitados: el tamaño reducido del checkpoint (60,2 MB) facilita su integración en sistemas embebidos o GPUs de gama baja, aunque no se han publicado medidas de latencia.

## Benchmarks y rendimiento
Los datos de validación publicados corresponden al mejor checkpoint registrado (época 20) sobre 11.266 imágenes y 10.925 cajas de referencia:

| Clase | Precision | Recall | F1 | AP50 | AP75 | AP50–95 | Cajas de referencia |
|---|---:|---:|---:|---:|---:|---:|---:|
| Global | 63,45% | 56,01% | 59,49% | 60,15% | 36,23% | 35,86% | 10.925 |
| flame | 61,18% | 55,36% | 58,12% | 58,91% | 36,48% | 35,26% | 5.727 |
| smoke | 65,73% | 56,67% | 60,86% | 61,39% | 35,98% | 36,47% | 5.198 |

El mejor AP50–95 registrado es 35,8649% en la época 20. La model card indica que estos valores corresponden a validación y que no se ha generado una nueva puntuación de test held-out con esta presentación. No se proporcionan comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el checkpoint pesa 60,2 MB, lo que sugiere requisitos modestos, pero no se han publicado medidas.
- GPU de entrenamiento documentada: NVIDIA L4.
- GPU recomendadas: no disponible; por el tamaño del checkpoint es plausible su ejecución en GPUs de consumo, pero no se confirma.
- ¿Cabe en GPU de consumo? No confirmado oficialmente; el tamaño reducido del archivo lo hace probable, pero no hay medidas de memoria en inferencia.
- Opciones de despliegue: Ultralytics (Python), con descarga vía `huggingface_hub`. No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card advierte explícitamente de que la diferencia de tamaño frente a YOLO11M no constituye una ventaja medida de latencia o memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño checkpoint | Clases | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fireviewer/yolo26s-flame-smoke-l4 | YOLO26s | ~60,2 MB | 2 (flame, smoke) | 928 px | AGPL-3.0 | Hugging Face |
| YOLO11M (referencia citada) | YOLO11 | ~201,3 MB | no disponible | no disponible | no disponible | no disponible |
| Otros detectores de fuego/humo | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card únicamente menciona YOLO11M como referencia de tamaño de checkpoint, sin ofrecer comparación de rendimiento. No se dispone de datos de benchmarks frente a alternativas de la misma categoría.

## Limitaciones y advertencias
- Humo tenue o lejano, incendios pequeños, reflejos, vapor, oclusiones y cambios de dominio de cámara pueden provocar omisiones y falsos positivos.
- El modelo no establece la causa, el origen geográfico ni la peligrosidad real de un incendio.
- Las puntuaciones de validación no cualifican al modelo como sistema de alarma de emergencia autónomo.
- El snapshot registrado corresponde a la época 20 con estado `phase=saving_checkpoint`; no se establece que el entrenamiento haya finalizado ni que se haya producido una parada automática.
- No se registra la versión exacta de Ultralytics utilizada en el entrenamiento, por lo que la compatibilidad de carga debe verificarse en el entorno elegido.
- La licencia AGPL-3.0 impone obligaciones de liberación del código fuente en determinados usos comerciales o en red.
- Las condiciones de las imágenes fuente del dataset son independientes y permanecen asociadas al mismo; deben mantenerse juntas las revisiones del modelo, etiquetas, preprocesado y dataset.
- No se han publicado medidas de latencia, memoria ni throughput, por lo que no debe asumirse ninguna ventaja de rendimiento por el tamaño del checkpoint.
- El umbral `conf=0.25` del ejemplo es orientativo y debe ajustarse al dominio objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fireviewer/yolo26s-flame-smoke-l4
- Dataset: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Perfil del autor: https://huggingface.co/fireviewer
- Catálogo de recursos: https://huggingface.co/spaces/fireviewer/README/blob/main/docs/RESOURCE_INDEX.md
- Documentación de protocolos y resultados: https://github.com/fireviewer/Fireviewer_doc/blob/main/docs/public/HUGGINGFACE.md
- Espacio README (imágenes de test): https://huggingface.co/spaces/fireviewer/README
