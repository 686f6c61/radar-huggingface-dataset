# anan19990108/regnetx-002-pycls-int8

## Resumen

RegNetX-002-pycls INT8 es una versión cuantizada a 8 bits del modelo de clasificación de imágenes RegNetX-002 (`timm/regnetx_002.pycls_in1k`), publicado por el usuario anan19990108. Clasifica recortes RGB de 224x224 píxeles en las 1.000 clases de ImageNet. El paquete distribuye tres artefactos de despliegue: ONNX (2,76 MiB), TFLite (2,87 MiB) y un contexto QNN para el HTP de Qualcomm (3,75 MiB), todos con pesos y activaciones de 8 bits.

La relevancia de esta ficha radica en que el autor documenta una evaluación reproducible de precisión y latencia en hardware Qualcomm QCS8550, comparando los tres artefactos cuantizados frente al modelo original en FP32. La pérdida relativa de precisión es inferior a 1 punto porcentual en los tres conjuntos de ImageNetV2 medidos, y la latencia p95 se reduce entre un 22 % y un 31 % respecto a una referencia cuantizada con W8A8 por defecto de Qualcomm AI Hub.

El modelo está pensado para inferencia en el borde (edge) en dispositivos con acelerador HTP de Qualcomm, aunque también se puede ejecutar en CPU mediante ONNX Runtime o LiteRT. El repositorio ocupa 0,0 GB y la licencia es MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RegNetX-002 (red convolucional, familia RegNet) |
| Parámetros totales | no disponible (el checkpoint base es RegNetX-002; el repo no declara el recuento exacto) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija de 224x224 RGB) |
| Tipos de cuantización | INT8 (pesos y activaciones de 8 bits, W8A8) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite, QNN context (binario para HTP) |

## Arquitectura y entrenamiento

RegNetX-002 es una red convolucional de la familia RegNet, diseñada mediante búsqueda de arquitecturas con parámetros de diseño cuantizados (ancho, profundidad, grupos). El modelo base `timm/regnetx_002.pycls_in1k` está preentrenado en ImageNet-1k con el pipeline de `timm`. El autor no documenta el proceso de entrenamiento original ni el número de tokens o épocas; esa información pertenece al modelo base y no se incluye en esta ficha.

La innovación técnica de esta versión es la cuantización a INT8 con entrada y salida en bytes: el modelo incorpora la normalización internamente y acepta píxeles RGB en bruto, con layout NCHW para ONNX y nativo, y NHWC con signo para TFLite. El autor indica que los tres artefactos se ejecutaron de forma independiente en rutas Linux HTP y que la cuantización se calibró con un conjunto de 400 imágenes; no se detalla el algoritmo de cuantización empleado.

## Capacidades

- Clasificación de imágenes: asigna un recorte RGB de 224x224 a una de las 1.000 clases de ImageNet.
- Inferencia en el borde: artefactos optimizados para CPU (ONNX Runtime, LiteRT) y para el acelerador HTP de Qualcomm (QNN).
- Entrada en bytes sin preprocesado externo: la normalización está incluida en el modelo.
- Salida con probabilidades cuantizadas y Top-5 de clases.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles o embebidos: el artefacto TFLite (2,87 MiB) se integra en aplicaciones Android o Linux con LiteRT y ejecuta inferencia en CPU sin necesidad de GPU.
- Inferencia acelerada en hardware Qualcomm: el contexto QNN (3,75 MiB) se ejecuta en el HTP de un QCS8550 con QAIRT 2.47.0, con latencia p95 de 2,129 ms en la medición del autor.
- Pipelines de visión en el borde con presupuesto de memoria reducido: al ocupar menos de 4 MiB por artefacto, cabe en dispositivos con RAM limitada y permite clasificar fotogramas de vídeo en tiempo real.
- Prototipado rápido en CPU: el artefacto ONNX se ejecuta con ONNX Runtime en un host Linux y sirve para validar el pipeline antes de desplegar en el dispositivo final.
- Clasificación de recortes en sistemas de inspección o catalogación: el modelo acepta recortes de 224x224 y devuelve Top-5 con probabilidades, adecuado para etiquetado automático de imágenes en lotes.
- Evaluación comparativa de cuantización: el repositorio incluye scripts de inferencia y resultados de precisión y latencia que permiten reproducir la comparación entre FP32, ONNX, TFLite y nativo en HTP.

## Benchmarks y rendimiento

Precisión en ImageNetV2 (recorte bilineal de 224 píxeles, misma preprocesado para FP32 y los tres artefactos):

