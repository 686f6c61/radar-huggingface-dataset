# Intel/object-classification

## Resumen

Object Classification es un caso de uso de analitica urbana ("Metro Analytics") publicado por Intel en Hugging Face, no un modelo de lenguaje. Se trata de un pipeline de deteccion y categorizacion de objetos orientado a vigilancia de trafico: detecta objetos con el detector YOLO26 de Ultralytics y agrupa las detecciones en dos categorias semanticas de alto nivel, `People` y `Vehicles`, en lugar de reportar las 80 clases COCO por separado. El objetivo es dar a operadores municipales una imagen inmediata de la escena (cuantas personas y cuantos vehiculos hay en un cruce, una rotonda o una camara urbana).

El repositorio empaqueta los pesos exportados a OpenVINO IR y scripts de exportacion y cuantizacion, con soporte para FP32, FP16 e INT8 (cuantizacion post-entrenamiento con NNCF). La inferencia se ejecuta sobre CPU, GPU y NPU de Intel mediante OpenVINO, y los ejemplos de integracion usan DLStreamer. Existe una alternativa basada en DETR (detr-resnet-50 de Facebook) que produce el mismo formato de salida y los mismos identificadores de clase, pensada para quien prefiera un detector transformer con licencia permisiva.

La relevancia actual del repositorio es practica: demuestra un patron de despliegue de vision por computador en el edge con cuantizacion INT8 y runtime OpenVINO, y ofrece variantes de YOLO26 (n, s, m, l) para equilibar throughput y recall. No es un modelo fundacional ni un LLM: es un artefacto de despliegue con licencia MIT en el repositorio, aunque los pesos subyacentes de YOLO26 estan bajo AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos: YOLO26 (Ultralytics, por defecto) o DETR con backbone ResNet-50 (alternativa) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision, cuantizacion post-entrenamiento con NNCF) |
| Idiomas soportados | en (etiquetas y documentacion) |
| Licencia | MIT para el repositorio; pesos YOLO26 bajo AGPL-3.0; DETR bajo Apache-2.0 |
| Formato de pesos | OpenVINO IR (.xml/.bin); pesos fuente PyTorch (Ultralytics / Hugging Face Transformers) |

