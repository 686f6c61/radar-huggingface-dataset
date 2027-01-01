# mlboydaisuke/YOLOE-S-CoreML

## Resumen

YOLOE-S-CoreML es la conversion a Core ML del modelo YOLOE-S (THU-MIG, Tsinghua 2025), un detector de objetos open-vocabulary con segmentacion de instancias que funciona en dispositivo (iPhone, iPad y Mac). A diferencia de los detectores con cabecera de texto fija, el modelo emite un embedding de region por ancla y la similitud region-texto se calcula en el cliente, de modo que cambiar la consulta textual no requiere volver a ejecutar el detector: solo una multiplicacion de matrices contra embeddings de texto cacheados.

El paquete lo publica mlboydaisuke dentro de su Core ML Model Zoo y consta de tres `.mlpackage` (detector YOLOE-S, encoder de texto MobileCLIP-B LT y cabecera RepRTA) que suman 133 MB. Esta pensado para inferencia on-device con `coremltools` y requiere iOS 17.0 o superior.

Su relevancia practica esta en que permite deteccion y segmentacion zero-shot en dispositivos Apple sin conexion y sin una lista de clases fija, a cambio de gestionar manualmente la secuencia de los tres modelos y de lidiar con una licencia mixta (AGPL-3.0 para YOLOE y terminos no comerciales de Apple para MobileCLIP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLOE-S con cabecera RepRTA y embeddings de region; encoder de texto MobileCLIP-B (LT) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible; conversion verificada en FP16 con `compute_units = .all` |
| Idiomas soportados | no disponible (consultas en texto; idioma no documentado) |
| Licencia | AGPL-3.0 (detector y RepRTA) + Apple ML Research Model License, no comercial (MobileCLIP) |
| Formato de pesos | Core ML `.mlpackage` (3 paquetes comprimidos en `.zip`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura propuesta en YOLOE: un backbone y neck tipo YOLO que producen, por ancla, un embedding de region antes de los logits de clase. La similitud region-texto se calcula en el cliente contra embeddings generados por el encoder de texto MobileCLIP-B (LT) de Apple, de forma que la rama de imagen no depende de la consulta textual y el coste de cambiar de concepto es una matmul. La cabecera RepRTA (region-text alignment) es la responsable de alinear las representaciones visuales con el espacio de texto, lo que habilita deteccion y segmentacion open-vocabulary.

No se dispone de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) en la informacion proporcionada. La conversion a Core ML se realizo con `coremltools` a partir de THU-MIG/yoloe; la model card advierte de problemas encontrados durante la conversion, como desbordamiento de atencion en FP16, limites de缓冲区 de la ANE y manejo de stride, y señala que cambiar `compute_units` respecto a la configuracion verificada (`all`) puede alterar la numerica o provocar fallos en GPU.

## Capacidades

- Deteccion de objetos zero-shot con consultas en texto libre ("person", "forklift", "coffee cup") sin lista fija de clases.
- Segmentacion de instancias: devuelve cajas y mascaras.
- Inferencia on-device en iPhone, iPad y Mac via Core ML, sin conexion a red.
- Cambio de consulta barato: solo una multiplicacion de matrices contra embeddings de texto cacheados.
- Paquetes sin estado: toda la secuenciacion y el buffering se gestionan en Swift.
- No dispone de soporte documentado de tool calling, agentes, multimodalidad de audio o modo de razonamiento.

## Casos de uso

- Inspeccion visual en campo sin conexion: la app captura la camara y consulta "extintor" o "casco"; el detector devuelve cajas y mascaras sin necesidad de red, gracias a que la rama de imagen no depende del texto.
- Clasificacion y recorte automatico en galerias locales de iOS/macOS: el usuario escribe un concepto y se segmentan las instancias correspondientes por matmul contra embeddings cacheados, sin re-ejecutar el detector.
- Inventario de objetos en tienda o almacen: con una lista de etiquetas predescargada, la app recorre las imagenes y segmenta cada instancia para contar elementos concretos.
- Asistencia a discapacidad visual: la camara del iPhone identifica y localiza objetos consultados y devuelve mascaras para resaltarlos en pantalla; funciona localmente por privacidad.
- Automatizacion de flujos en macOS: un script Swift procesa una carpeta de imagenes, segmenta instancias "documento", "taza" o "coche" y las recorta para pasos posteriores, aprovechando el Core ML para no depender de servicios en la nube.
- Prototipado de investigacion en dispositivos Apple: el repositorio incluye un proyecto SwiftUI (`sample_apps/YOLOEDemo`) para evaluar la deteccion open-vocabulary y la segmentacion antes de llevarlo a produccion.
- Filtrado previo en pipelines de vision en servidor/edge: si se puede ejecutar en Mac con Core ML, el modelo sirve como etapa rapida de deteccion zero-shot antes de un modelo mas pesado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: no se especifica; el paquete total ocupa 133 MB en disco (detector 18 MB, MobileCLIP-B LT 112 MB, RepRTA 4 MB). La model card advierte que no conviene tener dos modelos Core ML grandes residentes a la vez en un iPhone (riesgo de OOM): cargar, copiar salidas de los `MLMultiArray`, liberar y pasar al siguiente.
- GPU recomendadas: no disponible. El hardware objetivo es Apple Silicon (ANE y GPU) en iPhone, iPad y Mac; `compute_units = .all` es la configuracion verificada. Cambiarla puede alterar la numerica o fallar en GPU.
- Compatibilidad: minimo iOS 17.0.
- Despliegue: Core ML (`coremltools`) desde Swift; los `.mlpackage` se compilan al incorporarlos al target de Xcode o en tiempo de ejecucion con `MLModel.compileModel(at:)`. No hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Contexto/Clases | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOE-S-CoreML | Deteccion open-vocabulary + segmentacion | Core ML `.mlpackage` | Sin lista fija; consulta en texto | AGPL-3.0 + Apple no comercial | On-device Apple |
| THU-MIG/yoloe (upstream) | Mismo modelo en PyTorch | Pesos PyTorch | Igual que el Core ML | AGPL-3.0 | Referencia original; no on-device |
| MobileCLIP-B (LT) | Encoder de texto | Core ML | Espacio texto-imagen | Apple ML Research (no comercial) | Usado como encoder de texto en este paquete |
| Otros detectores YOLO (por ejemplo YOLOv8/YOLO11) | Deteccion con clases fijas | Core ML / ONNX | Clases fijas predefinidas | AGPL-3.0 (Ultralytics) | No open-vocabulary |

## Limitaciones y advertencias

- Licencia mixta: `yoloe_detector_s` y `reprta_s` heredan AGPL-3.0; `mobileclip_blt_text` usa la licencia de modelos de Apple ML Research, que restringe el uso a investigacion no comercial (`LICENSE-MobileCLIP-models`). La model card advierte que Apple retiro los terminos anteriores mas permisivos y recomienda revisar los terminos antes de cualquier uso comercial.
- La model card exige incluir la noticia: "Apple Machine Learning Research Model is licensed under the Apple Machine Learning Research Model License Agreement."
- Cambiar `compute_units` respecto a `.all` puede provocar desbordamiento de atencion en FP16 o fallos en GPU; la configuracion verificada no es negociable sin revalidar.
- Riesgo de OOM en iPhone si se cargan dos modelos Core ML grandes simultaneamente; hay que secuenciar y liberar.
- Paquetes sin estado: la secuenciacion y el buffering son responsabilidad del codigo Swift.
- No hay datos publicados de benchmarks, sesgos, idiomas soportados ni rendimiento; no se puede validar calidad frente a alternativas con numeros.
- No se documentan capacidades de tool calling, agentes, audio ni modo de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/YOLOE-S-CoreML
- Upstream YOLOE: https://github.com/THU-MIG/yoloe
- MobileCLIP (Apple): https://github.com/apple-aiml-research/ml-mobileclip
- MobileCLIP Core ML (Apple): https://huggingface.co/apple/coreml-mobileclip
- Core ML Models (john-rocky): https://github.com/john-rocky/CoreML-Models
- Notas de conversion: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- App de ejemplo: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOEDemo
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Referencia arXiv: arXiv:2503.07465
