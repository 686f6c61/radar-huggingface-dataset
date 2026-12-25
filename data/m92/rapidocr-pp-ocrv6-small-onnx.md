# m92/rapidocr-pp-ocrv6-small-onnx

## Resumen

`m92/rapidocr-pp-ocrv6-small-onnx` es un espejo (mirror) en Hugging Face de los modelos ONNX de deteccion y reconocimiento de texto de PP-OCRv6 en su variante small, procedentes del proyecto RapidOCR v3.10.0 de RapidAI, que a su vez deriva del ecosistema PaddleOCR de PaddlePaddle. No se trata de un modelo nuevo ni reentrenado: los pesos son identicos a los publicados en ModelScope y se redistribuyen para facilitar descargas fiables desde infraestructura fuera de China (CI, Docker, builds en la nube).

El repositorio contiene dos ficheros ONNX independientes: un detector de texto basado en DBNet (`PP-OCRv6_det_small.onnx`, 9,47 MB) y un reconocedor basado en CTC (`PP-OCRv6_rec_small.onnx`, 20,25 MB) con el diccionario de caracteres embebido en los metadatos del propio modelo (18.708 entradas, 37.415 caracteres). Ambos estan pensados para inferencia en CPU con ONNX Runtime, con un consumo de memoria muy bajo y sin dependencias de GPU.

Su relevancia practica es doble: por un lado, ofrece checksums SHA-256 verificados y URLs directas de descarga desde Hugging Face; por otro, la model card incluye notas de ajuste fino para CPU (tamano de lote de reconocimiento, desactivacion del spin-wait de ORT, paralelizacion sobre una sesion compartida) que permiten integrar el pipeline OCR en servidores modestos con latencias medidas sobre documentos escaneados densos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes ONNX independientes: detector de texto DBNet y reconocedor CTC (familia PP-OCRv6) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision image-to-text; no maneja contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX sin cuantizar explicitamente indicada; el runtime permite cuantizacion adicional) |
| Idiomas soportados | no disponible en los metadatos; el diccionario embebido contiene 37.415 caracteres, lo que sugiere cobertura multilingue/ideografica amplia, pero no se especifica la lista |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El pipeline sigue el esquema clasico de deteccion + reconocimiento de PP-OCR. El componente de deteccion es una red DBNet que localiza regiones de texto en la imagen; el de reconocimiento es una red con salida CTC que transcribe cada recorte de texto. La variante `small` reduce el coste computacional respecto a versiones mayores, orientandose a ejecucion en CPU.

No hay informacion disponible sobre datos de entrenamiento, numero de tokens o muestras, composicion del dataset, ni sobre procesos de RLHF/DPO (no aplicables a un modelo OCR). Tampoco se detallan innovaciones tecnicas del propio PP-OCRv6 en esta model card. Lo que si se documenta es que los pesos no han sido modificados respecto al upstream `RapidAI/RapidOCR` v3.10.0 y que se verifican con SHA-256. El reconocedor embebe el diccionario de caracteres en `custom_metadata_map["character"]`, eliminando la necesidad de un fichero externo, y no se incluye el clasificador de orientacion (`ch_ppocr_mobile_v2.0_cls_mobile.onnx`), ya que el espejo esta pensado para pipelines con `use_cls = False`.

## Capacidades

- Deteccion de regiones de texto en imagenes (DBNet) y reconocimiento de texto en recortes (CTC).
- Inferencia en CPU con ONNX Runtime, sin necesidad de GPU.
- Diccionario de caracteres embebido en el modelo (18.708 entradas / 37.415 caracteres).
- Funcionamiento autonomo con `onnxruntime` puro (implementando pre/post-procesado DBNet/CTC) o con la libreria `rapidocr` que aporta el pipeline completo.
- Division de cajas a nivel de palabra (`return_word_box = True`) para separar cajas de linea fusionadas en huecos de columna amplios.
- Procesado paralelo de reconocimiento sobre una unica sesion ONNX compartida.
- No incluye clasificador de orientacion (debe gestionarse aparte si se necesita).
- No dispone de tool calling, modo razonamiento, vision de proposito general ni capacidades de agente: es exclusivamente un modelo OCR.

## Casos de uso

