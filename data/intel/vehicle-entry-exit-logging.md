# Intel/vehicle-entry-exit-logging

## Resumen

Vehicle Entry/Exit Logging es un caso de uso de analitica de movilidad publicado por Intel en Hugging Face, no un modelo generativo al uso. Combina un detector de objetos en tiempo real (YOLO26 de Ultralytics, con DETR de Facebook como alternativa) exportado a OpenVINO IR, un rastreador multiobjeto (BoT-SORT) y una capa de postprocesado que registra eventos direccionales de entrada y salida cuando un vehiculo cruza una linea virtual configurable.

El paquete esta pensado para despliegue en el edge sobre CPU, GPU o NPU de Intel, con soporte de precisiones FP32, FP16 e INT8 (cuantizacion mixta con NNCF). Detecta cuatro clases de vehiculo: `car` (id 2), `motorcycle` (id 3), `bus` (id 5) y `truck` (id 7). Se distribuye con scripts de exportacion y cuantizacion, muestras de inferencia con OpenVINO y ejemplos de DLStreamer, e incluye un video de prueba de aparcamiento inteligente a 720p y 30 fps.

Su relevancia actual radica en que cubre un patron muy repetido en analitica de video (deteccion + tracking + cruce de linea) con una implementacion ligera, de codigo abierto (MIT) y optimizada para hardware Intel, evitando reentrenar detectores genericos para cada despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (default, variantes `yolo26n`/`s`/`m`/`l`) o DETR ResNet-50 (alternativa); tracking BoT-SORT y postprocesado de cruce de linea |
| Parametros totales | No disponible (depende de la variante; no se publican cifras) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | Ingles (etiqueta `en`; no aplica realmente al ser vision) |
| Licencia | MIT (el paquete); YOLO26 es AGPL-3.0 y DETR es Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); pesos fuente en PyTorch |
| Entrada | 640x640 (YOLO26) / 800x800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26) / `[1, 100, 6]` (DETR) |
| Clases detectadas | `car` (2), `motorcycle` (3), `bus` (5), `truck` (7) |
| Hardware soportado | CPU, GPU, NPU (Intel) |
| Motor de inferencia | OpenVINO; integracion con DLStreamer |

## Arquitectura y entrenamiento

El componente de deteccion es un detector de objetos de una etapa: YOLO26 en sus variantes `n`, `s`, `m` y `l`, o bien DETR ResNet-50, un detector transformer sin NMS entrenado sobre COCO. El script de exportacion incrusta en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases de DETR, de modo que ambos modelos producen el mismo layout de salida y los mismos identificadores de clase; las muestras de OpenVINO y DLStreamer funcionan con cualquiera de los dos cambiando la constante `MODEL`.

Sobre la deteccion se aplica un rastreador BoT-SORT que asigna identificadores estables entre fotogramas y una capa fina de postprocesado que registra un evento de entrada o salida cuando el centroide de un vehiculo rastreado cruza una linea virtual (en la muestra, horizontal al 60 % de la altura del fotograma). El paquete no entrena modelos nuevos: reutiliza pesos preentrenados y se limita a exportar, cuantizar y orquestar el pipeline. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF. No se publican detalles sobre el dataset de entrenamiento de YOLO26 ni sobre el proceso de ajuste del rastreador.

## Capacidades

- Deteccion de vehiculos en tiempo real en cuatro clases: coche, motocicleta, autobus y camion.
- Seguimiento multiobjeto con BoT-SORT, manteniendo identificadores de trayectoria entre fotogramas.
- Registro de eventos direccionales de entrada y salida mediante cruce de linea virtual configurable.
- Funcionamiento sin necesidad de imagenes de referencia a corto plazo (etiqueta `short-term-imageless`).
- Exportacion a OpenVINO IR en FP32, FP16 e INT8 con cuantizacion post-entrenamiento.
- Ejecucion en CPU, GPU y NPU de Intel; compatible con DLStreamer para pipelines de video.
- Intercambio de detector (YOLO26 o DETR) sin cambiar el codigo de las muestras.
- Soporte de video de entrada y generacion de video de salida con cajas de deteccion dibujadas.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni vision generativa: es un pipeline de vision por computador.

## Casos de uso

