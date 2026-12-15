# anan19990108/rio-detrv2-n-diorr-htp

## Resumen

RiO-DETRv2 Nano es un modelo de deteccion de objetos orientados (oriented object detection) especializado en imagenes aereas, desarrollado por el usuario anan19990108 a partir del checkpoint base RicePasteM/RiO-DETRv2. Detecta 20 categorias de objetos aereos del conjunto DIOR-R a una resolucion de entrada de 800 x 800. La ficha corresponde a la variante exportada y cuantizada para despliegue en ONNX, TFLite y QNN (Hexagon Tensor Processor de Qualcomm).

El modelo esta orientado a inferencia en el borde (edge), con artefactos preparados para CPU (ONNX Runtime), TFLite en CPU y en HTP, y un contexto QNN compilado para el chip QCS8550 con QAIRT 2.47. El repositorio ocupa 0,1 GB y contiene pesos en precision flotante (FP32) y una variante experimental con cuantizacion parcial W8A8 en el stem y las dos primeras etapas del backbone, manteniendo el resto en FP16 sobre HTP.

Es relevante para desarrolladores que necesitan deteccion orientada de objetos en plataformas embebidas o drones con aceleradores Qualcomm, donde el coste computacional y la latencia importan. El modelo se publica bajo licencia Apache-2.0 y hereda la arquitectura DETR con representacion de cajas orientadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR con deteccion orientada (RiO-DETRv2), backbone HGNetv2-Nano |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 800 x 800) |
| Tipos de cuantizacion | FP32, FP16 (HTP), W8A8 parcial en stem y dos primeras etapas del backbone |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (.bin) |

## Arquitectura y entrenamiento

El modelo sigue la familia DETRv2 adaptada a deteccion de objetos orientados (RiO-DETRv2), con backbone HGNetv2 en variante Nano. La salida son cajas orientadas (rotated bounding boxes) sobre 20 categorias del dataset DIOR-R, con resolucion de entrada de 800 x 800. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO; al tratarse de un modelo de vision, estas tecnicas no aplican de forma directa.

La innovacion tecnica destacable de esta ficha es el pipeline de exportacion y cuantizacion: se ofrecen artefactos ONNX FP32 para ORT CPU, TFLite FP32 de referencia, una variante TFLite experimental con cuantizacion parcial W8A8 (stem y dos primeras etapas del backbone) y un contexto QNN compilado para el HTP v73 del chip QCS8550 con QAIRT 2.47. El checkpoint original es `diorr/riov2_hgnetv2_n_diorr.pth` de RicePasteM/RiO-DETRv2, revision `5f578f57929aded1962ebf8c5584a4771461124f`.

## Capacidades

- Deteccion de objetos orientados en imagenes aereas con 20 categorias del conjunto DIOR-R.
- Salida de cajas orientadas (rotated bounding boxes) a resolucion de entrada 800 x 800.
- Inferencia en CPU mediante ONNX Runtime (FP32) y TFLite (FP32).
- Inferencia acelerada en Hexagon Tensor Processor (HTP) mediante TFLite (FP16) y QNN context.
- Variante experimental con cuantizacion parcial W8A8 para reducir latencia en HTP.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Deteccion de vehiculos y aeronaves en imagenes de satelite: el modelo devuelve cajas orientadas sobre 20 categorias de DIOR-R, adecuado para analisis de imagenes aereas con objetos de orientacion arbitraria.
- Vigilancia con drones en plataformas Qualcomm: el contexto QNN compilado para QCS8550 permite ejecutar la inferencia en el HTP del chip sin depender de GPU, con latencias p50 de aproximadamente 109 ms en la variante flotante.
- Procesado en el borde con CPU: la variante ONNX FP32 (16,71 MiB) y la TFLite FP32 (18,34 MiB) permiten desplegar el detector en dispositivos sin acelerador dedicado.
- Analisis de imagenes aereas en pipelines por lotes: la exportacion ONNX se integra en flujos de procesamiento con ONNX Runtime para clasificar y localizar objetos en grandes volumenes de imagenes.
- Prototipado de sistemas de teledeteccion: el modelo base RiO-DETRv2 y esta variante cuantizada sirven para validar detectores orientados antes de entrenar modelos propios sobre DIOR-R.
- Evaluacion comparativa de cuantizacion: la variante experimental W8A8 permite medir el compromiso entre latencia (103,361 ms p50 frente a 109,344 ms) y precision (mAP50-95 de 0,515765 frente a 0,530246).
- Integracion en aplicaciones moviles con TFLite: el grafo FP32 con soporte HTP FP16 facilita el despliegue en Android mediante el runtime de TFLite.

