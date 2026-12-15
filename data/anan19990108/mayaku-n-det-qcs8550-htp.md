# anan19990108/mayaku-n-det-qcs8550-htp

## Resumen

Mayaku Nano Detection es un modelo de deteccion de objetos de tipo "nano" empaquetado por el usuario anan19990108 a partir del checkpoint `mayaku-n-det.pth` del zoo de modelos de Datamarkin Mayaku. Detecta 365 categorias del conjunto Objects365 a partir de una entrada RGB de 640 × 640 y se distribuye en cuatro formatos: ONNX FP32, TFLite de referencia en FP16, TFLite INT8 (W8A8) y un contexto QNN precompilado para el HTP v73 del SoC Qualcomm QCS8550.

El interes de este paquete no esta en la arquitectura del detector en si (no se documenta en la model card), sino en su orientacion a despliegue en el borde: incluye artefactos listos para ejecutar con el delegado QNN de TFLite sobre el acelerador HTP de un QCS8550 con QAIRT 2.47, ademas de una build INT8 para Linux aarch64. El preprocesado y la NMS se ejecutan en el host, no en el modelo.

Es relevante porque ejemplifica un flujo completo de cuantizacion y compilacion para aceleradores NPU de Qualcomm, con medidas publicadas de precision y latencia sobre un subconjunto de 100 imagenes de COCO val2017. La licencia es Apache-2.0 y el unico idioma declarado es ingles (aunque, al ser un detector, el idioma es practicamente irrelevante).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de objetos, entrada 640 × 640 RGB) |
| Parametros totales | no disponible (pesos ONNX FP32 de 21,10 MB; TFLite INT8 de 5,74 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TFLite de referencia), W8A8 INT8 (TFLite) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del detector (backbone, cuello, cabeza, si es anchor-free o basado en DETR, etc.), ni los datos de entrenamiento, el numero de tokens o imagenes, ni si hubo tecnicas de ajuste fino. Lo unico documentado es la tarea: deteccion de objetos en 365 categorias de Objects365 con entrada RGB de 640 × 640.

El empaquetado si aporta informacion tecnica concreta sobre el proceso de despliegue. Se parte del checkpoint `mayaku-n-det.pth` (revision `2026-11-03`, Apache-2.0) del zoo de Datamarkin Mayaku y se generan cuatro artefactos: ONNX FP32 (21,10 MB), TFLite de referencia con pesos FP16 e I/O FP32 (10,59 MB), TFLite INT8 W8A8 con I/O FP32 (5,74 MB) y un contexto QNN de 11,84 MB compilado para HTP v73 de QCS8550 con QAIRT 2.47. La cuantizacion W8A8 reduce el tamano del artefacto aproximadamente a la mitad respecto al TFLite FP16 y, segun las medidas publicadas, incluso mejora ligeramente la precision media. El preprocesado de imagen y la supresion no maxima (NMS) se ejecutan en el host, fuera del grafo.

## Capacidades

- Deteccion de objetos en 365 categorias de Objects365 sobre imagenes RGB de 640 × 640.
- Salida de cajas, puntuaciones y clases (el ejemplo ONNX escribe `detections.json` con boxes, scores y class IDs).
- Ejecucion en CPU via ONNX Runtime y en CPU via TFLite.
- Aceleracion en NPU Qualcomm HTP v73 (QCS8550) mediante el delegado QNN de TFLite.
- Ejecucion en Linux aarch64 con la build INT8 y en Android con los ejemplos en punto flotante.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni modo "thinking"; es un detector puro.
- No se documenta soporte multilingue ni procesamiento de texto.

## Casos de uso

- Vigilancia y analitica de video en camaras IP con SoC Qualcomm: el contexto QNN para HTP v73 permite ejecutar inferencia a unos 2,7 ms p50 por imagen en el acelerador, lo que deja margen para procesar varios flujos a 30 fps en un dispositivo de borde sin GPU dedicada.
- Robotica movil y drones con QCS8550: la deteccion de 365 categorias de Objects365 cubre objetos cotidianos, vehiculos, mobiliario y herramientas, adecuada para navegacion reactiva y evitacion de obstaculos con latencia de milisegundos.
- Control de calidad en linea de produccion: la build TFLite INT8 para Linux aarch64 se integra en cadenas de inspeccion visual sobre CPUs ARM, detectando piezas y defectos dentro de las categorias disponibles del modelo.
- Sistemas de conteo y aforo: el modelo puede contar personas y vehiculos en imagenes fijas o secuencias, con la NMS ejecutada en el host para ajustar umbrales sin recompilar el grafo.
- Aplicaciones Android de reconocimiento de escena: los ejemplos en punto flotante permiten prototipar rapidamente en Android antes de pasar al delegado QNN, reutilizando el mismo pipeline de preprocesado y postprocesado.
- Prototipado e investigacion en deteccion: el ONNX FP32 de 21 MB se ejecuta en CPU con ONNX Runtime, util como linea base reproducible para comparar tecnicas de cuantizacion o para generar pseudoetiquetas sobre datasets propios.
- Automatizacion de inventario y logistica: la deteccion de categorias Objects365 permite localizar cajas, palets y productos en imagenes de almacen, integrandose en pipelines de vision existentes mediante el fichero de detecciones JSON.