- Gestion de aparcamientos: contar vehiculos que entran y salen de un parking colocando la linea virtual en la entrada; el rastreador evita dobles conteos cuando un coche se detiene sobre la linea.
- Analitica de peajes: registrar cada vehiculo que cruza un punto de peaje con marca de tiempo, util para aforos y facturacion aproximada.
- Monitorizacion de cocheras y flotas: seguimiento de entradas y salidas de autobuses y camiones en depositos, usando las clases `bus` y `truck`.
- Analisis de flujo de trafico: medir flujo direccional en intersecciones colocando lineas virtuales en cada ramal.
- Despliegue en edge con NPU o CPU Intel: al soportar FP16 e INT8 y ejecutarse en OpenVINO, es adecuado para camaras IP con computo limitado en el propio dispositivo.
- Integracion en pipelines de videovigilancia con DLStreamer: encadenar deteccion, tracking y eventos dentro de una arquitectura GStreamer existente.
- Prototipado rapido de analitica de movilidad: el script de exportacion descarga pesos, exporta y cuantiza en un solo paso, lo que permite validar el caso de uso con el video de muestra incluido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de mAP, latencia ni throughput para YOLO26 ni para DETR en este paquete.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible en la informacion proporcionada; depende de la variante (`yolo26n` a `yolo26l`) y de la precision.
- GPU recomendadas: no se especifican modelos concretos; el paquete declara soporte para GPU y NPU de Intel ademas de CPU.
- Compatibilidad por precision: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware consumer: si, al estar orientado a edge y soportar INT8; no se detallan modelos concretos de GPU consumer.
- Opciones de despliegue: OpenVINO (runtime nativo), DLStreamer para pipelines de video; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles; la model card recomienda las variantes pequenas (`yolo26n`, `yolo26s`) para despliegues de alto FPS en edge y las mayores para mejorar el recall en vehiculos lejanos.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (default en este paquete) | Detector de una etapa, variantes `n`/`s`/`m`/`l` | 640x640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en edge |
| DETR ResNet-50 (alternativa incluida) | Detector transformer sin NMS | 800x800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado, menor frame rate, licencia permisiva |
| Alternativas fuera del paquete | No disponible | No disponible | No disponible | No disponible | No se proporcionan comparativas con otros detectores |

La comparativa interna del paquete se limita a YOLO26 frente a DETR: YOLO26 prioriza rendimiento y DETR prioriza una licencia permisiva (Apache-2.0) a costa de menor velocidad. No hay datos de comparacion con otros detectores de vehiculos.

## Limitaciones y advertencias

- El paquete se distribuye bajo licencia MIT, pero el detector por defecto (YOLO26) es AGPL-3.0; el uso comercial del pipeline con YOLO26 puede quedar sujeto a obligaciones de la AGPL. DETR (Apache-2.0) es la alternativa si se requiere una licencia permisiva.
- No se publican cifras de precision (mAP) ni de latencia; cualquier estimacion de rendimiento en produccion debe medirse en el hardware objetivo.
- El rastreador y la logica de cruce de linea son una capa fina de postprocesado; no se documentan mecanismos avanzados frente a oclusiones prolongadas, cambios de carril o detecciones intermitentes.
- La muestra usa un rastreador de centroides simple y una linea horizontal al 60 % de la altura; la extension a otras geometrias de zona se menciona como posible, pero no se proporciona implementacion.
- El modelo detecta solo cuatro clases de vehiculo; no cubre peatones, ciclistas ni otros objetos.
- El paquete esta etiquetado como ingles, aunque al ser un modelo de vision el idioma no afecta a la inferencia.
- Requiere Python 3.11 o superior y un entorno con OpenVINO y DLStreamer instalados en el sistema; el entorno virtual debe crearse con `--system-site-packages`.
- La validacion se realizo con un stack de desarrollo RC1, lo que implica que algunas dependencias pueden cambiar.
- Riesgo de alucinacion no aplica (no es un modelo generativo); el riesgo principal es el de falsos positivos o negativos del detector y errores de conteo por cruces mal resueltos.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/vehicle-entry-exit-logging
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/vehicle-entry-exit-logging/resolve/main/export_and_quantize.sh
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Paper de BoT-SORT (arXiv:2206.14651): https://arxiv.org/abs/2206.14651
