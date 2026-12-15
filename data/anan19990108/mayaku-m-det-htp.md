# anan19990108/mayaku-m-det-htp

## Resumen

Mayaku Medium Detection (empaquetado como `anan19990108/mayaku-m-det-htp`) es un modelo de deteccion de objetos que identifica 365 categorias del conjunto Objects365 a partir de imagenes RGB de 640 × 640 píxeles. Lo publica el usuario `anan19990108` en Hugging Face, y el checkpoint original (`mayaku-m-det.pth`) procede del zoo de modelos de Datamarkin Mayaku, con licencia Apache-2.0. El repositorio no distribuye el modelo en formato de pesos de red neuronal convencional (safetensors o PyTorch), sino en formatos orientados al despliegue en dispositivos: ONNX FP32, TFLite (referencia en coma flotante e INT8 W8A8) y un contexto QNN compilado para el HTP del SoC Qualcomm QCS8550.

La relevancia de este paquete radica en que ofrece una ruta de despliegue completa para inferencia en el borde (edge), con cuantizacion W8A8 y aceleracion por el Hexagon Tensor Processor (HTP) de Qualcomm. El preprocesado y el NMS se ejecutan en el host, no dentro del grafo, lo que simplifica la integracion en pipelines de deteccion existentes. El repositorio ocupa 0,4 GB e incluye scripts de ejemplo, manifiestos de checksums y resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (familia no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32 (ONNX y TFLite de referencia), W8A8 INT8 (TFLite), contexto QNN compilado para HTP |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context (`context_qnn.bin`) |
| Entrada | Imagen RGB 640 × 640 |
| Categorias | 365 (Objects365) |
| Tamano del repo | 0,4 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del detector (backbone, cuello y cabeza), por lo que este dato queda como no disponible. Se sabe que es un detector de una etapa que produce cajas, puntuaciones y clases, y que el preprocesado y el NMS se realizan en el host, fuera del grafo del modelo. El checkpoint original es `mayaku-m-det.pth`, revision `2026-11-04`, del zoo de modelos de Datamarkin Mayaku.

No se documentan en la informacion disponible el numero de tokens ni el dataset de entrenamiento, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un detector de objetos). La innovacion tecnica destacable es el empaquetado multi-runtime: el mismo modelo se distribuye en ONNX FP32 para CPU, TFLite de referencia en coma flotante, TFLite INT8 W8A8 para Linux aarch64 con el delegado QNN, y un contexto QNN precompilado para el HTP v73 del QCS8550 con QAIRT 2.47.

## Capacidades

- Deteccion de objetos en 365 categorias de Objects365 sobre imagenes RGB de 640 × 640.
- Salida de cajas delimitadoras, puntuaciones de confianza e identificadores de clase.
- Inferencia en CPU mediante ONNX Runtime (FP32) y en dispositivos con acelerador Qualcomm HTP (QNN / TFLite INT8).
- Ejecucion en Linux aarch64 y Android con el delegado QNN.
- Cuantizacion W8A8 con entradas y salidas en FP32.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en dispositivos moviles Android con SoC Qualcomm: el contexto QNN compilado para el HTP v73 del QCS8550 permite ejecutar la inferencia en el acelerador dedicado, reduciendo el consumo frente a la ejecucion en CPU.
- Vigilancia y analitica de video en el borde: el modelo procesa fotogramas de 640 × 640 con latencia de invocacion de aproximadamente 5 ms en INT8 sobre el HTP, lo que lo hace adecuado para pipelines de video en tiempo real en hardware embebido.
- Automatizacion industrial y control de calidad: la deteccion de 365 categorias permite reconocer componentes, defectos o materiales en lineas de produccion, con el modelo desplegado en Linux aarch64 y el delegado QNN.
- Sistemas de conteo y clasificacion de inventario: la salida de cajas, puntuaciones y clases se integra directamente en pipelines de conteo y registro, con el NMS ejecutandose en el host.
- Prototipado rapido en CPU: la variante ONNX FP32 de 130,35 MB permite validar el pipeline de deteccion en un portatil o servidor sin acelerador antes de pasar al despliegue en el borde.
- Investigacion y evaluacion de cuantizacion: el paquete incluye resultados comparativos entre la linea base en coma flotante y la version INT8 sobre un subconjunto de 100 imagenes de COCO val2017, util para estudiar el impacto de la cuantizacion W8A8 en la precision.

