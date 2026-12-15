# anan19990108/pp-ocrv6-medium-det-640-htp

## Resumen

`anan19990108/pp-ocrv6-medium-det-640-htp` es un modelo de deteccion de regiones de texto derivado del checkpoint `inference.onnx` de `PaddlePaddle/PP-OCRv6_medium_det_onnx`, publicado por el usuario anan19990108. No es un modelo generativo ni un reconocedor de texto: es un detector de objetos (pipeline `object-detection`) que localiza cajas o poligonos de texto en imagenes de 640 x 640, y cuya salida debe decodificarse en el host.

Su relevancia practica esta en el empaquetado: el repositorio distribuye el mismo detector en ONNX FP32, ONNX INT8 (W8A8 QDQ), TFLite de referencia en coma flotante, TFLite INT8 y contextos nativos QNN para el HTP v73 del SoC Qualcomm QCS8550, tanto en Android como en Linux aarch64. Esto permite ejecutar la deteccion en aceleradores NPU de dispositivos embebidos con latencias del orden de 13-32 ms por imagen segun el backend, frente a unos 65-111 ms en coma flotante.

El modelo base esta licenciado bajo Apache-2.0 y el derivado mantiene la misma licencia. El tamano del repositorio es de aproximadamente 0,3 GB y los ficheros individuales van de 16,23 MB (ONNX INT8) a 61,99 MB (ONNX FP32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (detector de regiones de texto de la familia PP-OCRv6; el repositorio no detalla la topologia interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija de 640 x 640 |
| Tipos de cuantizacion | FP32, INT8 W8A8 (QDQ en ONNX), INT8 en TFLite y contextos QNN nativos |
| Idiomas soportados | no disponible (el modelo detecta regiones de texto, no reconoce caracteres) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, `model_int8.onnx`), TFLite (`model.tflite`, `model_int8.tflite`), QNN (`context_qnn.bin`, `context_int8.bin`) |

## Arquitectura y entrenamiento

El modelo es una version cuantizada y reempaquetada del checkpoint `inference.onnx` de `PaddlePaddle/PP-OCRv6_medium_det_onnx` (revision `61323801669c338b7891481ec7bac61ce31b576a`), que a su vez pertenece a la familia PP-OCRv6 de PaddlePaddle. La model card no describe la arquitectura interna (backbone, cabezas de deteccion, mecanismo de postprocesado de poligonos), ni el numero de parametros, ni los datos de entrenamiento, ni si hubo fases de ajuste fino o cuantizacion consciente del entrenamiento. Toda esa informacion figura como no disponible.

Lo que si se documenta es el proceso de conversion: se generan variantes ONNX FP32 e INT8 con cuantizacion W8A8 en formato QDQ y entradas/salidas en FP32, variantes TFLite de referencia e INT8, y contextos QNN compilados para el HTP v73 del QCS8550 con QAIRT 2.47.0.260601. El preprocesado de imagen y la decodificacion de poligonos se ejecutan en el host, no dentro del grafo. El repositorio incluye `SHA256SUMS`, `config.json` con la especificacion de entrada/salida y postprocesado, y `evaluation/results.json` con el hash SHA-256 del checkpoint original y el metodo de verificacion.

## Capacidades

- Deteccion de regiones de texto en imagenes de 640 x 640, con salida en forma de cajas o poligonos que el host debe decodificar.
- Ejecucion en CPU via ONNX Runtime, en dispositivos Linux aarch64 via TFLite C 2.11.1 y en el HTP v73 del QCS8550 via QNN (contextos nativos y ONNX Runtime QNN Execution Provider).
- Variantes cuantizadas a INT8 con perdida de calidad marginal segun las mediciones publicadas.
- No realiza reconocimiento de texto (OCR de caracteres): solo localiza regiones. Requiere un modelo de reconocimiento posterior para extraer el contenido textual.
- No dispone de tool calling, generacion de texto, razonamiento, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Digitalizacion de documentos en dispositivos moviles: el modelo localiza lineas y bloques de texto en capturas de 640 x 640 antes de pasar cada region a un reconocedor, aprovechando la variante TFLite INT8 (16,41 MB) para reducir huella en memoria.
- Pipelines de OCR en servidores sin GPU: la variante ONNX FP32 (61,99 MB) se ejecuta en ONNX Runtime CPU y sirve como etapa de deteccion previa a un modelo de reconocimiento, con un coste de integracion bajo.
- Procesamiento en el borde con NPU Qualcomm: los contextos QNN para QCS8550 HTP v73 permiten ejecutar la deteccion en Android o Linux aarch64 con latencias p50 de 13,45 ms (TFLite QNN INT8) o 30,88 ms (ONNX QNN EP INT8), adecuadas para captura continua de camara.
- Extraccion de texto en facturas y formularios escaneados: el detector aisla las regiones de interes y el sistema posterior aplica reglas o un reconocedor especializado por campo.
- Indexacion de archivos PDF escaneados: la deteccion por pagina permite segmentar el contenido antes de aplicar OCR completo, reduciendo el area procesada por el reconocedor.
- Sistemas de lectura de matricula o carteleria en camaras fijas: con imagenes redimensionadas a 640 x 640, el detector sirve como primera etapa para localizar el texto y descartar fotogramas sin contenido textual.
- Validacion de calidad de escaneos: contar y localizar regiones de texto permite detectar paginas en blanco, cortadas o con orientacion incorrecta antes de enviarlas a un OCR completo.

## Benchmarks y rendimiento

Las mediciones publicadas corresponden a un subconjunto de 50 imagenes del conjunto de validacion de ejemplo upstream, con 10 calentamientos y excluyendo el preprocesado y la decodificacion en host. Las columnas de calidad muestran el paso de coma flotante a INT8.

| Backend Linux HTP | Precision | Recall | Hmean | p50 / p95 (ms), float → INT8 |
|---|---|---|---|---|
| ONNX QNN EP `Session.Run` | 46,15% → 46,81% | 32,84% → 32,84% | 38,37% → 38,60% | 111,325 / 112,237 → 30,884 / 31,904 |
| QNN native backend execute | 46,15% → 46,81% | 32,84% → 32,84% | 38,37% → 38,60% | 111,332 / 112,042 → 31,026 / 31,246 |
| TFLite QNN `Invoke` | 46,15% → 45,83% | 32,84% → 32,84% | 38,37% → 38,26% | 65,938 / 66,390 → 13,450 / 14,527 |

El propio autor advierte de que el Hmean absoluto es bajo en ese subconjunto, por lo que estos numeros sirven para comparar backends y precisiones entre si, no como referencia de calidad del detector en produccion. No se han publicado resultados de benchmarks estandar (por ejemplo, sobre ICDAR o datasets publicos de deteccion de texto) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria: no aplica GPU dedicada; el modelo esta orientado a CPU y NPU. El fichero ONNX FP32 ocupa 61,99 MB y el ONNX INT8 16,23 MB; los contextos QNN ocupan 40,62 MB (float) y 19,62-19,96 MB (INT8).
- GPU recomendadas: no disponible. No se documenta ejecucion en CUDA ni en GPUs de escritorio.
- Compatibilidad con GPU de consumo: no disponible; el objetivo declarado son CPUs y el HTP v73 del Qualcomm QCS8550.
- Opciones de despliegue: ONNX Runtime CPU (FP32 e INT8), ONNX Runtime con QNN Execution Provider (ORT 1.24.4), TFLite C 2.11.1 en Linux aarch64 y contextos QNN nativos en Android y Linux aarch64 con QAIRT 2.47.0.260601.
- Latencia estimada: p50 de 13,45 ms y p95 de 14,527 ms con TFLite QNN INT8; p50 de 30,884 ms y p95 de 31,904 ms con ONNX QNN EP INT8; p50 de 111,325 ms y p95 de 112,237 ms en coma flotante con ONNX QNN EP. El throughput no se publica.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `anan19990108/pp-ocrv6-medium-det-640-htp` | Detector de regiones de texto | 640 x 640 | ONNX, TFLite, QNN | Apache-2.0 | Hugging Face, 194 descargas |
| `PaddlePaddle/PP-OCRv6_medium_det_onnx` | Detector de regiones de texto (modelo base) | no disponible | ONNX | Apache-2.0 | Hugging Face |
| Otros detectores de texto de la familia PP-OCR | Detector de regiones de texto | no disponible | Paddle, ONNX | Apache-2.0 | Hugging Face / PaddlePaddle |

La comparativa se limita al modelo base y a la familia PP-OCR porque la informacion disponible no incluye datos de modelos alternativos de deteccion de texto (parametros, contexto, rendimiento). No se dispone de cifras comparativas de rendimiento entre ellos.

## Limitaciones y advertencias

- El Hmean absoluto medido en el subconjunto de evaluacion es bajo (38,37% en coma flotante, 38,60% en INT8 con ONNX QNN EP), por lo que la calidad del detector en produccion debe validarse en el dominio concreto antes de adoptarlo.
- La evaluacion se realizo sobre solo 50 imagenes de un subconjunto de validacion upstream; no hay benchmarks publicos independientes.
- El modelo solo detecta regiones de texto; no reconoce caracteres. Cualquier caso de uso de OCR requiere un modelo de reconocimiento adicional.
- El preprocesado de imagen y la decodificacion de poligonos se ejecutan en el host, por lo que la latencia extremo a extremo sera mayor que las cifras de inferencia publicadas.
- Los contextos QNN estan compilados especificamente para el HTP v73 del QCS8550 con QAIRT 2.47.0.260601; no son portables a otros SoC ni a otras versiones del SDK sin recompilacion.
- Las variantes TFLite se validaron en Linux aarch64 con TFLite C 2.11.1; no se documenta compatibilidad con otras plataformas.
- No se documentan sesgos, limitaciones de idioma ni comportamiento con textos en alfabetos no latinos, al no ser un modelo de reconocimiento.
- La licencia Apache-2.0 permite uso comercial, pero el repositorio incluye `NOTICE` y `THIRD_PARTY_LICENSES.txt` que deben revisarse y conservarse en la redistribucion.
- El modelo base pertenece a PaddlePaddle; conviene verificar la cadena de licencias y atribuciones del checkpoint original antes de un despliegue comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-medium-det-640-htp
- Repositorio con los ficheros descargables: https://huggingface.co/anan19990108/pp-ocrv6-medium-det-640-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx
- Checkpoint original: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det_onnx/blob/61323801669c338b7891481ec7bac61ce31b576a/inference.onnx
- README detallado con resultados previos: https://huggingface.co/anan19990108/pp-ocrv6-medium-det-640-htp-onnx-tflite-qnn/blob/095d85f5888884c2522c527f45d9f811b1255c93/README.md
