# mlboydaisuke/YOLOv10n-CoreML

## Resumen

YOLOv10n-CoreML es la conversion a Core ML del detector de objetos YOLOv10 en su variante nano (n), desarrollada originalmente por THU-MIG y convertida por mlboydaisuke (john-rocky) para su ejecucion en dispositivo en iPhone, iPad y Mac. El modelo resuelve deteccion de objetos en tiempo real con una entrada de 640×640 píxeles y elimina la necesidad de supresion no maxima (NMS) en postprocesado gracias a la estrategia de doble asignacion introducida en YOLOv10.

La relevancia de esta publicacion radica en que empaqueta el modelo como `.mlpackage` para la libreria Core ML de Apple, con un tamano de descarga de 4 MB y un pico de RAM estimado de ~300 MB, lo que lo hace apto para inferencia local en dispositivos con recursos limitados. El paquete es sin estado: toda la secuenciacion y el almacenamiento en buffer recaen en el codigo Swift del integrador. Requiere como minimo iOS 17.0.

Al tratarse de una conversion y no de un modelo entrenado desde cero, sus capacidades, arquitectura y datos de entrenamiento son los heredados de YOLOv10 nano. La informacion disponible sobre esta publicacion concreta es limitada: no se publican idiomas, benchmarks propios ni hiperparametros de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (variante nano, "n"), red de deteccion de objetos con estrategia de doble asignacion y sin NMS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen 640×640) |
| Tipos de cuantizacion | no se especifica cuantizacion explicita; el paquete Core ML se verifico con `compute_units = all` (uso de Neural Engine, GPU y CPU) |
| Idiomas soportados | no disponible (modelo de vision; sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 (heredada de YOLOv10) |
| Formato de pesos | Core ML (`YOLOv10N.mlpackage.zip`, 4 MB) |

Datos adicionales de la model card: 1 paquete, 4 MB de descarga, minimo iOS 17.0, pico de RAM ~300 MB, `compute_units` verificado como `all`, SHA-256 `9a687144a6b0b764…`.

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv10 nano, un detector de objetos de una sola etapa. YOLOv10 introduce una estrategia de doble asignacion (consistent dual assignments) que permite prescindir de la supresion no maxima (NMS) durante la inferencia, reduciendo la latencia de postprocesado. La entrada es una imagen de 640×640. La model card no detalla el conteo de parametros, el conjunto de datos de entrenamiento ni el numero de tokens de imagen utilizados.

La publicacion es una conversion realizada con `coremltools` desde el repositorio upstream THU-MIG/yolov10, verificada con `compute_units = all`. La model card advierte explicitamente que cambiar el paquete a una configuracion de `compute_units` distinta puede alterar la numerica de forma silenciosa (desbordamiento de FP16 en la atencion) o provocar fallos en la GPU. El paquete es sin estado, por lo que la gestion de secuencias y buffers debe implementarse en Swift. No se documenta en la informacion disponible si hubo entrenamiento adicional, ajuste fino ni tecnicas de RLHF/DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes con entrada de 640×640.
- Inferencia en tiempo real sin NMS (postprocesado simplificado).
- Ejecucion en dispositivo en iPhone, iPad y Mac mediante Core ML.
- Aprovechamiento de Neural Engine, GPU y CPU en configuracion `compute_units = all`.
- Integracion en proyectos Swift/SwiftUI mediante compilacion en tiempo de build o en tiempo de ejecucion con `MLModel.compileModel`.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision generativa, audio ni tool calling.
- No hay soporte multilingue ni de agentes: es exclusivamente un detector de objetos.

## Casos de uso

- Deteccion de objetos en aplicaciones iOS nativas: integracion del `.mlpackage` en un target de Xcode para clasificar y localizar objetos en fotogramas de camara en tiempo real, con inferencia local y sin conexion.
- Procesado de fotos en la app Fotos o en apps de edicion: localizar objetos en imagenes subidas por el usuario antes de aplicar filtros, recortes o etiquetado automatico, aprovechando los ~300 MB de RAM de pico.
- Vision por computador en macOS: ejecucion de deteccion sobre capturas o flujos de camara en apps de escritorio para mac, con Core ML gestionando la aceleracion por Neural Engine.
- Automatizacion de inventario o control de calidad en dispositivos moviles: conteo y localizacion de piezas o productos a partir de fotos capturadas en el dispositivo, sin enviar imagenes a la nube.
- Prototipado rapido de pipelines de deteccion: usar la demo `YOLOv10Demo` (SwiftUI) o la app Models Zoo en el App Store para validar el modelo sin compilar, antes de integrarlo en produccion.
- Sistemas de asistencia en tiempo real en dispositivos con recursos limitados: al ser un modelo nano de 4 MB y ~300 MB de RAM, encaja en escenarios de movilidad o edge donde no cabe un detector de mayor tamano.
- Deteccion de objetos como paso previo a tareas de seguimiento o conteo: al ser un paquete sin estado, el integrador puede encadenar detecciones por fotograma y mantener el seguimiento en su propio codigo Swift.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: pico de ~300 MB de RAM segun la model card; no se especifica VRAM.
- GPU/dispositivo recomendado: iPhone, iPad o Mac con soporte Core ML; minimo iOS 17.0. La configuracion verificada es `compute_units = all`.
- Cabe en hardware de consumo: si, en iPhone, iPad y Mac compatibles con Core ML y iOS 17.0. No se indican requisitos especificos de GPU de escritorio (A100, H100, RTX 4090), ya que el paquete es para Core ML y no para CUDA.
- Opciones de despliegue: Core ML en iOS/macOS (compilacion en build time o en runtime con `MLModel.compileModel`), la app Models Zoo y la demo SwiftUI `YOLOv10Demo`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector Core ML).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Entrada | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| YOLOv10n-CoreML (este) | Core ML (.mlpackage) | 640×640 | 4 MB | AGPL-3.0 | Sin NMS, on-device Apple, iOS 17.0+ |
| YOLOv10 nano (THU-MIG, upstream) | PyTorch | 640×640 | no disponible | AGPL-3.0 | Modelo original; no es paquete Core ML |
| Otras variantes YOLOv10 (s, m, b, l, x) | PyTorch / otros | 640×640 | no disponible | AGPL-3.0 | No disponibles como Core ML en esta publicacion |

