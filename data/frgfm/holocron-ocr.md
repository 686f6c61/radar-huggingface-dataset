# frgfm/holocron-ocr

## Resumen

HolOCRon-ocr es un modelo de reconocimiento optico de caracteres (OCR) y comprension de documentos desarrollado por frgfm, publicado en Hugging Face bajo licencia Apache 2.0. Con tan solo 348.566 parametros, su propuesta es radicalmente distinta a la de los grandes modelos multimodales: ofrece lectura de texto impreso en ingles y frances de forma completamente offline, con un coste computacional minimo que le permite ejecutarse en CPU o en un iPhone.

El modelo resuelve tres tareas concretas: lectura de texto en recibos y documentos, deteccion de texto en multiples orientaciones y localizacion de codigos de barras y QR. Se entreno exclusivamente con datos sinteticos, incluido el dataset SYNTH-OCR de PleIAs, lo que elimina dependencias de corpus con problemas de privacidad o licencia. La version actual es v0.1.0, build 12, y se distribuye en tres formatos: PyTorch FP32, ONNX FP32 y Core ML.

Su relevancia actual radica en el nicho de OCR embebido y de bajo consumo: frente a soluciones basadas en modelos de vision-lenguaje de miles de millones de parametros, HolOCRon-ocr demuestra que una red de 348K parametros puede alcanzar un 2,34 % de tasa de error de caracteres en recibos sinteticos con 36,6 ms de mediana de procesamiento en un iPhone 13 mini. es una alternativa viable para procesamiento local en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal compacta para OCR y comprension de documentos (arquitectura interna no detallada en la model card) |
| Parametros totales | 348.566 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32 (PyTorch, ONNX y Core ML); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) y frances (fr) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pth), ONNX (cuatro redes y metadatos), Core ML (cuatro paquetes y metadatos) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo, mas alla de describirlo como una red de 348.566 parametros que lee texto impreso, detecta texto en multiples orientaciones y localiza codigos de barras y QR. El despliegue se organiza en cuatro redes independientes segun la documentacion de los paquetes ONNX y Core ML, lo que sugiere un pipeline modular: deteccion de regiones de texto, orientacion, reconocimiento y localizacion de codigos. El checkpoint utiliza el formato de checkpoint 5, que requiere el codigo de Holocron en la revision 5509cce2db6eeeecc38e6aded5ea5480e2baf003.

El entrenamiento se realizo integramente con datos sinteticos, incluido el dataset SYNTH-OCR de PleIAs. La model card no especifica el numero de tokens ni la composicion exacta del dataset, y tampoco indica si se emplearon tecnicas de RLHF o DPO. La receta de entrenamiento esta publicada en el repositorio de GitHub de Holocron, en la seccion de reconocimiento compacto. Una innovacion operativa destacable es el pipeline en Swift para iOS con seleccion de campos (comercio, fecha e importe total) y la posibilidad de delegar la decodificacion de codigos en Apple Vision bajo demanda.

## Capacidades

- Reconocimiento de texto impreso en ingles y frances sobre recibos y documentos.
- Deteccion de texto en multiples orientaciones, segun indica la model card.
- Localizacion de codigos de barras y codigos QR en la imagen.
- Extraccion estructurada de campos en recibos: comercio, fecha, total, redondeo y total neto.
- Salida en JSON con texto reconocido y posiciones, mediante la opcion `--scan` del runtime ONNX.
- Modo recibo especifico (`--receipt`) que separa lineas de ajuste y precio final.
- Soporte de ejecucion offline en iPhone (iOS 17 o superior) y en CPU, sin GPU.
- No incluye capacidades de tool calling, generacion de texto libre ni razonamiento multi-paso: es un modelo exclusivamente de imagen a texto.

## Casos de uso

- Digitalizacion de tickets y recibos en dispositivos moviles: la app de iOS procesa el ticket offline en 36,6 ms de mediana en un iPhone 13 mini y extrae comercio, fecha y total, con un CER del 2,34 % sobre imagenes sinteticas.
- Gestion documental en entornos sin conectividad: al ejecutarse en CPU via ONNX, permite digitalizar formularios o facturas en equipos de campo sin acceso a red ni GPU.
- Automatizacion de contabilidad: el runtime con `--receipt` separa conceptos como `GRAND TOTAL`, `Rounding` y `Net total` en filas independientes con posiciones, lo que facilita volcar los importes a un sistema de cierre contable.
- Verificacion de documentos en el propio dispositivo: el procesamiento local evita enviar imagenes de facturas o documentos legales a servicios en la nube.
- Logistica y trazabilidad: la deteccion de codigos de barras y QR con `--codes` permite localizar e identificar etiquetas en procesos de inventario o clasificacion de paquetes.
- Indexacion de archivos escaneados: el modo ordinario (sin `--receipt`) devuelve texto y posiciones en JSON, util para poblar un indice de busqueda sobre documentos en ingles o frances.
- Prototipado de pipelines OCR en CPU de bajo coste: miles de parametros (348.566) permiten iterar rapido en entornos CI sin GPU, reduciendo costes de infraestructura.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tiempo mediano de procesamiento | 36,6 ms | iPhone 13 mini, 56 imagenes sinteticas de recibos, build 12, de imagen decodificada a seleccion de campo |
| Percentil 95 de procesamiento | 45,7 ms | Mismas condiciones que la fila anterior |
| Tasa de error de caracteres (CER) | 2,34 % | Mismas condiciones, sin incluir captura de camara ni carga del modelo |
| Totales correctos en SROIE y WildReceipt | 405 de 654 | Pipeline Swift en Mac; 26 incorrectos y 223 sin resolver |

