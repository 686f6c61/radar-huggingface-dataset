# altslate/indic-pii-redactor-small

## Resumen

Indic PII Redactor (small) es un modelo de clasificación de tokens de 141 millones de parámetros desarrollado por el usuario altslate, construido sobre el encoder multilingüe jhu-clsp/mmBERT-small. Su tarea es localizar datos personales indios en texto en inglés, hindi y hinglish (mezcla de inglés e hindi escrito en alfabeto latino) para poder redactarlos antes de almacenarlos en logs, enviarlos a herramientas de analítica o pasarlos a un LLM.

Lo relevante frente a los modelos generalistas de detección de PII es su conjunto de 16 etiquetas específicas para la India: Aadhaar (incluidas formas enmascaradas y VIDs de 16 dígitos), PAN, GSTIN, IFSC, UPI, número de cuenta bancaria, teléfono, VOTER_ID, pasaporte, permiso de conducir, matrícula de vehículo, código postal, persona, dirección, correo electrónico y fecha de nacimiento. Además, está entrenado para no marcar números que se parecen pero no son identificadores personales: pedidos, UTR, PNR, OTP, líneas de atención, seguimiento o pólizas.

La versión actual se publicó el 19 de noviembre de 2026 y se actualizó el 24 de diciembre de 2026. El repositorio ocupa 2,6 GB e incluye pesos safetensors y exportaciones ONNX (fp32 de 563 MB e int8 dinámico de 142 MB), lo que permite ejecutarlo tanto con PyTorch y Transformers como con onnxruntime o transformers.js en navegador. La licencia es Apache 2.0, sin restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT / mmBERT-small), clasificación de tokens por token |
| Parametros totales | 140.654.241 (141M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | FP32 y ONNX int8 dinámico por canal; pesos safetensors en precisión completa |
| Idiomas soportados | Inglés (en), hindi (hi) y hinglish según la model card; el Hub declara en e hi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT derivado de jhu-clsp/mmBERT-small, ajustado para negación de entidades con 16 clases de PII (etiquetado B-/I- por token). No es un modelo generativo: devuelve logits por token que se agrupan con estrategias como `aggregation_strategy="simple"` para obtener entidades y offsets. La exportación ONNX admite `input_ids` y `attention_mask` como entradas y devuelve `logits`, y está probada con `@huggingface/transformers` 4.3.2 en Node 22 con `dtype` `fp32` y `q8`.

La model card no detalla el número de tokens de entrenamiento ni la composición exacta del corpus. Sí describe los conjuntos de evaluación: un split de desarrollo de 500 mensajes y un test held-out de 1.954 mensajes realistas (654 en hindi, 655 en hinglish, 645 en inglés, 267 sin PII) generados con Qwen3.8-27B alrededor de valores ficticios. No se menciona RLHF ni DPO, lo cual es coherente con un modelo de clasificación. La model card indica que la revisión actual fue elegida sobre splits de desarrollo separados y evaluada una sola vez en el test.

## Capacidades

- Detección y redacción de 16 tipos de PII: AADHAAR, PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Reconocimiento de formatos indios específicos: Aadhaar de 12 dígitos con agrupaciones variables, formas enmascaradas tipo `XXXX XXXX 1234`, VIDs de 16 dígitos, PAN en minúsculas y con espacios, EPIC antiguo tipo `MH/12/345/678901`, matrículas BH-series y en escritura devanagari.
- Texto multilingüe en inglés, hindi y hinglish, incluyendo nombres y direcciones en alfabeto latino y devanagari.
- Discriminación de números similares sin valor personal: IDs de pedido, transacciones, UTR, PNR, OTP, líneas de atención, números de seguimiento y de póliza.
- Devolución de offsets de entidad (start, end, etiqueta), lo que permite redactar reemplazando exactamente los caracteres detectados.
- Ejecución en varios entornos: pipeline de Transformers en PyTorch, onnxruntime y transformers.js en navegador.
- No es un modelo conversacional ni soporta tool calling, agentes, visión o audio.

## Casos de uso

- Redacción previa al envío a un LLM: ejecutar el modelo sobre mensajes de usuario antes de pasarlos a un modelo generativo externo, sustituyendo por etiquetas como `[AADHAAR]` o `[PHONE]` para reducir la exposición de datos personales en terceros.
- Registro (logging) y telemetría: filtrar trazas de aplicaciones y logs de backend para asegurar que no se guarden PAN, Aadhaar, cuentas bancarias ni direcciones en sistemas de observabilidad.
- Atención al cliente en banca y finanzas: los mensajes de chat en hinglish suelen combinar inglés, hindi y cifras bancarias; el modelo detecta UPI, IFSC, cuentas y teléfonos con una precisión de 0,995 y una tasa de falsas alarmas en mensajes sin PII del 1,9 % en el test held-out.
- Cumplimiento de KYC y documentos de alquiler: en formularios, contratos de alquiler y solicitudes de seguros se pueden redactar Aadhaar, PAN, pasaporte, permiso de conducir y direcciones antes de que esos documentos entren en pipelines de análisis o anonimización.
- Anonimización de capturas de pantalla: combinado con OCR abierto como PP-OCRv5 (latino y devanagari) en el espacio altslate/indic-screenshot-redactor, la model card reporta una cobertura del 90 % del texto latino y del 56 % del devanagari cuando se usa esta variante small.
- Generación de conjuntos de datos sintéticos o de evaluación: marcar automáticamente entidades PII en corpus para sustituirlas por valores ficticios de forma consistente, manteniendo la estructura de las frases.
- Procesamiento en el navegador: la exportación ONNX int8 (142 MB) permite ejecutar la detección en cliente con transformers.js para redactar texto antes de enviarlo a un servidor, con una pérdida de aproximadamente 2 puntos de recall frente a fp32.

## Benchmarks y rendimiento

Test held-out de 1.954 mensajes (654 hindi, 655 hinglish, 645 inglés, 267 sin PII). La recall y la precisión de redacción se calculan sobre caracteres de PII.

| Modelo | Parametros | Recall | Precision | Falsas alarmas sin PII | Recall en hindi |
|---|---|---|---|---|---|
| altslate/indic-pii-redactor-small (esta revisión) | 141M | 0,969 | 0,995 | 1,9 % | 0,936 |
| altslate/indic-pii-redactor-small (revisión anterior) | 141M | 0,995 | 0,995 | 2,6 % | 0,991 |
| Horizon-Labs/pii-redactor-small | 141M | 0,936 | 0,954 | 83 % | 0,936 |
| Horizon-Labs/pii-redactor-base | 308M | 0,945 | 0,949 | 94 % | 0,938 |
| urchade/gliner_multi_pii-v1 (umbral 0,5) | ~280M | 0,830 | 0,908 | 44 % | 0,626 |
| urchade/gliner_multi_pii-v1 (umbral 0,3) | ~280M | No disponible (tabla truncada en la fuente) | No disponible | No disponible | No disponible |

Comparación de runtimes en el split de desarrollo de 500 mensajes:

| Runtime | Recall | Precision | Falsas alarmas sin PII |
|---|---|---|---|
| PyTorch | 0,974 | 0,995 | 0 % |
| ONNX fp32 | 0,974 | 0,995 | 0 % |
| ONNX int8 | 0,956 | 0,996 | 0 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es generativo y la model card solo reporta métricas de redacción sobre sus propios conjuntos de evaluación.

## Requisitos de hardware

- VRAM para inferencia en FP32: en torno a 0,6 GB adicionales a los 563 MB del archivo ONNX fp32; con pesos safetensors en FP32 el modelo ocupa aproximadamente 1,6 GB de memoria (0,6 GB para inferencia si se cuantiza a int8, en torno a 0,2 GB de pesos más los tensores de activación).
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para FP32; para procesamiento en lote de alto rendimiento, A100, H100, L4 o A10G. Con ONNX int8 el modelo cabe cómodamente en GPUs de gama baja.
- GPU de consumo: sí. Cabe en cualquier RTX con 4 GB o más (e incluso menos con ONNX int8), así como en GPUs integradas con soporte de ONNX Runtime, dado el tamaño de 141M.
- Despliegue: Transformers con pipeline `token-classification`, ONNX Runtime, `@huggingface/transformers` en Node y navegador, y servidores de inferencia compatibles con Hugging Face Inference Endpoints (la etiqueta `endpoints_compatible` está presente en el Hub).
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput. Nodo de referencia: probado en Node 22 con `@huggingface/transformers` 4.3.2 en los modos fp32 y q8.
- Almacenamiento: el repositorio completo ocupa 2,6 GB; basta descargar safetensors o un archivo ONNX según el caso.

## Comparativa con modelos similares

| Aspecto | indic-pii-redactor-small | Horizon-Labs/pii-redactor-small | Horizon-Labs/pii-redactor-base | gliner_multi_pii-v1 |
|---|---|---|---|---|
| Parámetros | 141M | 141M | 308M | ~280M |
| Recall (test held-out) | 0,969 | 0,936 | 0,945 | 0,830 (umbral 0,5) |
| Precision | 0,995 | 0,954 | 0,949 | 0,908 (umbral 0,5) |
| Falsas alarmas sin PII | 1,9 % | 83 % | 94 % | 44 % (umbral 0,5) |
| Recall en hindi | 0,936 | 0,936 | 0,938 | 0,626 |
| Superconjunto de etiquetas | 16 tipos con identificadores indios | No disponible | No disponible | NER zero-shot con etiquetas generales |
| Licencia | Apache 2.0 | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face (safetensors y ONNX) | Hugging Face | Hugging Face | Hugging Face |

Frente a la variante base de la misma familia (altslate/indic-pii-redactor-base, 307M, 9 idiomas con dígitos en escritura nativa), este modelo small declina cubrir marathi, bengalí, tamil, telugu, gujarati o kannada y es más débil en texto devanagari leído por OCR (56 % de cobertura frente a 88 % en la variante base).

## Limitaciones y advertencias

- En la revisión actual la recall en hindi baja a 0,936 y la recall global a 0,969, frente a 0,991 y 0,995 de la revisión anterior; la model card lo atribuye a que la versión anterior tenía más falsas alarmas sin PII (2,6 % frente a 1,9 %).
- Es notablemente más débil en texto devanagari extraído por OCR: en el pipeline del espacio indic-screenshot-redactor, la variante small cubre el 56 % de los datos personales en devanagari, frente al 88 % de la variante base.
- La exportación ONNX int8 pierde unos 2 puntos de recall (0,956 frente a 0,974 en dev); no es recomendable cuando prima la recall sobre el ahorro de memoria.
- Los offsets del pipeline de Transformers pueden incluir el espacio previo al token, por lo que hay que recortar el inicio del span antes de redactar.
- No cubre otros idiomas indios ni escrituras nativas aparte del devanagari; para marathi, bengalí, tamil, telugu, gujarati o kannada hay que recurrir a la variante base.
- La evaluación se hizo sobre un split generado sintéticamente con Qwen3.8-27B a partir de valores ficticios; el rendimiento en corpus reales de producción puede diferir y conviene validar con muestras propias.
- Todo modelo de NER puede tener falsos negativos; para redacción de datos personales, el 1,9 % de mensajes sin PII con falsas alarmas y la recall del 0,969 implican que no debe ser el único control de cumplimiento.
- La model card no documenta sesgos de género, casta, religión o región en la detección de nombres (PERSON) ni en direcciones; no hay análisis publicado al respecto.
- Licencia Apache 2.0: sin restricción de uso comercial, siempre que se preserve el aviso de licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-small
- Variante base (307M, 9 idiomas): https://huggingface.co/altslate/indic-pii-redactor-base
- Demo de redacción de capturas: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Modelo base de arquitectura: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo comparable: https://huggingface.co/urchade/gliner_multi_pii-v1
- Referencias citadas en la model card: Horizon-Labs/pii-redactor-small y Horizon-Labs/pii-redactor-base (enlaces no incluidos en la información proporcionada).
