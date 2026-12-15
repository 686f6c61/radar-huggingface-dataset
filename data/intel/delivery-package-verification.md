# Intel/delivery-package-verification

## Resumen

Delivery/Package Verification es un caso de uso de deteccion de objetos publicado por Intel dentro de su familia de modelos optimizados para OpenVINO, orientado a la verificacion de paquetes y equipajes en flujos de video de vigilancia. El modelo no se entrena desde cero: se construye sobre detectores genericos preentrenados en COCO (YOLO26 de Ultralytics como opcion por defecto, o DETR de Facebook como alternativa) y se filtra en tiempo de ejecucion a las clases COCO `backpack`, `handbag` y `suitcase`, que se remapean a una unica clase de salida llamada `package`.

La propuesta es deliberadamente pragmatica: en lugar de requerir un modelo entrenado a medida, aprovecha clases existentes de COCO que cubren razonablemente escenarios de reparto (un mensajero con una caja, una maleta en una cinta, una mochila abandonada) y ofrece el pipeline completo de exportacion a OpenVINO IR, cuantizacion INT8 con NNCF y ejecucion sobre CPU, GPU y NPU de Intel. Se distribuye con scripts de exportacion y ejemplos de DLStreamer, lo que lo hace relevante para despliegues de analitica de video en el borde (edge) con hardware Intel, donde el rendimiento y la compatibilidad con el stack de inferencia importan mas que la precision absoluta de deteccion.

