# anan19990108/efficientdet-lite1-htp

## Resumen

EfficientDet-Lite1 384 es un modelo de deteccion de objetos derivado del checkpoint oficial EfficientDet-Lite1 de TensorFlow, empaquetado y verificado por el usuario anan19990108 en tres formatos: ONNX, TFLite y contexto nativo QNN para el acelerador HTP de Qualcomm. Detecta las 80 categorias de COCO sobre imagenes de entrada de 384 x 384 pixeles, con el preprocesado, la decodificacion de cajas y el NMS ejecutandose en el host.

El paquete es relevante para desarrolladores que despliegan vision por computador en dispositivos edge con SoC Qualcomm (en concreto QCS8550, HTP v73), ya que incluye un contexto QNN precompilado con QAIRT 2.47 y scripts de inferencia listos para usar. El modelo base EfficientDet-Lite1 es una variante compacta de la familia EfficientDet con backbone EfficientNet-Lite y cabeza BiFPN, pensada para inferencia en tiempo real en movil y edge.

La ficha se basa unicamente en la model card publicada y en los metadatos de Hugging Face; no hay informacion adicional sobre datos de entrenamiento, hiperparametros o arquitectura interna mas alla de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientDet-Lite1 (backbone EfficientNet-Lite + BiFPN + cabeza de deteccion), no disponible el detalle exacto de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384 x 384) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX, TFLite y contexto QNN; no se especifica el esquema de cuantizacion) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (17,85 MB), TFLite (6,08 MB), contexto QNN `context_qnn.bin` (12,20 MB) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en EfficientDet-Lite1, la variante ligera de EfficientDet orientada a dispositivos moviles. La entrada es una imagen RGB de 384 x 384 y la salida son cajas delimitadoras con puntuacion para las 80 clases de COCO. El pipeline de inferencia separa el trabajo del modelo (ejecutado en el runtime correspondiente: ONNX Runtime, TFLite o QNN HTP) del preprocesado de imagen, la decodificacion de cajas y el NMS, que corren en el host.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si hubo etapas de ajuste fino o tecnicas de optimizacion especificas. El autor indica que el checkpoint de origen es `1.tflite` de EfficientDet-Lite1 publicado en Kaggle Models (revision 1, licencia Apache-2.0), y que la verificacion de integridad se documenta mediante SHA-256 en `evaluation/results.json`.

## Capacidades

- Deteccion de objetos en imagenes para las 80 categorias de COCO.
- Entrada fija de 384 x 384 pixeles.
- Ejecucion en CPU mediante ONNX Runtime y TFLite.
- Ejecucion acelerada en el HTP de Qualcomm mediante QNN delegate (TFLite) y QNN EP (ONNX Runtime), ademas de un contexto QNN nativo precompilado.
- Salida con IDs de categoria COCO, puntuaciones y cajas en formato `[x, y, width, height]` referidas a la imagen original.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Deteccion de objetos en tiempo real en movil o dispositivo edge con SoC Qualcomm: el contexto QNN precompilado para QCS8550 HTP v73 permite ejecutar la inferencia en el acelerador con latencias de red p50 de 2,562 ms y p95 de 6,315 ms en TFLite `Invoke`, lo que lo hace adecuado para camaras en directo o aplicaciones de realidad aumentada.
- Analisis de imagenes en aplicaciones Android con QAIRT 2.47: el paquete incluye el `context_qnn.bin` listo para cargar en el HTP, evitando recompilar el grafo en el dispositivo.
- Pipelines de servidor con ONNX Runtime: el archivo `model.onnx` (17,85 MB) se puede servir con ONNX Runtime CPU o con el QNN Execution Provider en equipos con acelerador Qualcomm.
- Prototipado rapido en escritorio: el ejemplo `examples/infer.py --runtime tflite-cpu` permite ejecutar deteccion sobre una imagen local sin dependencias de GPU.
- Vision embebida en robots o drones con presupuesto de computo reducido: el modelo TFLite ocupa 6,08 MB y la inferencia en HTP deja la CPU libre para el resto del pipeline.
- Clasificacion y conteo de objetos en escenas controladas (retail, almacenes, control de aforo): el modelo detecta las clases COCO estandar y devuelve cajas en coordenadas de la imagen original, lo que simplifica la integracion con logica de negocio.
- Evaluacion comparativa de runtimes: el repositorio incluye resultados de precision y latencia para TFLite CPU, TFLite + QNN delegate, ONNX Runtime QNN EP y QNN nativo, util para decidir el backend de despliegue.

