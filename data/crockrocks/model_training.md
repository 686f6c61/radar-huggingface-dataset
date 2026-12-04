# crockrocks/model_training

## Resumen

`model_training` es un repositorio de entrenamiento y pesos publicados por el usuario crockrocks para construir detectores de objetos personalizados en tiempo real sobre cámaras IP (RTSP). No es un modelo de lenguaje: es un sistema reproducible que entrena y compara dos familias de detectores, RF-DETR (Roboflow, Apache-2.0) y Ultralytics YOLO26 (AGPL-3.0), sobre el mismo conjunto de datos, y exporta los pesos resultantes a ONNX para integrarlos en el pipeline `pai-vision/detect-pipeline`.

Los pesos incluidos en el repositorio son una demostración, no modelos de producción. Se han entrenado sobre un sustituto de Open Images V7 con cinco clases cotidianas (botella, teléfono móvil, bolso, lata y caja) y unas 50 imágenes por clase, degradadas para simular la calidad de un flujo RTSP. El objetivo declarado es mostrar el flujo completo de extremo a extremo: captura, autolabelado, revisión en CVAT, entrenamiento, evaluación, exportación y despliegue.

La relevancia práctica está en la comparativa honesta que publica entre ambas familias en un escenario de pocos datos y cámaras de vigilancia: RF-DETR-S alcanza 0,705 mAP50-95 en cámaras de test reservadas frente a 0,533 de YOLO26s con backbone congelado, con la diferencia de licencia (Apache-2.0 frente a AGPL-3.0) como factor decisivo para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores de objetos: RF-DETR-S (transformer DETR) y YOLO26s (CNN, Ultralytics) |
| Parametros totales | RF-DETR-S: 32 M; YOLO26s: 9,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | Exportacion ONNX (FP32); no se documentan cuantizaciones INT8/FP16 en el repo |
| Idiomas soportados | no disponible (modelo de vision, sin etiquetas de idioma) |
| Licencia | Mixta: pesos RF-DETR Apache-2.0; pesos YOLO26 AGPL-3.0; imagenes demo CC BY 2.0 |
| Formato de pesos | `.pth` (RF-DETR), `.pt` (YOLO26), `.onnx` con `.labels.json` |
| Entrada | RF-DETR-S: 512 px; YOLO26s: 960 px (variante ONNX 640 px para camaras 720p) |
| Clases demo | bottle, mobile_phone, handbag, tin_can, box (ids 0-4) |
| Libreria | ultralytics 8.4.164; rfdetr 1.12.1 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El repositorio entrena dos familias sobre los mismos datos. RF-DETR-S es un detector basado en transformer (familia DETR) con 32 M de parámetros, licencia Apache-2.0 y un AP50:95 de 60,2 en RF100-VL; YOLO26s es una CNN de 9,4 M de parámetros con 57,0 en la misma métrica y latencia TensorRT FP16 de 2,6 ms en T4 frente a 3,5 ms de RF-DETR-S. La estrategia recomendada es el fine-tuning completo de la red preentrenada en COCO, sustituyendo solo la cabeza de clases; el congelamiento del backbone se plantea como experimento (`--freeze-sweep 0 10`) y no como opción por defecto, porque por debajo de 3-10k imágenes los pesos preentrenados ganan con margen amplio.

El flujo de datos es: captura desde RTSP, extracción de fotogramas, autolabelado preliminar, revisión manual en CVAT, preparación del dataset, entrenamiento de ambos modelos, evaluación sobre escenas reservadas, exportación a ONNX con verificación y despliegue en `detect-pipeline`, con un bucle de reentrenamiento que reinyecta fotogramas difíciles (`infer_stream --harvest`). El conjunto demo usa Open Images V7 (CC BY 2.0) degradado para simular calidad de cámara, con unas 50 imágenes por clase y cinco clases. El conjunto de test son 66 imágenes y 124 cajas de dos pseudo-cámaras reservadas, por lo que el autor advierte que diferencias de pocos puntos son ruido.

## Capacidades

- Detección de objetos en tiempo real sobre flujos RTSP de cámaras IP, con seguimiento integrado en `scripts/infer_stream.py`.
- Detección de objetos pequeños y personalizados mediante fine-tuning de las cinco clases demo o de clases propias definidas en `configs/classes.yaml`.
- Comparación automatizada de dos familias de detectores sobre el mismo dataset, con métricas, curvas, matrices de confusión y configuraciones de entrenamiento por run.
- Exportación a ONNX con fichero de etiquetas (`.labels.json`) para su integración en pipelines de inferencia externos.
- Flujo few-shot: entrenamiento viable con decenas de imágenes por clase gracias al uso de pesos preentrenados.
- Bucle de mejora continua: recolección de fotogramas difíciles desde el stream, revisión y reentrenamiento.
- Autolabelado preliminar y revisión en CVAT como parte del pipeline.
- No soporta texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un sistema de visión por computador.

## Casos de uso

