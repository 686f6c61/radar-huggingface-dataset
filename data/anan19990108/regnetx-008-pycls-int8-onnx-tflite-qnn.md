# anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn

## Resumen

RegNetX-008-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes `timm/regnetx_008.pycls_in1k`, publicada por el usuario anan19990108. El modelo original es una red neuronal convolucional de la familia RegNetX (arquitectura de diseño de espacios de búsqueda de redes, propuesta por Facebook AI Research) con aproximadamente 8 millones de parámetros, entrenada para clasificar recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet-1k.

La relevancia de esta publicación radica en que ofrece tres artefactos de despliegue cuantizados de forma independiente —ONNX, TFLite y un contexto nativo QNN para el acelerador HTP de Qualcomm— con pesos y activaciones de 8 bits, pensados para inferencia en el borde (edge) y en dispositivos con NPU/Hexagon. El autor reporta que la cuantización mantiene la precisión dentro de 1 punto porcentual respecto al modelo FP32 y reduce la latencia p95 entre un 21 % y un 28 % frente a una referencia reconstruida con la cuantización W8A8 por defecto de Qualcomm AI Hub.

El modelo está orientado exclusivamente a clasificación de imágenes: no es un modelo de lenguaje ni un modelo multimodal generativo. Su licencia es MIT y los archivos públicos no requieren inicio de sesión para su descarga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN RegNetX (familia RegNet, diseño de espacio de búsqueda) |
| Parametros totales | Aproximadamente 8 millones (modelo base `regnetx_008.pycls_in1k`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantizacion | INT8 (pesos y activaciones, W8A8) |
| Idiomas soportados | No aplica (clasificación de imágenes; etiquetas de ImageNet-1k en inglés) |
| Licencia | MIT |
| Formato de pesos | ONNX (7,24 MiB), TFLite (7,44 MiB), QNN context binario (8,06 MiB) |
| Entrada | RGB 224x224; NCHW para ONNX/nativo, NHWC con signo para TFLite |
| Clases de salida | 1.000 clases de ImageNet-1k |
| Normalización | Incluida en el modelo (entrada en bytes RGB crudos) |

## Arquitectura y entrenamiento

El modelo base es `timm/regnetx_008.pycls_in1k`, una red convolucional de la familia RegNetX. RegNetX se caracteriza por un diseño parametrizado de bloques residuales con anchos y profundidades derivados de un espacio de búsqueda cuantizado, lo que produce redes eficientes en parámetros y operaciones. La variante `008` es la más pequeña de la familia, con unos 8 millones de parámetros, y está entrenada sobre ImageNet-1k con el pipeline de `timm` (etiqueta `pycls_in1k`, derivada del proyecto Pycls de Facebook AI Research).

La versión publicada aquí no ha sido reentrenada: es una cuantización post-entrenamiento (PTQ) a INT8 de pesos y activaciones. El autor indica que la calibración se realizó con un conjunto de 400 imágenes y que la cuantización se ejecutó de forma independiente para cada formato de despliegue (ONNX, TFLite y QNN nativo). La normalización de la entrada está embebida en el grafo, de modo que el modelo acepta píxeles RGB en bruto en lugar de tensores flotantes normalizados. No se dispone de información sobre el número de tokens (no aplica), composición del dataset de calibración más allá del tamaño, ni sobre técnicas de ajuste fino o RLHF (no aplicables a un clasificador).

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1k a partir de recortes RGB de 224x224 píxeles.
- Inferencia cuantizada a INT8 con pesos y activaciones de 8 bits en los tres formatos publicados.
- Ejecución en CPU mediante ONNX Runtime y LiteRT (TFLite), y en el acelerador HTP de Qualcomm (QCS8550) mediante el runtime QNN.
- Entrada en bytes RGB crudos con normalización integrada en el modelo (contrato de tensor documentado en `config.json`).
- Salida con las cinco clases más probables, sus etiquetas y probabilidades cuantizadas (según los ejemplos del autor).
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, visión general más allá de la clasificación ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles y de borde: el modelo cabe en menos de 8 MiB y se ejecuta con LiteRT o el delegado QNN en hardware Qualcomm, lo que permite clasificar fotos en el propio dispositivo sin enviar datos a la nube.
- Etiquetado automático de imágenes en pipelines de datos: con 8 millones de parámetros y una latencia p95 inferior a 1 ms en el HTP de un QCS8550, el modelo puede preetiquetar grandes lotes de imágenes para entrenar o curar datasets.
- Filtrado y moderación de contenido visual: al clasificar en 1.000 categorías de ImageNet, puede usarse como primera etapa para detectar categorías sensibles antes de un modelo más grande o de una revisión humana.
- Sistemas de visión embebidos en robótica o IoT: su tamaño reducido y su formato ONNX/TFLite permiten integrarlo en placas con recursos limitados para tareas de reconocimiento de objetos genéricos.
- Prototipado rápido de aplicaciones de visión: los ejemplos incluidos (`examples/infer.py`) permiten ejecutar inferencia en CPU en Linux con Python 3.12 sin necesidad de GPU, lo que facilita validar la integración antes de portar a hardware específico.
- Evaluación de cuantización y benchmarking de runtimes: el paquete incluye métricas de precisión y latencia comparadas con FP32 y con una referencia W8A8, útil para equipos que necesitan medir el impacto de la cuantización en sus propios despliegues.
- Clasificación en el acelerador Hexagon HTP de Qualcomm: el contexto QNN nativo está probado en QCS8550 con QAIRT 2.47.0.260601114230, adecuado para productos que ya usan ese SoC.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, mismo preprocesado para FP32 y las tres rutas HTP):

