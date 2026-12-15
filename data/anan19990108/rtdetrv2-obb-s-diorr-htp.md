# anan19990108/rtdetrv2-obb-s-diorr-htp

## Resumen

RT-DETRv2 OBB Small — DIOR-R es una exportación del modelo de detección de objetos orientados RT-DETRv2 en su variante Small, entrenado sobre el conjunto aéreo DIOR-R y publicado por el usuario anan19990108. El modelo detecta 20 categorías de objetos aéreos en imágenes de 800 × 800 píxeles y genera cajas delimitadoras orientadas (OBB), no cajas alineadas a los ejes, lo que lo hace adecuado para escenas aéreas donde los objetos aparecen rotados.

El paquete distribuye el checkpoint upstream `diorr/rtdetrv2_obb_hgnetv2_s_diorr.pth` de RicePasteM/RT-DETR-OBB convertido a tres formatos de despliegue: ONNX (FP32), TFLite (referencia FP32 y una variante experimental con cuantización mixta W8A8 en el stem y las dos primeras etapas del backbone) y un contexto QNN compilado para el HTP v73 del Qualcomm QCS8550 con QAIRT 2.47. La relevancia radica en que permite ejecutar detección orientada en dispositivos embebidos con acelerador NPU sin reentrenar, manteniendo la precisión del modelo original con una degradación controlada en la variante cuantizada.

El repositorio ocupa 0,2 GB y se publica bajo licencia Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETRv2 (transformer detector con backbone HGNetv2, variante Small) con cabeza OBB |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 800 × 800) |
| Tipos de cuantizacion | FP32 (ONNX, TFLite referencia), FP16 en HTP, W8A8 parcial en stem y dos primeras etapas del backbone (TFLite experimental) |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (.bin) con wrapper ORT (.onnx) |

## Arquitectura y entrenamiento

El modelo es un detector RT-DETRv2 en configuración Small con backbone HGNetv2, adaptado a detección de objetos orientados mediante una cabeza que predice cajas rotadas. El checkpoint upstream es `diorr/rtdetrv2_obb_hgnetv2_s_diorr.pth`, entrenado sobre DIOR-R, un conjunto de imágenes aéreas con 20 categorías de objetos anotados con cajas orientadas. La información disponible no detalla el número de tokens, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un detector).

La contribución de esta publicación es la conversión y el empaquetado para despliegue: exportación a ONNX FP32, a TFLite FP32 y a una variante TFLite experimental con cuantización W8A8 aplicada al stem y a las dos primeras etapas del backbone, dejando el resto de la red en coma flotante sobre el HTP. También se incluye un contexto QNN compilado para el QCS8550 (HTP v73, QAIRT 2.47) junto con un wrapper ONNX para ORT 1.24.4. La entrada es de 800 × 800 píxeles y la salida son detecciones orientadas con sus puntuaciones.

## Capacidades

- Detección de objetos orientados (OBB) en imágenes aéreas de 800 × 800 píxeles.
- Reconocimiento de 20 categorías de objetos del conjunto DIOR-R.
- Predicción de cajas delimitadoras rotadas, adecuada para objetos con orientación arbitraria.
- Ejecución en CPU mediante ONNX Runtime (build FP32) y en TFLite (referencia FP32).
- Aceleración en NPU Qualcomm HTP v73 (QCS8550) mediante el contexto QNN incluido.
- Variante experimental con cuantización parcial W8A8 para reducir coste computacional en HTP.
- No incluye capacidades de generación de texto, razonamiento, código, tool calling ni agentes.

## Casos de uso

