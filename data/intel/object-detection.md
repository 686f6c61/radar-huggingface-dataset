# Intel/object-detection

## Resumen

Intel/object-detection es un paquete de modelos de deteccion de objetos preparado para el runtime OpenVINO de Intel, orientado a despliegue en CPU, GPU y NPU. No es un modelo entrenado desde cero por Intel: es una exportacion y cuantizacion de detectores preentrenados sobre las 80 clases de COCO, con YOLO26 de Ultralytics como opcion por defecto y DETR (detr-resnet-50 de Facebook) como alternativa basada en transformer.

El repositorio incluye un script (`export_and_quantize.sh`) que descarga los pesos originales en PyTorch, los convierte a OpenVINO IR en FP32 o FP16 y, opcionalmente, aplica cuantizacion post-entrenamiento a INT8 mediante NNCF. El resultado son artefactos listos para inferencia en hardware Intel, con soporte de DLStreamer para pipelines de video.

Su relevancia radica en que ofrece un formato unificado de salida (`[1, 300, 6]` para YOLO26, `[1, 100, 6]` para DETR) y un conjunto de clases comun, de modo que las mismas muestras de OpenVINO y DLStreamer funcionan con cualquiera de los dos detectores. El tamano del repositorio es de 0.0 GB porque los pesos se descargan y generan en tiempo de ejecucion, no se almacenan en el hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (CNN, end-to-end, sin NMS) por defecto; DETR (transformer, sin NMS) como alternativa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision via NNCF) |
| Idiomas soportados | en (etiquetas de clases en ingles) |
| Licencia | MIT para el repositorio; los modelos base tienen licencias propias: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); pesos originales en PyTorch descargados en tiempo de ejecucion |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: empaqueta detectores preentrenados sobre COCO y los convierte a OpenVINO IR. La opcion por defecto es YOLO26 de Ultralytics, un detector en tiempo real end-to-end que elimina la necesidad de supresion de no maximos (NMS) manual. Se ofrecen cuatro variantes de escala: `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`, con entrada de 640 x 640 y salida `[1, 300, 6]`. Las variantes pequenas (`yolo26n`, `yolo26s`) estan pensadas para despliegue de alto FPS en el borde; las mayores mejoran el recall en objetos pequenos.

La alternativa es DETR (`detr-resnet-50` de Facebook), un detector basado en transformer y sin NMS, entrenado sobre COCO con entrada de 800 x 800 y salida `[1, 100, 6]`. El script de exportacion incrusta en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de forma que produce el mismo layout de salida y los mismos identificadores de clase que YOLO26. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF usando una imagen de calibracion incluida en el repositorio. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo tecnicas de ajuste fino adicionales.

## Capacidades

- Deteccion y clasificacion de objetos en las 80 clases de COCO (persona, vehiculo, animal, objetos cotidianos).
- Inferencia end-to-end sin NMS en ambos detectores (YOLO26 y DETR).
- Ejecucion en CPU, GPU y NPU mediante OpenVINO, con compatibilidad de precision documentada: FP32 en CPU/GPU, FP16 e INT8 en CPU/GPU/NPU.
- Integracion con DLStreamer para pipelines de analitica de video.
- Salida unificada entre YOLO26 y DETR para reutilizar las mismas muestras de codigo.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision-lenguaje, tool calling, modo thinking ni capacidades de audio: es exclusivamente un detector de objetos.

## Casos de uso

- Comprension de escena en camaras: identificar y clasificar todos los objetos visibles en un flujo de video manteniendo las 80 clases activas, adecuado para vigilancia generalista donde no basta con detectar personas o vehiculos.
- Monitorizacion de inventario: detectar articulos concretos (bolsas, maletas, botellas) sobre plataformas o lineas de produccion usando las clases COCO correspondientes.
- Deteccion de anomalias en zonas restringidas: marcar objetos inesperados en areas de acceso limitado comparando las detecciones contra una lista de clases permitidas.
- Analitica multiclase: recopilar estadisticas agregadas de personas, vehiculos y otras categorias en un espacio fisico para informes de ocupacion o trafico.
- Despliegue en el borde de alto FPS: usar `yolo26n` o `yolo26s` en CPU, GPU o NPU Intel con cuantizacion INT8 para maximizar el rendimiento por vatio en dispositivos sin GPU dedicada.
- Pipelines de video con DLStreamer: integrar el IR de OpenVINO en cadenas de procesamiento de video de Intel para analitica en tiempo real sobre streams RTSP o ficheros.
- Seleccion por licencia en producto comercial: elegir DETR (Apache-2.0) frente a YOLO26 (AGPL-3.0) cuando se requiera un detector transformer con licencia permisiva, aceptando un mayor coste computacional y menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware soportado: CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no se especifican modelos concretos; el runtime OpenVINO cubre GPU integradas y dedicadas de Intel, y el modelo tambien puede ejecutarse en CPU y NPU.
- Cabe en hardware de consumo: si, al estar disenado para CPU, GPU integrada y NPU Intel con cuantizacion INT8; no se detallan modelos concretos de consumer GPU.
- Opciones de despliegue: OpenVINO (runtime nativo), DLStreamer para pipelines de video; el repositorio incluye `openvino_sample.py` y `export_and_quantize.sh`.
- Latencia y throughput: no disponibles; el material indica que las variantes `yolo26n` y `yolo26s` se recomiendan para despliegue de alto FPS en el borde y que DETR es mas pesado y funciona a una tasa de fotogramas menor.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en dispositivos de borde; end-to-end sin NMS |
| DETR (`detr-resnet-50`) | una sola | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y menor FPS |
| Modelos especializados de persona/vehiculo | no disponible | no disponible | no disponible | no disponible | El repositorio los menciona como alternativa especializada, pero no aporta datos |

## Limitaciones y advertencias

- El repositorio se distribuye bajo licencia MIT, pero los modelos base tienen licencias distintas: YOLO26 es AGPL-3.0, lo que impone obligaciones de copyleft para uso comercial; DETR es Apache-2.0 y resulta mas adecuado si se necesita una licencia permisiva.
- La calibracion INT8 usa por defecto la imagen de ejemplo incluida; para precision de produccion debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue.
- El modelo cubre unicamente las 80 clases de COCO; no detecta categorias fuera de esa taxonomia.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Las etiquetas de clase estan en ingles.
- No se han publicado datos de benchmarks, latencia ni precision en la informacion disponible, por lo que no es posible verificar el rendimiento frente a alternativas.
- DETR funciona a menor tasa de fotogramas que YOLO26 y es mas pesado.
- El repositorio no almacena pesos (tamano 0.0 GB); la descarga y exportacion requieren ejecutar el script con acceso a red y dependencias (`openvino`, `ultralytics` o `transformers` y `torch`, y `nncf` para INT8).
- La validacion previa se realizo con la pila de desarrollo RC1, segun indica la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/object-detection
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/object-detection/resolve/main/export_and_quantize.sh
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- Modelo DETR (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
