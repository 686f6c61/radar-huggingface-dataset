# anan19990108/yolo26l-cls-int8

## Resumen

YOLO26L classification INT8 es una version cuantizada a 8 bits del clasificador de imagenes YOLO26L de Ultralytics, preparada por el usuario anan19990108. El modelo original es un clasificador de ImageNet a 224x224 que forma parte de la familia YOLO26; esta version convierte los pesos y activaciones a enteros de 8 bits (W8A8) y expone la salida como logits cuantizados en lugar de probabilidades, con el objetivo de preservar el orden del Top-5 en puntuaciones bajas.

La relevancia de esta ficha es practica: se distribuyen tres artefactos de despliegue (ONNX con QDQ, TFLite y un contexto QNN para el acelerador HTP de Qualcomm) con un tamano de repositorio de 0,1 GB y ficheros de unos 14 MiB cada uno. El autor reporta latencias p95 por debajo de 3 ms en Linux sobre el HTP y una precision dentro de un punto porcentual del modelo FP32 en los subconjuntos de evaluacion que documenta.

No es un modelo generativo ni un LLM: es un clasificador de imagenes con 1000 clases de ImageNet. La model card no publica el numero de parametros del checkpoint, aunque el tamano de los artefactos (13,8-14,0 MiB) es coherente con una red convolucional de decenas de millones de parametros cuantizados a 8 bits. La licencia es AGPL-3.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para clasificacion de imagenes (familia YOLO26L, checkpoint yolo26l-cls.pt v8.4.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones de 8 bits, bias y acumulacion INT32) |
| Idiomas soportados | no disponible (clasificacion de imagenes; las etiquetas son las 1000 clases de ImageNet) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (QDQ), TFLite, contexto QNN (context.bin para HTP) |

Otros datos tecnicos: entrada 224x224 RGB en NHWC; entrada UINT8 en ONNX y en el contexto nativo QNN, INT8 con desplazamiento de -128 en TFLite; salida de logits enteros (UINT8 o INT8 segun runtime); ficheros de aproximadamente 13,80-14,01 MiB; repositorio de 0,1 GB; config.json incluye las 1000 etiquetas, nombres de tensores, formas, escalas y zero points.

## Arquitectura y entrenamiento

La arquitectura subyacente es el clasificador YOLO26L de Ultralytics, una red convolucional entrenada para clasificacion de ImageNet a 224x224. Esta publicacion no entrena un modelo nuevo: parte del checkpoint oficial yolo26l-cls.pt de la release v8.4.0 (SHA-256 7a3aebb7de6f5d79f0153da627a5f68bd3d7df30e648c0fdb7f9217986ee129e) y lo somete a un proceso de reconstruccion y cuantizacion. La model card no detalla el numero de tokens ni la composicion del dataset de entrenamiento original, y advierte que el solapamiento del entrenamiento upstream con los conjuntos de evaluacion es desconocido.

La innovacion tecnica principal es el contrato de salida: en lugar de cuantizar tambien la Softmax terminal y devolver probabilidades, el modelo elimina esa cuantizacion y devuelve logits enteros. El consumidor debe decodificar como (codigo - zero_point) x escala, ordenar los codigos de forma descendente y romper empates por ID de clase. Se ofrecen tres rutas de ejecucion: ONNX con QDQ validado sobre el EP QNN de Linux, TFLite validado con el delegate QNN de Linux y un contexto nativo QNN especifico para el SoC ID 603 con QTI Linux AArch64 y QAIRT 2.47. Los pesos y activaciones corren como W8A8 en el HTP, mientras que la decodificacion de imagen y el ranking se ejecutan en el host.

## Capacidades

- Clasificacion de imagenes en las 1000 clases de ImageNet a resolucion 224x224.
- Salida de logits cuantizados con orden Top-5 preservado incluso en puntuaciones bajas.
- Inferencia W8A8 acelerada en el HTP de Qualcomm mediante contexto QNN nativo.
- Ejecucion en CPU mediante backends ONNX y TFLite con los ejemplos en Python incluidos.
- Decodificacion de JPEG en memoria integrada en el pipeline de referencia (decode, resize/crop, packing, inferencia y ranking).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo de lenguaje.
- No tiene capacidades multilingues, de vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): el contexto QNN de 13,80 MiB cabe en dispositivos con HTP de Qualcomm (SoC ID 603) y permite clasificar a latencias p95 de 2,927 ms en la ruta nativa, adecuado para inspeccion en tiempo real.
- Preetiquetado de datasets de imagen: usar el modelo para generar etiquetas Top-5 sobre grandes volumenes de imagenes antes de la revision humana, aprovechando el throughput del HTP y el bajo coste por inferencia.
- Filtrado y enrutamiento en pipelines de camaras: clasificar fotogramas para descartar o derivar imagenes a modelos mas pesados solo cuando la clase predicha pertenece a un conjunto de interes.
- Moderacion de contenido por categoria visual: clasificar imagenes subidas por usuarios en las clases de ImageNet y aplicar reglas de negocio sobre las categorias detectadas.
- Benchmarking de cuantizacion en hardware Qualcomm: el paquete incluye el contrato de salida y las instrucciones de reconstruccion, por lo que sirve para comparar el EP QNN de ONNX, el delegate TFLite y la ruta nativa sobre el mismo checkpoint.
- Prototipado en CPU sin GPU: los ejemplos con backends ONNX y TFLite permiten validar el pipeline de clasificacion en un portatil antes de desplegar en el dispositivo final.
- Verificacion de integridad de despliegue: SHA256SUMS identifica cada fichero entregado, util para pipelines de CI que validen artefactos antes de publicarlos en un dispositivo.

