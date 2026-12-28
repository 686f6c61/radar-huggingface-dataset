# m92/rapidocr-pp-ocrv5-server-onnx

## Resumen

`m92/rapidocr-pp-ocrv5-server-onnx` es un espejo (mirror) sin modificaciones en Hugging Face de los modelos ONNX del nivel *server* de PP-OCRv5 publicados por RapidAI dentro del proyecto RapidOCR. No se trata de un modelo entrenado por el autor del repositorio: los pesos son exactamente los mismos que los archivos originales alojados en ModelScope, redistribuidos en Hugging Face para que pipelines de CI, imágenes Docker y builds en la nube fuera de China puedan descargarlos de forma fiable.

El paquete incluye tres grafos ONNX de la familia PP-OCRv5: un detector de texto basado en DBNet (`ch_PP-OCRv5_det_server.onnx`, 84,04 MB), un reconocedor CTC (`ch_PP-OCRv5_rec_server.onnx`, 80,66 MB) con un diccionario de 18.383 entradas embebido en los metadatos del propio grafo, y un clasificador opcional de orientación de línea (`ch_PP-LCNet_x1_0_textline_ori_cls_server.onnx`, 6,46 MB). El repositorio ocupa 0,2 GB en total.

Su relevancia es práctica: el tier *server* de PP-OCRv5 ofrece mayor precisión que las variantes *mobile* que PaddlePaddle publica habitualmente en ONNX, y estos archivos permiten ejecutar OCR de alta exactitud sobre CPU mediante ONNX Runtime (o con ejecución en GPU/OpenVINO) sin depender de PaddlePaddle como runtime. La licencia es Apache 2.0 y el formato es ONNX, consumible desde Python, Rust, C# o Go si se implementan el preprocesado y postprocesado de DBNet y CTC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos o tres etapas: detector DBNet + reconocedor CTC + clasificador de orientacion de linea LCNet (opcional). Redes neuronales convolucionales en formato ONNX. |
| Parametros totales | No disponible (el repositorio publica tamanos de archivo, no recuentos de parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica: modelo de vision (image-to-text) sin ventana de contexto textual |
| Tipos de cuantizacion | No disponible (solo se distribuyen grafos ONNX sin cuantizar; no se enumeran variantes int8/FP16 en la informacion disponible) |
| Idiomas soportados | No disponibles en los metadatos de Hugging Face. El diccionario embebido es chino (`ch_` en los nombres de archivo) con 18.383 entradas / 36.775 caracteres |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

## Arquitectura y entrenamiento

El sistema es un pipeline clasico de OCR en cascada. La etapa de deteccion emplea DBNet (`ch_PP-OCRv5_det_server.onnx`) para localizar regiones de texto en la imagen; la etapa de reconocimiento es una red CTC (`ch_PP-OCRv5_rec_server.onnx`) que transcribe cada region recortada. De forma opcional, un clasificador LCNet de orientacion de linea (`ch_PP-LCNet_x1_0_textline_ori_cls_server.onnx`) corrige lineas rotadas 180 grados y espera entradas de forma `[N, 3, 80, 160]`; esta forma es distinta de la de PP-OCRv4 (`[N, 3, 48, 192]`), por lo que al activar `use_cls=True` en `rapidocr` es obligatorio pasar `"Cls.ocr_version": OCRVersion.PPOCRV5`.

No se publica en la informacion disponible ningun dato sobre volumen de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni innovaciones de entrenamiento. Se trata exclusivamente de una redistribucion de pesos: el repositorio declara de forma explicita que no ha reentrenado ni modificado los grafos. La unica aportacion tecnica del mirror es la verificacion de integridad (checksums SHA-256, firmas de grafo, metadatos del diccionario y pruebas de humo) y el empaquetado de los archivos junto a un `config.json` de metadatos de Hugging Face.

## Capacidades

- Deteccion de regiones de texto en imagenes y documentos (DBNet).
- Reconocimiento de texto impreso con CTC y diccionario chino embebido de 18.383 entradas / 36.775 caracteres.
- Clasificacion opcional de orientacion de linea (0 o 180 grados) mediante `use_cls=True`.
- Procesamiento de documentos escaneados y paginas de PDF rasterizadas (la prueba de humo del autor usa un PDF con `scale=2.0`).
- Inferencia sobre CPU con ONNX Runtime, con numero de hilos configurable (`intra_op_num_threads`), y soporte de otros execution providers (GPU, OpenVINO).
- Modelos autocontenidos: el diccionario de caracteres viaja dentro de los metadatos ONNX (`custom_metadata_map["character"]`), sin archivo de diccionario externo.
- Uso opcional sin la libreria `rapidocr`: los archivos son ONNX Runtime estandar y pueden consumirse desde otros lenguajes implementando el pre y postprocesado.
- No se documentan capacidades de generacion de texto libre, razonamiento, tool calling, agentes, vision general, audio ni modo de pensamiento.

## Casos de uso

- Digitalizacion masiva de archivo en papel: el detector DBNet y el reconocedor CTC en tier *server* permiten extraer texto de escaneos con mayor exactitud que las variantes *mobile*, por ejemplo en un proceso batch nocturno con ONNX Runtime sobre CPU multihilo.
- Extraccion de texto en pipelines de parseo documental (por ejemplo Docling, mencionado en la prueba de validacion del autor): se integra como motor OCR de pagina completa con `limit_side_len` configurable para equilibrar resolucion y coste.
- Procesamiento de PDF en entornos sin acceso a ModelScope: al ser un espejo en Hugging Face, los builds de CI, imagenes Docker y despliegues en nubes fuera de China pueden descargar los grafos de forma estable y verificar su integridad con `sha256sum -c checksums.sha256`.
- Indexacion y busqueda sobre documentos historicos en chino: el reconocedor embebe el diccionario completo, asi que un pipeline de extraccion de texto puede alimentar un indice de busqueda sin dependencias adicionales de ficheros auxiliares.
- Clasificacion de calidad y trazabilidad en pipelines de OCR regulados: los checksums SHA-256 publicados por archivo y el informe `parity_report.json` permiten auditar que los pesos usados en produccion son identicos a los del upstream RapidOCR v3.9.2.
- Pipelines de OCR en dispositivos o servidores con GPU integrada o aceleradores OpenVINO: el autor recomienda execution providers de GPU u OpenVINO para los grafos *server*, que son exigentes en CPU, con lo que se aprovecha hardware ya desplegado sin cambiar la pila de software.
- Integracion en servicios no basados en Python: al ser grafos ONNX estandar, pueden consumirse desde Rust, C# o Go implementando el preprocesado de DBNet y el postprocesado CTC, lo que permite incrustar OCR en servicios con requisitos de binario unico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo aporta resultados de una prueba de humo y de una prueba de paridad, obtenidos con `verify_parity.py`:

| Prueba | Configuracion | Resultado |
|---|---|---|
| Integridad SHA-256 | Todos los `.onnx` frente a `checksums.sha256` | Correcta |
| Diccionario embebido | Metadatos ONNX de `ch_PP-OCRv5_rec_server.onnx` | 18.383 entradas / 36.775 caracteres |
| Smoke test end-to-end | `fixtures/bookmark_sample.pdf`, `scale=2.0`, 4 hilos de CPU, `use_cls=False` | 1/1 OK, 10 cajas, 447 caracteres, confianza media 0,912, latencia 188.537,41 ms |
| Smoke test con clasificador | `fixtures/bookmark_sample.pdf`, `use_cls=True`, `Cls.ocr_version=OCRVersion.PPOCRV5` | 10 cajas, latencia 382.326,39 ms |

Estos tiempos corresponden a una ejecucion en CPU y muestran que el tier *server* es costoso sin aceleracion: la activacion del clasificador de orientacion mas que duplica la latencia en esa configuracion. No se proporcionan cifras de precision (exactitud de caracteres o de palabras) frente a otros modelos ni de throughput en GPU.

## Requisitos de hardware

- Almacenamiento y memoria de pesos: el repositorio completo ocupa 0,2 GB; el modelo pesado combinado (detector y reconocedor) suma aproximadamente 164,7 MB de grafos ONNX, mas 6,46 MB si se usa el clasificador.
- VRAM: no disponible en la informacion proporcionada. Al ser modelos de vision de tamano reducido, la huella de memoria es la correspondiente a los grafos y a los tensores de activacion de la imagen escalada; el autor no publica cifras.
- GPU recomendadas: no se especifican por modelo concreto. El autor indica de forma generica que se usen execution providers de GPU u OpenVINO, sin nombrar A100, H100 ni RTX.
- Encaje en GPU de consumo: no se indica explicitamente; el material solo advierte de que los grafos *server* son pesados en CPU y remite a las variantes `m92/rapidocr-pp-ocrv6-small-onnx` y `m92/rapidocr-pp-ocrv5-mobile-onnx` para pipelines en CPU.
- Opciones de despliegue: `rapidocr` sobre ONNX Runtime (probado por el autor), ONNX Runtime directo en Python, Rust, C# o Go con pre y postprocesado propio, execution providers de GPU o OpenVINO, y uso dentro de pipelines documentales como Docling (barrido de 29 PDF indicado en la herramienta de verificacion). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a estos grafos.
- Latencia medida: 188.537,41 ms para una pagina con `scale=2.0`, 4 hilos de CPU y `use_cls=False`; 382.326,39 ms con `use_cls=True`. Throughput en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Tier / rol | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `m92/rapidocr-pp-ocrv5-server-onnx` | OCR PP-OCRv5 server (det + rec + cls opcional) | 0,2 GB de repo; 84,04 MB det, 80,66 MB rec, 6,46 MB cls | No aplica | Solo smoke test y paridad; sin precision comparativa publicada | Apache 2.0 | Hugging Face |
| `m92/rapidocr-pp-ocrv5-mobile-onnx` | OCR PP-OCRv5 mobile | No disponible en la informacion | No aplica | No disponible | Apache 2.0 (segun el repositorio homonimo del mismo autor; no confirmado en esta ficha) | Hugging Face |
| `m92/rapidocr-pp-ocrv6-small-onnx` | OCR PP-OCRv6 small | No disponible en la informacion | No aplica | No disponible | No disponible | Hugging Face |
| Upstream `RapidAI/RapidOCR` v3.9.2 (ModelScope) | Mismos grafos det, rec y cls PP-OCRv5 server | Identicos a los del mirror | No aplica | Mismos resultados | Apache 2.0 | ModelScope |

La comparativa cuantitativa de precision entre tier *server*, *mobile* y PP-OCRv6 small no esta disponible en el material proporcionado; el unico criterio explicito del autor es que el tier *server* persigue mayor exactitud a cambio de un coste de CPU notablemente superior.

## Limitaciones y advertencias

- El repositorio es un espejo: no hay reentrenamiento ni ajuste de los pesos, y cualquier mejora o correccion debe rastrearse a PaddlePaddle/PaddleOCR y RapidAI/RapidOCR.
- No se declaran idiomas soportados en los metadatos de Hugging Face. Los grafos llevan el prefijo `ch_` y el diccionario embebido es de caracteres chinos, por lo que el reconocimiento de alfabetos latinos, cirilico o de otros sistemas no esta garantizado por la documentacion disponible.
- Los modelos *server* son exigentes en CPU: la latencia medida en el smoke test ronda los 188 segundos por pagina con 4 hilos y sube a unos 382 segundos con clasificador, lo que invalida su uso en pipelines interactivos sin GPU u OpenVINO.
- Al activar `use_cls=True` hay que pasar obligatoriamente `"Cls.ocr_version": OCRVersion.PPOCRV5`; de lo contrario, `rapidocr` no selecciona la forma de entrada `[3, 80, 160]` y las predicciones de orientacion carecen de sentido. RapidOCR ignora `Cls.cls_image_shape`.
- Usar los modelos sin `rapidocr` exige reimplementar el preprocesado y postprocesado de DBNet y CTC; errores en `limit_side_len`, `limit_type` o en el decodificado CTC degradan la calidad del resultado sin aviso.
- No hay datos publicados de exactitud (CER/WER) ni de sesgos: la evaluacion basada en un unico PDF de prueba no es representativa de dominios como formularios manuscritos, facturas o fotografia de calle.
- Riesgo de alucinacion en OCR: el reconocedor puede producir caracteres plausibles en zonas de baja calidad, ruido o imagenes sin texto; la confianza por linea (`scores`) es el unico indicador disponible para filtrar.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a PaddlePaddle/PaddleOCR y RapidAI/RapidOCR debe mantenerse; el repositorio incluye un archivo `LICENSE` de atribucion.
- El repositorio se creo y actualizo el 2026-12-27 y en el momento de la consulta no registra descargas ni likes; no hay historial de mantenimiento ni garantia de que se actualice con nuevas versiones upstream.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/m92/rapidocr-pp-ocrv5-server-onnx
- Variante mobile en CPU: https://huggingface.co/m92/rapidocr-pp-ocrv5-mobile-onnx
- Variante small de PP-OCRv6: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx
- Licencia de RapidOCR: https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
- Proyecto RapidOCR (origen de los grafos): https://github.com/RapidAI/RapidOCR
- Proyecto PaddleOCR (autores originales de PP-OCRv5): https://github.com/PaddlePaddle/PaddleOCR