## Benchmarks y rendimiento

Resultados publicados en la model card para TFLite sobre HTP, mismas 50 imagenes de test de DIOR-R, tras 10 calentamientos. La precision se mide con rotated IoU y VOC07 11-point AP. La preparacion y el procesamiento en host quedan fuera de la medicion.

| Variante TFLite HTP | p50 / p95 (ms) | AP50 | AP75 | mAP50-95 |
|---|---|---|---|---|
| Referencia flotante | 109,344 / 110,331 | 0,837419 | 0,540777 | 0,530246 |
| Experimento INT8 parcial | 103,361 / 104,352 | 0,811873 | 0,457638 | 0,515765 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB y los artefactos individuales van de 16,71 MiB (ONNX FP32) a 32,06 MiB (contexto QNN).
- GPU recomendadas: no aplica de forma directa; el modelo esta orientado a CPU (ONNX Runtime, TFLite) y a aceleradores Qualcomm Hexagon (HTP v73 en QCS8550).
- Cabe en hardware consumer: si, en CPU y en dispositivos con TFLite; el contexto QNN requiere el chip QCS8550 con HTP v73 y QAIRT 2.47.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite (CPU y HTP), QNN context con wrapper ORT 1.24.4.
- Latencia estimada: p50 de 109,344 ms y p95 de 110,331 ms en la variante flotante sobre HTP; p50 de 103,361 ms y p95 de 104,352 ms en la variante INT8 parcial, medidas sobre 50 imagenes de test de DIOR-R.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RiO-DETRv2 Nano (esta ficha, DIOR-R) | no disponible | 800 x 800 | mAP50-95 0,530246 (TFLite HTP flotante) | Apache-2.0 | Hugging Face, formatos ONNX/TFLite/QNN |
| RicePasteM/RiO-DETRv2 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| Otros detectores orientados de DIOR-R | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en imagenes aereas de DIOR-R; su rendimiento fuera de ese dominio no esta documentado.
- La cuantizacion parcial W8A8 reduce la precision de forma apreciable: AP75 baja de 0,540777 a 0,457638 y mAP50-95 de 0,530246 a 0,515765, por lo que debe evaluarse antes de usarla en produccion.
- El contexto QNN esta compilado especificamente para el chip QCS8550 con HTP v73 y QAIRT 2.47; no es portable a otros aceleradores sin recompilacion.
- El wrapper ORT `context.onnx` debe mantenerse junto al fichero `context_qnn.bin`; su eliminacion rompe el despliegue.
- No se han documentado sesgos, riesgos de alucinacion ni limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio y la licencia del checkpoint base.
- El numero de parametros y el detalle del entrenamiento no estan disponibles, lo que limita la evaluacion de coste computacional teorico.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp
- Repositorio de artefactos ONNX/TFLite/QNN: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/RicePasteM/RiO-DETRv2
- Checkpoint base: https://huggingface.co/RicePasteM/RiO-DETRv2/blob/5f578f57929aded1962ebf8c5584a4771461124f/diorr/riov2_hgnetv2_n_diorr.pth
- Resultados completos: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado: https://huggingface.co/anan19990108/rio-detrv2-n-diorr-htp-onnx-tflite-qnn/blob/d47bcecfb98d38632688422ed4c1c599b8e15071/README.md
