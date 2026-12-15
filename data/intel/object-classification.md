# Intel/object-classification

## Resumen

Intel/object-classification es un caso de uso de analitica urbana ("Metro Analytics") publicado por Intel que combina un detector de objetos en tiempo real (YOLO26, con DETR como alternativa) con una capa de categorizacion semantica orientada a trafico. En lugar de reportar las 80 clases COCO individualmente, agrupa las detecciones relevantes en dos categorias de alto nivel: `People` (clase COCO `person`) y `Vehicles` (bicycle, car, motorcycle, bus, train y truck). El modelo se distribuye como OpenVINO IR y esta pensado para ejecutarse en CPU, GPU y NPU de Intel, con soporte de precisiones FP32, FP16 e INT8.

El repositorio no contiene pesos preentrenados listos para usar, sino un script (`export_and_quantize.sh`) que descarga los pesos originales de PyTorch (Ultralytics para YOLO26 o Hugging Face Transformers para DETR), los exporta a OpenVINO IR y, opcionalmente, los cuantiza a INT8 con NNCF. El tamano del repo es de 0.0 GB, coherente con este enfoque de "receta de exportacion" en lugar de distribucion de pesos. La relevancia actual radica en su orientacion a despliegues de edge en infraestructura urbana (semaforos, camaras de interseccion, analitica de tendencias) con licencia MIT sobre el codigo y el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (CNN, default) o DETR (transformer, alternativa) + capa de remapeo de clases a People/Vehicles |
| Parametros totales | No disponible (depende de la variante: yolo26n/s/m/l o detr-resnet-50) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision via NNCF) |
| Idiomas soportados | Ingles (etiquetas de clase: People, Vehicles) |
| Licencia | MIT (repositorio); YOLO26: AGPL-3.0; DETR: Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); pesos fuente en PyTorch |
| Tamano de entrada | 640x640 (YOLO26), 800x800 (DETR) |
| Salida | `[1, 300, 6]` (YOLO26), `[1, 100, 6]` (DETR) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU (Intel) |
| Libreria | openvino |

## Arquitectura y entrenamiento

