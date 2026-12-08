# CobuildX-AI/cbx-indic-pii-extractor-17M

## Resumen

cbx-indic-pii-extractor-17M es un modelo de extracción de información personal (PII) especializado en textos de la India, desarrollado por CobuildX-AI. Se trata de un modelo de clasificación de tokens basado en la arquitectura ModernBERT (derivado de jhu-clsp/mmBERT-small) con 16,7 millones de parámetros, diseñado para localizar y etiquetar datos personales sensibles en 12 idiomas indios y en inglés indio, tanto en escritura nativa como romanizada y en texto con mezcla de idiomas (code-mixed).

El modelo resuelve un problema concreto de cumplimiento normativo y privacidad: la detección de identificadores propios del contexto indio como Aadhaar, PAN, UPI, IFSC, Voter ID o números de vehículo, que los sistemas genéricos de PII no cubren. Devuelve la posición exacta de cada valor detectado junto con una de 27 etiquetas posibles, lo que permite anonimizar o redactar documentos antes de procesarlos.

Esta es la variante más pequeña y rápida de una familia que también incluye versiones de 36M y 58M parámetros. Está destilada de un modelo interno mayor no publicado y está pensada para entornos con presupuesto ajustado de memoria o que se ejecutan íntegramente en CPU. La versión actual es la v0.3 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, derivado de jhu-clsp/mmBERT-small) |
| Parametros totales | 16.696.887 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (lectura en una sola pasada; textos más largos se dividen automáticamente) |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (12 idiomas indios más inglés indio) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT con 6 capas (conserva las capas 0, 4, 8, 12, 16 y 20 del modelo de 58M) y un vocabulario de 40.000 tokens. Incorpora una innovación de compresión: cada token se almacena como 128 números y se expande a 384 mediante una matriz compartida, lo que reduce el tamaño del checkpoint. Esta tabla de palabras comprimida requiere cargar el modelo mediante el script `pii.py` del repositorio; la carga estándar con `AutoModel` no la soporta.

El entrenamiento parte del modelo base jhu-clsp/mmBERT-small y se realizó sobre los mismos datos que la versión de 58M, combinando aprendizaje supervisado a partir de las etiquetas y destilación de conocimiento de las predicciones de un modelo interno mayor (el profesor no se ha publicado). El modelo se inicializa en `meta` y los pesos se asignan en CPU antes de mover el modelo al dispositivo seleccionado. La versión v0.3 puede fijarse con `--revision v0.3`.

## Capacidades

- Extracción de entidades PII con 27 etiquetas: PERSON, PHONE, EMAIL, ADDRESS, DATE_OF_BIRTH, DATE, AMOUNT, BANK_ACCOUNT, IFSC, UPI_ID, PAYMENT_CARD, AADHAAR, PAN, VOTER_ID, RATION_CARD, PASSPORT, DRIVERS_LICENSE, VEHICLE_REG, NATIONAL_ID, TAX_ID, CUSTOMER_ID, EMPLOYEE_ID, PATIENT_ID, SECRET, USERNAME, URL e IP_ADDRESS.
- Detección de identificadores propios de la India: Aadhaar (incluidos enmascarados), PAN, UPI, IFSC, Voter ID (EPIC), ration card, GSTIN, TAN, ABHA, APAAR, PF UAN y ESIC.
- Procesamiento de texto en escritura nativa, romanizada y code-mixed.
- Redacción automática mediante `redact()`, que sustituye cada valor por su etiqueta o por una plantilla personalizada.
- Filtrado por etiquetas concretas con el parámetro `labels` en `extract()`.
- Conservación de valores enmascarados: `XXXX XXXX 4521` se devuelve completo como AADHAAR y `**9813` como BANK_ACCOUNT.
- Inferencia en CPU y GPU, con soporte opcional de ONNX Runtime (1.23 o superior) mediante el operador de atención fusionada `com.microsoft.MultiHeadAttention`.
- No etiqueta códigos que no son datos personales: pedidos, facturas, tickets, transacciones, SKU, lotes, seguimiento, reservas ni líneas de ayuda públicas.

## Casos de uso

