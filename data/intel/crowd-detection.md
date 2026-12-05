# Intel/crowd-detection

## Resumen

Crowd Detection es un caso de uso de analitica para metro (Metro Analytics) publicado por Intel en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional entrenado desde cero, sino de un paquete de despliegue que empaqueta detectores de objetos de COCO (YOLO26 de Ultralytics como opcion por defecto, o DETR ResNet-50 de Facebook como alternativa) exportados a OpenVINO IR y filtrados en tiempo de ejecucion a la clase `person` (clase 0 de COCO). Su proposito es contar personas en flujos de video para estimar ocupacion y detectar aglomeraciones en estaciones de transporte.

El repositorio incluye scripts de exportacion y cuantizacion (`export_and_quantize.sh`), ejemplos de inferencia con OpenVINO (`openvino_sample.py`), muestras de video e imagen de prueba, y soporte declarado para DLStreamer. La deteccion se puede ejecutar en CPU, GPU y NPU mediante el runtime de OpenVINO, con precisiones FP32, FP16 e INT8 (cuantizacion post-entrenamiento con NNCF).

Es relevante ahora porque ofrece una via reproducible y ligera para desplegar conteo de personas en hardware Intel de borde, con variantes de YOLO26 desde `n` (nanopara alto FPS) hasta `l` (mayor recall en multitudes densas), y porque incorpora una ruta con licencia permisiva (DETR, Apache-2.0) frente a la ruta YOLO26 (AGPL-3.0). El repositorio pesa 0.0 GB porque los pesos se descargan y exportan en tiempo de ejecucion mediante el script, no se distribuyen como artefactos fijos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (Ultralytics, por defecto) o DETR ResNet-50 (Facebook, alternativa); exportado a OpenVINO IR |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 640x640 para YOLO26 y 800x800 para DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | en |
| Licencia | MIT (repositorio); pesos YOLO26 bajo AGPL-3.0; pesos DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); exportado desde PyTorch (Ultralytics o Transformers) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: reutiliza detectores ya entrenados sobre COCO. La ruta por defecto es YOLO26 de Ultralytics, un detector en tiempo real disponible en cuatro variantes (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) con entrada de 640x640 y salida de forma `[1, 300, 6]`. La ruta alternativa es DETR ResNet-50, un detector basado en transformer y libre de NMS, con entrada de 800x800 y salida `[1, 100, 6]`. El script de exportacion integra en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de modo que ambos modelos producen el mismo formato de salida y los mismos identificadores de clase, permitiendo intercambiarlos con una constante `MODEL` en los ejemplos.

La innovacion practica del paquete esta en el pipeline de despliegue: exportacion a OpenVINO IR, cuantizacion INT8 opcional con NNCF usando una imagen de calibracion incluida, y filtrado a la clase `person` en tiempo de ejecucion con un umbral de confianza configurable (0.4 en el ejemplo). No se documentan en la informacion disponible detalles sobre volumen de tokens, composicion del dataset de entrenamiento ni fases de RLHF o DPO, ya que se heredan de los modelos base de Ultralytics y Facebook.

## Capacidades

- Deteccion de objetos de las 80 clases de COCO, con filtrado en tiempo de ejecucion a la clase `person` (clase 0).
- Conteo de personas por fotograma para estimar ocupacion de plataformas y aforo.
- Procesamiento de imagen individual y de flujo de video (el script descarga `test.jpg` y `test_video.mp4` como muestras).
- Inferencia en CPU, GPU y NPU mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Integracion con DLStreamer para pipelines de video (etiqueta declarada en la model card).
- Seleccion de variante segun compromiso velocidad/recall: `yolo26n` y `yolo26s` para alto FPS en borde; `yolo26m` y `yolo26l` para mayor recall en multitudes densas.
- Alternativa con licencia permisiva (DETR ResNet-50, Apache-2.0) con el mismo contrato de salida.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es exclusivamente un detector visual.

## Casos de uso

