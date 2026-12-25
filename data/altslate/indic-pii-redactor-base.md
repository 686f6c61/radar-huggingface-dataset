# altslate/indic-pii-redactor-base

## Resumen

Indic PII Redactor (base) es un modelo de token classification de 307 millones de parámetros desarrollado por altslate, disenado para detectar y redactar datos personales indios en textos en ingles, hindi, hinglish, marati, bengali, tamil, telugu, guyarati y kannada. El modelo resuelve un problema concreto de cumplimiento normativo: antes de registrar, analizar o enviar texto a un LLM, es necesario enmascarar identificadores sensibles como Aadhaar, PAN, GSTIN, cuentas bancarias o UPI, que de otro modo filtrarian informacion personal regulada.

Esta construido sobre jhu-clsp/mmBERT-base, un encoder transformer multilingue preentrenado para idiomas indicos, afinado para etiquetado de secuencias con 16 tipos de entidad distintos. Su diferenciacion tecnica clave es el manejo de digitos en escrituras nativas (devanagari, bengali, tamil, etc.) y de nombres y direcciones en escritura india, algo que los modelos PII occidentales no cubren. Se distribuye con pesos safetensors y ONNX (fp32 e int8), y una licencia Apache 2.0 que permite uso comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder) |
| Parametros totales | 307.555.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | fp32; int8 dinamico per-channel (ONNX) |
| Idiomas soportados | en, hi, hinglish, mr, bn, ta, te, gu, kn |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 y quantized) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado sobre jhu-clsp/mmBERT-base, un checkpoint multilingue para lenguas indicas. La tarea es token classification con 16 etiquetas: AADHAAR, PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH. Incluye clases negativas explicitas para numeros que se parecen a PII pero no lo son (IDs de pedido, facturas, UTR, PNR, OTP, helplines, codigos de seguimiento), lo que reduce falsos positivos en produccion.

La model card indica que los datos de entrenamiento no estan detallados en cuanto a numero de tokens o composicion. Los conjuntos de evaluacion incluyen un test de seis idiomas con nombres no vistos (851 mensajes generados con Qwen3.8-27B alrededor de valores PII falsos), del que se reportan recall, precision y tasa de falsas alarmas sin PII. El umbral de decision y el checkpoint se seleccionaron en splits de desarrollo separados, y los tests principales se ejecutaron una sola vez sobre la revision actual, lo que aporta cierta garantia de honestidad metodologica.

## Capacidades

- Deteccion de 16 tipos de PII india: Aadhaar (incluidas formas enmascaradas `XXXX XXXX 1234` y VID de 16 digitos), PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Manejo de digitos en escrituras nativas (devanagari, bengali, tamil, telugu, guyarati, kannada) y de nombres y direcciones en escritura nativa.
- Soporte de texto mezclado hindi-ingles (hinglish).
- Discriminacion de numeros que no son PII (OTP, PNR, IDs de pedido, UTR, codigos de seguimiento).
- No es un modelo generativo: no hace tool calling, no soporta agentes ni razonamiento multi-paso.
- Salida compatible con pipelines de token-classification de transformers y con transformers.js para ejecucion en navegador.

## Casos de uso

- Redaccion previa al envio a un LLM: enmascarar Aadhaar, PAN o telefonos antes de pasar texto a un modelo remoto para evitar fuga de datos personales regulados.
- Cumplimiento del DPDP Act de India y normativa equivalente: anonimizar mensajes de usuarios en logs y analytics antes de almacenarlos, gracias a la deteccion de 16 tipos de identificadores oficiales.
- Atencion al cliente en idiomas indicos: redactar transcripciones multi-turno en hindi, bengali o tamil antes de enviarlas a un sistema de analitica o a un chatbot.
- Procesamiento de capturas de pantalla: combinado con OCR abierto (PP-OCRv5) en el Space indic-screenshot-redactor, el modelo cubre el 95% de PII en escritura latina y el 88% en devanagari sobre capturas de prueba.
- Pipelines de log scrubbing en backend: ejecutando la version ONNX int8 (309 MB) en Node con transformers.js para eliminar PII en tiempo real en el borde, sin enviar datos a terceros.
- Analisis de formularios KYC: extraer y enmascarar campos sensibles de formularios antes de archivarlos en un sistema de gestion documental.
- Anonimizacion de datasets para investigacion: preparar corpus en varios idiomas indicos para entrenamiento o publicacion eliminando identificadores personales.