- Redacción de documentos antes de enviarlos a un LLM: el modelo detecta y sustituye Aadhaar, PAN, teléfonos y direcciones en correos, formularios y transcripciones, evitando que datos personales salgan del perímetro de la organización.
- Cumplimiento normativo en banca y finanzas: identificación de cuentas bancarias, IFSC, UPI, tarjetas y GSTIN en comunicaciones con clientes para aplicar políticas de retención y minimización de datos.
- Procesamiento de registros sanitarios: extracción de MRN, UHID y números de registro hospitalario (PATIENT_ID) junto con nombres y fechas de nacimiento en historiales clínicos multilingües.
- Anonimización de transcripciones de call centers: el modelo maneja los cinco tipos de documento de su conjunto de evaluación, incluidos transcripciones de llamadas y mensajes de chat, con contexto de 8.192 tokens en una sola pasada.
- Enmascaramiento en pipelines de atención al cliente: integración en el preprocesado de chatbots para redactar OTP, MPIN, contraseñas y CVV (SECRET) antes de registrar conversaciones.
- Detección de PII en formularios escaneados con ruido: su conjunto de evaluación incluye formularios con ruido de escaneo, por lo que es adecuado para digitalización de documentación administrativa india.
- Filtrado de datos para entrenamiento: limpieza de corpus multilingües antes de usarlos en el ajuste de modelos, preservando los identificadores públicos y descartando los personales.
- Despliegue en dispositivos con recursos limitados: con 16,7M de parámetros y unos 11 ms por mensaje corto en CPU de 8 hilos, puede ejecutarse en el propio dispositivo o en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona el conjunto de evaluación IndicPIIDetX v0.1 (CobuildX, DOI 10.57967/hf/11457), con 10.035 documentos sintéticos en 13 idiomas y tres estilos de escritura, cinco tipos de documento y 1.489 documentos sin PII pero con códigos de apariencia similar, pero no se incluyen puntuaciones numéricas en la información proporcionada.

Datos de latencia aportados por el autor:

| Escenario | Hardware | Latencia |
|---|---|---|
| Mensaje corto | CPU, 8 hilos | ~11 ms |
| Documento de 2.000 caracteres | CPU, 8 hilos | ~72 ms |
| Inferencia general | GPU | ~5 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 16,7M de parámetros en safetensors el checkpoint ocupa una fracción de los 0,1 GB del repositorio. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en cualquier GPU moderna (RTX 4090, A100, H100) con latencias de ~5 ms, pero el modelo está optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada; es la variante pensada para presupuestos ajustados de memoria.
- Opciones de despliegue: script `pii.py` del repositorio (PyTorch), ONNX Runtime 1.23 o superior con `onnx/model.onnx` y el operador `com.microsoft.MultiHeadAttention`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~11 ms por mensaje corto y ~72 ms por documento de 2.000 caracteres en CPU de 8 hilos; ~5 ms en GPU. El texto se procesa en una sola pasada hasta 8.192 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indic-pii-extractor-17M | 16,7M | 8.192 | 12 indios + en | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-36M | no disponible | no disponible | 12 indios + en | Apache 2.0 | Hugging Face |
| cbx-indic-pii-extractor-58M | no disponible | no disponible | 12 indios + en | Apache 2.0 | Hugging Face |

Las versiones de 36M y 58M pertenecen a la misma familia y comparten idiomas y licencia; según el autor, el modelo de 58M obtiene mejores resultados y el de 17M es el más pequeño y rápido. No se dispone de datos de benchmarks para establecer comparaciones numéricas entre ellas ni con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- El modelo está destilado de un profesor interno no publicado; no es posible reproducir el proceso de destilación ni auditar el modelo original.
- La carga estándar con `AutoModel` no funciona debido a la tabla de palabras comprimida; es obligatorio usar `pii.py`.
- El ONNX usa el operador `com.microsoft.MultiHeadAttention`, por lo que otros runtimes ONNX pueden no cargarlo.
- Los resultados de evaluación proceden de un conjunto sintético (IndicPIIDetX v0.1); el rendimiento en datos reales de producción puede diferir.
- Riesgo de alucinación y de falsos positivos/negativos en la detección, especialmente en texto code-mixed o con ruido de escaneo; se recomienda validación humana en flujos sensibles.
- No se han publicado análisis de sesgos en la información disponible.
- El contexto está limitado a 8.192 tokens por pasada; los textos más largos se dividen automáticamente, lo que puede fragmentar entidades en los límites de corte.
- No etiqueta códigos no personales (pedidos, facturas, tickets, transacciones, SKU, lotes, seguimiento, reservas, líneas de ayuda públicas), lo que puede requerir lógica adicional si se necesitan.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base jhu-clsp/mmBERT-small.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-17M
- Versión de 36M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-36M
- Versión de 58M: https://huggingface.co/CobuildX-AI/cbx-indic-pii-extractor-58M
- Conjunto de evaluación IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX
- DOI de IndicPIIDetX: https://doi.org/10.57967/hf/11457
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
