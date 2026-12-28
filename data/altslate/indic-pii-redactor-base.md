# altslate/indic-pii-redactor-base

## Resumen

Indic PII Redactor (base) es un modelo de etiquetado de tokens (token classification) de 307,5 millones de parámetros desarrollado por altslate y construido sobre jhu-clsp/mmBERT-base (тронco encoder multilingüe de tipo ModernBERT). Su función es detectar y permitir redactar datos personales indios —Aadhaar, PAN, GSTIN, IFSC, UPI ID, cuentas bancarias, teléfonos, identificación electoral, pasaporte, carné de conducir, matrículas, códigos PIN, nombres, direcciones, correo electrónico y fecha de nacimiento— en texto en inglés, hindi, hinglish, maratí, bengalí, tamil, telugu, gujaratí y canarés, incluyendo dígitos y direcciones en escritura nativa.

Resuelve un problema concreto de conformidad y privacidad: evitar que datos personales indios lleguen a logs, sistemas de analítica o a peticiones a un LLM sin anonimizar. Está entrenado específicamente para no marcar números que se parecen pero no son PII (pedidos, facturas, UTR, PNR, OTP, líneas de atención, pólizas).

Es relevante ahora porque la versión actual tiene una debilidad documentada por el propio autor: sobre el benchmark público IndicPIIDetX detecta solo el 69 % de los nombres en texto en inglés y el 14 % en escritura nativa y texto mixto. Los identificadores numéricos, teléfonos, correos y direcciones funcionan mucho mejor, por lo que el uso responsable pasa por combinarlo con otro detector de nombres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmBERT-base, jhu-clsp/mmBERT-base) |
| Parametros totales | 307.555.617 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no especificada en la model card; hereda la del backbone mmBERT-base) |
| Tipos de cuantizacion | ONNX fp32, ONNX int8 dinámico per-channel, GGUF Q8_0 y F16; además safetensors en fp32 |
| Idiomas soportados | en, hi, mr, bn, ta, te, gu, kn (incluye hinglish como código mixto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8), GGUF (Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo es un token classifier sobre el encoder multilingüe mmBERT-base de jhu-clsp (arquitectura ModernBERT), con 307,5 millones de parámetros totales. Produce etiquetas B-/I- para 16 tipos de entidad PII, incluyendo formas enmascaradas de Aadhaar (`XXXX XXXX 1234`), VIDs de 16 dígitos, PAN en minúsculas o con espacios, PIN en escritura nativa (bengalí, tamil) y direcciones postales en escritura nativa.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó ajuste fino con RLHF/DPO u otras técnicas. Sí indica que el modelo y su umbral de decisión se eligieron sobre splits de desarrollo separados y que los resultados publicados provienen de datos que el modelo no vio en entrenamiento. El entrenamiento incluye ejemplos negativos deliberados (pedidos, facturas, UTR, PNR, OTP, líneas de atención, números de seguimiento y pólizas) para reducir falsos positivos en números con apariencia similar a un identificador personal.

## Capacidades

- Detección de 16 tipos de PII india: AADHAAR, PAN, GSTIN, IFSC, UPI_ID, BANK_ACCOUNT, PHONE, VOTER_ID, PASSPORT, DRIVING_LICENCE, VEHICLE_REG, PINCODE, PERSON, ADDRESS, EMAIL y DATE_OF_BIRTH.
- Reconocimiento de dígitos y direcciones en escritura nativa (bengalí, tamil, etc.), no solo en dígitos arábigos.
- Manejo de formas enmascaradas de Aadhaar y VIDs de 16 dígitos.
- Soporte multilingüe y de texto mixto (hinglish) en 8 idiomas más código mezclado.
- Discriminación entre PII y números de apariencia similar (pedidos, facturas, UTR, PNR, OTP, líneas de atención, pólizas).
- No es un modelo generativo: no hace tool calling, razonamiento ni agentes; devuelve spans con etiqueta para su posterior redacción.
- Exportación a ONNX (onnxruntime, transformers.js) y GGUF (llama.cpp) para ejecución local y en navegador.
- Fecha de nacimiento detectada de forma selectiva: otras fechas se dejan sin marcar.

## Casos de uso

- Redacción de logs y trazas de aplicaciones: antes de escribir a un sistema de logging, el modelo identifica Aadhaar, PAN, teléfonos y correos y permite sustituirlos por etiquetas `[AADHAAR]`, `[PHONE]`, etc. Es adecuado porque los identificadores numéricos y contactos tienen alta precisión según los splits de desarrollo.
- Anonimización previa a llamadas a un LLM: se ejecuta el token classifier en local (por ejemplo con ONNX int8 en un servicio) y se envían solo los textos redactados al modelo generativo, reduciendo la exposición de datos regulados.
- Cumplimiento en industria financiera y seguros: detección de PAN, IFSC, cuentas bancarias, UPI ID y Aadhaar en correos y formularios. Útil por la cobertura específica de formatos indios y de dígitos en escritura nativa.
- Atención al cliente: redacción de transcripciones y chats multi-turno en hindi, maratí, bengalí, tamil, telugu, gujaratí y canarés antes de almacenarlos o analizarlos; conviene añadir un detector de nombres complementario por su baja recall en esa entidad.
- Procesado de capturas de pantalla con OCR: el autor publica una demo que combina PP-OCRv5 (latino y devanagari) con este modelo y reporta cobertura del 95 % en datos personales en escritura latina y del 88 % en devanagari sobre capturas de prueba renderizadas.
- Anonimización en el navegador: la Space oficial usa transformers.js con el modelo ONNX int8 (309 MB) para que el texto no salga del dispositivo del usuario, útil en formularios web o herramientas internas sin backend.
- Despliegue en entornos con recursos limitados: la variante GGUF (Q8_0/F16) permite ejecutar la detección con llama.cpp y un cliente numpy en máquinas sin GPU.

## Benchmarks y rendimiento

Resultados publicados por el autor en splits de desarrollo (cada celda es recall / precisión / falsas alarmas sin PII):

| Runtime | en/hi/Hinglish dev (500) | Seis idiomas dev (300) | Seis idiomas dev, nombres no vistos (300) |
|---|---|---|---|
| PyTorch | 0,998 / 0,994 / 2,7 % | 0,984 / 0,987 / 3,2 % | 0,859 / 0,983 / 10,8 % |
| ONNX fp32 | 0,998 / 0,994 / 2,7 % | 0,984 / 0,987 / 3,2 % | 0,859 / 0,983 / 10,8 % |
| ONNX int8 | 0,999 / 0,994 / 2,7 % | 0,988 / 0,982 / 9,7 % | 0,853 / 0,980 / 21,6 % |

Advertencia del autor: el archivo int8 aproximadamente duplica las falsas alarmas en splits sin PII de seis idiomas; el int8 per-tensor empeoraba aún más (23 % en el split de seis idiomas).

Benchmark externo IndicPIIDetX (dataset de CobuildX-AI), añadido en la model card el 27 de diciembre de 2026: el modelo detecta solo el 69 % de los nombres en texto en inglés y el 14 % de los nombres en escritura nativa y texto mixto.

## Requisitos de hardware

- VRAM en fp32: alrededor de 1,2-1,3 GB de pesos más memoria de activaciones y tokenizador; según el metadato del Hub el modelo ocupa 307.555.617 parámetros (1,23 GB en fp32).
- VRAM en int8 ONNX: 309 MB de archivo más activaciones; cabe con holgura en GPU de 4-8 GB.
- GGUF Q8_0/F16: pensado para CPU con llama.cpp y un cliente numpy del autor.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también ejecuta en CPU y en navegador con transformers.js 4.3.2 (Node 22 probado con `dtype: "q8"` y `"fp32"`).
- Opciones de despliegue: transformers (pipeline `token-classification`), onnxruntime, `@huggingface/transformers`, llama.cpp (vía la variante GGUF) y las Spaces de altslate.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de precisión: usar fp32 cuando importen las falsas alarmas en textos sin PII; el int8 duplica la tasa de falsos positivos en splits multilingües.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|
| altslate/indic-pii-redactor-base | 307,5 M | en, hi, mr, bn, ta, te, gu, kn + hinglish | Apache-2.0 | Este modelo. Major recall en en/hi/Hinglish que la variante small; débil en nombres nativos (14 % en IndicPIIDetX) |
| altslate/indic-pii-redactor-small | 141 M | en, hi, hinglish | no disponible en la información proporcionada | Mitad de tamaño; pensado solo para en/hi/Hinglish, donde el base tiene mayor recall |
| CobuildX Indic PII 58M (cbx-indic-pii-extractor-58M) | 58 M | no disponible en la información proporcionada | Apache-2.0 | Alternativa recomendada por el propio autor para detectar nombres |
| jhu-clsp/mmBERT-base | 307 M | multilingüe (modelo base) | no disponible en la información proporcionada | Backbone base; no es un detector de PII por sí mismo |

## Limitaciones y advertencias

- Detección de nombres débil: el propio autor advierte de que en IndicPIIDetX —benchmark público elaborado por terceros— encuentra solo el 69 % de los nombres en inglés y el 14 % en escritura nativa y texto mixto. No fiarse del modelo únicamente para nombres; combinarlo con CobuildX Indic PII 58M u otro detector.
- Falsas alarmas en ONNX int8: aproximadamente duplica las alarmas sin PII en splits de seis idiomas (9,7 % y 21,6 % frente a 3,2 % y 10,8 % en fp32). Evitar int8 cuando los falsos positivos tengan coste.
- Rendimiento con nombres no vistos: recall baja a 0,859 en el split de seis idiomas con nombres no vistos, frente a 0,984-0,988 en nombres vistos.
- Cobertura geográfica y de formatos: orientado a PII india; la detección de números de documentos de otros países no está cubierta de forma explícita.
- Sesgos: no hay información sobre sesgos demográficos o lingüísticos en la documentación; el reparto del entrenamiento entre los 8 idiomas no está publicado.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución; no hay restricciones específicas adicionales documentadas.
- En producción: fijar el umbral de decisión y validar sobre datos propios, ya que los resultados publicados son de splits de desarrollo del autor.
- El modelo está en desarrollo activo: el autor ha anunciado una nueva versión que corrige la debilidad en nombres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/altslate/indic-pii-redactor-base
- Variante pequeña: https://huggingface.co/altslate/indic-pii-redactor-small
- Exportación GGUF: https://huggingface.co/altslate/indic-pii-redactor-base-GGUF
- Space de redacción en navegador: https://huggingface.co/spaces/altslate/indic-pii-redactor
- Space de redacción de capturas de pantalla: https://huggingface.co/spaces/altslate/indic-screenshot-redactor
- Benchmark IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- Alternativa para nombres (CobuildX Indic PII 58M): https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