- Detección de objetos en imágenes de satélite o dron: el modelo procesa imágenes aéreas de 800 × 800 y devuelve cajas orientadas, lo que permite localizar vehículos, barcos o aeronaves con su ángulo real de orientación en lugar de cajas alineadas.
- Despliegue en dispositivos embebidos con NPU Qualcomm: el contexto QNN compilado para el QCS8550 permite ejecutar la inferencia en el HTP v73 sin necesidad de conversión adicional, integrándose en pipelines de visión en borde.
- Prototipado rápido con ONNX Runtime: el archivo `model.onnx` en FP32 se ejecuta en CPU con ORT, útil para validar resultados y comparar con el checkpoint original antes de pasar a TFLite o QNN.
- Evaluación comparativa de cuantización: la variante TFLite con W8A8 parcial permite medir el impacto en precisión (mAP50–95 de 0,4919 frente a 0,5067 en FP32) y en latencia (p50 de 178,6 ms frente a 181,9 ms) sobre el mismo conjunto de 50 imágenes de test.
- Integración en aplicaciones móviles con TFLite: el archivo `model.tflite` de referencia en FP32 sirve como base para despliegue en Android o Linux embebido mediante el runtime TFLite.
- Análisis de imágenes aéreas en pipelines de teledetección: el modelo puede formar parte de un flujo de procesamiento por lotes que detecte y clasifique objetos orientados en ortofotos, con la salida en JSON generada por el script de ejemplo incluido.
- Benchmarking de aceleradores: los archivos y el script de evaluación permiten reproducir las mediciones de latencia y precisión publicadas en Linux HTP sobre las 50 imágenes de test de DIOR-R.

## Benchmarks y rendimiento

| TFLite HTP, 50 imágenes de test | p50 / p95 (ms) | AP50 | AP75 | mAP50–95 |
|---|---|---|---|---|
| Referencia en coma flotante | 181,925 / 182,867 | 0,764652 | 0,529972 | 0,506660 |
| Experimento INT8 parcial | 178,625 / 179,808 | 0,754503 | 0,509203 | 0,491938 |

Mediciones realizadas con `Invoke` de TFLite en Linux HTP sobre 50 imágenes de test de DIOR-R tras 10 calentamientos. La precisión se calcula con IoU rotada y AP VOC07 de 11 puntos. La preparación y el procesamiento en host quedan fuera de la medición de tiempos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ONNX FP32 ocupa 31,81 MiB y el TFLite de referencia 34,39 MiB, por lo que el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ORT) y a NPU Qualcomm HTP v73 (QCS8550).
- Cabe en GPU consumer: sí, por tamaño de pesos (decenas de MiB), aunque no se publican requisitos ni pruebas en GPU.
- Opciones de despliegue: ONNX Runtime (CPU, ORT 1.24.4 para el wrapper QNN), TFLite (CPU y HTP), QNN con QAIRT 2.47 sobre QCS8550.
- Latencia y throughput estimados: p50 de 181,9 ms y p95 de 182,9 ms en TFLite HTP con la referencia FP32; p50 de 178,6 ms y p95 de 179,8 ms con la variante INT8 parcial, sobre 50 imágenes de test.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia estructural, el modelo base es RicePasteM/RT-DETR-OBB (checkpoint `diorr/rtdetrv2_obb_hgnetv2_s_diorr.pth`), del que esta publicación es una exportación a ONNX, TFLite y QNN; no se incluyen métricas de otras alternativas de detección orientada para comparar.

## Limitaciones y advertencias

- El modelo está entrenado sobre DIOR-R (20 categorías aéreas); su rendimiento fuera de ese dominio no está documentado.
- La variante TFLite con cuantización W8A8 parcial reduce la precisión respecto a la referencia FP32 (mAP50–95 de 0,4919 frente a 0,5067), por lo que debe validarse antes de usarla en producción.
- El contexto QNN está compilado específicamente para el QCS8550 con HTP v73 y QAIRT 2.47; no es portable a otros aceleradores sin recompilación.
- El wrapper `context.onnx` debe mantenerse junto al archivo `context_qnn.bin` para que ORT 1.24.4 funcione correctamente.
- No se publican datos de sesgos, robustez ante condiciones de iluminación, oclusión o resoluciones distintas de 800 × 800.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los archivos LICENSE y NOTICE incluidos en el repositorio.
- El repositorio tiene 138 descargas y 0 likes en el momento de la consulta; se trata de una publicación reciente y poco validada por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp
- Repositorio de archivos (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/RicePasteM/RT-DETR-OBB
- Checkpoint upstream: https://huggingface.co/RicePasteM/RT-DETR-OBB/blob/f376e9dcedfb9a47a21ac71ef61ad99f8b545698/diorr/rtdetrv2_obb_hgnetv2_s_diorr.pth
- Resultados de evaluación: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado: https://huggingface.co/anan19990108/rtdetrv2-obb-s-diorr-htp-onnx-tflite-qnn/blob/5165a8b2274146034d750f76dc8339245cf30c3a/README.md
