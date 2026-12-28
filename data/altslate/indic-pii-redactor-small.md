# altslate/indic-pii-redactor-small

## Resumen

Indic PII Redactor (small) es un modelo de etiquetado de tokens (token classification) de 141 millones de parametros desarrollado por altslate, disenado para detectar datos personales de origen indio en texto en ingles, hindi e hinglish. Esta construido sobre el modelo base jhu-clsp/mmBERT-small, una variante de la arquitectura ModernBERT orientada a lenguas multilingues, y se distribuye bajo licencia Apache 2.0. Su proposito es permitir la redaccion o anonimizacion de informacion sensible antes de enviar texto a registros, sistemas de analitica o modelos de lenguaje.

El modelo cubre 16 tipos de entidad, incluyendo identificadores especificos de la India que los detectores genericos de PII no contemplan: Aadhaar, PAN, GSTIN, IFSC, UPI, numeros de cuenta bancaria, VOTER ID, pasaporte, permiso de conducir, matriculas de vehiculo, codigos postales, nombres, direcciones, correo electronico y fecha de nacimiento. Ademas, esta entrenado para no marcar numeros que se parecen a identificadores pero no lo son, como numeros de pedido, UTR, PNR, OTP o numeros de seguimiento.

Es relevante ahora porque el despliegue de LLM en produccion exige pipelines de redaccion previa para cumplir normativas de privacidad, y la mayoria de los modelos de PII disponibles estan centrados en contextos occidentales. Este modelo aborda el hueco especifico de identificadores indios y texto hinglish, con opciones de despliegue en PyTorch, ONNX y GGUF. Conviene senalar que el propio autor advierte de que la deteccion de nombres es debil en la revision actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (token classification, encoder) |
| Parametros totales | 140.654.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (ONNX), int8 dinamico per-channel (ONNX), Q8_0 y F16 (GGUF) |
| Idiomas soportados | en, hi (y hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un encoder de la familia ModernBERT, concretamente una variante pequena de jhu-clsp/mmBERT-small, adaptada a una tarea de etiquetado de secuencias con 16 clases de entidad. La salida es una secuencia de etiquetas BIO (B-/I-) por token, que se agrupan en entidades completas. El modelo base mmBERT-small esta pensado para multiples lenguas, lo que explica su soporte de ingles, hindi y texto mezclado hinglish.

El entrenamiento se realizo sobre mensajes realistas (chats bancarios, KYC, contratos de alquiler, reclamaciones de seguros) con datos que el modelo no vio en entrenamiento, segun las metricas reportadas. El autor indica que el modelo esta entrenado para dejar intactos numeros con apariencia de identificador pero sin serlo (pedidos, UTR, PNR, OTP, lineas de atencion, numeros de seguimiento y polizas). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, dado que es un modelo de clasificacion y no generativo. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de 16 tipos de entidad: AADHAAR, PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Reconocimiento de identificadores indios en formatos variados: Aadhaar de 12 digitos con cualquier agrupacion y formas enmascaradas, VID de 16 digitos, PAN en mayusculas, minusculas y con espacios, GSTIN de 15 caracteres, codigos IFSC, handles UPI, matriculas BH-series y en devanagari, y formatos antiguos de VOTER ID.
- Soporte de texto en ingles, hindi (devanagari) y hinglish.
- Capacidad de distinguir numeros que parecen identificadores pero no lo son (pedidos, UTR, PNR, OTP, lineas de atencion, seguimiento, polizas).
- Salida por token con etiquetas BIO, apta para pipelines de redaccion y anonimizacion.
- No dispone de tool calling, function calling, modo de razonamiento ni capacidades de vision o audio: es un modelo de clasificacion, no generativo.
- Compatible con transformers, onnxruntime y transformers.js, ademas de GGUF para llama.cpp.

## Casos de uso

- Redaccion previa al envio a LLM: el modelo detecta identificadores indios en el texto del usuario y los sustituye por etiquetas como [AADHAAR] o [PAN] antes de reenviar la peticion a un modelo generativo, reduciendo la exposicion de datos personales.
- Registro y analitica segura: en pipelines de logging, el modelo se ejecuta sobre mensajes entrantes para enmascarar telefonos, correos, direcciones y numeros de cuenta antes de almacenarlos, cumpliendo requisitos de privacidad.
- Atencion al cliente en banca: los chats bancarios contienen a menudo numeros de cuenta, UPI y PAN; el modelo permite anonimizar esas conversaciones antes de analizarlas o entrenar modelos internos.
- Procesamiento de documentos KYC: extraccion y redaccion de identificadores en formularios, contratos de alquiler y reclamaciones de seguros, aprovechando la deteccion de Aadhaar, PAN, pasaporte y permiso de conducir.
- Redaccion de capturas de pantalla: integrado con OCR abierto (PP-OCRv5, latin y devanagari) en el espacio altslate/indic-screenshot-redactor, el modelo cubre datos personales detectados en capturas renderizadas.
- Despliegue en navegador o edge: gracias a las variantes ONNX int8 (142 MB) y GGUF, puede ejecutarse en entornos con recursos limitados o en el navegador con transformers.js para redactar texto localmente.
- Filtrado de datos antes de analitica: en encuestas o formularios en hinglish, el modelo separa entidades sensibles de numeros operativos (pedidos, UTR) para no corromper metricas de negocio.

## Benchmarks y rendimiento

El autor reporta metricas sobre un split de desarrollo de 500 mensajes y un conjunto de test de 1.954 mensajes no vistos en entrenamiento. La metrica de recall y precision de redaccion cuenta caracteres de PII (si los caracteres correctos quedaron enmascarados, independientemente del tipo).

| Runtime | Recall | Precision | Falsas alarmas sin PII |
|---|---|---|---|
| PyTorch | 0.974 | 0.995 | 0% |
| ONNX fp32 | 0.974 | 0.995 | 0% |
| ONNX int8 | 0.956 | 0.996 | 0% |

En el benchmark publico IndicPIIDetX (creado por terceros), el autor advierte que el modelo solo encuentra el 42% de los nombres en texto en ingles y el 7% en devanagari y hindi mixto. Los identificadores numericos, telefonos, correos y direcciones mantienen un rendimiento mucho mejor. En el pipeline de capturas de pantalla con OCR, esta variante small cubre el 90% de datos personales en escritura latina y el 56% en devanagari, frente al 95% y 88% de la variante base.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en fp32 ocupa aproximadamente 563 MB (ONNX); en int8 dinamico, 142 MB. En PyTorch, los pesos safetensors rondan los 560 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe en tarjetas con 2 GB o mas de VRAM. Para lotes grandes o baja latencia, se recomienda una RTX 4090 o una A100/H100, aunque no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (pipeline token-classification), onnxruntime, transformers.js (dtype fp32 y q8, probado con @huggingface/transformers 4.3.2 en Node 22), y llama.cpp mediante los ficheros GGUF Q8_0 y F16 del repositorio altslate/indic-pii-redactor-small-GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Rendimiento en nombres |
|---|---|---|---|---|---|
| altslate/indic-pii-redactor-small | 141 M | no disponible | en, hi, hinglish | Apache 2.0 | 42% en ingles, 7% en devanagari (IndicPIIDetX) |
| altslate/indic-pii-redactor-base | 307 M | no disponible | 9 idiomas (incluye marathi, bengali, tamil, telugu, gujarati, kannada) | Apache 2.0 | 95% latin, 88% devanagari en capturas OCR |
| CobuildX Indic PII 58M (cbx-indic-pii-extractor-58M) | 58 M | no disponible | no disponible | Apache 2.0 | recomendado por el autor para deteccion de nombres |

La variante base de altslate es la alternativa natural cuando se necesita mayor cobertura de idiomas indios y mejor deteccion de nombres. El modelo de CobuildX se sugiere como detector adicional o sustituto si los nombres son criticos. No se dispone de datos de benchmarks comparativos completos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Deteccion de nombres debil: el autor advierte explicitamente de que no se confie en el modelo para encontrar nombres; en IndicPIIDetX solo detecta el 42% en ingles y el 7% en devanagari y hindi mixto.
- Rendimiento inferior en devanagari leido por OCR: en el pipeline de capturas de pantalla, esta variante small cubre el 56% de datos personales en devanagari frente al 88% de la variante base.
- La cuantizacion int8 pierde aproximadamente 2 puntos de recall respecto a fp32; se recomienda fp32 cuando el recall sea critico.
- Cobertura linguistica limitada a ingles, hindi y hinglish; para marathi, bengali, tamil, telugu, gujarati o kannada debe usarse la variante base.
- No es un modelo generativo: no soporta tool calling, razonamiento multi-paso ni agentes; su unica funcion es el etiquetado de tokens.
- Riesgo de falsos negativos en identificadores con formatos poco frecuentes o ruido de OCR; el autor no reporta tasas de alucinacion (no aplica a un modelo de clasificacion) pero si metricas de recall y precision.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe validar el rendimiento en su dominio concreto, especialmente si los nombres propios son parte critica del caso de uso.
- El modelo se actualizo el 27 de diciembre de 2026 con el aviso sobre nombres; revisiones posteriores pueden cambiar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-small
- Variante base (307M, 9 idiomas): https://huggingface.co/altslate/indic-pii-redactor-base
- Repositorio GGUF: https://huggingface.co/altslate/indic-pii-redactor-small-GGUF
- Espacio de redaccion de capturas: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Modelo CobuildX Indic PII 58M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