El repositorio es ligero (0,0 GB) porque no almacena pesos: el script descarga los pesos originales de PyTorch y genera el modelo OpenVINO en local. El modelo esta etiquetado como pipeline de `object-detection`, con licencia MIT para el repositorio, aunque las licencias de los modelos base subyacentes difieren (AGPL-3.0 para YOLO26, Apache-2.0 para DETR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (CNN, por defecto) o DETR ResNet-50 (transformer, alternativa) |
| Parametros totales | No disponible (depende de la variante: yolo26n/s/m/l o detr-resnet-50) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | Ingles (etiqueta `en`; las clases de salida son `package`) |
| Licencia | MIT para el repositorio; AGPL-3.0 para YOLO26 y Apache-2.0 para DETR |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`); pesos originales en PyTorch descargados por script |
| Tamano de entrada | 640 x 640 (YOLO26); 800 x 800 (DETR) |
| Formato de salida | `[1, 300, 6]` (YOLO26); `[1, 100, 6]` (DETR) |
| Clases detectadas | `package` (remapeo de `backpack`, `handbag`, `suitcase` de COCO) |
| Motor de inferencia | OpenVINO |
| Hardware soportado | CPU, GPU, NPU |
| Variantes disponibles | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`, `detr-resnet-50` |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa (YOLO26) o un detector transformer sin NMS (DETR ResNet-50), ambos preentrenados sobre el dataset COCO. No hay entrenamiento adicional ni fine-tuning especifico para paquetes: la adaptacion al caso de uso se realiza mediante filtrado y remapeo de clases en la salida, de modo que las detecciones de `backpack`, `handbag` y `suitcase` se presentan como `package`. El script de exportacion embebe en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases, de forma que ambas arquitecturas producen el mismo esquema de salida y los mismos identificadores de clase.

La innovacion tecnica principal no esta en la arquitectura sino en el pipeline de despliegue: exportacion a OpenVINO IR, cuantizacion INT8 con NNCF, compatibilidad con DLStreamer para analitica de video y ejecucion uniforme en CPU, GPU y NPU de Intel. La tabla de compatibilidad de precisiones indica que FP32 solo funciona en CPU y GPU, mientras que FP16 e INT8 funcionan en CPU, GPU y NPU. Las variantes mas pequenas (`yolo26n`, `yolo26s`) se recomiendan para despliegues de alto FPS en el borde, y las mayores (`yolo26m`, `yolo26l`) mejoran el recall en paquetes lejanos o parcialmente ocluidos. No se proporcionan datos sobre el numero de tokens, composicion del dataset ni uso de RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Deteccion de objetos en tiempo real en flujos de video y en imagenes individuales.
- Deteccion especifica de paquetes, bolsas y equipajes mediante el remapeo de clases COCO a `package`.
- Conteo de paquetes en cintas transportadoras o zonas de descarga.
- Ejecucion en CPU, GPU y NPU de Intel con el mismo modelo OpenVINO IR.
- Cuantizacion INT8 para reducir el coste computacional y aumentar el throughput.
- Integracion con DLStreamer para pipelines de analitica de video.
- Combinable con `ocr-text-recognition` de Intel para leer etiquetas o texto en los paquetes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo de vision generativo, audio ni thinking mode.

## Casos de uso

- Monitorizacion de muelles de descarga: el modelo detecta paquetes colocados o retirados en una zona de carga y permite verificar que el flujo de mercancia coincide con lo esperado, usando las variantes `yolo26n` o `yolo26s` para mantener alto FPS en camaras fijas.
- Deteccion de equipaje abandonado: al filtrar las clases `backpack`, `handbag` y `suitcase` como `package`, el modelo puede marcar bolsas sin vigilancia en andenes o vestibulos, con `yolo26m` o `yolo26l` si se necesita mayor recall en objetos lejanos.
- Conteo de paquetes en cinta transportadora: la salida `[1, 300, 6]` de YOLO26 permite contar detecciones por fotograma y agregar totales en un pipeline de DLStreamer, con cuantizacion INT8 para despliegue en NPU.
- Prevencion de robos: el modelo alerta cuando un paquete desaparece de una zona monitorizada comparando detecciones entre fotogramas consecutivos, aprovechando la inferencia de baja latencia en GPU o NPU.
- Verificacion de entregas en punto de recogida: combinado con `ocr-text-recognition`, el sistema detecta el paquete y lee la etiqueta para confirmar la identidad del envio antes de la entrega.
- Analitica de video en el borde con hardware Intel: al exportarse a OpenVINO IR y soportar CPU, GPU y NPU, el modelo se integra en equipos sin GPU dedicada, usando FP16 o INT8 para reducir el consumo.
- Prototipado rapido de casos de uso de deteccion de paquetes: el script `export_and_quantize.sh` descarga pesos, exporta a OpenVINO y cuantiza en un solo paso, lo que permite evaluar el modelo con una imagen y un video de prueba sin entrenar nada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un detector ligero y ejecutarse en OpenVINO, el consumo depende de la variante (`yolo26n` es la mas ligera y `yolo26l` la mas pesada) y de la precision (FP32, FP16 o INT8).
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta GPU de Intel a traves de OpenVINO. No se mencionan A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el modelo esta orientado a CPU, GPU y NPU de Intel, no a GPU NVIDIA.
- Opciones de despliegue: OpenVINO (runtime nativo), DLStreamer para pipelines de video, y scripts de exportacion con Ultralytics o Hugging Face Transformers segun el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles; la model card solo indica que las variantes `yolo26n` y `yolo26s` se recomiendan para despliegues de alto FPS en el borde y que DETR es mas pesado y corre a menor frame rate.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU; FP16 e INT8 en CPU, GPU y NPU.
- Requisitos de software: Python 3.11+, OpenVINO GenAI y DLStreamer (guia de instalacion en Ubuntu), con el entorno virtual creado con `--system-site-packages`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | CNN, una etapa | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Mayor throughput en el borde; variantes n/s/m/l |
| DETR ResNet-50 | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado, menor frame rate; licencia permisiva |
| Delivery/Package Verification (este repo) | Envoltorio OpenVINO sobre YOLO26 o DETR | 640 x 640 o 800 x 800 | `[1, 300, 6]` o `[1, 100, 6]` | MIT (repo) | Remapeo a clase `package`; scripts de exportacion y cuantizacion |

La comparativa se limita a las dos arquitecturas base que el propio repositorio ofrece; no se dispone de datos de benchmarks frente a otros detectores de paquetes.

## Limitaciones y advertencias

- El modelo no esta entrenado especificamente para paquetes: depende de que las clases COCO `backpack`, `handbag` y `suitcase` cubran el objeto, lo que puede fallar con cajas de carton, paquetes pequenos o envios sin forma de bolsa o maleta.
- Riesgo de falsos positivos y falsos negativos en objetos parcialmente ocluidos o lejanos; las variantes mayores mejoran el recall pero reducen el FPS.
- La licencia del repositorio es MIT, pero YOLO26 se distribuye bajo AGPL-3.0, lo que puede restringir el uso comercial si se elige esa variante; DETR es Apache-2.0 y evita ese problema.
- El modelo solo etiqueta en ingles (`en`) y la unica clase de salida es `package`; no proporciona subtipos ni atributos del paquete.
- No es un modelo de lenguaje: no soporta razonamiento, tool calling, agentes ni generacion de texto.
- La validacion se realizo con el stack de desarrollo RC1; pueden existir diferencias con versiones estables de OpenVINO o DLStreamer.
- El repositorio no incluye pesos: requiere ejecutar el script de exportacion y descargar los pesos originales, lo que anade dependencias de red y de las librerias `ultralytics`, `transformers`, `torch` y `nncf`.
- Para leer etiquetas o texto en los paquetes es necesario combinar el modelo con `ocr-text-recognition`; por si solo no realiza OCR.

## Enlaces

- Hugging Face: https://huggingface.co/Intel/delivery-package-verification
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 en Hugging Face: https://huggingface.co/facebook/detr-resnet-50
- Caso de uso OCR de Intel: https://huggingface.co/Intel/ocr-text-recognition
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/delivery-package-verification/resolve/main/export_and_quantize.sh