## Benchmarks y rendimiento

Resultados del test de seis idiomas con nombres no vistos (851 mensajes, 103 sin PII), medidos como recall, precision y tasa de falsas alarmas en mensajes sin PII:

| Modelo | Parametros | Recall | Precision | No-PII FA |
|---|---|---|---|---|
| indic-pii-redactor-base (revision actual) | 307M | 0,861 | 0,989 | 4,9% |
| indic-pii-redactor-base (revision previa v6b) | 307M | 0,874 | 0,989 | 5,8% |

Recall por idioma en el test de nombres no vistos: bn 0,898; gu 0,890; kn 0,858; mr 0,892; ta 0,786; te 0,850.

Resultados en splits de desarrollo por runtime:

| Runtime | en/hi/hinglish dev (500) | seis idiomas dev (300) | seis idiomas dev, nombres no vistos (300) |
|---|---|---|---|
| PyTorch | 0,998 / 0,994 / 2,7% | 0,984 / 0,987 / 3,2% | 0,859 / 0,983 / 10,8% |
| ONNX fp32 | 0,998 / 0,994 / 2,7% | 0,984 / 0,987 / 3,2% | 0,859 / 0,983 / 10,8% |
| ONNX int8 | 0,999 / 0,994 / 2,7% | 0,988 / 0,982 / 9,7% | 0,853 / 0,980 / 21,6% |

Cada celda es recall / precision / tasa de falsas alarmas en mensajes sin PII.

## Requisitos de hardware

- VRAM estimada en fp32: aproximadamente 1,2 GB en disco y del orden de 2 GB de VRAM en inferencia GPU; en CPU es viable para lotes pequenos.
- VRAM estimada en int8 ONNX: aproximadamente 300-500 MB, adecuado para dispositivos de borde y navegadores.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); para throughput alto en servidor, A100 o H100 con vLLM o TGI.
- Cabe en consumer GPU: si, en todas las gamas actuales con al menos 4 GB.
- Opciones de despliegue: transformers (PyTorch), onnxruntime, transformers.js (navegador y Node 22 con `@huggingface/transformers` 4.3.2), TGI y vLLM para serving con batching.
- Latencia y throughput: no se reportan cifras concretas en la informacion disponible; al ser un encoder de 307M con secuencias cortas, se espera un throughput alto en GPU y uso viable en CPU para lotes pequenos.
- Recomendacion del autor: usar fp32 cuando importan los falsos positivos; el int8 duplica aproximadamente las falsas alarmas en los splits de seis idiomas.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| altslate/indic-pii-redactor-base | 307M | 9 (en, hi, hinglish y seis indicos) | Apache 2.0 | 16 tipos de PII india, digitos en escritura nativa |
| altslate/indic-pii-redactor-small | 141M | en, hi, hinglish | no disponible | mitad de tamano, recall algo menor en esos tres idiomas |
| jhu-clsp/mmBERT-base | ~307M | multilingue indico | no disponible | checkpoint base; no hace deteccion de PII por si solo |

No se dispone en la informacion proporcionada de otros modelos publicos de deteccion de PII especificamente india con los que comparar cifras de benchmarks.

## Limitaciones y advertencias

- El recall en tamil (0,786) y kannada (0,858) es inferior al de otros idiomas en el test de nombres no vistos; puede requerir revision humana en despliegues sensibles para esos idiomas.
- Las falsas alarmas sin PII en los splits multilingues son del 4,9% en test (fp32), pero suben al 21,6% con ONNX int8 en el split de nombres no vistos: usar fp32 si los falsos positivos son criticos.
- No es un modelo generativo: no ejecuta razonamiento, agentes ni tool calling.
- La longitud de contexto no se indica en la informacion disponible; al derivar de ModernBERT, los textos largos pueden requerir troceado.
- Los resultados provienen de datos sinteticos generados con Qwen3.8-27B; el rendimiento en texto real de produccion puede diferir.
- La etiqueta DATE_OF_BIRTH excluye otras fechas, pero puede confundirse en formatos poco habituales; verificar en el caso de uso.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base mmBERT tiene su propia licencia que no figura en la model card; revisar antes de distribuir en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-base
- Version small: https://huggingface.co/altslate/indic-pii-redactor-small
- Space de prueba en navegador: https://huggingface.co/spaces/altslate/indic-pii-redactor
- Space de redaccion de capturas: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Modelo base: jhu-clsp/mmBERT-base
