# fireviewer/yolo11m-fire-smoke-histrical-first

## Resumen

YOLO11m-fire-smoke-histrical-first es un detector de objetos basado en la arquitectura YOLO11 en su variante media (m), desarrollado por el usuario fireviewer y publicado en Hugging Face bajo licencia AGPL-3.0. El modelo resuelve la deteccion de llama y humo visibles en imagenes, devolviendo etiquetas de clase, puntuaciones de confianza y cajas delimitadoras en coordenadas de pixel de la imagen de origen. Se trata de un checkpoint historico (E42) del entrenamiento original, conservado por el autor para reproducibilidad y como origen de una conversion documentada a formato Cadryl.

El modelo se ha evaluado sobre el split de test filtrado del dataset FASDD_CV, con 13.789 imagenes y 16.787 cajas de llama/humo tras excluir 2.095 identificadores con solapamiento conocido. En esa evaluacion alcanza un mAP50-95 del 46,79 por ciento con la evaluacion nativa de Ultralytics, y un 46,84 por ciento con la verificacion cruzada COCOeval, con un recall del 69,05 por ciento en el punto de mejor F1 medio. El checkpoint corresponde a un entrenamiento previo al reentrenamiento en A100 y no es una copia identica a bytes de este ultimo.

La relevancia del modelo reside en su caracter de referencia historica y en la documentacion detallada del proceso de evaluacion, que incluye hash SHA-256 de los pesos, revision fijada del repositorio y metricas de falsos positivos sobre imagenes negativas (5,98 por ciento de imagenes con al menos una deteccion a confianza 0,25). No obstante, su uso previsto es la investigacion, la revision offline y la evaluacion comparativa de imagenes autorizadas, no la alerta en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante media, m) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en FP32 para evaluacion; el formato .pt admite exportacion a otros formatos via Ultralytics) |
| Idiomas soportados | no aplica (modelo de deteccion visual, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, `best.pt`) |
| Tamano del repositorio | 0,2 GB |
| Entrada | Imagen RGB, letterbox de Ultralytics, `imgsz=928` |
| Clases de salida | 0 = fire, 1 = smoke |
| Revision fijada | `96c02e0404ff47db85b0aca2b66046d3564bb8b9` |
| SHA-256 de los pesos | `a820dd96a3088e8666da88219f11fabf8468d601fb558f1cedce49dfcfac822f` |
| Runtime de evaluacion | Ultralytics 8.4.210, NVIDIA L4, FP32 |
| Dataset de entrenamiento | fireviewer/fireviewer_fire_smoke_flame_v3_native |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante media, una red de deteccion de objetos de una sola etapa con backbone y cuello de caracteristicas optimizados para el equilibrio entre precision y coste computacional. La salida es un conjunto de cajas delimitadoras con etiqueta de clase y confianza, en coordenadas de pixel de la imagen de entrada. La inferencia se realiza con letterbox a 928 pixeles y NMS consciente de clase con IoU 0,70, con un limite de 300 detecciones.

Los datos de entrenamiento provienen del dataset fireviewer_fire_smoke_flame_v3_native, con dos clases: fuego y humo. No se dispone de informacion sobre el numero exacto de tokens (no aplica), composicion detallada del dataset, ni sobre el uso de tecnicas de RLHF o DPO (no aplicables a un detector visual). La validacion original del checkpoint reporta precision del 67,51 por ciento, recall del 61,98 por ciento, mAP50 del 65,07 por ciento y mAP50-95 del 38,63 por ciento. El autor advierte que estos valores corresponden a la validacion del entrenamiento y no a los resultados del test FASDD_CV.

La innovacion tecnica destacable no reside en la arquitectura en si, sino en la documentacion del proceso de evaluacion: fijacion de revision, hash de pesos, exclusion explicita de identificadores solapados y verificacion cruzada con COCOeval. El modelo es un checkpoint historico, no una copia identica del reentrenamiento en A100, y conserva sus etiquetas originales de clase.

## Capacidades

- Deteccion de llama visible y humo en imagenes RGB, con devolucion de etiqueta de clase, confianza y caja delimitadora en coordenadas de pixel.
- Deteccion de objetos de una sola etapa con NMS consciente de clase (IoU 0,70) y limite de 300 detecciones.
- Inferencia a resolucion de 928 pixeles con letterbox de Ultralytics.
- Exportacion a otros formatos y runtimes a traves de la libreria Ultralytics (no documentada especificamente para este checkpoint).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente visual.
- No dispone de modo de razonamiento (thinking mode), vision multimodal, audio ni generacion de texto.

## Casos de uso

