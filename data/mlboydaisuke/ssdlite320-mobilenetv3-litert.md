# mlboydaisuke/ssdlite320-mobilenetv3-litert

## Resumen

SSDLite320-MobileNetV3-Large-LiteRT es una conversión del detector de objetos `ssdlite320_mobilenet_v3_large` de torchvision, entrenado sobre COCO y redistribuido en formato LiteRT (TFLite) para ejecutarse en el delegado GPU CompiledModel (ML Drift) de dispositivos Android. Lo publica el usuario `mlboydaisuke` y la conversión se realiza mediante litert-torch sin parches internos al modelo, con pesos en FP16 de 7,2 MB y un coste computacional de 0,59 GMACs.

El modelo resuelve la detección de objetos en tiempo real en el propio dispositivo (on-device), evitando la latencia y el coste de enviar fotogramas a un servidor. Su relevancia radica en que el grafo completo se delega en OpenCL: en un Pixel 8a (Tensor G3) los 286 nodos del grafo se ejecutan en el delegado `LITERT_CL` en una única partición y sin fallback a CPU, permitiendo inferencia sobre cámara en directo.

La salida del modelo son las cabezas crudas de SSD (12 tensores) en lugar de detecciones postprocesadas, de modo que el decodificado de cajas, el softmax y el NMS se realizan en el código de la aplicación. La entrada es un tensor `[1, 3, 320, 320]` en NCHW, RGB y normalizado con `pixel/127.5 - 1`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SSD con backbone MobileNetV3-Large (SSDLite320) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP16 (pesos y activaciones); 7,2 MB en tflite |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause (codigo y pesos de torchvision; terminos del dataset COCO para los datos de entrenamiento) |
| Formato de pesos | LiteRT / TFLite (FP16) para delegado GPU CompiledModel |
| Entrada | `[1, 3, 320, 320]` NCHW, RGB, normalizacion `pixel/127.5 - 1` |
| Salida | 12 tensores crudos: `cls[i]` `[1, 546, H, W]` y `box[i]` `[1, 24, H, W]` para H=W=20, 10, 5, 3, 2, 1 |
| Anclas | 3234 cajas por defecto, escalas 0,2-0,95, aspect ratios {1, 2, 3, 1/2, 1/3} |
| Clases | 91 (90 de COCO + background en indice 0) |
| Coste computacional | 0,59 GMACs |
| Tamano del repositorio | 0,0 GB reportado en Hugging Face |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SSD-Lite aplicada sobre MobileNetV3-Large como extractor de caracteristicas. La deteccion se reparte en seis niveles de caracteristicas con resoluciones espaciales H=W=20, 10, 5, 3, 2 y 1, cada uno con 6 anclas por posicion y 91 clases, lo que da un total de 3234 anclas. La cabeza de clasificacion produce tensores `[1, 546, H, W]` (6 anclas x 91 clases) y la de regresion `[1, 24, H, W]` (6 anclas x 4 desplazamientos de caja).

La conversion a LiteRT se realizo con litert-torch a FP16 y sin parches internos al modelo. Para maximizar la compatibilidad con el delegado GPU se conserva la E/S en NCHW (sin `to_channel_last_io`, que provocaria que los global pools de SqueezeExcitation de MobileNetV3 se transformaran en `GATHER_ND`) y se exponen las cabezas crudas en lugar del postprocesado SSD estandar, porque `DefaultBoxGenerator` y el NMS se traducen a operaciones rechazadas por la GPU (`GATHER_ND`, `TOPK`, tensores de mas de 4 dimensiones). El grafo final no contiene Flex ni operaciones personalizadas, tiene como maximo 4 dimensiones por tensor, 0 dimensiones dinamicas y emplea `SUM` (x8) y `TRANSPOSE` (x11), todas aceptadas por Mali ML Drift en dispositivo. Los pesos FP16 son fieles bit a bit a PyTorch, con correlacion por salida >= 0,99999.

No se dispone de informacion sobre el proceso de entrenamiento del modelo original (numero de tokens o imagenes, composicion del dataset, uso de RLHF o DPO), salvo que se entreno sobre COCO segun los tags y la model card.

## Capacidades

- Deteccion de objetos en imagen y en flujo de camara en tiempo real, con 90 clases de COCO mas la clase background.
- Inferencia on-device con delegacion completa en GPU mediante OpenCL (ML Drift) en Android.
- Ejecucion sin fallback a CPU en el dispositivo verificado (Pixel 8a, Tensor G3), con los 286 nodos del grafo en una unica particion.
- Salida cruda de cabezas SSD (clasificacion y regresion de cajas) para que la aplicacion implemente el decodificado y el NMS.
- Postprocesado en logica de aplicacion replicable frente a torchvision: con el tflite FP16 se obtienen 298/300 cajas coincidentes a IoU 0,99 respecto al modelo de torchvision.
- No dispone de soporte de texto, tool calling, agentes, capacidades multilingues ni modos de vision generativa (es un detector, no un modelo generativo).

## Casos de uso

