# CobuildX-AI/cbx-indic-pii-extractor-36M

## Resumen

cbx-indic-pii-extractor-36M es un modelo de clasificación de tokens (token classification) especializado en la detección de información personal identificable (PII) en texto en lenguas de la India y en inglés indio. Lo desarrolla CobuildX-AI y se distribuye con licencia Apache 2.0. Resuelve un problema concreto: localizar y etiquetar datos sensibles —Aadhaar, PAN, UPI, IFSC, números de teléfono, cuentas bancarias, secretos como OTP o contraseñas— devolviendo la posición exacta de cada valor dentro del texto, lo que permite anonimizar o redactar documentos antes de almacenarlos o procesarlos.

El modelo parte de jhu-clsp/mmBERT-small y se ha destilado a partir de una versión mayor de 58M parámetros del mismo autor, conservando 11 de sus 22 capas y su vocabulario de 40.000 tokens. Con 36,5 millones de parámetros y una ventana de contexto de 8.192 tokens, está pensado para ejecutarse en CPU con latencias bajas (unos 19 ms para un mensaje corto y 129 ms para un documento de 2.000 caracteres con 8 hilos), lo que lo hace apto para despliegues de privacidad en tiempo real sin GPU.

Su relevancia actual radica en la combinación de cobertura multilingüe (12 lenguas indias más inglés, en escritura nativa, romanizada y con mezcla de códigos), granularidad de etiquetas (27 categorías) y un coste computacional muy contenido. La versión actual es la v0.3 y existen variantes de 17M y 58M parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (base jhu-clsp/mmBERT-small), encoder transformer con atención completa y local alternada |
| Parámetros totales | 36.476.215 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (lectura en una sola pasada; textos más largos se dividen automáticamente) |
| Tipos de cuantización | no disponible (se distribuyen pesos safetensors y ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT derivado de mmBERT-small, con una mezcla de capas de atención completa y atención local que se mantiene intacta tras la reducción de profundidad. Se conservan 11 de las 22 capas del modelo de 58M (una de cada dos) y el vocabulario de 40.000 tokens. La tarea es clasificación de tokens con 27 etiquetas, devolviendo offsets de inicio y fin para cada entidad detectada.

El entrenamiento combina supervisión con las etiquetas del corpus y destilación de conocimiento desde un modelo interno mayor no publicado, sobre el mismo conjunto de datos que el modelo de 58M. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a este tipo de tarea, pero no confirmado). La evaluación se realizó sobre IndicPIIDetX v0.1, un conjunto sintético de 10.035 documentos en las mismas 13 lenguas y tres estilos de escritura, generado de forma independiente a los datos de entrenamiento.

## Capacidades

- Extracción de entidades PII con posición exacta (offsets de inicio y fin) en texto multilingüe.
- 27 etiquetas: PERSON, PHONE, EMAIL, ADDRESS, DATE_OF_BIRTH, DATE, AMOUNT, BANK_ACCOUNT, IFSC, UPI_ID, PAYMENT_CARD, AADHAAR, PAN, VOTER_ID, RATION_CARD, PASSPORT, DRIVERS_LICENSE, VEHICLE_REG, NATIONAL_ID, TAX_ID, CUSTOMER_ID, EMPLOYEE_ID, PATIENT_ID, SECRET, USERNAME, URL, IP_ADDRESS.
- Cobertura de 12 lenguas indias más inglés indio, en escritura nativa, romanizada y texto con mezcla de códigos.
- Reconocimiento de valores enmascarados (por ejemplo, tarjetas o Aadhaar parcialmente ocultos como `XXXX XXXX XXXX 1234` o `XXXX XXXX 4521`).
- Función de redacción (`redact()`) que sustituye cada valor detectado por su etiqueta o por una plantilla personalizable.
- Filtrado por etiquetas concretas en la extracción (`labels=[...]`).
- Ejecución en CPU y GPU, con soporte de ONNX Runtime mediante el operador fusionado de atención de Microsoft.
- No etiqueta códigos que no son datos personales (pedidos, facturas, tickets, transacciones, SKU, lotes, seguimiento, reservas, líneas de ayuda públicas).

## Casos de uso

