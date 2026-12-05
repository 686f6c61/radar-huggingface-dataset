# anan19990108/pp-ocrv6-small-rec-48x320-htp

## Resumen

PP-OCRv6 Small Recognition 48x320 es un modelo de reconocimiento optico de caracteres (OCR) especializado en lineas de texto, derivado del checkpoint `inference.onnx` de PaddlePaddle/PP-OCRv6_small_rec_onnx. Lo publica el usuario anan19990108 como un paquete de artefactos optimizados para despliegue en el borde (edge), con conversiones a TFLite, ONNX y QNN nativo orientadas al acelerador HTP (Hexagon Tensor Processor) de Qualcomm, concretamente sobre el SoC QCS8550 con HTP v73. El modelo recibe un recorte de imagen de 48 x 320 pixeles y devuelve la cadena de texto reconocida mediante decodificacion CTC.

El interes de esta publicacion no reside en un nuevo modelo de lenguaje, sino en la ingenieria de despliegue: ofrece variantes en FP32 e INT8 (W8A8) con contratos de entrada/salida bien definidos, junto con mediciones de latencia y calidad (CER, exactitud) sobre hardware real. Esto lo hace relevante para quienes necesitan OCR de linea de texto de baja latencia en dispositivos moviles o sistemas embebidos con NPU Qualcomm, sin depender de frameworks de servidor.

El repositorio pesa aproximadamente 0,1 GB y la licencia es Apache-2.0, heredada del modelo base. No se trata de un transformer generativo ni de un modelo conversacional: es un reconocedor de texto por vision, por lo que las secciones de capacidades y casos de uso se centran en OCR y no en generacion de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente para reconocimiento de texto OCR (arquitectura exacta no disponible; derivada de PP-OCRv6 small rec) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de imagen 48 x 320 px |
| Tipos de cuantizacion | FP32, INT8 W8A8 (QDQ), INT8 con normalizacion INT32; variante podada con destilacion en INT8 |
| Idiomas soportados | no disponible (el modelo base PP-OCR esta orientado a texto latino y chino; la model card no lo especifica) |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (.tflite), ONNX (.onnx), QNN context binary (.bin) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto basado en el checkpoint PP-OCRv6 small rec de PaddlePaddle, convertido a multiples runtimes. La model card no detalla la arquitectura interna (capas, atencion, tipo de backbone), pero si especifica el contrato de inferencia: entrada de imagen de 48 x 320 pixeles, salida decodificada mediante CTC en el host. La ejecucion de las capas aprendidas se delega al HTP de Qualcomm con tensores externos en FP32 en las builds W8A8 de Linux.

El autor no proporciona informacion sobre el dataset de entrenamiento, numero de tokens o imagenes, ni sobre procesos de RLHF/DPO (no aplicables a un modelo OCR). La innovacion tecnica destacable es la cadena de conversion y optimizacion: cuantizacion W8A8 con QDQ, compilacion a contextos QNN nativos para Android y Linux, y un estudio de compresion que compara poda de canales, factorizacion de bajo rango y reconstruccion guiada por profesor. La variante podada y destilada en INT8 mantiene el mismo contrato de tensores y CTC, y se ejecuta completamente delegada en el HTP de Linux.

## Capacidades

- Reconocimiento de texto en recortes de linea de imagen de 48 x 320 pixeles, devolviendo la cadena reconocida.
- Decodificacion CTC en el host a partir de la salida del modelo.
- Ejecucion acelerada en HTP Qualcomm (QCS8550, HTP v73) mediante TFLite delegate, ONNX Runtime QNN EP o QNN nativo.
- Ejecucion en CPU mediante ONNX Runtime (variante FP32) y en CPU con ai-edge-litert (variante TFLite).
- Soporte de cuantizacion INT8 con precision de calidad medida (CER y exactitud reportados).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de lenguaje; es exclusivamente image-to-text de OCR.
- Capacidades multilingues: no disponibles en la documentacion; dependen del diccionario de caracteres empaquetado (`assets/characters.json`).

## Casos de uso

- Digitalizacion de documentos en dispositivos moviles: el modelo procesa recortes de linea de 48 x 320 px y devuelve texto, adecuado para escaneres de facturas o tickets en Android con NPU Qualcomm, con latencias p95 de 2,5 ms en INT8 sobre HTP.
- Lectura de matriculas o señaletica en sistemas embebidos: al ejecutarse en QCS8550 con HTP v73, puede integrarse en camaras o terminales de borde que requieran OCR de baja latencia sin conexion a servidor.
- Preprocesado de pipelines de OCR en servidor: la variante ONNX FP32 con ONNX Runtime CPU permite reconocer lineas de texto en lotes dentro de un pipeline mas amplio de deteccion + reconocimiento.
- Automatizacion de entrada de datos en formularios: integrado tras un detector de lineas de texto, convierte recortes en cadenas para rellenar campos estructurados en aplicaciones de escritorio o web.
- Procesamiento OCR en Linux aarch64 con aceleracion: las builds W8A8 para Linux HTP permiten desplegar reconocimiento en dispositivos aarch64 con QAIRT 2.47, reduciendo latencia frente a CPU.
- Prototipado y evaluacion de compresion de modelos: el estudio de compresion y la variante podada/destilada sirven como referencia para quienes investigan cuantizacion y poda en modelos OCR de borde.

