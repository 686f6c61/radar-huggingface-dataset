# Intel/crowd-detection

## Resumen

Crowd Detection es un caso de uso de analitica para metro publicado por Intel dentro de su ecosistema OpenVINO. No se trata de un modelo de lenguaje, sino de un detector de objetos orientado a contar personas en flujos de video para estimar ocupacion y detectar aglomeraciones. Se construye sobre YOLO26 de Ultralytics (variantes `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`), con DETR (`detr-resnet-50` de Facebook) como alternativa basada en transformer.

El modelo se exporta a OpenVINO IR y se filtra en tiempo de ejecucion a la clase `person` (clase 0 de COCO). Soporta precisiones FP32, FP16 e INT8 (cuantizacion mixta con NNCF) y ejecucion en CPU, GPU y NPU. Su relevancia actual radica en que ofrece un pipeline listo para produccion en edge con DLStreamer, pensado para despliegues de alta tasa de fotogramas en estaciones y recintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (por defecto) o DETR (alternativa transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | en (etiqueta de la model card) |
| Licencia | MIT (repositorio); pesos base: AGPL-3.0 para YOLO26, Apache-2.0 para DETR |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`), exportado desde PyTorch |

## Arquitectura y entrenamiento

YOLO26 es un detector de objetos en tiempo real entrenado sobre el dataset COCO; la variante por defecto es `yolo26n`. El modelo se exporta a OpenVINO IR y, opcionalmente, se cuantiza a INT8 mediante cuantizacion post-entrenamiento con NNCF. En tiempo de ejecucion se filtra la salida a la clase `person` (COCO clase 0). Las variantes disponibles son `yolo26n`, `yolo26s`, `yolo26m` y `yolo26l`; las mas pequenas (`n`, `s`) se recomiendan para despliegues edge de alto FPS y las mayores mejoran el recall en aglomeraciones densas.

La alternativa DETR (`detr-resnet-50`) es un detector basado en transformer, sin NMS, entrenado tambien sobre COCO y con licencia Apache-2.0. El script de exportacion incrusta la normalizacion, la decodificacion de cajas y el remapeo de clases dentro del IR de OpenVINO, de modo que DETR produce el mismo layout de salida y los mismos identificadores de clase que YOLO26. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el proceso de ajuste, al no ser aplicable a un detector de vision.

## Capacidades

- Deteccion de objetos de la clase `person` en imagenes y video.
- Conteo de personas en tiempo real para estimar ocupacion.
- Salida con layout `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR.
- Ejecucion en CPU, GPU y NPU mediante OpenVINO.
- Compatibilidad con DLStreamer para pipelines de video.
- Soporte de precisiones FP32, FP16 e INT8.
- Seleccion de modelo (YOLO26 o DETR) mediante una constante `MODEL` en los scripts de ejemplo.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agentes.

## Casos de uso

- Ocupacion de andenes: contar pasajeros en espera en andenes de estacion usando `yolo26s` o `yolo26m` para mantener recall en aglomeraciones, con salida de conteo por fotograma.
- Flujo de entrada y salida: monitorizar el transito peatonal en puertas y tornos mediante DLStreamer, agregando conteos por intervalo para estimar el caudal.
- Alertas de aglomeracion: disparar notificaciones cuando el conteo de personas supera un umbral configurable, utilizando el conteo por fotograma como senal de disparo.
- Seguridad publica: apoyo a la conciencia situacional en intercambiadores de transporte y recintos, con deteccion en tiempo real en CPU o NPU.
- Despliegue en edge de alto FPS: usar `yolo26n` o `yolo26s` en precision INT8 sobre NPU o CPU para maximizar la tasa de fotogramas por dispositivo.
- Sustitucion por detector con licencia permisiva: emplear DETR (`detr-resnet-50`, Apache-2.0) cuando se requiera una licencia permisiva, aceptando un mayor coste computacional y menor tasa de fotogramas.
- Analitica de aforo en recintos: integrar el conteo en paneles de ocupacion para control de aforo, con la misma API de OpenVINO y DLStreamer que el resto de muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo se ejecuta en CPU, GPU y NPU con OpenVINO.
- GPU recomendadas: no se especifican modelos concretos; se indica soporte generico de GPU, CPU y NPU.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware consumer: no se confirma de forma explicita, pero el soporte de CPU y NPU con INT8 sugiere despliegue en equipos edge.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer, exportacion a OpenVINO IR y cuantizacion con NNCF.
- Latencia y throughput: no disponibles; la model card menciona que las variantes `yolo26n` y `yolo26s` se recomiendan para alto FPS en edge, sin cifras concretas.
- Requisitos de entorno: Python 3.11 o superior, con `--system-site-packages` para acceder a OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Mayor throughput en edge |
| DETR | `detr-resnet-50` | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS, mas pesado y menor FPS |

## Limitaciones y advertencias

- La licencia MIT del repositorio no cubre los pesos base: YOLO26 se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft para uso comercial; DETR es Apache-2.0.
- La calibracion INT8 incluida usa una unica imagen de ejemplo; para precision en produccion debe sustituirse por un conjunto representativo de fotogramas del sitio de despliegue.
- El modelo solo detecta la clase `person`; no cubre otros objetos ni tareas.
- No se dispone de datos sobre sesgos, tasas de alucinacion (no aplica a un detector) ni metricas de precision publicadas.
- La model card etiqueta el idioma como `en`, aunque al ser un detector de vision la relevancia linguistica es limitada.
- El modelo se distribuye como caso de uso y scripts de exportacion, no como pesos preentrenados listos para descargar en el repositorio (tamano del repo: 0.0 GB).
- La validacion previa se realizo con el stack de desarrollo RC1; conviene verificar compatibilidad con versiones estables de OpenVINO y DLStreamer.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/crowd-detection
- Documentacion de YOLO26: https://docs.ultralytics.com/models/yolo26/
- DETR en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
