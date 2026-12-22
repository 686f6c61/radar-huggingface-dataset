# aixfoundry/goyolo

## Resumen

goyolo es un repositorio de pesos de inferencia para la biblioteca homónima goyolo, una implementación en Go puro de inferencia YOLO construida sobre gotorch (sin CGO, sin libtorch y sin dependencias de terceros más allá de la biblioteca estándar de Go y `golang.org/x/*`). Lo desarrolla aixfoundry y publica en Hugging Face un conjunto de catorce versiones de la familia YOLO, desde YOLOv1 hasta YOLOv13 y YOLO26, en formatos `.safetensors` y `.weights` de darknet.

El problema que resuelve es la inferencia de detección de objetos en entornos Go sin cadena de dependencias C/C++ ni runtime de PyTorch, algo relevante para servicios backend, edge computing y despliegues en CPU donde se quiere evitar CGO y contenedores pesados. El repositorio ocupa 4,7 GB y agrupa pesos de distintos tamaños: desde 8,4 MB (YOLOv9-t) hasta 753 MB (YOLOv1).

Cada versión está validada con pruebas de paridad por capa frente a PyTorch y pruebas de emparejamiento de detecciones de extremo a extremo, lo que permite usar los pesos con garantías de reproducibilidad numérica en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia YOLO (CNN de detección de objetos); variantes darknet, CSPDarknet, EfficientRep, C2f, C3k2, area attention, hypergraph |
| Parametros totales | No disponible de forma agregada; por versión, los pesos van de 8,4 MB (YOLOv9-t) a 753 MB (YOLOv1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen 448×448 a 640×640 según versión) |
| Tipos de cuantizacion | No disponible; los safetensors son grafos de inferencia en float32 |
| Idiomas soportados | No aplica (detección de objetos) |
| Licencia | `mitnc-1.0-plus-upstream-weights` (licencia propia más pesos upstream con sus licencias: GPL-3.0 y AGPL-3.0) |
| Formato de pesos | `.safetensors` (float32, grafos fused) y `.weights` de darknet (v1, v2, v4) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios: redistribuye pesos de terceros adaptados a la biblioteca goyolo. Las catorce versiones cubren arquitecturas YOLO históricas y recientes: YOLOv1 (darknet original con 24 capas FC), YOLOv2 (anchor-based, VOC 20 clases), YOLOv3u (C3 + SPPF), YOLOv4 (CSPDarknet53 + SPP + PANet), YOLOv5nu (C3), YOLOv6n (EfficientRep, deploy-fused), YOLOv7 (E-ELAN, RepConv fused), YOLOv8n (C2f, cabeza DFL), YOLOv9-t (RepOGELPNet, PAFPN), YOLOv10n (cabeza one-to-one sin NMS), YOLO11n (C3k2, C2PSA), YOLO12n (area attention), YOLOv13n (HyperACE con hypergraph, FullPAD, DSConv) y YOLO26n (regresión directa sin DFL, doble cabeza).

Los archivos `.safetensors` son grafos de inferencia exportados en float32 con las variantes Reparam y deploy-fused ya fusionadas y, cuando el export upstream lo permite, batch-norm plegado. Los `.weights` de darknet (v1, v2, v4) se cargan mediante el parser propio de goyolo. No se detallan en la información disponible los datasets de entrenamiento, el número de tokens ni procesos de RLHF/DPO, por ser pesos preentrenados de terceros.

La innovación técnica destacable está en la biblioteca de inferencia: kernels con estabilidad bit a bit en gotorch (resultados idénticos entre la compilación por defecto y `GOEXPERIMENT=simd`, y entre distintos números de hilos), con contrato de paridad por capa frente a PyTorch (atol 0,01 / rtol 0,02 o más estricto) y pruebas de emparejamiento de detecciones de extremo a extremo.

## Capacidades