## Benchmarks y rendimiento

Medidas publicadas sobre el mismo subconjunto de 100 imagenes de COCO val2017, restringido a las 69 clases compartidas con Objects365, en Linux con TFLite sobre HTP (10 calentamientos):

| Variante | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Linea base en punto flotante | 0,3667 | 0,5022 | 0,3877 | 4,217 | 4,330 |
| INT8 completa | 0,3710 | 0,5137 | 0,3914 | 2,747 | 2,935 |

La cuantizacion INT8 mejora ligeramente las tres metricas de precision y reduce la latencia mediana de invocacion un 34,9 % (de 4,217 ms a 2,747 ms) y la p95 un 32,2 %. Los resultados archivados tambien cubren las rutas ONNX en punto flotante y nativa. No se publican resultados sobre el conjunto completo de Objects365 ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM: no aplica; es un modelo de borde que se ejecuta en CPU, NPU o GPU integrada. El artefacto mas grande (ONNX FP32) ocupa 21,10 MB en disco.
- NPU objetivo: Qualcomm QCS8550 con HTP v73 y QAIRT 2.47 (contexto QNN de 11,84 MB).
- CPU: cualquier CPU x86 o ARM para el ONNX FP32 con ONNX Runtime; Linux aarch64 con TFLite C 2.11.1 y delegado QNN para la build INT8.
- GPU dedicada: no requerida; no se documenta soporte CUDA ni TensorRT.
- Cabe en cualquier GPU de consumo, aunque no es su escenario de despliegue previsto.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite con delegado QNN (HTP), ejecucion nativa en Android para los ejemplos en punto flotante. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector.
- Latencia: 2,747 ms p50 y 2,935 ms p95 por invocacion en HTP con la build INT8; 4,217 ms p50 y 4,330 ms p95 en punto flotante, sobre 10 calentamientos. No se publica throughput agregado ni latencia en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros detectores en la informacion disponible. Como referencia de categoria, el modelo se situa en el segmento de detectores "nano" para borde (entrada 640 × 640, artefacto INT8 de 5,74 MB, 365 clases), pero no hay datos en la model card que permitan contrastar precision o latencia frente a alternativas como YOLO-nano, NanoDet o EfficientDet-Lite.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mayaku Nano Detection (este) | no disponible (5,74 MB INT8) | no aplica | AP 0,3710 en subconjunto de 100 imagenes COCO val2017 (69 clases) | Apache-2.0 | Hugging Face, ONNX/TFLite/QNN |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta la arquitectura, el dataset de entrenamiento ni el proceso de ajuste, lo que dificulta evaluar sesgos y generalizacion fuera de Objects365.
- Las metricas publicadas corresponden a un subconjunto de 100 imagenes de COCO val2017 y solo a las 69 clases compartidas con Objects365; no hay evaluacion sobre el conjunto completo de 365 clases ni sobre dominios distintos.
- Riesgo de alucinacion en el sentido de falsos positivos y confusiones entre clases cercanas, habitual en detectores entrenados con 365 categorias; no se publican curvas de precision-recall por clase.
- El preprocesado y la NMS se ejecutan en el host, por lo que el rendimiento extremo a extremo depende tambien de la CPU y del codigo de postprocesado.
- El contexto QNN esta compilado especificamente para QCS8550 HTP v73 con QAIRT 2.47; no es portable a otros SoC ni a otras versiones del runtime sin recompilacion.
- La build INT8 requiere TFLite C 2.11.1 con delegado QNN y Linux aarch64; el TFLite de referencia necesita el delegado QNN correspondiente para ejecutar en HTP.
- El idioma declarado es ingles, aunque en un detector de objetos el impacto practico es minimo.
- Licencia Apache-2.0: permite uso comercial con atribucion y conservacion del aviso de licencia; deben revisarse `NOTICE` y `THIRD_PARTY_LICENSES.txt` por las dependencias de terceros.
- El checkpoint original `mayaku-n-det.pth` no estaba disponible para descarga directa en el momento de la verificacion segun la propia model card; la reproducibilidad depende del manifiesto y del SHA-256 archivados en `evaluation/results.json`.
- El repositorio figura con 0,0 GB de tamano y 178 descargas, lo que sugiere un paquete pequeno y poco validado por la comunidad; no hay likes ni issues publicos que aporten evidencia adicional.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/mayaku-n-det-qcs8550-htp
- Repositorio de artefactos referenciado en la model card: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn
- Checkpoint ONNX FP32: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- TFLite de referencia: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN para QCS8550: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/resolve/main/qnn/qcs8550-android-qairt2.47/context_qnn.bin?download=true
- TFLite INT8: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/resolve/main/tflite/model_int8.tflite?download=true
- README detallado con resultados anteriores: https://huggingface.co/anan19990108/mayaku-n-det-htp-onnx-tflite-qnn/blob/05ea60ad7433b752ed7963f5e1ea756266ce9b01/README.md
- Zoo de modelos Datamarkin Mayaku: https://github.com/emrahnazif/mayaku#models