## Benchmarks y rendimiento

| Runtime y conjunto COCO val2017 | bbox AP | AP50 |
|---|---|---|
| TFLite CPU original, 5.000 imagenes | 0,302 | 0,471 |
| TFLite + QNN delegate HTP, 100 imagenes fijas | 0,347 | 0,539 |
| ONNX Runtime QNN EP HTP, 100 imagenes fijas | 0,356 | 0,544 |
| Contexto QNN nativo HTP, 100 imagenes fijas | 0,356 | 0,544 |

El subconjunto de 100 imagenes para HTP corresponde a los primeros 100 IDs de COCO val2017. La latencia de red en Android HTP fue de p50/p95 = 2,562 / 6,315 ms para TFLite `Invoke` con un warmup por inicializacion, y de 8,104 / 20,739 ms para ONNX `Session.Run` tras 10 warmups. La estimacion del log nativo es provisional segun el autor.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo es de vision y se ejecuta en CPU o en el HTP de Qualcomm. El archivo TFLite ocupa 6,08 MB, el ONNX 17,85 MB y el contexto QNN 12,20 MB.
- GPU recomendadas: no disponible; el autor no documenta ejecucion en GPU NVIDIA o AMD. El objetivo principal es el HTP de Qualcomm (QCS8550, HTP v73) y CPU.
- Cabe en GPU consumer: no hay datos publicados al respecto; el modelo es lo bastante pequeno como para caber en cualquier GPU consumer, pero no se ha verificado ni documentado.
- Opciones de despliegue: ONNX Runtime (CPU y QNN EP), TFLite (CPU y QNN delegate), QNN nativo con QAIRT 2.47 en Android.
- Latencia y throughput: en HTP de QCS8550, p50/p95 de 2,562 / 6,315 ms (TFLite + QNN delegate) y 8,104 / 20,739 ms (ONNX Runtime QNN EP). No se publican cifras de throughput ni latencias en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EfficientDet-Lite1 384 (este paquete) | no disponible | 384 x 384 | no aplica | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| EfficientDet-Lite1 original (Kaggle Models) | no disponible | 384 x 384 | no aplica | Apache-2.0 | Kaggle Models, TFLite |
| EfficientDet-Lite0 | no disponible | 320 x 320 | no aplica | Apache-2.0 | Kaggle Models, TFLite |
| EfficientDet-Lite2 | no disponible | 448 x 448 | no aplica | Apache-2.0 | Kaggle Models, TFLite |

No se dispone de datos de parametros ni de precision para los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, entrada y licencia.

## Limitaciones y advertencias

- Solo detecta las 80 clases de COCO; no cubre categorias fuera de ese conjunto sin reentrenamiento.
- La resolucion de entrada esta fija en 384 x 384; objetos muy pequenos o escenas de alta resolucion pueden perder precision.
- El contexto QNN precompilado esta atado a QCS8550 HTP v73 y QAIRT 2.47; en otro hardware o version de QAIRT habra que recompilar.
- El subconjunto de evaluacion en HTP son solo 100 imagenes, por lo que las cifras de AP pueden no ser representativas del conjunto completo de COCO val2017.
- La estimacion de latencia del log nativo es provisional segun el propio autor.
- No se documentan sesgos conocidos del modelo base; al ser un detector COCO hereda los sesgos de ese dataset.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si puede producir detecciones falsas positivas con puntuaciones bajas, por lo que conviene aplicar umbrales de confianza.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantia; revisar `LICENSE` y `NOTICE` del repositorio.
- El tamano del repo en Hugging Face aparece como 0.0 GB, lo que sugiere que los archivos se referencian desde otro repositorio (`anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn`); verificar la disponibilidad de los enlaces antes de integrar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/efficientdet-lite1-htp
- Repositorio con los archivos: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn
- Checkpoint original en Kaggle Models: https://www.kaggle.com/models/tensorflow/efficientdet/TfLite/lite1-detection-default/1
- Resultados de evaluacion: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/665f06f8bae7223df07fc2b80b1c03ad22e56b31/README.md
- Licencia: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/main/LICENSE
- Aviso legal: https://huggingface.co/anan19990108/efficientdet-lite1-htp-onnx-tflite-qnn/blob/main/NOTICE
