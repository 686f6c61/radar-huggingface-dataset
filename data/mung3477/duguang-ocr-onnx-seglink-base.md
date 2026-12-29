# mung3477/duguang-ocr-onnx-seglink-base

## Resumen

`mung3477/duguang-ocr-onnx-seglink-base` es un snapshot empaquetado del motor OCR de DuGuang en formato ONNX, publicado por el usuario mung3477. No se trata de un modelo entrenado por el autor, sino de una instantánea reproducible de los pesos `base_seglink++` de DAMO (ModelScope) junto con el codigo `luckycucu/duguang-ocr-onnx` (Apache-2.0, commit `f28ed49`) y un parche local aplicado sobre `dgocr/det_seglink.py`. El objetivo es que cualquier evaluacion reproduzca exactamente las metricas obtenidas en el repositorio `Dreambench-Meticulous` (`rating/ocr_cache/`, `*_results.json`).

El modelo resuelve dos tareas: deteccion de lineas de texto (SegLink++, variante de entrada 1024x1024, ~82 MB en ONNX) y reconocimiento de texto (modelo general, ~77 MB en ONNX). El pipeline esta orientado a un par de idiomas, ingles y chino, y se ejecuta mediante `onnxruntime-gpu` con `CUDAExecutionProvider` o en CPU como respaldo. Su relevancia es acotada: es una herramienta de evaluacion reproducible, no un modelo generativo, y su interés practico reside en el parche de batching que corrige un fallo de descarte silencioso en lotes con imagenes sin texto.