- Vigilancia de activos en plantas industriales: detectar bidones, abrazaderas metálicas o bombonas de gas en cámaras IP fijas, usando el flujo RTSP documentado y reentrenando con imágenes del propio emplazamiento.
- Control de inventario en almacenes: las clases demo (caja, lata, botella) sirven de punto de partida para contar existencias en estanterías mediante el detector ONNX integrado en `detect-pipeline`.
- Monitorización de seguridad en comercios: detección de bolsos o teléfonos móviles como demostración de la cadena completa, sustituyendo las clases por las del negocio.
- Prototipado rápido de detectores personalizados: con unas 50 imágenes por clase y pesos preentrenados, el pipeline permite validar la viabilidad de una detección antes de invertir en anotación masiva.
- Evaluación comparativa de arquitecturas para un caso concreto: el repositorio incluye tablas de comparación y barridos de tamaño de entrada que permiten decidir entre RF-DETR y YOLO26 según licencia, latencia y precisión en el hardware objetivo.
- Despliegue en dispositivos con restricciones de cómputo: la variante ONNX de YOLO26s a 640 px está pensada para cámaras de 720p y ofrece la latencia más baja de las dos familias en GPU T4.
- Integración en pipelines de videoanalítica existentes: el formato ONNX con etiquetas facilita conectar el detector con sistemas de gestión de eventos o alertas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre cámaras de test reservadas (66 imágenes, 124 cajas):

| Modelo | Entrada | mAP50-95 (cámaras reservadas) | Licencia |
|---|---|---|---|
| RF-DETR-S fine-tune | 512 | 0,705 | Apache-2.0 |
| RF-DETR-S ONNX (tiles full-frame) | 512 | 0,719 | Apache-2.0 |
| YOLO26s, backbone congelado | 960 | 0,533 | AGPL-3.0 |
| YOLO26s ONNX a 640 (recomendado para 720p) | 640 | 0,487 | AGPL-3.0 |
| YOLO26s ONNX a 960 (tamano de entrenamiento) | 960 | 0,410 | AGPL-3.0 |
| YOLO26s fine-tune completo | 960 | 0,419 | AGPL-3.0 |

Datos comparativos de las familias citados en la model card:

| Métrica | YOLO26s | RF-DETR-S / M |
|---|---|---|
| Transferencia a nuevos datasets (RF100-VL AP50:95) | 57,0 | 60,2 / 61,2 |
| Latencia TensorRT FP16 en T4 | 2,6 ms | 3,5 / 4,4 ms |
| Parámetros | 9,4 M | 32 / 34 M |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño (9,4 M y 32 M de parámetros) ambos modelos caben holgadamente en cualquier GPU consumer con 4 GB o más en FP32/FP16.
- GPU recomendadas: el autor reporta latencias en NVIDIA T4; el entorno de entrenamiento documentado usa una AMD RX 9060 XT con ROCm. Cualquier GPU con soporte CUDA o ROCm moderna es suficiente para entrenamiento e inferencia.
- Cabe en GPU consumer: sí, ambos modelos son ligeros; no se documentan requisitos mínimos concretos.
- Opciones de despliegue: ONNX Runtime a través de `pai-vision/detect-pipeline`, scripts propios de inferencia sobre RTSP, librerías `ultralytics` y `rfdetr` para carga directa de pesos.
- Latencia y throughput: 2,6 ms por imagen para YOLO26s y 3,5 ms para RF-DETR-S en T4 con TensorRT FP16 según la comparativa de la model card; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Aspecto | RF-DETR-S (este repo) | YOLO26s (este repo) | Detectores COCO preentrenados genéricos |
|---|---|---|---|
| Parámetros | 32 M | 9,4 M | variable |
| mAP50-95 en test reservado | 0,705 | 0,533 | no disponible |
| RF100-VL AP50:95 | 60,2 | 57,0 | no disponible |
| Latencia T4 TensorRT FP16 | 3,5 ms | 2,6 ms | no disponible |
| Licencia | Apache-2.0 | AGPL-3.0 | según modelo |
| Formato de pesos | `.pth`, ONNX | `.pt`, ONNX | según modelo |
| Fine-tuning few-shot | sí | sí | sí |

## Limitaciones y advertencias

- Los pesos publicados son una demostración, no modelos de producción: el autor lo indica explícitamente. No deben usarse como detector de un emplazamiento real sin reentrenar.
- Los datos de entrenamiento son fotos de consumo de Open Images V7 con degradación simulada; no son vistas elevadas de CCTV y no etiquetan todas las instancias (algunas botellas y cajas quedan sin anotar).
- El conjunto de test es muy pequeño (66 imágenes, 124 cajas de dos pseudo-cámaras), por lo que diferencias de pocos puntos en mAP son ruido estadístico.
- Licencia mixta: los pesos derivados de YOLO26 son AGPL-3.0, lo que impone obligaciones de copyleft para uso en red y puede requerir licencia comercial de Ultralytics; los derivados de RF-DETR son Apache-2.0. Verificar `docs/LICENSES.md` antes de cualquier despliegue comercial.
- Riesgo de falsos positivos y negativos en clases visualmente similares (lata frente a botella, caja frente a bolso) inherente al entrenamiento con pocas muestras.
- No hay soporte de texto, razonamiento ni multilingüismo: cualquier expectativa de modelo generativo es inaplicable.
- El estado de reanudación de entrenamiento (checkpoints Lightning y pesos EMA duplicados) no está incluido en el repositorio.
- No se documentan sesgos demográficos ni de otro tipo más allá de los derivados del dataset de origen (Open Images V7).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/crockrocks/model_training
- Documentación de licencias: https://huggingface.co/crockrocks/model_training/blob/main/docs/LICENSES.md
- Guía del flujo RTSP: `docs/RTSP_WORKFLOW.md` dentro del repositorio
- Ejemplo trabajado con Open Images: `docs/DEMO_OPENIMAGES.md` dentro del repositorio
- Informe de investigación: `reports/Custom small object detector training.md` dentro del repositorio
- Pipeline de destino: `pai-vision/detect-pipeline` (referenciado en la model card)
- Librería RF-DETR: `pip install "rfdetr==1.12.1"`
- Librería Ultralytics: `pip install "ultralytics==8.4.164"`