## Benchmarks y rendimiento

| Ambito Linux HTP | Subconjunto | Exactitud (float → INT8) | CER (float → INT8) | p50 / p95 ms (float → INT8) |
|---|---|---|---|---|
| ONNX QNN EP `Session.Run` | 100 recortes | 69,00% → 66,00% | 12,34% → 13,61% | 21,248 / 22,115 → 2,468 / 2,495 |
| QNN native backend execute | 100 recortes | 69,00% → 66,00% | 12,34% → 13,61% | 21,495 / 21,706 → 2,441 / 2,553 |
| TFLite QNN `Invoke` | 256 recortes reservados | 74,22% → 73,05% | 12,14% → 13,37% | 7,676 / 7,746 → 5,497 / 5,674 |

Las cifras de calidad muestran float → INT8. La evaluacion usa recortes de validacion de ejemplo del upstream; los tiempos usan 10 calentamientos y excluyen preprocesado y decodificacion en host. En el estudio de compresion, la variante podada y destilada en INT8 sobre 128 recortes reservados obtuvo p95 de 5,535 ms frente a 5,619 ms, y CER de 10,31% frente a 9,19% del modelo INT8 TFLite existente.

## Requisitos de hardware

- VRAM/RAM: el modelo es pequeno; los artefactos ocupan entre 6,02 MB (ONNX INT8) y 21,13 MB (TFLite FP32). El consumo de memoria en ejecucion no se detalla, pero es del orden de decenas de MB.
- GPU recomendadas: no aplica; el modelo esta orientado a CPU y a NPU Qualcomm (HTP v73 en QCS8550). No se documenta soporte de GPU NVIDIA.
- Cabe en cualquier dispositivo de consumo: telefonos Android con QCS8550, sistemas Linux aarch64 y CPU de escritorio.
- Opciones de despliegue: TFLite con QNN delegate (Linux aarch64, TFLite C 2.11.1), ONNX Runtime 1.24.4 con QNN EP y QAIRT 2.47, QNN nativo (contextos para Android y Linux), y ai-edge-litert en CPU para la variante podada.
- Latencia: p95 de 2,495 ms (ONNX QNN EP INT8) y 5,674 ms (TFLite QNN INT8) sobre HTP; en float, p95 de 22,115 ms y 7,746 ms respectivamente. Throughput no reportado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Formatos | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (PP-OCRv6 small rec 48x320 HTP) | OCR de linea | 48 x 320 px | TFLite, ONNX, QNN | Apache-2.0 | Optimizado para HTP Qualcomm; CER ~12-13% |
| PaddlePaddle/PP-OCRv6_small_rec_onnx | OCR de linea (base) | no disponible | ONNX | Apache-2.0 | Checkpoint upstream; sin optimizacion para HTP |
| PP-OCRv5 / PP-OCRv4 (familia PaddleOCR) | OCR de linea | variable | Paddle, ONNX | Apache-2.0 | Generaciones anteriores; datos de rendimiento no disponibles en esta informacion |
| Tesseract LSTM | OCR de linea | variable | binario propio | Apache-2.0 | Motor OCR clasico; comparacion de rendimiento no disponible en esta informacion |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada; la comparativa se limita a caracteristicas y licencia.

## Limitaciones y advertencias

- Solo reconoce lineas de texto en recortes de 48 x 320 px; no realiza deteccion de texto ni procesa imagenes completas.
- Requiere decodificacion CTC en el host; el modelo no emite texto directamente.
- La exactitud y el CER medidos son modestos (exactitud 66-74%, CER 12-13%), por lo que no es adecuado para aplicaciones de alta precision sin validacion adicional.
- La cuantizacion INT8 degrada la calidad respecto a FP32 (por ejemplo, exactitud 69,00% → 66,00% en ONNX QNN EP).
- Idiomas soportados no documentados; dependen del diccionario de caracteres empaquetado y del modelo base.
- Las builds QNN nativo para Android solo funcionan en QCS8550 con HTP v73 y QAIRT 2.47; no son portables a otro hardware.
- Riesgo de alucinacion en el sentido de errores de reconocimiento (sustituciones, omisiones) en texto de baja calidad o fuentes no vistas.
- Licencia Apache-2.0 permite uso comercial, pero se deben respetar los avisos de terceros (`THIRD_PARTY_LICENSES.txt`, `NOTICE`).
- No hay informacion sobre sesgos; al ser OCR, los sesgos se manifiestan como diferencias de rendimiento entre idiomas, alfabetos o estilos tipograficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx
- Checkpoint upstream (revision fijada): https://huggingface.co/PaddlePaddle/PP-OCRv6_small_rec_onnx/blob/b8f84f0b80c529de40b4fbb3544b84fa7233a513/inference.onnx
- Guia Linux TFLite INT8: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/examples/LINUX_INT8.md
- Guia Linux ONNX QNN EP y nativo INT8: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/examples/LINUX_QNN_INT8.md
- Ejemplos Android floating: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/examples/ANDROID.md
- Ejemplos Android INT8: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/examples/ANDROID_INT8.md
- Estudio de compresion: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/evaluation/compression-study.md
- Resultados completos: https://huggingface.co/anan19990108/pp-ocrv6-small-rec-48x320-htp/blob/main/evaluation/results.json
