# anan19990108/resnet10t-c3-int8-onnx-tflite-qnn

## Resumen
ResNet10t-c3 INT8 (ONNX / TFLite / QNN) es una versión cuantizada a 8 bits del modelo de clasificación de imágenes timm/resnet10t.c3_in1k, publicado por el usuario anan19990108. El modelo clasifica un recorte RGB de 224x224 píxeles en una de las 1.000 clases de ImageNet y se distribuye en tres formatos: ONNX, TFLite y un contexto nativo para el acelerador HTP de Qualcomm. La cuantización cubre tanto pesos como activaciones (W8A8) y el propio modelo incorpora la normalización, de modo que la entrada son bytes RGB sin procesar.

El interés de esta publicación radica en su orientación a despliegue en el borde: los tres artefactos ocupan en torno a 5,25-5,29 MiB, están probados en Linux aarch64 y el contexto QNN está validado sobre el chip QCS8550 con QAIRT 2.47.0. El autor documenta pérdidas de precisión inferiores a un punto porcentual frente al modelo FP32 en tres particiones de ImageNetV2, así como reducciones de latencia p95 del 23-30 % frente a una referencia reconstruida con la cuantización por defecto de Qualcomm AI Hub.

La ficha se basa únicamente en la información publicada en la model card y en los metadatos de Hugging Face; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (variante resnet10t, familia timm), red convolucional |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | INT8 con pesos y activaciones de 8 bits (W8A8) |
| Idiomas soportados | no disponible (clasificación de imágenes con etiquetas de ImageNet) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (5,25 MiB), TFLite (5,29 MiB), contexto QNN para HTP (5,29 MiB) |

## Arquitectura y entrenamiento
El modelo base es timm/resnet10t.c3_in1k, una ResNet de la familia "10t" con configuración de canales c3, preentrenada en ImageNet-1k. Esta publicación no entrena desde cero: parte del checkpoint original de timm y genera tres artefactos cuantizados de forma independiente a INT8.

La cuantización utiliza una calibración con un conjunto de 400 imágenes, según se describe en la comparativa de latencia frente a la referencia de Qualcomm AI Hub. El modelo cuantizado integra la normalización en el grafo y acepta bytes RGB crudos como entrada, en formato NCHW para ONNX y nativo, y NHWC con signo para TFLite. El contexto nativo está compilado para el HTP de QCS8550 en Linux aarch64 con QAIRT 2.47.0.260601114230. No se detalla la composición del dataset de entrenamiento ni si hubo etapas de ajuste fino adicionales.

## Capacidades
- Clasificación de imágenes en 1.000 clases de ImageNet a partir de un recorte RGB de 224x224.
- Inferencia en tres formatos: ONNX Runtime (CPU y EP de QNN en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y contexto nativo QNN para HTP.
- Preprocesamiento integrado: normalización incluida en el modelo y entrada en bytes RGB sin procesar.
- Salida con los cinco mejores identificadores de clase, etiquetas y probabilidades cuantizadas.
- Ejecución en el borde sobre Linux aarch64 y aceleración por DSP/HTP en QCS8550.
- No dispone de generación de texto, tool calling, capacidades de agente ni procesamiento multimodal más allá de la imagen de entrada.

## Casos de uso
- Clasificación de imágenes en dispositivos de borde: el modelo cabe en unos 5 MiB y puede ejecutarse en CPU o en el HTP de QCS8550, lo que permite clasificar capturas de cámara en tiempo real sin conexión a la nube.
- Pipelines de visión en tiempo real sobre Linux aarch64: con latencias p95 por debajo de 1 ms en ONNX y TFLite (excluyendo E/S de fichero y creación de contexto), es adecuado para procesar flujos de vídeo continuos en placas embebidas.
- Filtrado y etiquetado automático de imágenes en cámaras IP o dispositivos IoT: la entrada directa en bytes RGB y la normalización integrada simplifican el preprocesamiento en firmware con recursos limitados.
- Prototipado rápido con ONNX o TFLite en CPU: los artefactos son pequeños y se ejecutan con ONNX Runtime o LiteRT sin GPU, lo que facilita validar modelos de clasificación en portátiles y contenedores.
- Aceleración mediante el delegado QNN en Linux: el contexto nativo permite aprovechar el HTP de Qualcomm en aplicaciones de visión embebida con menor latencia que la ejecución en CPU.
- Componente de extracción de características o clasificación previa en pipelines mayores: al ser una ResNet cuantizada de bajo coste, puede actuar como primera etapa de filtrado antes de modelos más pesados.
- Evaluación comparativa de despliegue cuantizado: el autor publica métricas de precisión y latencia en tres particiones de ImageNetV2, lo que permite usar el paquete como referencia para comparar estrategias de cuantización en el borde.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles; las tres rutas cuantizadas dan los mismos resultados):