No hay disponibles resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion proporcionada, por tratarse de un modelo de OCR y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra oficial; con 348.566 parametros en FP32, el peso del modelo es de 1,63 MB en PyTorch, por lo que la huella de memoria es minima y cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; la model card solo documenta ejecucion en CPU y en iPhone con iOS 17 o superior.
- Cabida en GPU consumer: si, en cualquier GPU consumer e incluso en CPU sin aceleracion dedicada.
- Opciones de despliegue: runtime ONNX en CPU (Python 3.11, sin PyTorch, via uv y Rust estable), PyTorch FP32, app nativa de iOS con Core ML, y ejecucion via el paquete de Core ML con Xcode y XcodeGen.
- Latencia y throughput estimados: 36,6 ms de mediana y 45,7 ms en el percentil 95 para recibos sinteticos en iPhone 13 mini; no se proporcionan cifras de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion local | Observaciones |
|---|---|---|---|---|---|
| HolOCRon-ocr | 348.566 | No aplica (vision) | Apache 2.0 | CPU, iOS via Core ML, ONNX | OCR especializado en texto impreso, codigos y recibos; CER 2,34 % en sinteticos |
| Modelos OCR basados en VLM de gran escala (familia tipo Qwen-VL, PaliGemma) | Miles de millones | No disponible en esta ficha | Variable (varias licencias) | Requieren GPU o cuantizacion | Capacidad de comprension de documento mas amplia, pero con mayor huella de memoria y despliegue |
| Tesseract OCR | No disponible | No aplica | Apache 2.0 | CPU | OCR clasico sin modelos de lenguaje; sin localizacion de codigos de barras o QR integrada |
| DocTR | No disponible | No aplica | Apache 2.0 | CPU, GPU | Framework OCR de documentos en Python; sin integracion nativa en iOS documentada en esta ficha |

Los datos de referencia de los modelos comparados no se han extraido de la informacion proporcionada; se listan solo como referencia de categoria y sus valores concretos deben verificarse en sus respectivas fichas.

## Limitaciones y advertencias

- No dispone de entrenamiento especializado para lectura de escritura manuscrita ni para interpretacion de graficos.
- Riesgo de alucinacion y de errores de lectura: la model card advierte que el modelo puede omitir texto pequeno, confundir digitos y reordenar lineas.
- En la evaluacion sobre 654 totales etiquetados de SROIE y WildReceipt, 223 importes quedaron sin resolver y 26 fueron incorrectos; hay que revisar los campos criticos antes de copiarlos.
- Los resultados de CER (2,34 %) y latencia (36,6 ms) se obtuvieron sobre imagenes sinteticas de recibos, no sobre documentos reales de produccion.
- SROIE y WildReceipt se utilizaron como guia de desarrollo, por lo que los datos de evaluacion no son completamente independientes del proceso de desarrollo.
- Idiomas limitados a ingles y frances; no hay soporte documentado para castellano.
- No es un modelo de lenguaje: no admite prompts de texto libre, tool calling ni razonamiento multi-turno.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y distribucion de la licencia, sin las clausulas de proteccion de patentes adicionales que si incluyen licencias como Apache 2.0 con terminos modificados; en cualquier caso, verificar el aviso de licencia del repositorio.
- El checkpoint utiliza el formato 5 y requiere el codigo de Holocron en una revision concreta; los archivos de la raiz siguen sirviendo el lector original en posicion vertical, lo que puede llevar a errores si se mezclan pesos y codigo.

## Enlaces

- Hugging Face: https://huggingface.co/frgfm/holocron-ocr
- Dataset SYNTH-OCR: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Repositorio en GitHub: https://github.com/frgfm/holocron
- Receta de entrenamiento (reconocimiento compacto): https://github.com/frgfm/holocron/blob/5509cce2db6eeeecc38e6aded5ea5480e2baf003/references/recognition/COMPACT.md#fine-print
- Detalles de evaluacion (pull request 648): https://github.com/frgfm/holocron/pull/648
- Checkpoint PyTorch FP32: https://huggingface.co/frgfm/holocron-ocr/resolve/5de18e45b3efda33905d4968006fc8932d05c086/print/ocr.pth
- Paquetes ONNX FP32: https://huggingface.co/frgfm/holocron-ocr/tree/5de18e45b3efda33905d4968006fc8932d05c086/print/fp32
- Paquetes Core ML: https://huggingface.co/frgfm/holocron-ocr/resolve/5de18e45b3efda33905d4968006fc8932d05c086/print/coreml.zip
- Sumas de comprobacion SHA256: https://huggingface.co/frgfm/holocron-ocr/raw/5de18e45b3efda33905d4968006fc8932d05c086/print/SHA256SUMS
- Imagen de ejemplo (recibo sintetico): https://huggingface.co/frgfm/holocron-ocr/resolve/5de18e45b3efda33905d4968006fc8932d05c086/print/rounding.png
- Model card original: https://huggingface.co/frgfm/holocron-ocr/blob/75d79cb74cb198e7acea3edd1daa3806de0f2639/README.md