No se dispone en la informacion proporcionada de comparativas con otros detectores convertidos a Core ML ni de cifras de precision o latencia para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft y puede afectar al uso comercial o a la distribucion de aplicaciones que integren el modelo; revisar las obligaciones de la AGPL antes de usarlo en produccion.
- El paquete esta verificado solo con `compute_units = all`; cambiar de configuracion puede alterar los resultados (desbordamiento FP16) o provocar fallos en la GPU.
- El paquete es sin estado: no gestiona secuencias ni buffering, que deben implementarse en Swift.
- Modelo nano: la precision de deteccion es menor que la de variantes mayores de YOLOv10 (s, m, b, l, x), especialmente en objetos pequenos o escenas densas.
- Sin informacion publicada de sesgos, dominios de entrenamiento ni cobertura de clases en esta publicacion.
- Dependencia de plataforma: solo funciona en el ecosistema Apple con Core ML; no es portable a CUDA o CPU generica sin reconversion.
- No se indican benchmarks ni metricas (mAP, latencia) en la informacion disponible, por lo que el rendimiento real no puede verificarse a partir de la ficha.
- Requiere iOS 17.0 o superior, lo que excluye versiones anteriores del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/YOLOv10n-CoreML
- Upstream YOLOv10: https://github.com/THU-MIG/yolov10
- Paper (referencia arXiv): https://arxiv.org/abs/2405.14458
- Demo SwiftUI: https://github.com/john-rocky/CoreML-Models/tree/master/sample_apps/YOLOv10Demo
- App Models Zoo: https://apps.apple.com/app/id6762083207
- Notas de conversion Core ML: https://github.com/john-rocky/CoreML-Models/blob/master/docs/coreml_conversion_notes.md
- Indice CoreML-Models: https://github.com/john-rocky/CoreML-Models
- Coleccion Core ML Model Zoo: https://huggingface.co/collections/mlboydaisuke/core-ml-model-zoo-6a7078dc888e7b13efd35631
- Peticiones de modelos on-device: https://github.com/john-rocky/on-device-requests
