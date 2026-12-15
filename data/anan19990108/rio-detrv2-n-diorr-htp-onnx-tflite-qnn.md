# anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn

## Resumen

RiO-DETRv2 Nano es un modelo de detección de objetos orientados (oriented object detection) especializado en imágenes aéreas del conjunto DIOR-R, con 20 categorías y resolución de entrada de 800 × 800 píxeles. El checkpoint original (`diorr/riov2_hgnetv2_n_diorr.pth`) proviene del proyecto RicePasteM/RiO-DETRv2 y ha sido exportado y cuantizado por el usuario anan19990108 en formatos ONNX, TFLite y QNN para su despliegue en dispositivos con NPU Qualcomm Hexagon (HTP).

Esta ficha corresponde a la variante de despliegue en borde, no al modelo de entrenamiento original. El paquete incluye un modelo ONNX en FP32 para CPU con ONNX Runtime, un TFLite de referencia en FP32/FP16 para HTP, un TFLite experimental con cuantización parcial W8A8 en el stem y las dos primeras etapas del backbone, y un contexto QNN compilado para el SoC QCS8550 con QAIRT 2.47.

Su relevancia radica en que demuestra un flujo completo de conversión y cuantización de un detector DETR orientado a NPU de Qualcomm, con métricas medidas sobre el propio dispositivo (latencia p50/p95 y precisión AP con IoU rotado), lo que resulta útil para quien necesite desplegar detección aérea en hardware embebido con presupuesto de cómputo restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR v2 con backbone HGNetv2 (variante Nano), detección orientada |
| Parametros totales | no disponible (el fichero ONNX FP32 ocupa 16,71 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 800 × 800) |
| Tipos de cuantizacion | FP32 (ONNX y TFLite de referencia), FP16 en HTP, W8A8 parcial en stem y dos primeras etapas del backbone (TFLite experimental) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`) y wrapper ORT (`context.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la familia DETR v2 aplicada a detección de objetos orientados: un backbone convolucional HGNetv2 en tamaño Nano extrae características de la imagen de 800 × 800, y un decoder transformer produce las cajas orientadas (con ángulo) y las clases para las 20 categorías de DIOR-R. Al ser un DETR, la predicción es directa sin necesidad de anchors ni de supresión de no máximos posterior, lo que simplifica el postprocesado en dispositivos embebidos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO, ya que esta ficha describe una exportación cuantizada y no el proceso de entrenamiento del checkpoint original. La innovación técnica destacable de este paquete es la cuantización parcial: el stem y las dos primeras etapas del backbone se cuantizan a W8A8 mientras el resto de la red permanece en punto flotante sobre el HTP, lo que reduce el coste computacional con una pérdida de precisión medida y acotada.

## Capacidades

- Detección de objetos orientados (con ángulo) en imágenes aéreas de 800 × 800 píxeles.
- Clasificación en 20 categorías del conjunto DIOR-R.
- Inferencia en CPU mediante ONNX Runtime (modelo FP32).
- Inferencia en NPU Qualcomm Hexagon HTP mediante TFLite (FP16) o contexto QNN compilado.
- Ejecución en el SoC QCS8550 con QAIRT 2.47 (contexto QNN precompilado).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Inspección aérea con dron en borde: el modelo se ejecuta sobre el HTP de un SoC QCS8550 con latencias p50 de ~103–109 ms por imagen de 800 × 800, adecuado para detección en tiempo casi real a bordo sin enviar vídeo a la nube.
- Detección de vehículos y aviones en imágenes satelitales: las 20 categorías de DIOR-R cubren objetos aéreos típicos (aviones, barcos, vehículos, puentes, etc.) con cajas orientadas que se ajustan mejor a objetos alargados que las cajas axis-aligned.
- Monitorización de infraestructuras críticas: integración en pipelines de inspección periódica de puertos, aeropuertos o presas donde se requiere localizar objetos con orientación precisa.
- Prototipado en CPU: el fichero ONNX FP32 permite validar el pipeline completo de inferencia y postprocesado en un portátil antes de portar a NPU.
- Evaluación comparativa de cuantización: el par de ficheros TFLite (referencia FP16 y experimental W8A8 parcial) permite medir el impacto real de la cuantización en AP y latencia sobre el mismo hardware.
- Integración en sistemas de vigilancia con presupuesto energético: al ejecutarse en HTP de bajo consumo, encaja en dispositivos alimentados por batería que no pueden sostener una GPU.
- Benchmarking de despliegue en borde: útil como referencia reproducible para comparar frameworks (ORT, TFLite, QNN) sobre el mismo checkpoint.

