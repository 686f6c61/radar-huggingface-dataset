# mobilint/GELANc_seg

## Resumen

GELANc_seg es un modelo de segmentación de instancias publicado por Mobilint en Hugging Face, derivado de la arquitectura GELANc del repositorio oficial de YOLOv9 (WongKinYiu/yolov9). El modelo se distribuye en formato MXQv7 (compilado para el runtime propietario de Mobilint, `aries-rb`) y también con soporte ONNX, orientado a la aceleración en hardware de Mobilint. Su tarea principal es la segmentación de instancias sobre imágenes, evaluada sobre el conjunto COCO val2017 completo (5000 muestras).

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de despliegue empaquetado para el ecosistema ARIES de Mobilint, con métricas de release check verificables (mAP50-95 de 0,41221 en COCO) y un hash SHA-256 reproducible. No es un modelo de lenguaje ni un modelo fundacional generalista; es un modelo de visión por computador especializado en segmentación de instancias, con licencia GPL-3.0, lo que condiciona su uso en productos propietarios.

No hay información disponible sobre arquitectura interna detallada, número de parámetros, datos de entrenamiento ni idiomas, más allá de la referencia al linaje YOLOv9/GELANc y al tamaño del artefacto MXQ (31 459 140 bytes, aproximadamente 30 MB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GELANc (linaje YOLOv9, según el autor); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible; se distribuye un artefacto MXQv7 compilado |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | GPL-3.0 |
| Formato de pesos | MXQv7 (runtime `aries-rb` de Mobilint); también etiquetado como ONNX |

## Arquitectura y entrenamiento

El modelo pertenece a la familia GELANc, una variante de la arquitectura GELAN (Generalized Efficient Layer Aggregation Network) introducida en YOLOv9. La model card indica explícitamente como origen el repositorio `WongKinYiu/yolov9`, por lo que la arquitectura de backbone y cabeza de segmentación sigue el diseño de YOLOv9 en su variante compacta (sufijo `c`). No se proporcionan detalles sobre el número de capas, canales, función de pérdida, ni sobre el proceso de entrenamiento (dataset, épocas, aumentos de datos, inicialización).

El artefacto distribuido es un paquete compilado MXQv7 de 31 459 140 bytes con hash SHA-256 `b1c67b4af7ee42f8000632d5b7aed95f49b181a4b6c09c3b3bff3f7247702a9e`. El paquete declara soporte para cuatro modos de ejecución en el runtime ARIES: `single`, `multi`, `global4` y `global8`, que corresponden a esquemas de compilación/ejecución del toolchain de Mobilint (no se documenta su semántica exacta). La evaluación se realizó con el release check 1.5.1, run `20261205T091500Z-8b44088c`, toolchain `2ce0bc8a4676`, con `inference_scheme: all`. No se documenta si hubo entrenamiento adicional, destilación o fine-tuning respecto al checkpoint original de YOLOv9.

## Capacidades

- Segmentación de instancias sobre imágenes: genera máscaras por instancia, evaluado con el protocolo `coco/coco-mask-map@1` sobre COCO val2017.
- Detección implícita de objetos: la segmentación de instancias de linaje YOLOv9 produce simultáneamente cajas y máscaras.
- Ejecución compilada para el runtime `aries-rb` de Mobilint en cuatro modos (`single`, `multi`, `global4`, `global8`).
- Exportación/uso en formato ONNX según las etiquetas del repositorio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión generalista, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Segmentación de instancias en pipelines de visión industrial: el modelo puede integrarse en cadenas de inspección para delimitar piezas o defectos por instancia, aprovechando su formato MXQ compilado para el runtime ARIES de Mobilint.
- Despliegue en hardware de borde con acelerador Mobilint: al estar empaquetado como MXQv7 con modos `single`/`multi`/`global4`/`global8`, está pensado para ejecutarse en el stack propietario con distintos esquemas de paralelismo o agrupación.
- Prototipado en investigación con ONNX: la etiqueta ONNX permite cargar el modelo en runtimes estándar (ONNX Runtime) para experimentos de segmentación sobre COCO u otros datasets con anotaciones de máscaras.
- Análisis de escenas en vídeo o imagen fija: segmentación por instancia de objetos cotidianos (personas, vehículos, mobiliario) usando las clases de COCO, adecuada para conteo y seguimiento básico.
- Generación de máscaras para anotación asistida: uso del modelo como preanotador en flujos de etiquetado de datasets de segmentación, reduciendo el trabajo manual antes de revisión humana.
- Evaluación comparativa de toolchains: el paquete incluye metadatos de release check (run_id, toolchain_hash, retention_percent de 99,61 % en mAP50-95), lo que lo hace útil como referencia reproducible para validar versiones del compilador de Mobilint.

## Benchmarks y rendimiento

| Benchmark | Metrica | Valor | Conjunto | Muestras |
|---|---|---|---|---|
| COCO mask mAP | mAP50-95 | 0,41221 | coco/val2017/all | 5000 |
| Retencion tras compilacion | retention_percent (mAP50-95) | 99,6133 % | coco/val2017/all | 5000 |

No se han publicado en la información disponible resultados adicionales (mAP50, mAP75, mAP por tamaño, velocidad de inferencia ni comparativas con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El artefacto MXQ pesa aproximadamente 30 MB, lo que sugiere un modelo compacto, pero no se documenta el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. El modelo está orientado al runtime `aries-rb` de Mobilint; no se especifican GPU NVIDIA/AMD compatibles.
- Compatibilidad con GPU de consumo: no disponible; no se confirma soporte en RTX 4090, RTX 3090 u otras.
- Opciones de despliegue: runtime `aries-rb` de Mobilint (formato MXQv7) y, según las etiquetas, ONNX (ONNX Runtime). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de segmentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GELANc_seg (Mobilint) | no disponible | no aplica | mAP50-95 0,41221 en COCO val2017 | GPL-3.0 | Hugging Face (mobilint/GELANc_seg) |
| YOLOv9 (WongKinYiu) | no disponible en esta ficha | no aplica | no disponible en esta ficha | GPL-3.0 | GitHub WongKinYiu/yolov9 |
| Mask R-CNN (referencia COCO) | no disponible en esta ficha | no aplica | no disponible en esta ficha | permisiva (MIT/Apache según implementación) | múltiples |

La comparativa se limita al linaje declarado (YOLOv9) y a la referencia clásica de segmentación de instancias (Mask R-CNN); no hay datos suficientes en la información proporcionada para comparar parámetros, latencia ni métricas de los alternativas.

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; su integración en productos propietarios o servicios distribuidos requiere revisión legal y, en muchos casos, liberar el código derivado.
- Sesgos conocidos: no documentados; al estar entrenado sobre COCO (si se confirma el linaje YOLOv9), hereda los sesgos de clases y distribución de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos pequeños, ocluidos o fuera de las clases de COCO.
- Limitaciones de contexto o idioma: no aplica; es un modelo de visión sin componente textual.
- Caveats para producción: el formato principal es MXQv7, ligado al runtime propietario `aries-rb` de Mobilint; la portabilidad fuera de ese stack depende de la exportación ONNX, no verificada en esta ficha. No se documentan versiones cuantizadas, requisitos de memoria ni latencias, lo que dificulta dimensionar despliegues.
- Metadatos incompletos: no hay información sobre parámetros, datos de entrenamiento, preprocesado requerido (tamaño de entrada, normalización) ni clases soportadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el tamaño del repo figura como 0.0 GB pese a existir un artefacto de ~30 MB, lo que sugiere metadatos incompletos o recién publicados.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/GELANc_seg
- Repositorio de origen (YOLOv9): https://github.com/WongKinYiu/yolov9
- Carpeta de archivo del modelo en Mobilint: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/instance_segmentation/GELANc_seg