- Digitalizacion de facturas y extractos bancarios: el pipeline det+rec extrae lineas de texto de escaneos densos; las notas de la model card miden 3.699 ms totales sobre un documento de 2481x3508 con 187 recortes en CPU.
- Extraccion de tablas sin bordes: con `return_word_box = True` se pueden separar cajas de linea en columnas, util en extractos y estados de cuenta.
- Pipelines de documentos en CI/Docker: las URLs directas y los SHA-256 permiten descargas reproducibles en entornos fuera de China sin depender de ModelScope.
- Servidores HTTP de OCR concurrentes: desactivando el spin-wait de ORT (`session.intra_op.allow_spinning = "0"`) y compartiendo una sesion con 2-4 hilos de reconocimiento se evita contencion y duplicacion de RAM.
- Procesado por lotes de archivos escaneados en equipos sin GPU: los modelos suman ~30 MB en disco y caben en cualquier maquina, lo que permite convertir PDFs escaneados a Markdown/JSON.
- OCR embebido en aplicaciones de escritorio o moviles: al ser modelos ONNX pequenos, pueden integrarse en apps nativas via bindings de ONNX Runtime (Python, Rust, C#, Go).
- Lectura de documentos en entornos aislados (air-gapped): al no depender de descargas en tiempo de ejecucion mas alla del fichero ONNX, es viable en despliegues cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta un desglose de latencias en CPU sobre un documento escaneado concreto:

| Fase | Media (ms) | % Total |
|---|---:|---:|
| `det_ort` | 583,90 | 15,8% |
| `rec_ort` | 2.868,93 | 77,6% |
| `det_pre_post_crop` | 93,27 | 2,5% |
| `rec_post` (con `return_word_box`) | 104,46 | 2,8% |
| `rec_pre` | 40,04 | 1,1% |
| `load_and_prep` | 8,52 | 0,2% |
| **Total** | **3.699,12** | **100,0%** |

Nota adicional de la model card: con `rec_batch_num = 1` en CPU el rendimiento es tipicamente un 25-38% mejor que con lote 16.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta disenado para CPU con ONNX Runtime.
- Memoria en disco: ~30 MB totales (9,47 MB detector + 20,25 MB reconocedor).
- GPU: no requerida; compatible con cualquier hardware que ejecute ONNX Runtime (CPU x86/ARM, y opcionalmente GPUs si se configura ONNX Runtime con provider CUDA/ROCm).
- Cabe en cualquier equipo consumer, incluidos portatiles y dispositivos de gama baja.
- Despliegue: ONNX Runtime directo (Python, Rust, C#, Go) o mediante `rapidocr`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no son runtimes de OCR).
- Latencia estimada: ~3,7 s por documento escaneado de 2481x3508 con 187 recortes en CPU (medida de la model card).
- Throughput tipico: la model card no da cifras agregadas; sugiere 2-4 workers de reconocimiento sobre una sesion compartida segun cores disponibles.
- Recomendaciones de ajuste en CPU: `rec_batch_num = 1`, `intra_op_num_threads = 4`, `session.intra_op.allow_spinning = "0"`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `m92/rapidocr-pp-ocrv6-small-onnx` | OCR det+rec (ONNX) | ~30 MB | no aplica | 3,7 s/doc en CPU (dato de la model card) | Apache 2.0 | Hugging Face + ModelScope (upstream) |
| PP-OCRv6 (PaddleOCR/RapidOCR original) | OCR det+rec | similar (variante small) | no aplica | no disponible en este repositorio | Apache 2.0 | ModelScope / GitHub RapidOCR |
| PP-OCRv5 / variantes mobile | OCR det+rec | no disponible | no aplica | no disponible | Apache 2.0 | GitHub RapidOCR / PaddleOCR |

No se dispone de datos de benchmarks comparativos publicados en la informacion proporcionada.

## Limitaciones y advertencias

- Es un espejo sin modificaciones: cualquier error o limitacion de PP-OCRv6 upstream se reproduce aqui.
- No incluye clasificador de orientacion; imagenes giradas pueden fallar si el pipeline no las endereza antes.
- El diccionario embebido contiene 37.415 caracteres, pero no se documenta la lista de idiomas/alfabetos soportados oficialmente.
- No hay datos de sesgos; como todo OCR entrenado sobre datasets mayoritariamente en chino/ingles, puede degradarse con alfabetos menos representados, manuscritos y baja resolucion.
- Riesgo de alucinacion tipico de modelos OCR en imagenes borrosas o con ruido: puede producir caracteres plausibles pero incorrectos.
- El rendimiento medido (3,7 s/doc) corresponde a un documento concreto; documentos mas grandes o con mas recortes pueden tardar significativamente mas.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a PaddleOCR y RapidOCR debe mantenerse.
- No hay garantia de mantenimiento continuo del espejo; el autor lo justifica para un proyecto propio (ParseExtract) todavia no publicado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx
- Descarga detector: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx/resolve/main/PP-OCRv6_det_small.onnx
- Descarga reconocedor: https://huggingface.co/m92/rapidocr-pp-ocrv6-small-onnx/resolve/main/PP-OCRv6_rec_small.onnx
- Repositorio RapidOCR: https://github.com/RapidAI/RapidOCR
- Repositorio PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Licencia Apache 2.0 (RapidOCR): https://github.com/RapidAI/RapidOCR/blob/main/LICENSE