- Anonimización de registros sanitarios: el modelo puede detectar PATIENT_ID, nombres, direcciones y teléfonos en historiales clínicos multilingües antes de compartirlos con terceros o de almacenarlos en entornos no confiables, aprovechando su contexto de 8.192 tokens para procesar informes completos en una pasada.
- Cumplimiento normativo en banca y finanzas: permite localizar AADHAAR, PAN, cuentas bancarias, IFSC, UPI_ID y tarjetas en comunicaciones con clientes, lo que facilita la redacción automática de documentos antes de auditorías o de exportaciones de datos.
- Filtrado de PII en chats de atención al cliente: con latencias de unos 19 ms por mensaje corto en CPU, se puede integrar en el pipeline de mensajería para redactar datos sensibles en tiempo real antes de registrar las conversaciones.
- Procesamiento de transcripciones de llamadas: el modelo cubre transcripciones telefónicas (una de las tipologías del benchmark IndicPIIDetX) y detecta OTP, MPIN, contraseñas y CVV, lo que lo hace útil para enmascarar grabaciones de centros de contacto.
- Preparación de datasets para entrenamiento: permite limpiar corpus multilingües de PII antes de usarlos en el ajuste de modelos, con soporte para texto romanizado y con mezcla de códigos habitual en redes sociales.
- Enmascaramiento en formularios y documentos escaneados: detecta direcciones con PIN, números de documento y datos de identidad en formularios con ruido de escaneo, adecuado para digitalización de expedientes administrativos.
- Protección de datos en pasarelas de correo y SMS: al ejecutarse en CPU con bajo coste, puede desplegarse como servicio de redacción en el servidor de correo o en la pasarela de SMS para eliminar PII de los mensajes salientes.

## Benchmarks y rendimiento

La información disponible menciona la evaluación sobre IndicPIIDetX v0.1 (10.035 documentos sintéticos, split de test de 8.028 documentos, F1 tipado) y afirma que el modelo de 58M y el modelo interno mayor obtienen puntuaciones superiores, pero no se proporcionan los valores numéricos concretos del 36M ni de sus competidores.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida; con 36,5M parámetros en fp32 ocupa aproximadamente 146 MB de pesos, y en fp16 unos 73 MB. El repositorio completo pesa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el modelo está optimizado para CPU y no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de borde.
- Opciones de despliegue: PyTorch (clase `PIIExtractor` incluida en el repositorio), ONNX Runtime 1.23 o superior (con el operador `com.microsoft.MultiHeadAttention`), y despliegue como servicio mediante el script de ejemplo incluido. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un encoder de clasificación de tokens.
- Latencia: aproximadamente 19 ms para un mensaje corto y 129 ms para un documento de 2.000 caracteres en CPU con 8 hilos; aproximadamente 8 ms en GPU.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indic-pii-extractor-36M | 36,5M | 8.192 | 12 indias + en | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-58M | ~58M | 8.192 (según modelo base) | 12 indias + en | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-17M | ~17M | no disponible | 12 indias + en | Apache 2.0 | Hugging Face |
| Modelo interno del autor (teacher) | no disponible | no disponible | no disponible | no liberado | No disponible |

Las tres variantes públicas comparten etiquetas y lenguas; el 36M supone un equilibrio entre el 17M (más rápido) y el 58M (mayor precisión). No se dispone de datos de benchmarks comparativos numéricos entre ellas en la información proporcionada.

## Limitaciones y advertencias

- El modelo se ha destilado de un teacher no publicado y retrenado sobre datos propios; no se detalla la composición del dataset, lo que dificulta evaluar sesgos de dominio o de representación lingüística.
- Riesgo de alucinación de entidades: al ser un modelo de clasificación de tokens, puede etiquetar erróneamente cadenas que se parecen a identificadores (el propio benchmark incluye documentos con códigos señuelo), por lo que conviene revisar los falsos positivos en producción.
- La evaluación se realizó sobre un conjunto sintético (IndicPIIDetX), no sobre datos reales; el rendimiento en dominios reales puede diferir.
- No se etiquetan códigos no personales (pedidos, facturas, tickets, transacciones, SKU, lotes, seguimiento, reservas, líneas de ayuda públicas), lo que puede requerir lógica adicional si el flujo necesita distinguir esos casos.
- El soporte ONNX depende del operador fusionado `com.microsoft.MultiHeadAttention`; otros runtimes ONNX pueden no cargar el modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento normativo (RGPD, DPDP Act india u otras) derivado del uso del modelo.
- No se documentan sesgos conocidos específicos ni evaluaciones por subgrupo demográfico o por lengua.
- La longitud de contexto es de 8.192 tokens; textos más largos se dividen automáticamente, lo que puede fragmentar entidades que crucen el límite de división.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-36M
- Variante de 58M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Variante de 17M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-17M
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- DOI del dataset: https://doi.org/10.57967/hf/11457
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