- Detección de objetos sobre imágenes en catorce versiones de la familia YOLO, con entradas de 448×448, 416×416, 608×608 o 640×640 según el modelo.
- Inferencia en Go puro sobre CPU, sin CGO, sin libtorch y sin dependencias externas más allá de la biblioteca estándar y `golang.org/x/*`.
- Decodificación y NMS integrados en la biblioteca (latencia añadida de aproximadamente 2,5 ms).
- API en Go con carga tipada de pesos (`v13.Load[float32]`), carga de imagen con letterbox (`goyolo.LoadImageTensor`), forward (`m.Forward`) y postprocesado (`v13.NmsSort`, `v13.DecodeRows`).
- CLI uniforme para todas las versiones (`go run ./cmd/yolo -model ... -weights ... -image ...`).
- YOLOv10n y YOLO26n incluyen cabezas sin NMS o de regresión directa según la arquitectura upstream.
- No dispone de generación de texto, tool calling, capacidades de agente ni soporte multilingüe: es un modelo exclusivamente de visión.

## Casos de uso

- Servicios backend en Go con detección de objetos: integrar goyolo directamente en un binario Go sin CGO ni dependencias nativas, útil para microservicios que procesan imágenes subidas por usuarios y necesitan evitar cadenas de compilación C/C++.
- Edge computing y dispositivos embebidos: modelos como YOLOv9-t (8,4 MB), YOLO26n (9,8 MB) o YOLOv13n (10 MB) caben en memoria reducida y se ejecutan en CPU, adecuados para Raspberry Pi o gateways industriales.
- Procesamiento por lotes en pipelines de datos: con latencias de 0,4–0,7 s por imagen en CPU de 32 hilos para los modelos `n`, se pueden procesar volúmenes moderados de imágenes en tareas de etiquetado, moderación o inventario sin GPU.
- Validación y auditoría de detecciones: las pruebas de paridad y de emparejamiento de detecciones permiten usar los pesos como referencia reproducible frente a implementaciones PyTorch en procesos de control de calidad.
- Prototipado y comparación de arquitecturas YOLO: el repositorio reúne catorce versiones con la misma interfaz CLI y API, lo que facilita comparar precisión y coste entre generaciones sin cambiar de framework.
- Aplicaciones de visión en entornos con restricciones de red o sin acceso a PyTorch: la descarga directa por `curl` o `hf download`, con soporte de `HF_ENDPOINT=https://hf-mirror.com`, permite desplegar en redes aisladas o con espejos.
- Detección en tiempo casi real en CPU con `GOEXPERIMENT=simd`: YOLOv1 a 448 tarda 0,32 s y YOLOv7 a 640 tarda 1,2 s en un EPYC de 32 hilos, suficiente para aplicaciones de vigilancia o conteo con baja cadencia.

## Benchmarks y rendimiento

Rendimiento en CPU (AMD EPYC, 32 hilos, compilación Go por defecto):

| Versión | Forward | Con `GOEXPERIMENT=simd` |
|---|---|---|
| YOLOv7 @640 | 2,2 s | 1,2 s |
| YOLOv3u @640 | 4,5 s | 1,8 s |
| YOLOv4 @608 | 4,2 s | 2,5 s |
| YOLOv1 @448 | 0,89 s | 0,32 s |
| YOLO26n @640 | 0,49 s | no disponible |
| YOLOv13n @640 | 1,03 s | no disponible |
| YOLOv8/9/10/11/12-n @640 | 0,4–0,7 s | no disponible |

La decodificación y el NMS añaden aproximadamente 2,5 ms. La referencia de PyTorch en CPU (4 hilos, oneDNN) es entre 2 y 4 veces más rápida; la contrapartida de gotorch es el contrato de paridad bit a bit (multiplicación y suma RNE sin FMA, acumulación en orden estricto).

