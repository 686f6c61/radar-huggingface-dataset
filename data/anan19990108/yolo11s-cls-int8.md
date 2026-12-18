# anan19990108/yolo11s-cls-int8

## Resumen

YOLO11s-cls-int8 es un paquete de clasificacion de imagenes derivado del checkpoint oficial de clasificacion YOLO11s de Ultralytics, publicado por el usuario anan19990108 en Hugging Face. El modelo clasifica recortes RGB de 224x224 en las 1.000 clases de ImageNet y se distribuye en tres formatos cuantizados a INT8: ONNX, TFLite y un contexto compilado para el backend QNN HTP de Qualcomm.

El paquete esta orientado a despliegue en dispositivos con aceleracion NPU de Qualcomm (SoC ID 603, arquitectura Linux AArch64), con ejemplos de inferencia en Python tanto para ONNX Runtime como para el delegado QNN de TFLite, ademas de un ejemplo nativo que ejecuta el contexto compilado. El autor reporta latencias p95 inferiores a 1 ms para el pipeline completo de decodificacion JPEG, recorte, empaquetado, inferencia y ranking en el hardware objetivo.

Su relevancia radica en que demuestra un flujo completo de cuantizacion PTQ (post-training quantization) con fidelidad respecto a FP32 (menos de un punto porcentual de diferencia en top-1 y top-5) y una receta de calibracion determinista reproducible mediante el ejemplo de reconstruccion incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (rama de clasificacion), red convolucional para clasificacion de imagenes |
| Parametros totales | no disponible (tamano de pesos INT8: 6,71 MiB ONNX, 6,70 MiB TFLite, 6,63 MiB context.bin) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones), sesgos y acumulacion en INT32 |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, TFLite, QNN context binario (Linux AArch64 HTP) |

## Arquitectura y entrenamiento

El modelo es una red convolucional de la familia YOLO11 en su variante "s" (small) adaptada a clasificacion de imagenes, derivada del checkpoint oficial `yolo11s-cls.pt` de Ultralytics (version 8.4.0). La entrada es un recorte RGB de 224x224 y la salida son 1.000 clases de ImageNet. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino adicionales.

El paquete aplica cuantizacion post-entrenamiento (PTQ) a INT8 con una receta de calibracion determinista documentada en el ejemplo de reconstruccion del repositorio. Las transformaciones del grafo y los hashes del checkpoint se registran en `config.json`. El autor menciona una "codificacion de atencion soportada" en la comparacion de latencias, lo que sugiere que el grafo incluye algun mecanismo de atencion propio de la arquitectura YOLO11, aunque no se detalla su implementacion. El contexto nativo se compila para QAIRT 2.47.0 sobre SoC Qualcomm ID 603.

## Capacidades

- Clasificacion de imagenes en 1.000 clases de ImageNet a partir de recortes RGB de 224x224.
- Inferencia cuantizada INT8 en tres runtimes: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN y QNN nativo sobre HTP.
- Ejecucion en CPU mediante el ejemplo Python incluido (imprime las cinco etiquetas y probabilidades mas altas).
- Preprocesamiento y ranking en host; solo la parte neuronal se ejecuta en la NPU.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking ni de capacidades de audio o vision mas alla de la clasificacion.

## Casos de uso

- Clasificacion en tiempo real en dispositivos moviles o embebidos con NPU Qualcomm: el modelo cabe en menos de 7 MiB en INT8 y el pipeline completo (JPEG a top-5) se ejecuta en menos de 1 ms p95 en el hardware de referencia, lo que permite procesar flujos de video a alta frecuencia.
- Etiquetado automatico de grandes volumenes de imagenes: con una fidelidad de menos de un punto porcentual frente a FP32 en top-1 y top-5, el modelo es adecuado para preetiquetar datasets antes de una revision humana.
- Moderacion o filtrado de contenido por categoria: las 1.000 clases de ImageNet cubren un rango amplio de objetos y escenas, util para descartar o enrutar imagenes en pipelines de ingestion.
- Sistemas de vision en el borde con presupuesto de memoria muy reducido: los 6,7 MiB de pesos permiten cargar el modelo junto a otros componentes en dispositivos con RAM limitada.
- Prototipado de pipelines de cuantizacion: el ejemplo de reconstruccion con receta de calibracion determinista y hashes sirve como referencia reproducible para equipos que quieran cuantizar sus propios checkpoints YOLO11.
- Clasificacion de recortes en aplicaciones de retail o inventario: el modelo acepta recortes de 224x224, formato habitual tras un detector de objetos, y su baja latencia permite encadenarlo a un detector sin cuello de botella.