## Benchmarks y rendimiento

Resultados publicados sobre un subconjunto de 100 imagenes de COCO val2017, restringido a las 69 clases compartidas con Objects365, medidos en el HTP de Linux con TFLite (10 calentamientos):

| Variante | AP | AP50 | AP75 | Invoke p50 (ms) | Invoke p95 (ms) |
|---|---|---|---|---|---|
| Linea base en coma flotante | 0,4498 | 0,6172 | 0,4804 | 13,494 | 13,834 |
| Full INT8 (W8A8) | 0,4517 | 0,6176 | 0,4827 | 5,063 | 5,136 |

La version INT8 mantiene la precision (AP ligeramente superior en este subconjunto) y reduce la latencia de invocacion de aproximadamente 13,5 ms a 5,1 ms, es decir, un factor de mejora de alrededor de 2,7×. El repositorio incluye mediciones adicionales para las rutas ONNX en coma flotante y nativa en `evaluation/results.json`.

## Requisitos de hardware

- Inferencia en CPU: la variante ONNX FP32 (130,35 MB) funciona con ONNX Runtime en CPU, sin requisitos de VRAM.
- Inferencia en el borde: la variante TFLite INT8 (33,68 MB) y el contexto QNN (66,84 MB) estan pensados para el HTP v73 del Qualcomm QCS8550, con QAIRT 2.47.0.260601 y TFLite C 2.11.1 con el delegado QNN.
- No se requieren GPU de datacenter (A100, H100) ni GPU de consumo (RTX 4090); el modelo esta orientado a dispositivos con acelerador Qualcomm.
- Opciones de despliegue: ONNX Runtime (CPU), TFLite con delegado QNN (Linux aarch64 y Android), y ejecucion nativa mediante QNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia medida en el HTP: p50 de 5,063 ms y p95 de 5,136 ms con INT8; p50 de 13,494 ms y p95 de 13,834 ms con la linea base en coma flotante.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, se trata de un detector de objetos de una etapa para Objects365 orientado al borde, pero la model card no incluye datos de parametros ni comparaciones con otros detectores (por ejemplo, variantes de YOLO o RT-DETR), por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- La model card no detalla la arquitectura interna ni el numero de parametros, lo que dificulta estimar costes de entrenamiento o ajuste fino.
- La evaluacion se limita a 100 imagenes de COCO val2017 y a las 69 clases compartidas con Objects365; no hay resultados sobre el conjunto completo de 365 categorias.
- El contexto QNN y la variante TFLite INT8 estan compilados especificamente para el HTP v73 del QCS8550 con QAIRT 2.47; no son portables a otros SoC o versiones de runtime sin recompilacion.
- El preprocesado y el NMS se ejecutan en el host, por lo que el rendimiento real depende tambien del coste de esas operaciones fuera del acelerador.
- La descarga directa original del checkpoint `mayaku-m-det.pth` no estaba disponible en el momento de la verificacion; la procedencia se apoya en el manifiesto archivado y en el checksum SHA-256.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica a un detector), pero no hay informacion sobre el equilibrio de clases del entrenamiento ni sobre el rendimiento en condiciones de baja iluminacion u oclusion.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de terceros listadas en `THIRD_PARTY_LICENSES.txt` y el archivo `NOTICE`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/mayaku-m-det-htp
- Repositorio de artefactos (ONNX / TFLite / QNN): https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn
- Modelo ONNX FP32: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Modelo TFLite de referencia: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/resolve/main/qnn/qcs8550-android-qairt2.47/context_qnn.bin?download=true
- Modelo TFLite INT8: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/resolve/main/tflite/model_int8.tflite?download=true
- Resultados de evaluacion: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado: https://huggingface.co/anan19990108/mayaku-m-det-htp-onnx-tflite-qnn/blob/e3d1eb542b50306b5160c9aeae7f478f506276f5/README.md
- Zoo de modelos Datamarkin Mayaku: https://github.com/emrahnazif/mayaku#models
