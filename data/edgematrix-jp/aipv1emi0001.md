# Edgematrix-JP/AIPV1EMI0001

## Resumen

AIPV1EMI0001 es un repositorio de Hugging Face publicado por Edgematrix-JP que contiene motores TensorRT precompilados para tres detectores de objetos de la familia YOLO (YOLO26n, YOLOv10n y YOLOv7-tiny), empaquetados para su uso con EdgeAI Station Update Pack 8 sobre NVIDIA Jetson Orin NX de 16 GB. No se trata de un modelo de lenguaje ni de un modelo entrenado por el autor: es un artefacto de despliegue que compila pesos upstream (Ultralytics y WongKinYiu) a engines específicos de hardware y versión de TensorRT.

El paquete resuelve un problema de reproducibilidad y despliegue en el borde: los engines de TensorRT son dependientes de la GPU, del JetPack y de la versión de TensorRT, por lo que distribuir los binarios ya compilados (con sumas SHA-256 verificables) ahorra al integrador el proceso de exportación y compilación. Cada engine se corresponde con el usado en los informes de capacidad de cámara del proyecto, lo que permite auditar que el binario desplegado coincide con el medido.

La relevancia actual es acotada pero concreta: para pipelines de videovigilancia y analítica en el borde con DeepStream 7.0 sobre Jetson, ofrece tres alternativas de detector con licencias distintas (AGPL-3.0 para YOLO26n y YOLOv10n, GPL-3.0 para YOLOv7-tiny) y huellas verificables. El repositorio ocupa 0,1 GB y no incluye pesos fuente, sino únicamente los engines compilados y sus metadatos de construcción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tres detectores YOLO: YOLO26n, YOLOv10n y YOLOv7-tiny (CNN de deteccion de objetos) |
| Parametros totales | no disponible (no se declara el numero de parametros de cada variante) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (compilado con `trtexec --fp16`); no se garantiza que todas las capas usen kernels FP16 |
| Idiomas soportados | no disponible (no aplica a deteccion de objetos; las etiquetas de clase dependen del dataset upstream) |
| Licencia | `other` en el repo; pesos: AGPL-3.0 (YOLO26n, YOLOv10n), GPL-3.0 (YOLOv7-tiny) |
| Formato de pesos | Engines TensorRT (`.engine`) para Jetson Orin NX 16 GB, JetPack 6.0 / L4T R36.3.0, CUDA 12.2, TensorRT 8.6.2.3, DeepStream 7.0; tags `onnx`, `tensorrt` |
| Entrada | 640 × 640 RGB |
| Perfil de batch dinamico | 1 / 8 / 8 |
| Postprocesado | YOLOv7-tiny incluye plugin `EfficientNMS_TRT`; los otros usan cabeceras NMS-free |
| Tamano del repositorio | 0,1 GB |
| Libreria declarada | tensorrt |

## Arquitectura y entrenamiento

Los tres engines corresponden a arquitecturas YOLO de tercera generacion distintas, todas ellas redes convolucionales de una sola etapa para deteccion de objetos. YOLO26n y YOLOv10n son variantes "nano" de Ultralytics; YOLOv10 introduce cabeceras de deteccion sin NMS (NMS-free), lo que explica que sus engines no requieran el plugin de supresion de no maximos. YOLOv7-tiny, de WongKinYiu, es una variante compacta que si depende de `EfficientNMS_TRT` en el grafo TensorRT.

El autor no entrena ni ajusta pesos: el repositorio contiene exclusivamente los binarios compilados a partir de pesos upstream, junto con `build_info.json` (digest de cada engine, URL y checksum de los pesos fuente, sabor y stack objetivo) y `SHA256SUMS`. La compilacion se realizo con `trtexec --fp16` sobre Jetson Orin NX 16 GB con JetPack 6.0, CUDA 12.2, TensorRT 8.6.2.3 y DeepStream 7.0. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que no aplican a este tipo de artefacto.

## Capacidades

- Deteccion de objetos en tiempo real sobre flujo de camara, con clases propias de los pesos upstream (persona, coche, camion, etc., segun el dataset de entrenamiento de cada YOLO).
- Tres sabores intercambiables con el mismo contrato de entrada (640 × 640 RGB) y perfil de batch dinamico 1/8/8, lo que permite comparar detectores sin cambiar el pipeline.
- Integracion nativa con DeepStream 7.0 mediante los engines TensorRT y, en el caso de YOLOv7-tiny, el plugin `EfficientNMS_TRT`.
- Verificacion de integridad criptografica: `sha256sum -c SHA256SUMS` y `build_info.json` permiten auditar que el binario coincide con el reportado en el informe de capacidad.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de objetos, no un modelo generativo.

## Casos de uso