El pipeline se compone de dos etapas: primero un detector de objetos (YOLO26 en su version por defecto, o DETR-ResNet-50 como alternativa) y despues una capa de postprocesado que remapea las clases COCO a las dos categorias de trafico. YOLO26 es un detector CNN en tiempo real de Ultralytics disponible en cuatro variantes (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`); las variantes pequenas se recomiendan para despliegues edge de alto FPS y las grandes mejoran el recall en objetos pequenos. DETR es un detector transformer sin NMS entrenado sobre COCO y publicado bajo Apache-2.0; el script de exportacion embebe la normalizacion, la decodificacion de cajas y el remapeo de clases dentro del OpenVINO IR, de modo que ambos modelos producen el mismo layout de salida y los mismos ids de clase.

No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento ni sobre si hubo tecnicas de ajuste fino adicionales (RLHF/DPO no aplican a un detector). El entrenamiento subyacente corresponde a los pesos originales de YOLO26 (Ultralytics) o DETR (Facebook), no a un reentrenamiento especifico de Intel. La innovacion tecnica destacable es la cuantizacion post-entrenamiento con NNCF a INT8 y la integracion con DLStreamer para pipelines de video en tiempo real.

## Capacidades

- Deteccion de objetos en imagenes y video en tiempo real con YOLO26 o DETR.
- Categorizacion semantica de trafico: agrupa las detecciones en `People` y `Vehicles`, ignorando el resto de clases COCO.
- Salida con layout uniforme `[1, N, 6]` (caja + clase + confianza) independiente del detector elegido.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad con DLStreamer para pipelines de analitica de video.
- Soporte de cuantizacion a INT8 con NNCF para maximizar el rendimiento en edge.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision, no de lenguaje).

## Casos de uso

- Concienciacion situacional en camaras urbanas: el modelo resume cada flujo de camara en conteos en vivo de `People` y `Vehicles`, lo que permite a los operadores obtener una vision inmediata de la escena sin procesar las 80 clases COCO.
- Operaciones urbanas automatizadas: los conteos por categoria alimentan la logica de temporizacion de semaforos, deteccion de congestion y despacho de recursos, gracias a la salida compacta y uniforme del modelo.
- Monitorizacion de intersecciones y rotondas: seguimiento de la mezcla de peatones y vehiculos en cruces concurridos, adecuado por la precision de YOLO26 en tiempo real y su capacidad de ejecutarse en edge.
- Analitica de tendencias: agregacion de conteos por categoria a lo largo del tiempo para entender patrones de trafico, aprovechando la salida consistente entre variantes del modelo.
- Despliegue en edge de alto FPS: las variantes `yolo26n` y `yolo26s` en INT8 sobre NPU o GPU Intel permiten procesar multiples flujos de video con baja latencia.
- Deteccion con requisitos de licencia permisiva: la alternativa DETR (Apache-2.0) permite integrar el modelo en productos comerciales sin las restricciones AGPL-3.0 de YOLO26, a costa de un menor frame rate.
- Pipelines de video con DLStreamer: integracion directa en infraestructura de analitica de video de Intel para procesar flujos de camaras de trafico en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explicita; al tratarse de un detector YOLO26n/s/m/l o DETR-ResNet-50, el consumo es bajo y cabe en memoria de CPU/NPU/GPU integrada, pero no se proporcionan cifras concretas.
- GPU recomendadas: GPU Intel (segun la model card, el modelo soporta CPU, GPU y NPU de Intel; no se especifican modelos concretos como Arc, A100 o H100).
- Cabe en hardware consumer: si, en CPU y GPU/NPU Intel; no se detallan modelos concretos de consumer GPU.
- Opciones de despliegue: OpenVINO (motor principal), DLStreamer para pipelines de video, exportacion via Ultralytics (YOLO26) o Hugging Face Transformers (DETR); cuantizacion con NNCF.
- Latencia y throughput estimados: no disponibles; la model card indica que las variantes `yolo26n` y `yolo26s` se recomiendan para alto FPS en edge y que DETR es mas pesado y corre a menor frame rate.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 en CPU, GPU y NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| YOLO26 (default, este repo) | No disponible (n/s/m/l) | 640x640 | AGPL-3.0 | OpenVINO | Maximo throughput en edge |
| DETR-ResNet-50 (alternativa en este repo) | No disponible | 800x800 | Apache-2.0 | OpenVINO | Transformer sin NMS, mas pesado, menor FPS |
| Detector COCO generico (80 clases) | No disponible | Variable | Variable | Variable | Reporta todas las clases; este repo las agrupa en People/Vehicles |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no incluye pesos preentrenados: es necesario ejecutar el script de exportacion, que descarga pesos de terceros (Ultralytics o Facebook) y requiere conexion a internet.
- La licencia MIT del repositorio no cubre los pesos de YOLO26, que estan bajo AGPL-3.0; el uso comercial de YOLO26 puede tener implicaciones de copyleft. DETR (Apache-2.0) es la alternativa permisiva.
- El modelo solo detecta las categorias `People` y `Vehicles`; el resto de clases COCO se ignoran, por lo que no es adecuado para tareas de deteccion general.
- Riesgo de alucinacion/falsos positivos inherente a los detectores de objetos, especialmente en escenas con oclusion o baja resolucion; no se proporcionan metricas de precision/recall.
- No hay informacion sobre sesgos del modelo ni sobre el rendimiento en condiciones de iluminacion adversa, clima o camaras de baja calidad.
- El modelo esta etiquetado solo para ingles en las etiquetas de clase; no es un modelo multilingue.
- La validacion previa se realizo con un stack RC1 de desarrollo; puede requerir versiones especificas de OpenVINO y DLStreamer.
- El script requiere Python 3.11+ y el flag `--system-site-packages` en el entorno virtual para acceder a los paquetes del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/object-classification
- Script de exportacion: https://huggingface.co/Intel/object-classification/resolve/main/export_and_quantize.sh
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR-ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer para Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