## Benchmarks y rendimiento

Precision Top-1 / Top-5 reportada por el autor sobre subconjuntos de ImageNetV2 (no son resultados oficiales de validacion de ImageNet):

| Evaluacion | Imagenes | FP32 | ONNX | TFLite | Nativo |
|---|---:|---:|---:|---:|---:|
| ImageNetV2 MatchedFrequency | 10000 | 67,50% / 87,38% | 67,38% / 87,27% | 67,49% / 87,32% | 67,38% / 87,27% |
| ImageNetV2 Threshold0.7 (subconjunto disjunto) | 3902 | 76,09% / 93,41% | 75,86% / 93,54% | 75,99% / 93,49% | 75,86% / 93,54% |
| ImageNetV2 TopImages (confirmacion disjunta) | 3869 | 83,25% / 97,26% | 83,25% / 97,16% | 83,64% / 97,26% | 83,25% / 97,16% |

Latencia en Linux (JPEG a Top-5, p95, mediciones emparejadas sobre el mismo checkpoint, orden ABBABAAB, diez calentamientos, 500 imagenes por ejecucion, core 7, mediana de cuatro valores p95 por brazo):

| Runtime | p95 | Referencia p95 | Reduccion |
|---|---:|---:|---:|
| ONNX QNN EP | 1,545 ms | 1,714 ms | 9,88% |
| TFLite QNN delegate | 1,183 ms | 1,267 ms | 6,61% |
| QNN nativo | 2,927 ms | 3,273 ms | 10,56% |

Las mediciones incluyen decodificacion JPEG en memoria, resize/crop, packing, inferencia en HTP y ranking; excluyen lecturas de fichero e inicializacion. No hay mediciones de potencia, termicas ni de memoria.

## Requisitos de hardware

- VRAM: no aplica en la ruta objetivo; el modelo esta pensado para el HTP de Qualcomm y para CPU. En CPU, los artefactos de unos 14 MiB son ligeros y no requieren GPU.
- GPU recomendadas: no disponible; la model card no documenta ejecucion en GPU (A100, H100, RTX 4090, etc.).
- Consumer GPU: no se documenta soporte; el foco son aceleradores HTP y CPU.
- Despliegue: ONNX Runtime con EP QNN en Linux, TFLite con delegate QNN, contexto QNN nativo (SoC ID 603, QTI Linux AArch64, QAIRT 2.47), y backends CPU mediante los ejemplos de ONNX y TFLite.
- Latencia: p95 de 1,183-2,927 ms en Linux segun runtime (ver tabla de benchmarks); no se publica throughput agregado.
- Memoria y potencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-cls-int8 (este) | no disponible | 224x224 | Top-1 67,38-83,25% segun subconjunto ImageNetV2 | AGPL-3.0 | Hugging Face (ONNX, TFLite, QNN) |
| YOLO26L clasificador FP32 (Ultralytics) | no disponible | 224x224 | Top-1 67,50-83,25% segun subconjunto ImageNetV2 | AGPL-3.0 | GitHub Releases (yolo26l-cls.pt) |
| Otros clasificadores ImageNet cuantizados INT8 | no disponible | 224x224 | no disponible | variable | variable |

La comparativa se limita al modelo base FP32 del que deriva, ya que la informacion proporcionada no incluye datos de otros clasificadores cuantizados comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso conversacional es inadecuado.
- La evaluacion se hace sobre subconjuntos de ImageNetV2, no sobre la validacion oficial de ImageNet; el autor lo advierte explicitamente.
- El solapamiento del entrenamiento upstream con los conjuntos de evaluacion es desconocido, por lo que las cifras de precision deben interpretarse con cautela.
- La salida son logits cuantizados, no probabilidades; usarlos como probabilidades sin decodificar (codigo - zero_point) x escala produce resultados incorrectos.
- El contexto QNN nativo es especifico del objetivo (SoC ID 603, QTI Linux AArch64, QAIRT 2.47); no es portable a otros SoC ni versiones de SDK.
- La ruta nativa QNN solo esta validada en Linux AArch64; los ejemplos Python usan backends CPU.
- No hay mediciones de potencia, termicas ni de memoria publicadas.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo que distribuya el modelo o derivados; revisar compatibilidad antes de uso comercial cerrado.
- Riesgo de sesgo y alucinacion: al ser un clasificador, el riesgo es de clasificacion erronea y de sesgos heredados del dataset ImageNet del modelo base; no se documentan analisis de sesgo.
- El modelo solo cubre las 1000 clases de ImageNet; cualquier categoria fuera de ese vocabulario no sera representada correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/yolo26l-cls-int8
- ONNX: https://huggingface.co/anan19990108/yolo26l-cls-int8/resolve/main/onnx/model.onnx?download=true
- TFLite: https://huggingface.co/anan19990108/yolo26l-cls-int8/resolve/main/tflite/model.tflite?download=true
- Contexto QNN: https://huggingface.co/anan19990108/yolo26l-cls-int8/resolve/main/qnn/linux-aarch64-htp/context.bin?download=true
- Checkpoint original YOLO26L: https://github.com/ultralytics/assets/releases/download/v8.4.0/yolo26l-cls.pt
- Detalles de evaluacion: evaluation/results.json (en el repositorio del modelo)
- Instrucciones de reconstruccion: examples/rebuild/README.md (en el repositorio del modelo)
- Licencia AGPL-3.0: LICENSE (en el repositorio del modelo)
- Avisos de terceros: THIRD_PARTY_LICENSES.txt (en el repositorio del modelo)
