# Intel/heatmap-generation

## Resumen

Heatmap Generation es un caso de uso de analitica de movilidad desarrollado por Intel que combina deteccion de objetos en video con agregacion de mapas de calor de velocidad. El paquete no es un modelo de lenguaje, sino un pipeline de vision por computador que detecta objetos en cada fotograma y colorea cada region de la escena segun la velocidad a la que se desplaza el trafico, generando una superposicion codificada por color (rojo = rapido, amarillo/verde = medio, azul = lento o estacionario).

El componente de deteccion subyacente es YOLO26 de Ultralytics (variantes `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`), con DETR (`detr-resnet-50` de Facebook) como alternativa basada en transformer y sin NMS. El modelo se exporta a OpenVINO IR y se cuantiza a INT8 mediante NNCF, con soporte para CPU, GPU y NPU de Intel, lo que lo hace adecuado para despliegue en el borde con alto rendimiento.

Su relevancia actual radica en que ofrece un flujo reproducible (scripts de exportacion, cuantizacion y muestras de OpenVINO y DLStreamer) para analitica de trafico y flujos peatonales en entornos de ciudad inteligente, con licencia MIT para el repositorio y precisiones FP32, FP16 e INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (CNN, por defecto) o DETR ResNet-50 (transformer, alternativa); pipeline de agregacion de heatmap de velocidad |
| Parametros totales | No disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen 640 x 640 en YOLO26 y 800 x 800 en DETR) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision mediante NNCF) |
| Idiomas soportados | Ingles (etiquetas de clases COCO) |
| Licencia | MIT para el repositorio; YOLO26 bajo AGPL-3.0 y DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml` / `.bin`); pesos originales en PyTorch |

## Arquitectura y entrenamiento

El pipeline se compone de dos etapas. La primera es un detector de objetos: YOLO26, un detector en tiempo real de Ultralytics disponible en cuatro variantes de tamano (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) con entrada de 640 x 640 y salida `[1, 300, 6]`; o bien DETR ResNet-50, un detector basado en transformer y sin NMS con entrada de 800 x 800 y salida `[1, 100, 6]`. El script de exportacion integra en el IR de OpenVINO la normalizacion de DETR, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo formato de salida y los mismos identificadores de clase.

La segunda etapa calcula el desplazamiento por fotograma de cada deteccion como estimacion de velocidad, lo deposita sobre la huella del objeto y lo promedia por localizacion con suavizado gaussiano para producir la superposicion coloreada. El modelo detecta las 80 clases de COCO, y el heatmap se colorea segun la velocidad del objeto. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF. No se dispone de informacion sobre el numero de tokens, composicion del dataset de entrenamiento ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en video sobre las 80 clases de COCO.
- Estimacion de velocidad por objeto a partir del desplazamiento entre fotogramas.
- Agregacion de mapas de calor de velocidad con suavizado gaussiano y codificacion por color (rojo rapido, amarillo/verde medio, azul lento).
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con DLStreamer para pipelines de analitica de video.
- Exportacion y cuantizacion automatizadas (FP32, FP16, INT8) mediante script.
- Soporte de dos detectores intercambiables (YOLO26 y DETR) con el mismo formato de salida.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de lenguaje, al no ser un modelo de lenguaje.

## Casos de uso

- Mapeo de velocidad de trafico: el pipeline detecta vehiculos en cada fotograma y colorea las vias segun su velocidad, permitiendo identificar corredores rapidos y carriles congestionados en camaras de trafico urbano.
- Deteccion de congestion: al promediar la velocidad por localizacion con suavizado gaussiano, las zonas persistentemente lentas (azul) quedan resaltadas para planificacion de seguridad vial.
- Analisis de flujo peatonal: el modelo compara vias de paso rapido frente a zonas de permanencia, util para diseno de espacios publicos y estaciones.
- Deteccion de incidentes: la identificacion de movimientos inusualmente rapidos o detenidos permite marcar posibles incidentes en tiempo real sobre el video.
- Analitica de movilidad en el borde: con las variantes `yolo26n` y `yolo26s` y cuantizacion INT8, el pipeline puede ejecutarse en dispositivos Intel de bajo consumo para despliegues de alta tasa de fotogramas.
- Integracion en pipelines de video con DLStreamer: el modelo se integra en flujos de analitica de video existentes para alimentar paneles de movilidad o sistemas de alerta.
- Seleccion de detector segun requisito de licencia: en entornos que exigen licencia permisiva, DETR (Apache-2.0) sustituye a YOLO26 (AGPL-3.0) con el mismo formato de salida y las mismas muestras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repositorio es de 0,1 GB y el modelo se exporta a OpenVINO IR en FP32, FP16 o INT8.
- GPU recomendadas: hardware Intel con soporte OpenVINO (CPU, GPU y NPU); no se especifican modelos concretos de GPU.
- Compatibilidad por precision: FP32 en CPU y GPU (no en NPU); FP16 e INT8 en CPU, GPU y NPU.
- Cabe en hardware de consumo: si, al ejecutarse en CPU y NPU de Intel con cuantizacion INT8; no se detallan modelos concretos.
- Opciones de despliegue: OpenVINO (runtime), DLStreamer, y scripts de exportacion con Ultralytics o Hugging Face Transformers y NNCF para cuantizacion.
- Latencia y throughput estimados: no disponibles; la model card recomienda las variantes `yolo26n` y `yolo26s` para despliegue de alto FPS en el borde y las mayores para mejorar el recall en objetos pequenos o lejanos.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en dispositivos de borde |
| DETR | `detr-resnet-50` | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y menor tasa de fotogramas |

## Limitaciones y advertencias

- La licencia del repositorio es MIT, pero YOLO26 (modelo por defecto) esta bajo AGPL-3.0, lo que puede restringir el uso comercial; DETR (Apache-2.0) es la alternativa permisiva.
- La estimacion de velocidad se basa en el desplazamiento por fotograma, por lo que depende de la tasa de fotogramas y de la calibracion de la camara; no se documentan metodos de calibracion.
- El heatmap se colorea segun velocidad relativa y no se especifican umbrales absolutos en km/h.
- El modelo detecta las 80 clases de COCO y esta orientado a trafico y flujos peatonales; no se documenta rendimiento en dominios fuera de COCO.
- El idioma soportado es ingles para las etiquetas de clase.
- No se han publicado benchmarks ni metricas de precision/recall en la informacion disponible.
- La validacion previa se realizo con la pila de desarrollo RC1, por lo que pueden existir diferencias con versiones estables.
- El script requiere Python 3.11+ y el flag `--system-site-packages` para acceder a los paquetes de OpenVINO y DLStreamer instalados en el sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/heatmap-generation
- YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/heatmap-generation/resolve/main/export_and_quantize.sh
- Paper de referencia (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
