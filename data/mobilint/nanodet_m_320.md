# mobilint/NanoDet_m_320

## Resumen

NanoDet_m_320 es un modelo de deteccion de objetos en imagenes, variante "m" (media) con entrada de 320x320 pixeles, publicado por mobilint dentro de su catalogo de modelos compilados para su toolchain de inferencia. Se trata de una redistribucion del NanoDet original de RangiLyu (https://github.com/RangiLyu/nanodet), convertido al formato propietario MXQv7 y empaquetado para su despliegue en el runtime de mobilint.

El modelo resuelve deteccion de objetos bounding-box sobre el dataset COCO (80 clases), con un mAP@[0.5:0.95] de 0,20243 medido sobre las 5000 imagenes de validacion de COCO val2017. Su relevancia practica radica en que es un detector ultraligero (pesos de 3.242.193 bytes, aproximadamente 3,1 MB) pensado para inferencia en dispositivos con recursos limitados, con modos de ejecucion configurables (single, multi, global4, global8) que permiten ajustar el reparto de computo en el acelerador.

No es un modelo de lenguaje ni un modelo generativo: es un detector convolucional de una etapa, sin parametros de contexto, sin capacidades multilingues y sin API conversacional. La informacion disponible no detalla el numero exacto de parametros, la arquitectura interna ni los datos de entrenamiento mas alla de la evaluacion en COCO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (familia NanoDet, backbone convolucional ligero); no disponible el detalle exacto de capas |
| Parametros totales | No disponible (peso del artefacto: 3.242.193 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible; el artefacto se distribuye compilado en formato MXQv7 |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | Apache-2.0 |
| Formato de pesos | MXQv7 (formato propietario de mobilint); el tag del repositorio incluye onnx |

## Arquitectura y entrenamiento

NanoDet es un detector de objetos de una sola etapa disenado para ser extremadamente ligero, con un backbone convolucional compacto y una cabeza de deteccion sin anclas (anchor-free) basada en distribuciones de calidad de localizacion. La variante "m" corresponde al tamano medio de la familia, y el sufijo 320 indica que la resolucion de entrada es de 320x320 pixeles. El modelo original se entrena sobre COCO; la informacion proporcionada no detalla el numero de imagenes de entrenamiento, las tecnicas de aumento de datos ni si hubo destilacion de un modelo mayor.

La publicacion de mobilint no redistribuye los pesos originales en formato estandar, sino una compilacion al formato MXQv7 generada por su toolchain (commit 2ce0bc8a4676, release 1.5.1). El modelo soporta cuatro modos de ejecucion del core: `single`, `multi`, `global4` y `global8`, que controlan como se reparte la carga de inferencia. El fichero compilado tiene un SHA-256 de `7fcf9bce855e601b1bd3c0c7316a31ec58a5b96c701b15cb68bad11ec07bbaa8` y un tamano de 3.242.193 bytes. La retencion de precision respecto al modelo de referencia se reporta en un 98,42 % de mAP@[0.5:0.95], lo que indica una perdida minima por la compilacion.

## Capacidades

- Deteccion de objetos bounding-box sobre las 80 clases de COCO.
- Entrada de imagen de 320x320 pixeles; no se especifica si admite otras resoluciones.
- Inferencia compilada para el runtime de mobilint con cuatro modos de ejecucion (`single`, `multi`, `global4`, `global8`).
- No dispone de generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling, function calling ni agentes.
- No tiene capacidades multilingues ni de vision-lenguaje; no es un modelo multimodal.
- No dispone de modo de razonamiento (thinking) ni de procesamiento de audio.

## Casos de uso

- Deteccion de objetos en dispositivos embebidos: el artefacto de 3,1 MB y la resolucion de 320x320 permiten ejecutar deteccion en tiempo real en hardware con memoria y computo limitados, como camaras IP, robots de bajo coste o placas con acelerador dedicado.
- Moderacion de contenido visual: el modelo puede localizar personas, vehiculos y objetos de las 80 clases de COCO en imagenes subidas por usuarios para filtrar contenido no deseado antes de su publicacion.
- Analisis de aforo y trafico: conteo de personas y vehiculos en imagenes de camaras de vigilancia, usando la salida de bounding-box para agregar detecciones por fotograma.
- Automatizacion de inventario en retail: deteccion de productos y estanterias en fotografias capturadas con movil o camara fija, aprovechando la ligereza del modelo para procesar lotes grandes de imagenes.
- Preprocesado para pipelines de vision: uso del detector como primera etapa para recortar regiones de interes que alimentan clasificadores o modelos OCR posteriores.
- Prototipado rapido en investigacion: validacion de pipelines de deteccion con un modelo de referencia ligero y bien conocido (NanoDet) antes de escalar a variantes mayores o a modelos propietarios.
- Monitorizacion de flotas o logistica: deteccion de vehiculos y palets en imagenes de camaras industriales, con despliegue en el runtime de mobilint sobre el acelerador objetivo.

## Benchmarks y rendimiento

Los unicos datos de evaluacion disponibles provienen del release check 1.5.1 de mobilint sobre COCO val2017 (5000 muestras):

| Metrica | Valor |
|---|---|
| mAP@[0.5:0.95] | 0,20243 |
| Retencion de mAP@[0.5:0.95] respecto al modelo de referencia | 98,42 % |
| Dataset de evaluacion | COCO val2017 (5000 imagenes) |
| Protocolo | coco/coco-bbox-map@1 |
| Run ID | 20261205T091459Z-7748ecea |
| Toolchain | 2ce0bc8a4676 (release 1.5.1) |

No se han publicado resultados de benchmarks adicionales (mAP@0.5, latencia, throughput) en la informacion disponible. No se dispone de comparativas con otros detectores en la misma fuente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el artefacto pesa 3,1 MB, por lo que la huella de memoria es muy reducida (del orden de decenas de MB incluyendo buffers de activacion a 320x320).
- GPU recomendadas: no se especifican; el modelo esta compilado para el runtime de mobilint y su acelerador objetivo (tag `aries-rb`), no para GPU de proposito general.
- Compatibilidad con GPU de consumo: no disponible; el formato MXQv7 no es directamente ejecutable en CUDA sin el toolchain de mobilint.
- Opciones de despliegue: runtime de mobilint con los modos `single`, `multi`, `global4` y `global8`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | mAP@[0.5:0.95] COCO | Licencia | Formato |
|---|---|---|---|---|---|
| mobilint/NanoDet_m_320 | Detector de una etapa | 320x320 | 0,20243 | Apache-2.0 | MXQv7 |
| NanoDet original (RangiLyu) | Detector de una etapa | 320x320 (variante m) | No disponible en esta ficha | Apache-2.0 | PyTorch / ONNX |
| Otros detectores ligeros (YOLO-nano, etc.) | Detector de una etapa | Variable | No disponible en esta ficha | Variable | Variable |

La comparativa se limita al modelo original del que deriva, ya que la informacion proporcionada no incluye resultados de terceros. El dato relevante es que la version compilada de mobilint retiene el 98,42 % del mAP del modelo de referencia, por lo que su rendimiento es practicamente equivalente al NanoDet_m_320 original.

## Limitaciones y advertencias

- El mAP@[0.5:0.95] de 0,20243 es bajo en terminos absolutos; el modelo esta pensado para escenarios de recursos muy limitados, no para precision maxima.
- La informacion disponible no detalla sesgos del dataset COCO ni el rendimiento por clase; COCO tiene clases con muy pocas instancias y el detector puede fallar en ellas.
- Riesgo de falsos positivos y falsos negativos en objetos pequenos u ocluidos, inherente a un detector de 320x320 y muy ligero.
- El formato MXQv7 es propietario de mobilint; no es portable a otros runtimes sin el toolchain correspondiente, lo que limita su uso fuera del ecosistema del autor.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del runtime de mobilint y del modelo original de RangiLyu.
- No se especifican los datos de entrenamiento ni el proceso de compilacion; no hay garantia documentada de reproducibilidad fuera del release check publicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/mobilint/NanoDet_m_320
- Repositorio del modelo original (NanoDet): https://github.com/RangiLyu/nanodet
- Carpeta del modelo en mblt-model-arxiv: https://github.com/mobilint/mblt-model-arxiv/tree/main/models/object_detection/NanoDet_m_320