| Split | Imágenes | FP32 Top-1 / Top-5 | ONNX | TFLite | Nativo |
|---|---:|---|---|---|---|
| mf | 10.000 | 54,18 % / 77,00 % | 54,13 % / 76,89 % | 54,13 % / 76,89 % | 54,13 % / 76,89 % |
| disjoint | 3.902 | 63,10 % / 85,80 % | 62,97 % / 86,03 % | 62,97 % / 86,03 % | 62,97 % / 86,03 % |
| topimages-confirm | 3.869 | 74,18 % / 92,43 % | 74,52 % / 92,63 % | 74,52 % / 92,63 % | 74,52 % / 92,63 % |

Latencia p95 en QCS8550 HTP, Linux aarch64, QAIRT 2.47.0.260601114230 (mediana de cuatro valores p95 por brazo, 10 calentamientos y 500 imágenes por ejecución):

| Runtime | Referencia p95 (ms) | Este modelo p95 (ms) | Reducción |
|---|---:|---:|---:|
| onnx | 1,291 | 0,887 | 31,3 % |
| tflite | 1,096 | 0,854 | 22,0 % |
| nativo | 2,729 | 2,129 | 22,0 % |

La referencia se reconstruyó desde el mismo checkpoint con W8A8 por defecto de Qualcomm AI Hub y el conjunto de calibración de 400 imágenes; no es un modelo publicado por Qualcomm. El autor advierte que la validación completa de ImageNet-1k no se midió y que el solapamiento con el preentrenamiento es desconocido.

## Requisitos de hardware

- VRAM/RAM estimada: inferior a 4 MiB por artefacto (ONNX 2,76 MiB, TFLite 2,87 MiB, QNN 3,75 MiB); el consumo en ejecución es mínimo y no requiere GPU.
- GPU recomendadas: no aplica; el modelo está optimizado para CPU y para el HTP de Qualcomm.
- Cabe en cualquier GPU de consumo y en dispositivos embebidos con pocos megabytes de memoria.
- Opciones de despliegue: ONNX Runtime (CPU y Linux QNN EP), LiteRT (CPU y delegado QNN en Linux), y ejecución nativa con `qnn-net-run`, `libQnnHtp.so` y librerías de runtime/DSP de Qualcomm (QAIRT 2.47.0.260601114230).
- Latencia y throughput: p95 de 0,854 ms (TFLite), 0,887 ms (ONNX) y 2,129 ms (nativo) en QCS8550 HTP según las mediciones del autor; no se reporta throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RegNetX-002-pycls INT8 (este) | no disponible (base RegNetX-002) | 224x224 RGB | ImageNetV2 mf Top-1 54,13 % | MIT | Hugging Face, ONNX/TFLite/QNN |
| `timm/regnetx_002.pycls_in1k` (FP32) | no disponible | 224x224 RGB | ImageNetV2 mf Top-1 54,18 % | MIT | Hugging Face, safetensors |
| Referencia W8A8 Qualcomm AI Hub | no disponible | 224x224 RGB | comprobada en 500 imágenes de diagnóstico (sin cifra publicada) | no disponible | reconstruida por el autor, no publicada |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La validación completa de ImageNet-1k no se midió; los resultados se limitan a tres splits de ImageNetV2.
- El solapamiento entre el conjunto de evaluación y los datos de preentrenamiento es desconocido.
- La cuantización INT8 introduce una pérdida de precisión relativa inferior a 1 punto porcentual en los conjuntos medidos, pero puede ser mayor en dominios fuera de ImageNet.
- El artefacto QNN requiere librerías de runtime y DSP de Qualcomm suministradas por separado y una versión concreta de QAIRT (2.47.0.260601114230).
- El layout de entrada difiere entre formatos (NCHW para ONNX y nativo, NHWC con signo para TFLite); un uso incorrecto del layout produce resultados erróneos.
- La licencia MIT permite uso comercial, pero se deben respetar las licencias de los ejemplos y etiquetas incluidas en `THIRD_PARTY_LICENSES.txt`.
- El modelo no procesa texto ni tiene capacidades multilingües; su alcance se limita a clasificación de imágenes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/regnetx-002-pycls-int8
- Modelo base: https://huggingface.co/timm/regnetx_002.pycls_in1k
- Checkpoint original: https://huggingface.co/timm/regnetx_002.pycls_in1k/resolve/2e9ff4c4c1b7aaf0326ab5903602ecf32d2c06e2/model.safetensors
- Descarga ONNX: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/onnx/model.onnx?download=true
- Descarga TFLite: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/tflite/model.tflite?download=true
- Descarga QNN: https://huggingface.co/anan19990108/regnetx-002-pycls-int8-onnx-tflite-qnn/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