| Split de ImageNetV2 | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 61,10 % / 82,79 % | 61,26 % / 82,23 % | 61,26 % / 82,23 % | 61,26 % / 82,23 % |
| disjoint | 3.902 | 69,63 % / 90,21 % | 69,63 % / 89,75 % | 69,63 % / 89,75 % | 69,63 % / 89,75 % |
| topimages-confirm | 3.869 | 79,71 % / 95,43 % | 79,74 % / 95,30 % | 79,74 % / 95,30 % | 79,74 % / 95,30 % |

El autor indica que la pérdida relativa de cada ruta está dentro de 1 punto porcentual respecto a FP32, que el preprocesado difiere de los benchmarks del paper/publicador, que se desconoce el solapamiento con el pretraining y que no se midió la validación completa de ImageNet-1k.

Latencia en QCS8550 HTP (Linux aarch64, QAIRT 2.47.0.260601114230; p95 en milisegundos, 10 warmups y 500 imágenes por ejecución, orden ABBABAAB, mediana de cuatro p95 por brazo):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,324 | 0,950 | 28,2 % |
| tflite | 1,122 | 0,884 | 21,2 % |
| nativo | 2,771 | 2,148 | 22,5 % |

La referencia se reconstruyó desde el mismo checkpoint con la cuantización W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. La referencia mantiene E/S flotante en los límites, mientras que este modelo usa E/S en bytes. El autor señala que la comparación refleja artefactos desplegables con distintos presupuestos de optimización local, no algoritmos de cuantización aislados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: menos de 16 MiB de peso en disco por formato (7,24 MiB ONNX, 7,44 MiB TFLite, 8,06 MiB QNN); el consumo en memoria en ejecución es del orden de decenas de MiB, aunque no se publica una cifra exacta.
- GPU recomendadas: no aplica; el modelo está pensado para CPU y NPU. No se reportan pruebas en GPU.
- Cabe en cualquier GPU de consumo (incluso integradas) y en CPU, aunque el rendimiento óptimo se obtiene en el HTP de Qualcomm.
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT/TFLite (CPU y delegado QNN en Linux), y runtime nativo QNN con `qnn-net-run` y `libQnnHtp.so` (suministrados aparte).
- Latencia y throughput: p95 de 0,950 ms (ONNX), 0,884 ms (TFLite) y 2,148 ms (nativo) en QCS8550 HTP, incluyendo decodificación JPEG en memoria, recorte, empaquetado, inferencia y Top-5, excluyendo E/S de archivo, carga y creación de contexto. No se reporta throughput en CPU ni en otras plataformas.
- Requisitos de entorno: Python 3.12 en host Linux para los ejemplos; para inferencia nativa se requiere Linux aarch64 en el objetivo y QAIRT 2.47.0.260601114230.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RegNetX-008 INT8) | ~8 M | 224x224 RGB | ImageNetV2 mf 61,26 % Top-1 (INT8) | MIT | ONNX, TFLite, QNN |
| `timm/regnetx_008.pycls_in1k` (FP32) | ~8 M | 224x224 RGB | ImageNetV2 mf 61,10 % Top-1 (FP32) | MIT | safetensors (timm) |
| Referencia W8A8 Qualcomm AI Hub (reconstruida) | ~8 M | 224x224 RGB | No publicada en detalle; verificada en 500 imágenes de diagnóstico | No especificada | Artefacto de referencia del autor |
| Otras variantes RegNetX (p. ej. `regnetx_016`, `regnetx_032`) | 9–19 M | 224x224 RGB | No disponible en la información proporcionada | MIT (timm) | safetensors (timm) |

No se dispone de datos comparativos con otros clasificadores cuantizados (MobileNetV2/V3, EfficientNet-Lite) en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica en las 1.000 clases de ImageNet-1k; no es un modelo generativo ni multimodal y no puede usarse para tareas de texto, razonamiento o detección de objetos con cajas.
- La precisión reportada corresponde a ImageNetV2 con un preprocesado distinto del usado en el paper; no se midió la validación completa de ImageNet-1k, por lo que las cifras no son directamente comparables con los benchmarks publicados del modelo base.
- Se desconoce el solapamiento entre el conjunto de evaluación y los datos de pretraining, lo que puede inflar las métricas.
- La cuantización INT8 introduce una pérdida de precisión (dentro de 1 punto porcentual según el autor) que puede ser mayor en dominios fuera de ImageNet.
- El formato QNN nativo está probado únicamente en QCS8550 HTP con Linux aarch64 y QAIRT 2.47.0.260601114230; otras plataformas o versiones de runtime no están verificadas.
- Los ejemplos requieren Python 3.12 en host Linux; no se documenta soporte en Windows ni macOS.
- El modelo hereda los sesgos del dataset ImageNet-1k y del checkpoint original de `timm`, no evaluados en esta publicación.
- Aunque la licencia es MIT, los archivos de ejemplo y etiquetas tienen licencias propias recogidas en `THIRD_PARTY_LICENSES.txt`, que deben revisarse antes de uso comercial.
- El repositorio tiene 0,0 GB reportados y 64 descargas; el autor no publica métricas de robustez, calibración de probabilidades ni comportamiento ante entradas fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn
- Modelo base: https://huggingface.co/timm/regnetx_008.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_008.pycls_in1k/resolve/8b159eee8664b5271d0a327def42232e8a1a65a6/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN context: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Licencia MIT: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/blob/main/LICENSE
- Atribución: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/blob/main/NOTICE
- Licencias de ejemplos y etiquetas: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/blob/main/THIRD_PARTY_LICENSES.txt
- Checksums: https://huggingface.co/anan19990108/regnetx-008-pycls-int8-onnx-tflite-qnn/blob/main/SHA256SUMS