- Deteccion en camara en directo en Android: el modelo expone las cabezas crudas y se ejecuta integramente en la GPU, por lo que la aplicacion puede decodificar cajas y aplicar NMS fotograma a fotograma con baja latencia y sin red.
- Aplicaciones de accesibilidad: identificacion de objetos o personas en pantalla o camara para asistir a usuarios con discapacidad visual, con ejecucion local que evita enviar imagenes a un servidor.
- Escaneo y conteo de articulos en retail: el detector permite localizar productos en imagenes capturadas por el dispositivo y contar existencias en estanterias o inventarios.
- Inspeccion visual en campo: verificacion de presencia o ausencia de objetos en imagenes tomadas por moviles o dispositivos embebidos con Android, minimizando datos transmitidos.
- Filtrado previo en pipelines de vision: uso del detector como etapa rapida de localizacion de objetos sobre fotogramas o imagenes antes de pasar a modelos mas pesados o a la nube.
- Automatizacion de galeria y fotografia: clasificacion y recorte automatico de objetos en fotos mediante deteccion local, con 0,59 GMACs de coste para permitir procesado por lotes en dispositivo.
- Prototipado y validacion de conversiones: el repositorio incluye la app de ejemplo y scripts de conversion/validacion, por lo que tambien sirve como referencia para convertir otros modelos torchvision a LiteRT con el delegado GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento proporcionada es la fidelidad del postprocesado: 298/300 cajas coincidentes a IoU 0,99 frente a torchvision sobre el tflite FP16, y la delegacion de 286/286 nodos a OpenCL en un Pixel 8a (Tensor G3) con correlacion por salida >= 0,99999 respecto a PyTorch.

## Requisitos de hardware

- VRAM/tamano en memoria: pesos FP16 de 7,2 MB; el coste computacional es de 0,59 GMACs, por lo que la huella de memoria es muy reducida.
- Dispositivos verificados: Pixel 8a con Tensor G3, ejecutando el grafo completo en el delegado GPU `LITERT_CL` sobre OpenCL.
- GPU compatibles: la conversion apunta al delegado GPU CompiledModel (ML Drift) de LiteRT, con operaciones aceptadas por Mali ML Drift; no se han publicado pruebas en otras GPU.
- Cabe en GPU consumer: no aplica directamente, ya que el objetivo es on-device Android; no se especifica un requisito de VRAM de escritorio.
- Opciones de despliegue: LiteRT (TFLite) para Android; el repositorio incluye una app de ejemplo Android con camara en directo y scripts de conversion y validacion. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible (no se cifran valores de ms por fotograma ni FPS).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SSDLite320-MobileNetV3-Large-LiteRT (FP16) | no disponible (0,59 GMACs) | no aplica (vision) | 298/300 cajas a IoU 0,99 frente a torchvision; 286/286 nodos en GPU | BSD-3-Clause | Hugging Face, app Android y scripts en GitHub |
| torchvision ssdlite320_mobilenet_v3_large | no disponible (0,59 GMACs) | no aplica (vision) | Referencia de la comparacion anterior | BSD-3-Clause | PyTorch Vision |
| Otras variantes LiteRT/TFLite de deteccion on-device | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

No se dispone de datos de parametros totales ni de benchmarks numericos (mAP o latencias) en la informacion proporcionada, por lo que la comparativa se limita a los datos citados.

## Limitaciones y advertencias

- La salida no incluye postprocesado: el integrador debe reconstruir las 3234 cajas por defecto (escala 0,2-0,95, aspect ratios {1, 2, 3, 1/2, 1/3}), aplicar softmax sobre 91 clases, umbral de score, decodificar los desplazamientos `(dx, dy, dw, dh)` con `BoxCoder(10, 10, 5, 5)` y aplicar NMS por clase. Omitir este paso invalida las detecciones.
- La entrada debe ser RGB en NCHW y normalizada con `pixel/127.5 - 1`; no se usa la normalizacion habitual de ImageNet. El redimensionado es bilineal en modo stretch a 320x320, no con relleno.
- Es un detector entrenado solo sobre COCO: no tiene capacidades generativas, de texto ni de razonamiento, y su precision fuera de las 90 clases de COCO no esta garantizada.
- La compatibilidad se ha verificado en Pixel 8a (Tensor G3) con Mali ML Drift; el comportamiento en otros SoC o delegados GPU no esta documentada.
- No se han publicado metricas de precision (mAP, recall) ni de latencia; no es posible cuantificar su rendimiento absoluto sin evaluacion propia.
- Licencia BSD-3-Clause para codigo y pesos, pero los datos de entrenamiento (COCO) tienen sus propios terminos que aplican al uso del modelo.
- No se dispone de informacion en la model card sobre sesgos, idiomas ni advertencias adicionales de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/ssdlite320-mobilenetv3-litert
- App Android de ejemplo y scripts de conversion/validacion: https://github.com/john-rocky/LiteRT-Models/tree/main/ssdlite
- Documentacion de torchvision (modelo original): https://pytorch.org/vision/stable/models/generated/torchvision.models.detection.ssdlite320_mobilenet_v3_large.html
- Solicitudes de modelos on-device: https://github.com/john-rocky/on-device-requests