- Ocupacion de andenes: contar pasajeros en espera en plataformas de metro a partir del flujo de camaras, usando el conteo de la clase `person` por fotograma para estimar el aforo instantaneo.
- Control de flujo entrada/salida: monitorizar el transito de peatones en tornos y puertas contando detecciones a lo largo del tiempo, con variantes `yolo26n` o `yolo26s` para mantener alto FPS en hardware de borde.
- Alertas de aglomeracion: disparar notificaciones cuando el conteo de personas cruza un umbral configurado, adecuado para seguridad en intercambiadores y recintos.
- Analitica de seguridad publica: apoyo a la conciencia situacional en hubs de transporte y recintos, desplegando el modelo en NPU o GPU integrada para reducir coste energetico.
- Despliegue en borde sin GPU dedicada: al ejecutarse en CPU y NPU via OpenVINO, permite instalar el detector en equipos compactos de estacion sin aceleradores de datacenter.
- Integracion en pipelines de video con DLStreamer: encadenar deteccion y conteo dentro de flujos GStreamer para analitica en tiempo real sobre camaras IP.
- Prototipado con licencia permisiva: usar la variante DETR (Apache-2.0) cuando la AGPL-3.0 de YOLO26 no encaje en el modelo de distribucion del producto, aceptando menor tasa de fotogramas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para ninguna de las variantes (YOLO26 `n`/`s`/`m`/`l` ni DETR ResNet-50).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al ser detectores ligeros y ejecutarse via OpenVINO, el consumo es moderado, pero no se publican cifras.
- GPU recomendadas: no se especifican modelos concretos; la model card declara soporte para CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 en CPU, GPU y NPU; INT8 en CPU, GPU y NPU.
- Cabe en GPU de consumo: previsiblemente si para las variantes `yolo26n`/`yolo26s` en FP16 o INT8, aunque no se confirma con datos publicados.
- Opciones de despliegue: runtime de OpenVINO (`openvino`), DLStreamer, y exportacion desde Ultralytics o Transformers; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia de pesos | Framework de despliegue |
|---|---|---|---|---|---|
| Crowd Detection (YOLO26) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640x640 | `[1, 300, 6]` | AGPL-3.0 | OpenVINO IR |
| Crowd Detection (DETR) | `detr-resnet-50` | 800x800 | `[1, 100, 6]` | Apache-2.0 | OpenVINO IR |
| YOLO26 original (Ultralytics) | `n`, `s`, `m`, `l` | 640x640 | formato Ultralytics | AGPL-3.0 | PyTorch / exportaciones |
| DETR ResNet-50 original (Facebook) | `detr-resnet-50` | 800x800 | formato Transformers | Apache-2.0 | PyTorch / Transformers |

La diferencia frente a los modelos base es el empaquetado: Crowd Detection anade exportacion a OpenVINO IR, cuantizacion INT8 con NNCF, filtrado a la clase `person` y ejemplos listos para DLStreamer. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo detecta la clase `person`; no es un detector de uso general en produccion tal como se empaqueta, aunque los pesos base cubren las 80 clases de COCO.
- La calibracion INT8 incluida usa una unica imagen de muestra; para precision real en produccion hay que sustituirla por fotogramas representativos del sitio de despliegue, tal como advierte la propia model card.
- La licencia del repositorio es MIT, pero los pesos YOLO26 estan bajo AGPL-3.0, lo que puede condicionar el uso comercial y la distribucion; la ruta DETR (Apache-2.0) evita esa restriccion a costa de menor velocidad.
- DETR es mas pesado y funciona a menor tasa de fotogramas que YOLO26.
- Riesgo de falsos positivos y negativos en multitudes densas u oclusiones; las variantes pequenas priorizan velocidad sobre recall.
- No hay datos publicados de sesgo, mAP ni evaluacion por subgrupos demograficos; el rendimiento puede variar segun iluminacion, angulo de camara y densidad.
- Idioma declarado: solo ingles; no aplica a tareas linguisticas.
- No se documentan requisitos exactos de memoria, latencia ni compatibilidad con aceleradores no Intel.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Intel/crowd-detection
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Web de Intel: https://www.intel.com/content/www/us/en/homepage.html
- Centro de descargas de Intel: https://www.intel.fr/content/www/fr/fr/download-center/home.html
