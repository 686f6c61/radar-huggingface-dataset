# altslate/indic-pii-redactor-base

## Resumen

Indic PII Redactor (base) es un modelo de clasificación de tokens desarrollado por altslate que detecta datos personales de origen indio en texto escrito en inglés, hindi, hinglish, maratí, bengalí, tamil, telugu, guyaratí y canná. Se construye sobre el encoder multilingüe jhu-clsp/mmBERT-base y cuenta con 307.555.617 parámetros, lo que lo sitúa en la gama media de encoders, adecuada para inferencia en CPU y en GPUs de consumo.

El problema que resuelve es concreto: antes de registrar texto en logs, enviarlo a un sistema de analítica o pasarlo a un LLM, es necesario enmascarar identificadores sensibles como Aadhaar, PAN, GSTIN, IFSC, UPI, cuentas bancarias, teléfonos, pasaportes, matrículas o direcciones. El modelo distingue estos identificadores de números que se les parecen (IDs de pedido, facturas, UTR, PNR, OTP, números de seguimiento), lo que reduce los falsos positivos en producción.

Su relevancia actual radica en la cobertura de escrituras nativas (dígitos bengalíes, tamil, etc.) y de nombres y direcciones en escritura índica, un hueco habitual en los detectores de PII entrenados solo con datos occidentales. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y ONNX (fp32 e int8) facilitan su integración en pipelines locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-base) |
| Parametros totales | 307.555.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (PyTorch y ONNX) e int8 dinámica per-channel (ONNX) |
| Idiomas soportados | en, hi, mr, bn, ta, te, gu, kn (además de hinglish como registro mixto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT (la familia a la que pertenece mmBERT-base) adaptado a clasificación de tokens con 16 etiquetas de entidad. La salida es una secuencia de etiquetas B-/I- por token, que el pipeline de transformers agrega en spans mediante `aggregation_strategy="simple"`. El tokenizador añade un espacio inicial a los tokens, por lo que la model card recomienda recortar los offsets antes de aplicar la redacción.

No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset. La model card sí indica que el conjunto de evaluación se construyó con mensajes generados por Qwen3.8-27B en torno a valores de PII falsos, usando nombres y ciudades que no aparecen en ninguna lista de entrenamiento, y que el modelo y su umbral de decisión se eligieron sobre splits de desarrollo separados. Se menciona también que el modelo está entrenado para dejar pasar números que se parecen a la PII pero no lo son (IDs de pedido, facturas, UTR, PNR, OTP, números de seguimiento y de póliza).

## Capacidades

- Detección de 16 tipos de entidad: AADHAAR (incluidas formas enmascaradas como `XXXX XXXX 1234` y VID de 16 dígitos), PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Reconocimiento de dígitos en escritura nativa (bengalí, tamil, etc.) y de nombres y direcciones en escrituras índicas.
- Discriminación de falsos positivos: números de pedido, facturas, tickets, transacciones, UTR, PNR, OTP, líneas de ayuda, seguimiento y pólizas.
- Soporte de texto mixto hinglish (hindi transliterado al latín) junto con inglés e hindi nativo.
- No es un modelo generativo: no soporta tool calling, function calling ni razonamiento multi-paso. Su función es exclusivamente de etiquetado de tokens.
- Ejecutable en navegador mediante transformers.js con el archivo ONNX int8.

## Casos de uso

- Redacción previa a logs: interceptar mensajes de usuario antes de escribirlos en sistemas de logging y sustituir los spans detectados por `[AADHAAR]`, `[PAN]`, `[PHONE]`, etc., evitando que la PII quede almacenada en disco.
- Sanitización antes de enviar texto a un LLM: aplicar el modelo como paso previo en un pipeline RAG o de chat para eliminar identificadores indios antes de que el texto salga del perímetro de la organización.
- Cumplimiento normativo en atención al cliente: procesar transcripciones de chats y correos en inglés, hindi o hinglish para generar versiones anonimizadas que puedan revisarse o analizarse sin exponer datos personales.
- Anonimización de datasets para analítica: aplicar el modelo sobre corpus multilingües índicos antes de compartirlos con equipos de ciencia de datos o de publicarlos.
- Redacción de capturas de pantalla: combinado con OCR abierto (PP-OCRv5, latino y devanagari) en el Space `altslate/indic-screenshot-redactor`, permite cubrir PII visible en imágenes; la model card reporta cobertura del 95% en datos latinos y del 88% en devanagari sobre capturas de prueba renderizadas.
- Enmascarado en el navegador: el Space `altslate/indic-pii-redactor` ejecuta el ONNX int8 localmente con transformers.js, de modo que el texto del usuario no abandona el dispositivo; útil para herramientas de productividad o formularios web.
- Preprocesado en pipelines de moderación o auditoría: etiquetar entidades para alimentar revisiones humanas o clasificadores posteriores que necesiten saber qué tipo de dato sensible aparece en cada mensaje.

## Benchmarks y rendimiento

Resultados sobre datos no vistos en entrenamiento, según la model card. Cada celda de los splits de desarrollo es recall / precisión / tasa de falsos positivos en mensajes sin PII (FA).

Conjunto de test de seis idiomas con nombres no vistos (851 mensajes, 103 sin PII):

| Modelo | Params | Recall | Precisión | FA sin PII | bn | gu | kn | mr | ta | te |
|---|---|---|---|---|---|---|---|---|---|---|
| indic-pii-redactor-base (esta revisión) | 307M | 0,861 | 0,989 | 4,9% | 0,898 | 0,890 | 0,858 | 0,892 | 0,786 | 0,850 |
| revisión anterior | 307M | 0,874 | 0,989 | 5,8% | 0,916 | 0,882 | 0,880 | 0,906 | 0,808 | 0,863 |

Splits de desarrollo por runtime:

| Runtime | en/hi/Hinglish dev (500) | seis idiomas dev (300) | seis idiomas dev, nombres no vistos (300) |
|---|---|---|---|
| PyTorch | 0,998 / 0,994 / 2,7% | 0,984 / 0,987 / 3,2% | 0,859 / 0,983 / 10,8% |
| ONNX fp32 | 0,998 / 0,994 / 2,7% | 0,984 / 0,987 / 3,2% | 0,859 / 0,983 / 10,8% |
| ONNX int8 | 0,999 / 0,994 / 2,7% | 0,988 / 0,982 / 9,7% | 0,853 / 0,980 / 21,6% |

La model card advierte que el archivo int8 aproximadamente duplica las falsas alarmas en los splits de seis idiomas y que la cuantización int8 per-tensor simple fue peor (23% en el split de seis idiomas). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo fp32 ocupa 1,2 GB en ONNX y el int8 unos 309 MB; en PyTorch con safetensors el repositorio completo pesa 8,3 GB, pero la inferencia en fp32 ronda 1,2-1,3 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM para fp32, o 1 GB para int8; A100, H100 y RTX 4090 son sobredimensionadas para este modelo y solo tienen sentido en despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 3060, RTX 4060 y superiores; también funciona en CPU.
- Opciones de despliegue: transformers (pipeline de token-classification), onnxruntime, transformers.js (`dtype: "q8"` o `"fp32"`), y servidores compatibles con endpoints (el tag `endpoints_compatible` está presente). La model card cita pruebas con `@huggingface/transformers` 4.3.2 en Node 22.
- Latencia y throughput: no disponibles en la información proporcionada. Al ser un encoder de 307M, la latencia por secuencia en GPU moderna es del orden de milisegundos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Params | Idiomas | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| altslate/indic-pii-redactor-base | 307M | en, hi, hinglish, mr, bn, ta, te, gu, kn | no disponible | Recall 0,861 / precisión 0,989 / FA 4,9% en test de seis idiomas con nombres no vistos | apache-2.0 | Hugging Face, ONNX, transformers.js |
| altslate/indic-pii-redactor-small | 141M | en, hi, hinglish | no disponible | Mayor recall que el base en esos tres idiomas según la model card; sin cifras detalladas | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | multilingüe | no disponible | Modelo base sin fine-tuning para PII | no disponible | Hugging Face |

No se dispone de datos de otros detectores de PII comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en PII de India; identificadores de otros países (NIF, NIE, IBAN europeo, SSN estadounidense) no forman parte de sus 16 etiquetas.
- La cuantización int8 duplica aproximadamente la tasa de falsas alarmas en mensajes sin PII en los splits de seis idiomas (9,7% frente a 3,2% en fp32); para entornos donde las falsas alarmas importan, la model card recomienda usar fp32.
- El recall cae en nombres no vistos: 0,861 en el test de seis idiomas con nombres y ciudades fuera de las listas de entrenamiento, frente a 0,984 en el split de desarrollo de seis idiomas. El rendimiento en tamil es el más bajo (0,786).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos: el modelo puede enmascarar números que no son PII o dejar pasar PII con formatos atípicos.
- No se detalla la composición del dataset de entrenamiento ni el número de tokens, lo que dificulta evaluar sesgos de dominio o de género en la detección de nombres.
- Aunque la licencia es Apache 2.0, conviene verificar que el modelo base jhu-clsp/mmBERT-base tenga términos compatibles para uso comercial.
- El modelo no genera texto ni razona: cualquier expectativa de uso como LLM o agente queda fuera de su alcance.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-base
- Modelo pequeño: https://huggingface.co/altslate/indic-pii-redactor-small
- Space de redacción en navegador: https://huggingface.co/spaces/altslate/indic-pii-redactor
- Space de redacción de capturas de pantalla: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Librería transformers.js: https://github.com/huggingface/transformers.js