No se han publicado resultados de benchmarks de precisión (mAP, latencia en GPU) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el modo por defecto, que es CPU puro; no se documenta soporte de GPU.
- GPU recomendadas: no disponible; la biblioteca está orientada a CPU.
- Cabe en consumer GPU: no disponible; el diseño es de inferencia en CPU.
- Opciones de despliegue: binario Go (`go install github.com/aixfoundry/goyolo/cmd/yolo@v0.3.0`), biblioteca Go embebida, CLI `go run ./cmd/yolo`, y descarga de pesos mediante `hf download`, script `fetch_weights.sh` o `curl`. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de detección.
- Latencia y throughput estimados: 0,4–0,7 s por imagen en modelos `n` a 640×640 en CPU EPYC de 32 hilos; 0,32 s para YOLOv1 con SIMD; 1,03 s para YOLOv13n; 2,2 s para YOLOv7. El throughput depende del número de hilos y del tamaño de la imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goyolo (YOLOv8n) | Detección YOLO en Go | 13 MB | Imagen 640×640 | Upstream AGPL-3.0 | Hugging Face / GitHub |
| Ultralytics YOLOv8 | Detección YOLO en Python | ~13 MB | Imagen 640×640 | AGPL-3.0 | PyPI / GitHub |
| YOLOv10n (THU-MIG) | Detección YOLO sin NMS | 11 MB | Imagen 640×640 | AGPL-3.0 | GitHub / Hugging Face |
| YOLO26n (Ultralytics) | Detección YOLO regresión directa | 9,8 MB | Imagen 640×640 | AGPL-3.0 | GitHub |

La diferencia principal de goyolo frente a las implementaciones de referencia no está en la precisión (los pesos son los mismos), sino en el runtime: Go puro sin CGO frente a Python con PyTorch. El coste es un rendimiento entre 2 y 4 veces menor en CPU que PyTorch con oneDNN, compensado por la reproducibilidad bit a bit y la ausencia de dependencias nativas.

## Limitaciones y advertencias

- Licencia compleja: `mitnc-1.0-plus-upstream-weights` combina una licencia propia con pesos upstream bajo GPL-3.0 (v1, v2, v4, v6, v7) y AGPL-3.0 (v3, v5, v8, v9, v10, v11, v12, v13, v26); el uso comercial exige revisar las obligaciones de cada versión.
- Sin soporte de GPU documentado: la inferencia es exclusivamente en CPU, con latencias de 0,4 a 4,5 s por imagen según la versión.
- Rendimiento inferior a PyTorch en CPU (2–4 veces más lento) por el contrato de paridad bit a bit.
- No se documentan métricas de precisión (mAP) ni evaluaciones en datasets de referencia en la información disponible.
- Los modelos `n` y `t` son variantes pequeñas orientadas a velocidad; para escenas densas o clases poco representadas pueden requerir variantes mayores no incluidas en el repositorio.
- YOLOv1 y YOLOv2 usan vocabulario VOC de 20 clases y entradas de 448×448 y 416×416, con menor precisión que las generaciones posteriores.
- Riesgo de falsos positivos y negativos propio de detectores YOLO en dominios no vistos; no hay fine-tuning documentado en el repositorio.
- La información sobre cuantización es no disponible; los pesos safetensors son float32 y no se ofrecen variantes int8 o fp16.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni soporte documentado fuera del repositorio GitHub del autor.

## Enlaces

- Hugging Face: https://huggingface.co/aixfoundry/goyolo
- Repositorio goyolo: https://github.com/aixfoundry/goyolo
- Repositorio gotorch: https://github.com/aixfoundry/gotorch
- Darknet original (YOLOv1/v2): https://pjreddie.com/darknet/yolo/ y https://pjreddie.com/darknet/yolov2/
- AlexeyAB/darknet (YOLOv4): https://github.com/AlexeyAB/darknet
- Ultralytics (YOLOv3u, v5, v8, v11, v12, v26): https://github.com/ultralytics/ultralytics
- meituan/YOLOv6: https://github.com/meituan/YOLOv6
- WongKinYiu/yolov7: https://github.com/WongKinYiu/yolov7
- WongKinYiu/yolov9: https://github.com/WongKinYiu/yolov9
- THU-MIG/yolov10: https://github.com/THU-MIG/yolov10
- iMoonLab/yolov13: https://github.com/iMoonLab/yolov13
