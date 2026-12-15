# anan19990108/pp-ocrv6-medium-rec-48x320-htp

## Resumen

`anan19990108/pp-ocrv6-medium-rec-48x320-htp` es una version cuantizada y empaquetada del modelo de reconocimiento de texto de PaddlePaddle PP-OCRv6 Medium, preparada para ejecutarse en aceleradores HTP (Hexagon Tensor Processor) de Qualcomm, concretamente sobre el SoC QCS8550 con HTP v73 y QAIRT 2.47. El modelo recibe un recorte de linea de texto de 48 x 320 pixeles y devuelve la transcripcion mediante decodificacion CTC ejecutada en el host.

El repositorio distribuye el mismo modelo en varios formatos: ONNX FP32 e INT8, TFLite de referencia en coma flotante e INT8, y contextos binarios nativos de QNN para Android y Linux. El objetivo es doble: por un lado, ofrecer una referencia funcional en CPU con ONNX Runtime; por otro, permitir despliegue en dispositivos edge con aceleracion NPU/Hexagon, donde la version INT8 reduce el peso a unos 20 MB y los tiempos de inferencia a pocos milisegundos.

Su relevancia actual radica en que cubre el hueco de despliegue de OCR de lineas en hardware movil y embebido con un modelo Apache-2.0, sin dependencias de nube. No es un modelo generativo ni un LLM: es un reconocedor especializado de lineas de texto que forma parte de un pipeline OCR mayor (deteccion de cajas + reconocimiento + postproceso).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional/recurrente de reconocimiento de lineas OCR (familia PP-OCRv6); arquitectura interna detallada no disponible |
| Parametros totales | No disponible (peso FP32 ONNX de 76,49 MB; INT8 de 20,18 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de imagen 48 x 320 pixeles |
| Tipos de cuantizacion | FP32, INT8 (W8A8 QDQ con E/S en FP32) |
| Idiomas soportados | No disponible en la ficha (heredado del checkpoint base PP-OCRv6; diccionario empaquetado con el ejemplo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX, TFLite, QNN context bin |
| Tamano del repositorio | 0,3 GB |
| Pipeline | image-to-text |
| Modelo base | PaddlePaddle/PP-OCRv6_medium_rec_onnx |

## Arquitectura y entrenamiento

El modelo es un reconocedor de lineas de texto de la familia PP-OCRv6 en su variante "medium rec", es decir, el modulo de reconocimiento del sistema PP-OCRv6. Trabaja sobre recortes de linea normalizados a 48 x 320 pixeles y produce una secuencia de tokens que se decodifica con CTC en el host (no en el acelerador). La model card no detalla la topologia interna (capas, atencion, backbone) ni los datos de entrenamiento, numero de tokens o procedimiento de alineacion; esa informacion corresponde al checkpoint base `PaddlePaddle/PP-OCRv6_medium_rec_onnx`, no reproducida aqui.

La aportacion tecnica de este repositorio no es el entrenamiento, sino la cadena de cuantizacion y empaquetado para HTP: las capas aprendidas se ejecutan en el Hexagon Tensor Processor con tensores externos en FP32, mientras que la decodificacion CTC permanece en CPU. Se ofrecen variantes W8A8 QDQ (cuantizacion de pesos y activaciones a 8 bits con nodos Q/DQ) y contextos nativos QNN especificos para QCS8550 HTP v73 con QAIRT 2.47.0.260601. El checkpoint de origen es `inference.onnx` de PaddlePaddle, revision `50c7eacafc52fa7bcf4194e8cd08e46f8558504b`, con SHA-256 y metodo de verificacion documentados en `evaluation/results.json`.

## Capacidades

- Reconocimiento de texto (OCR) sobre recortes de linea de 48 x 320 pixeles, con salida de secuencia decodificada por CTC.
- Inferencia en CPU via ONNX Runtime (modelo FP32 de 76,49 MB).
- Inferencia acelerada en HTP de Qualcomm (QCS8550, HTP v73) mediante ONNX Runtime QNN EP, backend nativo QNN y TFLite con delegado QNN.
- Ejecucion en Android y Linux aarch64 con contextos QNN precompilados.
- Cuantizacion INT8 W8A8 con E/S en FP32 para reducir huella (20,18 MB en ONNX INT8, 20,59 MB en TFLite INT8, 19,94-20,08 MB en contextos QNN INT8).
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo discriminativo de OCR.
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del diccionario y del modelo base).

## Casos de uso

- Digitalizacion de documentos en dispositivos moviles: el modelo reconoce lineas de texto en recortes de 48 x 320 pixeles y, combinado con un detector de cajas, permite extraer texto de facturas, tickets o formularios en el propio telefono con el HTP de QCS8550, sin enviar imagenes a la nube.
- Lectura de matricula o etiquetas en edge: en camaras industriales o de trafico con SoC Qualcomm, la variante INT8 de ~20 MB y latencias de ~2,5-4,8 ms (p50) permiten procesar flujos de video en tiempo real para leer identificadores impresos.
- Pipeline OCR de bajo consumo en Linux embebido: usando el contexto QNN nativo INT8 sobre Linux aarch64 con QAIRT 2.47, se integra en gateways o dispositivos IoT que necesitan extraer texto de capturas periodicas sin GPU.
- Automatizacion de archivo y clasificacion documental: el modelo alimenta un pipeline de digitalizacion masiva donde cada linea recortada se transcribe y se indexa; la licencia Apache-2.0 permite uso comercial sin restricciones de atribucion mas alla de la licencia.
- Verificacion de calidad en lineas de produccion: lectura de numeros de serie, lotes o codigos impresos en piezas, con la variante TFLite INT8 (2,49 ms p50 / 2,52 ms p95 en el conjunto de 100 recortes) para inspeccion en cadena.
- Prototipado rapido en CPU: la version ONNX FP32 (76,49 MB) con ONNX Runtime CPU permite validar el pipeline OCR en portatil antes de portar a HTP, usando el ejemplo `examples/infer.py` incluido en el repositorio.
- Investigacion en cuantizacion y despliegue NPU: el repositorio publica mediciones comparativas float frente a INT8 en tres backends (ONNX QNN EP, QNN nativo, TFLite QNN), lo que lo hace util como banco de pruebas para estudiar el impacto de W8A8 en precision de OCR.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 recortes del conjunto de validacion de ejemplo (precision exacta y CER, float → INT8; tiempos p50 / p95 en ms, excluyendo preprocesado y decodificacion en host):

| Backend Linux HTP | Precision exacta | CER | p50 / p95 ms (float → INT8) |
|---|---|---|---|
| ONNX QNN EP `Session.Run` | 66,00% → 64,00% | 13,43% → 14,52% | 46,224 / 46,688 → 4,775 / 4,796 |
| QNN backend nativo `execute` | 66,00% → 64,00% | 13,43% → 14,52% | 45,620 / 46,153 → 4,750 / 4,862 |
| TFLite QNN `Invoke` | 66,00% → 67,00% | 13,43% → 12,16% | 18,283 / 18,435 → 2,493 / 2,520 |

Las mediciones usan 10 calentamientos y excluyen el preprocesado y la decodificacion en host. No se publican resultados de benchmarks estandar de OCR (por ejemplo, sobre ICDAR o similares) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia en CPU: el modelo ONNX FP32 ocupa 76,49 MB en disco; la variante INT8, 20,18 MB. La memoria en ejecucion es del orden de cientos de MB con ONNX Runtime, no disponible con precision.
- Acelerador objetivo: Qualcomm QCS8550 con HTP v73 y QAIRT 2.47.0.260601 (contextos QNN compilados para esa combinacion concreta).
- No cabe en GPU consumer en el sentido habitual: no se distribuyen pesos en formatos CUDA; el despliegue acelerado es via HTP, no via CUDA/ROCm.
- Opciones de despliegue: ONNX Runtime CPU (FP32), ONNX Runtime con QNN EP (INT8), backend nativo QNN (contextos `.bin`), TFLite C 2.11.1 con delegado QNN en Linux aarch64 y Android.
- Latencia estimada en QCS8550 HTP: p50 de 4,75-4,78 ms en INT8 con ONNX QNN EP y QNN nativo; 2,49 ms en TFLite QNN INT8; en float, 45,6-46,2 ms (ONNX/QNN) y 18,3 ms (TFLite).
- Throughput: no disponible de forma explicita; con p50 de ~2,5 ms en TFLite INT8 el limite teorico es de cientos de recortes por segundo, sujeto a preprocesado y decodificacion en host.

## Comparativa con modelos similares

| Modelo | Parametros / peso | Entrada | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Este modelo (PP-OCRv6 medium rec 48x320 HTP) | 76,49 MB FP32 / 20,18 MB INT8 | 48 x 320 px | Apache-2.0 | ONNX, TFLite, QNN (HTP QCS8550) | Cuantizado y empaquetado para HTP |
| PaddlePaddle/PP-OCRv6_medium_rec_onnx | No disponible | 48 x 320 px (heredado) | Apache-2.0 | ONNX | Checkpoint base sin empaquetado HTP |
| Otros reconocedores OCR de lineas (p. ej. CRNN/TroCR) | No disponible | Variable | Variable | Variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de comparativas publicadas frente a alternativas concretas en la informacion proporcionada; la comparativa mas directa es con el checkpoint base del que deriva.

## Limitaciones y advertencias

- El modelo solo reconoce lineas ya recortadas de 48 x 320 pixeles; no incluye deteccion de cajas de texto ni segmentacion de parrafos. Requiere un detector previo en el pipeline.
- La decodificacion CTC se ejecuta en el host, por lo que el tiempo total de extremo a extremo incluye preprocesado y decodificacion no medidos en los benchmarks publicados.
- Los contextos QNN estan compilados para QCS8550 HTP v73 con QAIRT 2.47.0.260601; no son portables a otros SoC o versiones de QAIRT sin recompilacion.
- La precision exacta reportada en el conjunto de 100 recortes es del 64-67%, con CER del 12-15%; es un dato de evaluacion interna sobre un subconjunto pequeno, no un benchmark estandar, y puede no reflejar el rendimiento en dominios distintos.
- La cuantizacion INT8 degrada ligeramente la precision en ONNX QNN EP y QNN nativo (66% → 64% de precision exacta, CER 13,43% → 14,52%), aunque en TFLite QNN mejora en ese subconjunto (66% → 67%).
- No se especifican los idiomas soportados ni el diccionario en la ficha; el reconocimiento depende del diccionario empaquetado con el ejemplo y del checkpoint base.
- Riesgo de alucinacion: al ser un modelo CTC discriminatorio, no genera texto libre, pero puede producir transcripciones erroneas en imagenes de baja calidad, rotadas o con tipografias no vistas.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de conservar avisos de licencia y NOTICE; revisar `THIRD_PARTY_LICENSES.txt` por dependencias de terceros.
- El repositorio tiene 157 descargas y 0 likes en el momento de la consulta; es un empaquetado de terceros sobre el checkpoint oficial de PaddlePaddle, no un modelo publicado por el equipo de PaddlePaddle.

## Enlaces

- Hugging Face: https://huggingface.co/anan19990108/pp-ocrv6-medium-rec-48x320-htp
- Repositorio de ficheros (ONNX/TFLite/QNN): https://huggingface.co/anan19990108/pp-ocrv6-medium-rec-48x320-htp-onnx-tflite-qnn
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx
- Checkpoint de origen (revision fijada): https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec_onnx/blob/50c7eacafc52fa7bcf4194e8cd08e46f8558504b/inference.onnx
- Mediciones completas: https://huggingface.co/anan19990108/pp-ocrv6-medium-rec-48x320-htp-onnx-tflite-qnn/blob/main/evaluation/results.json
- README detallado y resultados previos: https://huggingface.co/anan19990108/pp-ocrv6-medium-rec-48x320-htp-onnx-tflite-qnn/blob/65faabadd14f74717918a426a2d7cd7ce949c02c/README.md