El repositorio ocupa aproximadamente 0,2 GB y no presenta descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegLink++ para deteccion de lineas de texto (det, variante 1024x1024) y red de reconocimiento general (rec), ambas exportadas a ONNX |
| Parametros totales | No disponible (pesos ONNX de ~82 MB det y ~77 MB rec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo OCR, no secuencial con contexto de prompt); entrada fija de imagen a 1024x1024 en el detector |
| Tipos de cuantizacion | No disponible; los ficheros distribuidos son ONNX sin cuantizar segun la model card |
| Idiomas soportados | Ingles (`en`) y chino (`zho`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx`), cargados con `onnxruntime-gpu` |

## Arquitectura y entrenamiento

El componente de deteccion es SegLink++, una arquitectura de deteccion de lineas de texto que combina deteccion de segmentos y prediccion de enlaces entre segmentos para reconstruir lineas completas. El snapshot fija la variante `model_1024x1024.onnx` porque `eval_ocr.py` establece `img_size=1024`; la demo original de upstream usaba 512x512. El componente de reconocimiento es un modelo general de OCR de DAMO proveniente de `iic/cv_convnextTiny_ocr-recognition-general_damo`.

Los pesos proceden de ModelScope (DAMO) y se distribuyen a traves de `mscoder/duguang-ocr-onnx-v2`; el detector corresponde a `iic/cv_resnet18_ocr-detection-line-level_damo`. La model card no documenta el volumen de tokens, la composicion del dataset de entrenamiento ni el uso de RLHF o DPO, por lo que esos datos figuran como no disponibles. La innovacion tecnica del repositorio es el parche de batching en `dgocr/det_seglink.py`: upstream abortaba todo el lote (`return {"polygons": []}`) ante la primera imagen sin texto detectado, provocando etiquetado o descarte silencioso del resto del lote; la version parcheada anade una lista de poligonos vacia para esa imagen y continua decodificando el lote. El parche tambien se distribuye como `duguang-det-seglink-batchfix.patch` para aplicar con `git apply` sobre el commit `f28ed49`.

## Capacidades

- Deteccion de lineas de texto en imagenes con entrada fijada a 1024x1024.
- Reconocimiento de texto en ingles y chino, con soporte general de documentos.
- Procesamiento por lotes (`batch`) con tolerancia a imagenes sin texto tras el parche.
- Ejecucion en GPU mediante `CUDAExecutionProvider` (y opcionalmente `TensorrtExecutionProvider`) o en CPU.
- API Python de alto nivel `DGOCR` con el metodo `run(images=[...])`.
- No presenta soporte de tool calling, agentes, razonamiento multi-paso, vision generativa ni modo de pensamiento; es exclusivamente OCR.

## Casos de uso

- Digitalizacion de documentos escaneados: el pipeline detecta y reconoce lineas de texto en imagenes de documentos con el par de pesos general (det 1024x1024 + rec general), adecuado para corpus mayoritariamente en ingles o chino.
- Reproduccion exacta de evaluaciones: cargar este snapshot en la ruta `models/duguang-ocr-onnx/` permite que `eval_ocr.py` reproduzca las metricas cacheadas en `Dreambench-Meticulous` (`rating/ocr_cache/`, `*_results.json`) sin depende de la variabilidad del clon de upstream.
- Procesado de lotes mixtos con imagenes sin texto: el parche garantiza que, si un lote contiene fotos o paginas en blanco, las imagenes posteriores no se descarten y el resultado refleje cada imagen con `[]` cuando no hay deteccion.
- Extraccion de texto en corpus bilingues chino-ingles: util en documentos con mezcla de ambos idiomas, como fichas tecnicas o memorandos.
- Integracion en pipelines de Python con `onnxruntime-gpu`: el modelo se ejecuta con `opencv-python`, `pyclipper`, `shapely`, `numpy` y `pillow`, lo que permite insertarlo en procesos existentes de extraccion de datos sin dependencias de frameworks de deep learning profundos.
- Evaluacion comparativa de motores OCR: al estar fijados los pesos, la variante det y la revision del codigo, sirve como linea base reproducible frente a otros motores OCR en pruebas de precision (la card menciona la dependencia `levenshtein` para calcular distancias de edicion).
- Ejecucion en CPU sin GPU: cuando `CUDAExecutionProvider` no puede activarse (por ejemplo, por falta de `libcudnn.so.9` en el loader path), `eval_ocr.py` hace fallback a CPU con un aviso, lo que permite usar el motor en entornos sin aceleracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe la reproducibilidad de los resultados cacheados en `Dreambench-Meticulous`, sin cifras de precision, latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; cualitativamente baja, dado que los pesos ONNX suman ~159 MB entre detector (~82 MB) y reconocedor (~77 MB), y el cuello de botella principal es la resolucion de entrada de 1024x1024.
- GPU recomendadas: no disponibles en la model card; se menciona una maquina de experimentacion con 8xH100, pero no se afirma que sea requisito.
- Cabe en GPU consumer: si, de forma previsible, pero no se documenta el consumo ni los modelos concretos recomendados.
- Opciones de despliegue: `onnxruntime-gpu` 1.31.1 con `CUDAExecutionProvider`, `TensorrtExecutionProvider` o CPU, a traves del paquete `dgocr` (`DGOCR`). No se menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo OCR.
- Dependencias de entorno: Python 3.11.16, `opencv-python` 4.11.0.86, `levenshtein` 0.27.5, `numpy` 2.4.6, `pillow` 13.0.0, `pyclipper` 1.4.0, `shapely` 2.2.0, `tqdm` 4.70.1. En GPU, `onnxruntime-gpu` requiere `libcudnn.so.9` en el loader path (`CUDNN_LIB_DIR`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mung3477/duguang-ocr-onnx-seglink-base` (este) | OCR det + rec en ONNX (SegLink++ 1024x1024 + rec general) | 1024x1024 | en, zho | Apache-2.0 | Hugging Face (snapshot) |
| `luckycucu/duguang-ocr-onnx` | Codigo upstream del mismo pipeline (sin parche de batching) | 512x512 por defecto en la demo | en, zho | Apache-2.0 | GitHub, commit `f28ed49` |
| `mscoder/duguang-ocr-onnx-v2` | Paquete de pesos ModelScope/DAMO equivalente | no disponible | en, zho | no disponible en la informacion | ModelScope / Hugging Face |

La diferencia operativa entre este snapshot y el clon fresco de upstream es el parche de batching en `dgocr/det_seglink.py` y el uso fijado de la variante de deteccion 1024x1024. No se dispone de comparativas de rendimiento frente a otros motores OCR en la informacion proporcionada.

## Limitaciones y advertencias

- Es un snapshot instrumental: no se actualiza con correcciones de upstream y su proposito es la reproducibilidad de una evaluacion concreta.
- El modelo cubre solo ingles y chino; el rendimiento en otros idiomas no esta documentado.
- La deteccion de texto esta fijada a 1024x1024; un cambio de resolucion altera los resultados respecto a los cacheados.
- Sin el parche de batching, cualquier imagen sin texto aborta el lote y etiqueta o descarta las imagenes siguientes; es un riesgo serio si se usa un clon de upstream sin aplicar.
- No hay cifras publicadas de precision, alucinacion ni rendimiento, por lo que no puede evaluarse su calidad sin ejecutar pruebas propias.
- La licencia Apache-2.0 es permisiva para uso comercial, pero no se documentan restricciones derivadas de los pesos originales de ModelScope/DAMO en la model card.
- Los requisitos de `libcudnn.so.9` para `onnxruntime-gpu` pueden provocar fallback silencioso a CPU (con aviso) en entornos mal configurados, con degradacion de rendimiento no medida.
- El repositorio no registra descargas ni likes en el momento de la consulta, y el autor es un usuario individual, no un equipo mantenido; no hay garantia de soporte ni de mantenimiento.

## Enlaces

- [Hugging Face: mung3477/duguang-ocr-onnx-seglink-base](https://huggingface.co/mung3477/duguang-ocr-onnx-seglink-base)
- [Codigo upstream: luckycucu/duguang-ocr-onnx (commit f28ed49)](https://github.com/luckycucu/duguang-ocr-onnx)
- Pesos de reconocimiento en ModelScope: `iic/cv_convnextTiny_ocr-recognition-general_damo`
- Pesos de deteccion en ModelScope: `iic/cv_resnet18_ocr-detection-line-level_damo`
- Paquete de pesos: `mscoder/duguang-ocr-onnx-v2`
- Repositorio de evaluacion: `Dreambench-Meticulous` (incluye `engine-setup/duguang-det-seglink-batchfix.patch`)