- Revision offline de imagenes de vigilancia forestal: el modelo permite procesar lotes de imagenes autorizadas y revisar detecciones de llama y humo con confianza y cajas, adecuado para auditoria posterior y no para alerta en vivo.
- Evaluacion comparativa de detectores de incendio: sirve como referencia historica frente a otros checkpoints de la misma familia, gracias a la documentacion detallada de metricas y al hash de pesos fijado.
- Reproducibilidad de experimentos: la revision fijada y el SHA-256 permiten reconstruir exactamente la evaluacion publicada sobre FASDD_CV filtrado.
- Analisis de falsos positivos en imagenes negativas: con un 5,98 por ciento de imagenes negativas con al menos una deteccion a confianza 0,25, el modelo es util para estudiar el comportamiento ante glare, nubes, niebla y vapor.
- Prototipado de pipelines de deteccion con Ultralytics: la integracion directa con la libreria facilita la incorporacion del modelo en flujos de experimentacion y comparacion.
- Conversion a formatos alternativos: el autor lo documenta como origen de una conversion a Cadryl, por lo que sirve como base para estudiar dicho proceso de conversion.
- Docencia y formacion en vision por computador: la ficha tecnica y las metricas detalladas lo convierten en un ejemplo didactico de evaluacion rigurosa de detectores.

## Benchmarks y rendimiento

Resultados sobre el test FASDD_CV filtrado (13.789 imagenes, 16.787 cajas de llama/humo, 4.863 imagenes negativas, 2.095 identificadores solapados excluidos):

| Metrica | Valor |
|---|---:|
| mAP50-95, evaluacion nativa de Ultralytics | 46,79 % |
| mAP50-95, verificacion cruzada COCOeval (maxDets=100) | 46,84 % |
| Recall nativo en el mejor F1 medio del test | 69,05 % |
| Recall nativo menos recall de validacion del checkpoint | +7,07 pp |
| Recall de cajas a confianza 0,25, IoU 0,50 | 69,15 % |
| Imagenes negativas con al menos una deteccion a confianza 0,25 | 291 / 4.863 (5,98 %) |

Validacion original del entrenamiento (no son resultados del test FASDD_CV):

| Precision | Recall | mAP50 | mAP50-95 |
|---:|---:|---:|---:|
| 67,51 % | 61,98 % | 65,07 % | 38,63 % |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo se evaluo en una NVIDIA L4 en FP32 con batch 16.
- GPU recomendadas: NVIDIA L4 (runtime de evaluacion documentado); por tamano del repositorio (0,2 GB) es probable que quepa en GPU de consumo, aunque no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no confirmado; el tamano de pesos y la resolucion de entrada (928 px) sugieren que es viable en GPUs consumer modernas, pero no hay dato oficial.
- Opciones de despliegue: Ultralytics 8.4.210 con `huggingface_hub` para descarga de pesos; exportacion a otros runtimes via Ultralytics (no documentada para este checkpoint).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia interna de la misma familia, el autor menciona un reentrenamiento en A100 distinto de este checkpoint historico, pero no se aportan metricas de ese reentrenamiento ni de otros detectores de incendio.

| Modelo | Parametros | Contexto | mAP50-95 (FASDD_CV filtrado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo11m-fire-smoke-histrical-first | no disponible (YOLO11m) | no aplica | 46,79 % | AGPL-3.0 | Hugging Face |
| Reentrenamiento A100 (mismo autor) | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros detectores de incendio | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo puede fallar o generar falsas alertas ante humo tenue o lejano, incendios pequenos, deslumbramientos, nubes, niebla, vapor y camaras no familiares.
- El benchmark no establece la fiabilidad de alerta en vivo, las tasas de falsa alarma en eventos reales ni el origen geografico de las detecciones.
- No debe utilizarse como unico sistema para decisiones de emergencia.
- El 5,98 por ciento de imagenes negativas presentan al menos una deteccion a confianza 0,25, lo que indica un riesgo de falsos positivos no despreciable.
- La licencia AGPL-3.0 impone obligaciones de copyleft para uso comercial y distribucion; las imagenes de entrenamiento y evaluacion conservan sus propios terminos de origen.
- El modelo es un checkpoint historico, no una copia identica del reentrenamiento en A100; las integraciones deben usar sus etiquetas originales de clase.
- El test filtrado excluye 2.095 identificadores solapados, pero pueden persistir escenas de linaje desconocido o casi duplicadas; no se garantiza independencia total.
- No se dispone de informacion sobre sesgos especificos, rendimiento multilingue (no aplica) ni latencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fireviewer/yolo11m-fire-smoke-histrical-first
- Dataset de entrenamiento: https://huggingface.co/datasets/fireviewer/fireviewer_fire_smoke_flame_v3_native
- Fuente oficial de FASDD_CV: https://doi.org/10.57760/sciencedb.j00104.00103
- Libreria Ultralytics: https://github.com/ultralytics/ultralytics
- Libreria huggingface_hub: https://github.com/huggingface/huggingface_hub
