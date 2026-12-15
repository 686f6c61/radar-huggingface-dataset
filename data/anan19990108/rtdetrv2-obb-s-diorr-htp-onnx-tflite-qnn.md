# anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn

## Resumen

RT-DETRv2 OBB Small — DIOR-R es una exportación multiformato del checkpoint `rtdetrv2_obb_hgnetv2_s_diorr.pth` de RicePasteM/RT-DETR-OBB, publicada por el usuario anan19990108. Implementa detección de objetos orientados (oriented bounding boxes) sobre imágenes aéreas de 800 × 800 píxeles, cubriendo 20 categorías del conjunto DIOR-R. El modelo se distribuye en ONNX (FP32), TFLite (referencia FP32 y una variante experimental con cuantización parcial W8A8) y un contexto QNN compilado para el HTP v73 del Qualcomm QCS8550 con QAIRT 2.47.

Su relevancia radica en que empaqueta un detector aéreo orientado en formatos listos para despliegue en dispositivos edge con aceleración NPU (HTP de Qualcomm), algo poco habitual en la familia RT-DETR. El repo ocupa 0,2 GB y las descargas públicas no requieren autenticación. La licencia es Apache-2.0, heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 con backbone HGNetv2-S y cabeza OBB (oriented bounding box) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 800 × 800) |
| Tipos de cuantizacion | FP32 (ONNX y TFLite referencia), W8A8 parcial (TFLite experimental: stem y dos primeras etapas del backbone), FP16 en HTP |
| Idiomas soportados | no aplica (detección de objetos; sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`) y wrapper ORT (`context.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura RT-DETRv2 (Real-Time DETR versión 2), un detector basado en transformer con decodificador DETR y backbone convolutional HGNetv2 en su variante Small. La cabeza está adaptada a detección orientada (OBB), de modo que predice cajas rotadas en lugar de rectángulos alineados a los ejes, lo que es adecuado para objetos aéreos con orientación arbitraria. La resolución de entrada es 800 × 800 y el conjunto de clases corresponde a las 20 categorías de DIOR-R.

No se proporcionan en la información disponible detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo etapas de ajuste con RLHF/DPO (no aplica en un detector). El checkpoint upstream fue entrenado por RicePasteM sobre DIOR-R; esta publicación se limita a exportar y cuantizar ese checkpoint para ONNX, TFLite y QNN/HTP. La variante TFLite experimental aplica cuantización W8A8 solo al stem y a las dos primeras etapas del backbone, manteniendo el resto en punto flotante sobre HTP.

## Capacidades

- Detección de objetos orientados (cajas rotadas) en imágenes aéreas de 800 × 800.
- Clasificación en 20 categorías del conjunto DIOR-R.
- Inferencia en CPU vía ONNX Runtime (modelo FP32 de 31,81 MiB).
- Inferencia en TFLite (referencia FP32 de 34,39 MiB y variante INT8 mixta de 35,24 MB).
- Ejecución acelerada en NPU Qualcomm HTP v73 (QCS8550) mediante contexto QNN de 45,08 MiB.
- Integración con ORT 1.24.4 mediante `context.onnx` acompañando al contexto QNN.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Detección de vehículos y aviones en imágenes satelitales: el modelo predice cajas orientadas, lo que permite estimar rumbo y orientación de objetos alargados en ortomosaicos de 800 × 800, algo que los detectores con cajas alineadas a ejes no capturan bien.
- Procesamiento en dron o cámara aérea embarcada: la variante QNN para QCS8550 HTP v73 permite ejecutar inferencia en un SoC Qualcomm sin GPU dedicada, con latencias p50/p95 de ~182 ms en el benchmark publicado.
- Análisis de imágenes de teledetección en servidor: el archivo ONNX FP32 se integra en pipelines existentes con ONNX Runtime en CPU, sin necesidad de GPU, para clasificar escenas DIOR-R.
- Aplicaciones móviles Android con TFLite: el archivo `model.tflite` de 34,39 MiB se carga con el intérprete TFLite estándar, facilitando prototipos en dispositivos con aceleración NNAPI o GPU.
- Monitorización de puertos y aeropuertos: las 20 clases de DIOR-R incluyen categorías de infraestructura y vehículos, útiles para conteo y localización orientada en imágenes de vigilancia aérea.
- Investigación en detección orientada: sirve como referencia reproducible (con SHA256SUMS y `evaluation/results.json`) para comparar cuantizaciones W8A8 parciales frente a FP32 en tareas OBB.
- Despliegue en edge con requisitos de tamaño: el repo completo ocupa 0,2 GB y los artefactos individuales rondan 30-45 MiB, lo que encaja en dispositivos con almacenamiento limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 50 imágenes de test de DIOR-R, inferencia TFLite `Invoke` en Linux HTP tras 10 warmups (preparación y procesamiento en host excluidos del tiempo; AP con IoU rotado y VOC07 11-point):

| Variante TFLite HTP | p50 / p95 (ms) | AP50 | AP75 | mAP50–95 |
|---|---|---|---|---|
| Referencia en punto flotante | 181,925 / 182,867 | 0,764652 | 0,529972 | 0,506660 |
| Experimento INT8 parcial | 178,625 / 179,808 | 0,754503 | 0,509203 | 0,491938 |

La cuantización parcial W8A8 reduce la latencia mediana en ~3,3 ms (≈1,8 %) a costa de ~1,5 puntos de mAP50–95.

## Requisitos de hardware

- VRAM/RAM: no se especifica; los artefactos pesan entre 31,81 MiB (ONNX FP32) y 45,08 MiB (contexto QNN), por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponibles; el modelo está orientado a CPU (ONNX Runtime) y a NPU Qualcomm HTP v73 (QCS8550), no a GPU de escritorio.
- Compatibilidad con GPU consumer: no se reporta soporte CUDA; el despliegue documentado es CPU, TFLite y HTP.
- Opciones de despliegue: ONNX Runtime (CPU, versión 1.24.4 para el wrapper QNN), intérprete TFLite, QAIRT 2.47 sobre Linux para QCS8550.
- Latencia y throughput: p50 ≈ 182 ms y p95 ≈ 183 ms por imagen en TFLite HTP (FP32) sobre 50 imágenes; no se reporta throughput agregado ni latencia en CPU.

## Comparativa con modelos similares

No se dispone de comparativas publicadas en la información proporcionada frente a otros detectores orientados (por ejemplo, variantes de YOLO-OBB o Faster R-CNN rotado). Los únicos datos comparativos disponibles son internos al propio repo (FP32 frente a INT8 parcial en TFLite HTP), recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre DIOR-R (20 clases); no generaliza a categorías fuera de ese conjunto sin reentrenamiento.
- Resolución de entrada fija de 800 × 800; imágenes de otra escala requieren redimensionado, con posible pérdida de objetos pequeños.
- La variante INT8 parcial es experimental y degrada la precisión (mAP50–95 de 0,5067 a 0,4919 en el benchmark).
- El contexto QNN está compilado específicamente para QCS8550 / HTP v73 con QAIRT 2.47; no es portable a otros SoC o versiones del SDK sin recompilación.
- El wrapper `context.onnx` debe mantenerse junto a `context_qnn.bin` y requiere ORT 1.24.4.
- No hay información sobre sesgos demográficos o geográficos del dataset DIOR-R ni sobre robustez ante condiciones atmosféricas adversas.
- Licencia Apache-2.0: permite uso comercial con atribución y conservación del NOTICE, pero el autor no ofrece garantías.
- No se publican métricas de calibración de confianza ni curvas precisión-recall completas más allá de los AP reportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/RicePasteM/RT-DETR-OBB
- Checkpoint upstream: https://huggingface.co/RicePasteM/RT-DETR-OBB/blob/f376e9dcedfb9a47a21ac71ef61ad99f8b545698/diorr/rtdetrv2_obb_hgnetv2_s_diorr.pth
- Configuración de entrada/salida y postprocesado: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/config.json
- Sumas SHA-256: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/SHA256SUMS
- Resultados completos de evaluación: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- Guía de despliegue en Linux HTP: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/examples/LINUX.md
- README con mediciones previas: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/5165a8b2274146034d750f76dc8339245cf30c3a/README.md
- Licencia: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/LICENSE
- Aviso legal: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/NOTICE