- Videovigilancia en el borde con Jetson Orin NX: desplegar el engine directamente en DeepStream 7.0 para contar personas y vehiculos en directo, sin necesidad de exportar ni compilar en el dispositivo. El perfil de batch 1/8/8 permite ajustar el numero de streams simultaneos.
- Analitica de aforo y trafico en camaras IP: usar YOLO26n o YOLOv10n como detector base con cabecera NMS-free, reduciendo latencia de postprocesado frente a variantes que requieren NMS.
- Benchmarking de capacidad de camaras: como los engines coinciden con los usados en el informe de capacidad del repositorio, sirven para reproducir las mediciones de throughput por stream en un Orin NX 16 GB.
- Prototipado rapido en entornos con JetPack 6.0: al estar precompilados, eliminan el paso de `trtexec` y permiten validar el pipeline de deteccion en minutos.
- Comparativa de detectores en produccion: intercambiar YOLO26n, YOLOv10n y YOLOv7-tiny manteniendo la misma entrada y el mismo stack para medir precision frente a latencia en el hardware real.
- Auditoria de cadena de suministro de modelos: verificar con `SHA256SUMS` y `build_info.json` que el engine desplegado corresponde a los pesos upstream declarados, util en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite al informe de capacidad de camara del repositorio de GitHub (`doc/benchmarks/orin-nx-16gb-jp6.0/capacity.md`) para los valores de rendimiento, pero dichos numeros no se incluyen en la model card proporcionada.

## Requisitos de hardware

- Hardware objetivo: NVIDIA Jetson Orin NX 16 GB. Los engines son especificos de hardware y de version de TensorRT; no son portables a otras GPU sin recompilar.
- Stack obligatorio: JetPack 6.0 / L4T R36.3.0, CUDA 12.2, TensorRT 8.6.2.3 y DeepStream 7.0 (EdgeAI Station Update Pack 8).
- VRAM estimada: no disponible. El repositorio ocupa 0,1 GB, pero no se declara el consumo en memoria en ejecucion de cada engine.
- GPU de consumo: no aplica; los engines estan compilados para la iGPU Ampere de Orin NX. En una RTX 4090 u otra GPU de escritorio habria que recompilar con los notebooks de construccion del repositorio.
- Opciones de despliegue: DeepStream 7.0 con TensorRT 8.6.2.3; exportacion y compilacion alternativa mediante los notebooks de `edge-ai/AIPV1EMI0001/tree/main/notebooks`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor los remite al informe de capacidad del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Postprocesado | Licencia de pesos | Formato |
|---|---|---|---|---|---|
| YOLO26n (este repo) | no disponible | 640 × 640 RGB | NMS-free | AGPL-3.0 | TensorRT engine (Orin NX) |
| YOLOv10n (este repo) | no disponible | 640 × 640 RGB | NMS-free | AGPL-3.0 | TensorRT engine (Orin NX) |
| YOLOv7-tiny (este repo) | no disponible | 640 × 640 RGB | EfficientNMS_TRT | GPL-3.0 | TensorRT engine (Orin NX) |

No se dispone de datos de precision ni de latencia comparada entre los tres sabores en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Frente a alternativas de la misma categoria (por ejemplo, otros detectores de una etapa con cabecera NMS-free), la diferencia principal de este repositorio es la entrega de binarios precompilados y verificables para un stack concreto, no una mejora arquitectonica propia.

## Limitaciones y advertencias

- Los engines son dependientes de hardware y de version de TensorRT: en una estacion con otro JetPack o TensorRT hay que recompilar; no son binarios portables.
- El flag `--fp16` de `trtexec` permite kernels FP16 pero no garantiza que todas las capas se ejecuten en FP16, por lo que el rendimiento puede variar respecto a lo esperado.
- Licencias restrictivas para uso comercial: AGPL-3.0 (YOLO26n, YOLOv10n) y GPL-3.0 (YOLOv7-tiny) imponen obligaciones de copyleft sobre el codigo derivado; la licencia `other` del repositorio no sustituye a las de los pesos upstream. Consultar cada licencia upstream antes de usar o redistribuir.
- No se declaran sesgos, tasas de alucinacion ni limitaciones de idioma porque no es un modelo de lenguaje; los sesgos de deteccion dependen del dataset de entrenamiento de cada YOLO upstream, no documentado aqui.
- No se publican metricas de precision (mAP), latencia ni throughput en la model card; el rendimiento real debe consultarse en el informe de capacidad del repositorio de GitHub.
- El repositorio no contiene los pesos fuente ni el codigo de entrenamiento, solo los engines y metadatos; la reproducibilidad completa depende de los enlaces upstream indicados en `build_info.json`.
- El uso esta acotado a deteccion de objetos: no ofrece generacion de texto, razonamiento, codigo ni capacidades multimodales mas alla de la vision.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Edgematrix-JP/AIPV1EMI0001
- Repositorio GitHub del proyecto: https://github.com/edge-ai/AIPV1EMI0001
- Notebooks de construccion: https://github.com/edge-ai/AIPV1EMI0001/tree/main/notebooks
- Informe de capacidad de camara: https://github.com/edge-ai/AIPV1EMI0001/blob/main/doc/benchmarks/orin-nx-16gb-jp6.0/capacity.md
- Documentacion de Ultralytics YOLO26: https://docs.ultralytics.com/models/yolo26/
- Documentacion de Ultralytics YOLOv10: https://docs.ultralytics.com/models/yolov10/
- Repositorio de WongKinYiu YOLOv7: https://github.com/WongKinYiu/yolov7