Otros datos tecnicos: entrada de 640 x 640 para YOLO26 y 800 x 800 para DETR; salida `[1, 300, 6]` para YOLO26 y `[1, 100, 6]` para DETR; variantes YOLO26 disponibles: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`; tamano del repositorio 0.0 GB; 130 descargas y 2 likes en el momento de la consulta.

## Arquitectura y entrenamiento

El componente principal es YOLO26, un detector de objetos en tiempo real de la familia Ultralytics. El repositorio no entrena un modelo nuevo: descarga los pesos PyTorch originales, los exporta a OpenVINO IR y, opcionalmente, aplica cuantizacion post-entrenamiento con NNCF usando un fotograma del video de muestra incluido (`test_video.mp4`, rotonda urbana a 640x360). La model card advierte explicitamente que ese conjunto de calibracion es solo de muestra y que, para precision en produccion, debe sustituirse por un conjunto representativo de fotogramas del despliegue objetivo.

La innovacion tecnica del artefacto no esta en el detector sino en la capa de post-proceso: el script de exportacion integra en el grafo OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases, de modo que tanto YOLO26 como DETR emiten el mismo layout de salida y los mismos identificadores de clase. Esa uniformidad permite que las mismas muestras de OpenVINO y DLStreamer funcionen con cualquiera de los dos detectores, seleccionado mediante una constante `MODEL`. La categorizacion agrupa la clase COCO `person` en `People` y las clases `bicycle`, `car`, `motorcycle`, `bus`, `train` y `truck` en `Vehicles`; el resto de clases se descarta. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento ni si hubo RLHF/DPO (no aplica a un detector).

## Capacidades

- Deteccion de objetos en imagenes y video con YOLO26 o DETR.
- Categorizacion de trafico en dos grupos semanticos: `People` y `Vehicles`.
- Filtrado de clases irrelevantes para mantener la salida centrada en seguridad vial.
- Exportacion a OpenVINO IR en FP32, FP16 e INT8.
- Cuantizacion post-entrenamiento con NNCF a partir de un conjunto de calibracion configurable.
- Inferencia en CPU, GPU y NPU de Intel mediante OpenVINO.
- Integracion con DLStreamer para pipelines de video.
- Compatibilidad de salida entre YOLO26 y DETR (mismo layout y class ids).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un modelo de vision.

## Casos de uso

- Situacional de camaras urbanas: resumir cada feed como recuentos en vivo de `People` y `Vehicles`, adecuado porque la salida agregada reduce el ruido de 80 clases a dos categorias operativas.
- Operaciones municipales automatizadas: alimentar los recuentos por categoria en la logica de temporizacion semaforica, gestion de congestion y despacho de servicios, gracias a la latencia baja de las variantes `yolo26n` y `yolo26s` en INT8 sobre CPU o NPU.
- Monitorizacion de intersecciones y rotondas: seguir la mezcla de peatones y vehiculos en cruces concurridos, con la variante `yolo26m` o `yolo26l` si se necesita mayor recall en objetos pequenos.
- Analitica de tendencias: agregar recuentos por categoria a lo largo del tiempo para caracterizar patrones de trafico, usando el pipeline DLStreamer para procesar flujos continuos.
- Despliegue en edge con requisitos de licencia permisiva: elegir DETR (Apache-2.0) cuando la AGPL-3.0 de YOLO26 no sea aceptable, aceptando menor framerate y mayor coste computacional (entrada 800 x 800).
- Prototipado rapido en hardware Intel: el script `export_and_quantize.sh` descarga pesos, exporta a OpenVINO IR y cuantiza en un solo paso, lo que permite validar un caso de uso de vision antes de invertir en un pipeline de produccion.
- Vigilancia de aforo peatonal en espacios publicos: contar personas por fotograma y agregar series temporales para estimar ocupacion, apoyandose en la cuantizacion INT8 para ejecutar en NPU de bajo consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende de la variante (n, s, m, l) y de la precision.
- GPU recomendadas: no se especifican modelos concretos; la model card indica soporte para CPU, GPU y NPU de Intel mediante OpenVINO.
- Compatibilidad de precision por dispositivo: FP32 en CPU y GPU (no en NPU); FP16 en CPU, GPU y NPU; INT8 en CPU, GPU y NPU.
- Opciones de despliegue: OpenVINO Runtime, DLStreamer, exportacion desde Ultralytics (YOLO26) o Hugging Face Transformers (DETR), cuantizacion con NNCF.
- Latencia y throughput: no disponibles; la model card solo indica que las variantes `yolo26n` y `yolo26s` estan recomendadas para despliegue edge de alto FPS y que DETR es mas pesado y corre a menor framerate.
- Entorno: Python 3.11 o superior, entorno virtual con `--system-site-packages` para acceder a OpenVINO y DLStreamer instalados en el sistema.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (variantes n/s/m/l) | Detector YOLO | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en edge; recall mejorable con variantes mayores |
| DETR (detr-resnet-50) | Transformer sin NMS | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Mas pesado, menor framerate; licencia permisiva |
| Detector COCO generico | no disponible | no disponible | 80 clases | no disponible | Reporta todas las clases, sin agrupacion People/Vehicles |

La comparativa se limita a las dos opciones incluidas en el propio repositorio; no se dispone de datos de rendimiento comparado con otros detectores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo reconoce las clases de trafico definidas; cualquier otro objeto COCO se descarta, lo que puede ocultar informacion relevante en escenas no viales.
- La calibracion INT8 usa un unico fotograma del video de muestra; en produccion es imprescindible sustituirlo por un conjunto representativo o la precision puede degradarse.
- La licencia MIT del repositorio no cubre los pesos de YOLO26, que estan bajo AGPL-3.0; el uso comercial de esos pesos requiere revisar las obligaciones de dicha licencia. DETR (Apache-2.0) es la alternativa si se necesita una licencia permisiva.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Idioma de etiquetas y documentacion: solo ingles.
- Riesgo de falsos negativos y positivos inherente a la deteccion de objetos, especialmente en objetos pequenos o con oclusion; las variantes mayores mejoran el recall a costa de throughput.
- La model card indica que la validacion previa se hizo con el stack de desarrollo RC1; conviene verificar la matriz de soporte de dispositivos antes de elegir runtime.
- No se publican datos de sesgo, benchmarks ni evaluacion de precision en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Intel/object-classification
- Script de exportacion y cuantizacion: https://huggingface.co/Intel/object-classification/resolve/main/export_and_quantize.sh
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
- OpenVINO (Intel): https://www.intel.com/content/www/us/en/developer/tools/openvino-toolkit/overview.html
- DLStreamer: https://github.com/open-edge-platform/dlstreamer
- NNCF (cuantizacion): https://github.com/openvinotoolkit/nncf