## Benchmarks y rendimiento

Precision top-1 / top-5 sobre recortes RGB identicos, medidos el 2026-12-10. No son resultados oficiales de validacion de ImageNet y el solapamiento con el conjunto de entrenamiento es desconocido.

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 62,50% / 84,13% | 62,18% / 83,51% | 62,44% / 83,58% | 62,18% / 83,51% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 71,42% / 91,11% | 71,19% / 90,54% | 71,40% / 90,67% | 71,19% / 90,54% |
| ImageNetV2 TopImages (confirmacion disjunta final) | 3869 | 81,05% / 96,02% | 80,82% / 95,63% | 81,16% / 95,58% | 80,82% / 95,63% |

Latencia en Linux (mediciones emparejadas del 2026-12-10, mismo checkpoint, placa, entradas y afinidad de nucleos; orden ABBABAAB, diez calentamientos y 500 imagenes por ejecucion; mediana de cuatro mediciones p95 por brazo):

| Runtime | JPEG a top-5 p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 0,884 ms | 1,049 ms | 15,67% |
| TFLite QNN delegate | 0,798 ms | 0,881 ms | 9,38% |
| QNN nativo | 2,198 ms | 2,503 ms | 12,19% |

Los tiempos incluyen decodificacion JPEG en memoria, recorte, empaquetado, inferencia y ranking; excluyen lecturas de fichero y configuracion. No hay mediciones de consumo, temperatura ni memoria.

## Requisitos de hardware

- VRAM/RAM: los pesos INT8 ocupan entre 6,63 y 6,71 MiB; el consumo total de memoria no esta medido.
- GPU recomendadas: no disponible. El paquete esta orientado a NPU Qualcomm (SoC ID 603) y a CPU mediante ONNX Runtime o TFLite.
- Compatibilidad con GPU consumer: no disponible; no se documenta ejecucion en GPU NVIDIA o AMD.
- Despliegue: ONNX Runtime con QNN EP, LiteRT/TFLite con delegado QNN, QNN nativo (context.bin) sobre Linux AArch64 con QAIRT 2.47.0, y ejecucion en CPU con los ejemplos Python incluidos (Python 3.12).
- Latencia: 0,798 ms p95 (TFLite QNN), 0,884 ms p95 (ONNX QNN EP) y 2,198 ms p95 (QNN nativo) para el pipeline completo JPEG a top-5 en el hardware de referencia. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|---|
| YOLO11s-cls-int8 (este) | no disponible (6,7 MiB INT8) | 224x224 RGB | no aplica | AGPL-3.0 | ONNX, TFLite, QNN | Top-1 62,18% en ImageNetV2 MatchedFrequency (ONNX) |
| YOLO11s-cls oficial (FP32) | no disponible | 224x224 RGB | no aplica | AGPL-3.0 | PyTorch (.pt) | Top-1 62,50% en la misma evaluacion; referencia del paquete |
| MobileNetV3 / EfficientNet-Lite | no disponible | 224x224 RGB | no aplica | variable | TFLite, ONNX | Alternativas habituales de clasificacion movil; sin datos comparativos en la informacion disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a la referencia FP32 del propio autor.

## Limitaciones y advertencias

- Las metricas de precision se han medido sobre subconjuntos de ImageNetV2, no sobre la validacion oficial de ImageNet, y el solapamiento con el conjunto de entrenamiento es desconocido.
- El contexto nativo esta compilado para un SoC concreto (Qualcomm SoC ID 603) y QAIRT 2.47.0 sobre Linux AArch64; no es portable a otros chips sin recompilacion.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso en servicios en red puede requerir la publicacion del codigo fuente correspondiente. Ultralytics ofrece licencias comerciales alternativas.
- No se han publicado mediciones de consumo, temperatura ni memoria, lo que dificulta dimensionar despliegues en produccion.
- El modelo solo realiza clasificacion de imagenes en 1.000 clases; no detecta objetos, no segmenta y no genera texto.
- La cuantizacion INT8 introduce una perdida de hasta un punto porcentual en top-1 y top-5 frente a FP32 segun las evaluaciones del autor.
- No hay informacion sobre sesgos del modelo ni sobre el idioma o la procedencia de las etiquetas.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/yolo11s-cls-int8
- Repositorio del paquete (descargas): https://huggingface.co/anan19990108/yolo11s-cls-int8-onnx-tflite-qnn
- Checkpoint oficial YOLO11s-cls: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo11s-cls.pt
- Licencia Ultralytics: https://www.ultralytics.com/license