## Benchmarks y rendimiento

Resultados medidos en Linux HTP con TFLite `Invoke` sobre 50 imágenes de test de DIOR-R tras 10 warmups. La precisión usa IoU rotado con AP VOC07 de 11 puntos. La preparación y el procesado en host quedan fuera del tiempo medido.

| Variante TFLite HTP | p50 / p95 (ms) | AP50 | AP75 | mAP50–95 |
|---|---|---|---|---|
| Referencia en punto flotante | 109,344 / 110,331 | 0,837419 | 0,540777 | 0,530246 |
| Experimento INT8 parcial | 103,361 / 104,352 | 0,811873 | 0,457638 | 0,515765 |

La cuantización parcial reduce la latencia p50 en torno a un 5,5 % y el mAP50–95 en unos 1,45 puntos, con una caída más pronunciada en AP75 (de 0,5408 a 0,4576), lo que indica que la cuantización afecta especialmente a la precisión de localización fina.

## Requisitos de hardware

- VRAM/tamaño en memoria: el ONNX FP32 ocupa 16,71 MiB; el TFLite de referencia 18,34 MiB; el TFLite INT8 parcial 18,96 MB; el contexto QNN 32,06 MiB. El repositorio completo ocupa 0,1 GB.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU (ORT) y a NPU Qualcomm Hexagon HTP v73 en QCS8550.
- Consumer GPU: no se documenta soporte GPU; por tamaño (menos de 20 MiB) cabría en cualquier GPU consumer, pero no hay datos de rendimiento en ese escenario.
- Opciones de despliegue: ONNX Runtime 1.24.4 (con wrapper `context.onnx`), TFLite (referencia y experimental), QNN/QAIRT 2.47 en QCS8550 Linux.
- Latencia: p50 de 109,344 ms (FP16) y 103,361 ms (INT8 parcial) en HTP; p95 de 110,331 ms y 104,352 ms respectivamente. No se reporta throughput en CPU ni en GPU.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros detectores orientados (por ejemplo, variantes de Oriented R-CNN, ReDet o RoI Transformer) ni con otros tamaños de la familia RiO-DETRv2. Los únicos datos comparativos disponibles son internos al propio paquete: la variante FP16 frente a la variante INT8 parcial, recogidos en la sección de benchmarks.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para las 20 categorías de DIOR-R y para imágenes aéreas de 800 × 800; su rendimiento fuera de ese dominio no está documentado.
- La variante TFLite INT8 parcial es experimental según el propio autor, con caída notable en AP75; no debería usarse en producción sin validación propia.
- El contexto QNN está compilado para un SoC concreto (QCS8550, HTP v73, QAIRT 2.47); no es portable a otros chips sin recompilación.
- El wrapper `context.onnx` debe mantenerse junto a `context_qnn.bin`; su tamaño reportado es 0,00 MiB, lo que sugiere que es un fichero de enlace o metadatos.
- No hay información sobre sesgos del modelo, idiomas ni robustez frente a condiciones de imagen distintas de las de DIOR-R.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio por si el checkpoint upstream añade condiciones.
- Riesgo de alucinación en el sentido de falsos positivos o detecciones espurias en escenas fuera de distribución; no se reportan métricas de ese escenario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/RicePasteM/RiO-DETRv2
- Checkpoint upstream: https://huggingface.co/RicePasteM/RiO-DETRv2/blob/5f578f57929aded1962ebf8c5584a4771461124f/diorr/riov2_hgnetv2_n_diorr.pth
- Resultados completos de evaluación: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado (revisión anterior): https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn/blob/d47bcecfb98d38632688422ed4c1c599b8e15071/README.md