| Partición | Imágenes | FP32 Top-1 / Top-5 | ONNX / TFLite / Nativo Top-1 / Top-5 |
|---|---:|---|---|
| mf | 10.000 | 54,80 % / 77,77 % | 54,57 % / 77,33 % |
| disjoint | 3.902 | 63,51 % / 86,03 % | 63,76 % / 85,73 % |
| topimages-confirm | 3.869 | 74,83 % / 93,05 % | 74,41 % / 93,05 % |

Latencia p95 extremo a extremo en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0; incluye decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5; excluye E/S de fichero, carga y creación de contexto; 10 calentamientos y 500 imágenes por ejecución):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,158 | 0,808 | 30,3 % |
| tflite | 1,015 | 0,752 | 25,9 % |
| nativo | 2,564 | 1,960 | 23,6 % |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. No se midió la validación completa de ImageNet-1k.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño de los artefactos (5,25-5,29 MiB) sugiere un consumo de memoria muy bajo, apto para dispositivos embebidos.
- GPU recomendadas: el autor solo documenta compatibilidad con CPU (ONNX Runtime y LiteRT) y con el HTP de Qualcomm QCS8550 en Linux aarch64 con QAIRT 2.47.0.260601114230.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; el despliegue probado es en CPU y en el acelerador HTP de Qualcomm.
- Opciones de despliegue: ONNX Runtime (CPU y EP de QNN en Linux), LiteRT/TFLite (CPU y delegado QNN en Linux) y ejecución nativa con qnn-net-run sobre el HTP.
- Latencia y throughput: p95 de 0,808 ms (ONNX), 0,752 ms (TFLite) y 1,960 ms (nativo) en QCS8550 HTP, según la tabla de latencia; no se publica throughput en imágenes por segundo.
- Entorno de referencia: Python 3.12 en host Linux para los ejemplos; el paquete nativo requiere qnn-net-run, libQnnHtp.so y las bibliotecas de runtime/DSP correspondientes, suministradas por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anan19990108/resnet10t-c3-int8-onnx-tflite-qnn | no disponible | 224x224 RGB | ImageNetV2 mf: 54,57 % Top-1 | Apache-2.0 | Hugging Face (ONNX, TFLite, QNN) |
| timm/resnet10t.c3_in1k (FP32) | no disponible | 224x224 RGB | ImageNetV2 mf: 54,80 % Top-1 | Apache-2.0 | Hugging Face (safetensors) |
| Referencia Qualcomm AI Hub W8A8 | no disponible | 224x224 RGB | comprobada en 500 imágenes de diagnóstico (sin cifra publicada) | no disponible | reconstruida por el autor, no publicada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- La validación completa de ImageNet-1k no se ha medido; las cifras de precisión proceden de tres particiones de ImageNetV2 y de un conjunto de diagnóstico de 500 imágenes.
- El preprocesamiento empleado difiere de los benchmarks del publicador y del paper original, y el solapamiento con el preentrenamiento es desconocido, por lo que las cifras no son directamente comparables con las publicadas para el modelo base.
- La cuantización introduce pérdidas de precisión de hasta aproximadamente un punto porcentual en Top-1/Top-5 respecto a FP32.
- La comparativa de latencia frente a la referencia de Qualcomm AI Hub no aísla algoritmos de cuantización: compara artefactos desplegables con distintos presupuestos de optimización local.
- El contexto nativo QNN está validado únicamente para QCS8550 HTP en Linux aarch64 con QAIRT 2.47.0.260601114230; otras plataformas no están verificadas.
- La ejecución nativa requiere bibliotecas de runtime y DSP suministradas por separado (qnn-net-run, libQnnHtp.so), lo que añade dependencias externas al despliegue.
- El modelo está limitado a clasificación de imágenes en 1.000 clases de ImageNet; no cubre otras tareas de visión ni generación de texto.
- La licencia Apache-2.0 cubre el modelo, pero las etiquetas de WordNet tienen su propia licencia recogida en THIRD_PARTY_LICENSES.txt.
- No se han documentado sesgos ni riesgos de alucinación específicos más allá de los inherentes a un clasificador de ImageNet.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/resnet10t.c3_in1k
- Checkpoint original: https://huggingface.co/timm/resnet10t.c3_in1k/resolve/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/model.safetensors
- README del modelo base (commit fijado): https://huggingface.co/timm/resnet10t.c3_in1k/blob/fef8ff3dffd046f1951abf71d0a48ec16a7d52d3/README.md
- Descarga ONNX: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga contexto QNN: https://huggingface.co/anan19990108/resnet10t-c3-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
