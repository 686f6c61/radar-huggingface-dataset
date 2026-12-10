# CobuildX-AI/cbx-indim-pii-extractor-32M

## Resumen

cbx-indim-pii-extractor-32M es un modelo de clasificación de tokens (token-classification) especializado en la detección de información personal identificable (PII) en textos de la India. Lo desarrolla CobuildX-AI como un ajuste fino de su modelo base InDIM-small (32M parámetros), y está pensado para tareas de privacidad, redacción y cumplimiento normativo en entornos multilingües del subcontinente indio.

El modelo resuelve un problema concreto: la mayoría de detectores de PII están entrenados para inglés y no reconocen identificadores administrativos indios como Aadhaar, PAN, IFSC, UPI o números de vehículo, ni funcionan correctamente en escrituras nativas o en texto romanizado y code-mixed. Este modelo cubre 27 etiquetas distintas sobre 12 idiomas indios más inglés indio.

Con 31,5 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo pequeño orientado a despliegue en CPU (unos 9 ms para un mensaje corto y 50 ms para un documento de 600 tokens con 8 hilos), lo que lo hace adecuado para filtrar datos sensibles en pipelines de producción sin necesidad de GPU. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 31.512.631 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de preentrenamiento; lectura en una pasada hasta 8.192 tokens con división automática |
| Tipos de cuantizacion | no disponible (se distribuye en safetensors y ONNX) |
| Idiomas soportados | hi, bn, mr, ta, te, kn, ml, gu, pa, or, as, ur, en (escritura nativa, romanizada y code-mixed) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT de 32M parámetros, base InDIM-small, ajustado para etiquetado de secuencias (token classification) con 27 etiquetas de PII. La model card indica que el ajuste fino se realizó sobre datos de entrenamiento sintéticos con una receta estándar de fine-tuning, seleccionando la tasa de aprendizaje por validación. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset.

Una innovación operativa destacable es el sistema de umbrales de confianza: `pii_config.json` almacena una confianza mínima para 16 de las etiquetas, ajustada sobre el split de desarrollo de IndicPIIDetX para reducir falsos positivos. El paquete `pii.py` aplica estos umbrales y permite desactivarlos (`pii.min_conf = {}`) para priorizar exhaustividad. El modelo conserva las máscaras en valores enmascarados (por ejemplo, `XXXX XXXX 4521` se devuelve entero como AADHAAR) y ofrece una versión ONNX con atención fusionada que produce los mismos spans que PyTorch (verificado en 300 documentos).

## Capacidades

- Detección de PII con 27 etiquetas: PERSON, PHONE, EMAIL, ADDRESS, DATE_OF_BIRTH, DATE, AMOUNT, BANK_ACCOUNT, IFSC, UPI_ID, PAYMENT_CARD, AADHAAR, PAN, VOTER_ID, RATION_CARD, PASSPORT, DRIVERS_LICENSE, VEHICLE_REG, NATIONAL_ID, TAX_ID, CUSTOMER_ID, EMPLOYEE_ID, PATIENT_ID, SECRET, USERNAME, URL e IP_ADDRESS.
- Reconocimiento de identificadores administrativos indios específicos: Aadhaar, PAN, GSTIN, TAN, IFSC, UPI, EPIC, ABHA, APAAR, PF UAN y ESIC.
- Procesamiento multilingüe en 12 idiomas indios (hindi, bengalí, marathi, tamil, telugu, kannada, malayu, guyaratí, punyabí, odia, asamés y urdu) más inglés indio, en escritura nativa, romanizada y texto code-mixed.
- Extracción con posiciones exactas (offsets de inicio y fin) de cada valor detectado.
- Redacción automática: reemplazo de cada valor por una etiqueta entre corchetes (`[LABEL]`).
- Filtrado por etiquetas concretas mediante el parámetro `labels`.
- Manejo de valores enmascarados (tarjetas y Aadhaar parcialmente ocultos).
- Distinción entre códigos personales y códigos no personales (pedidos, facturas, tickets, SKU, números de seguimiento y líneas de ayuda públicas no se etiquetan).
- Lectura de textos largos con división automática por encima de 8.192 tokens.

## Casos de uso

- Redacción de documentos antes de almacenamiento: el modelo detecta y sustituye Aadhaar, PAN, teléfonos y direcciones en formularios y expedientes, permitiendo cumplir requisitos de minimización de datos antes de persistir la información.
- Cumplimiento normativo en banca y finanzas: identificación de números de cuenta, IFSC, UPI y tarjetas en comunicaciones de clientes, con umbrales de confianza ajustados para reducir falsos positivos en revisiones automáticas.
- Filtrado de PII en logs y trazas de aplicaciones: procesamiento en CPU a unos 9 ms por mensaje corto, adecuado para insertarse en pipelines de observabilidad sin añadir latencia significativa.
- Atención al cliente multilingüe: detección de datos personales en conversaciones en hindi, tamil o texto code-mixed antes de enviar transcripciones a sistemas externos o de terceros.
- Anonimización de datasets para investigación: etiquetado de corpus en 12 idiomas indios con offsets exactos, útil para construir conjuntos de datos publicables sin información identificable.
- Detección de secretos en soportes: identificación de OTP, MPIN, contraseñas y CVV en mensajes de soporte o correos, con la etiqueta SECRET dedicada.
- Procesamiento de documentación sanitaria: reconocimiento de MRN, UHID y números de registro hospitalario (PATIENT_ID) en historiales clínicos digitalizados.

## Benchmarks y rendimiento

Resultados de la model card sobre conjuntos de test independientes (F1 tipado; media de 3 ejecuciones de entrenamiento salvo indicación):

| Modelo | Parámetros | IndicPIIDetX test, 27 etiquetas | IndicPIIDetX, 14 tipos compartidos | Documentos sin PII marcados ↓ | Ylemis India-PII | IndiaPII-Bench | Señuelos IndiaPII detectados ↓ |
|---|---|---|---|---|---|---|---|
| InDIM-small (base de este modelo) | 32M | 0.910 | 0.951 | 39.0% | 0.986 | 0.960 | 20.0% |
| mmBERT-small | 140M | 0.897 | 0.931 | 35.0% | 0.985 | 0.949 | 16.2% |
| mmBERT-base (1 ejecución) | 307M | 0.916 | 0.958 | 33.4% | 0.984 | 0.951 | 11.8% |
| IndicBERT v2 | 278M | 0.904 | 0.952 | 48.0% | 0.987 | 0.951 | 13.0% |

El modelo base de 32M iguala o supera a alternativas de 140M a 307M parámetros en F1 sobre IndicPIIDetX e IndiaPII-Bench, aunque presenta una tasa algo mayor de falsos positivos en documentos sin PII (39,0%) y de señuelos detectados (20,0%) en comparación con mmBERT-base.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 31,5M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Con GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente.
- Cabe en GPU consumer: sí, en todas las tarjetas actuales, e incluso en CPU.
- Opciones de despliegue: PyTorch (script `pii.py` incluido), ONNX Runtime 1.23 o superior con atención fusionada (`onnx/model.onnx`), y descarga vía `huggingface_hub`.
- Latencia estimada: unos 9 ms para un mensaje corto y 50 ms para un documento de 600 tokens en CPU con 8 hilos, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | F1 IndicPIIDetX (27 etiquetas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cbx-indim-pii-extractor-32M | 32M | 512 (lectura hasta 8.192) | 0.910 | Apache 2.0 | Hugging Face |
| mmBERT-small | 140M | no disponible | 0.897 | no disponible | Hugging Face |
| mmBERT-base | 307M | no disponible | 0.916 | no disponible | Hugging Face |
| IndicBERT v2 | 278M | no disponible | 0.904 | no disponible | Hugging Face |

La ventaja principal del modelo de CobuildX-AI es la relación entre rendimiento y tamaño: con 32M parámetros obtiene un F1 de 0,910, próximo al 0,916 de mmBERT-base (307M), con menor coste computacional y despliegue en CPU.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al entrenarse sobre datos sintéticos, puede no reflejar la distribución real de PII en dominios muy específicos.
- Riesgo de alucinación: como etiquetador de tokens, el riesgo se traduce en falsos positivos; la model card reporta un 39,0% de documentos sin PII marcados erróneamente y un 20,0% de señuelos detectados en IndiaPII-Bench.
- Limitaciones de contexto: el preentrenamiento usó 512 tokens; aunque la lectura en una pasada llega a 8.192 tokens, textos más largos se dividen automáticamente y podrían perder spans en los bordes de los fragmentos.
- Limitaciones de idioma: cubre 12 idiomas indios e inglés indio; no está orientado a otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de evaluación citados (IndicPIIDetX, Ylemis India-PII con CC0, IndiaPII-Bench con CC BY 4.0) si se redistribuyen.
- Caveat para producción: los umbrales de confianza de `pii_config.json` están ajustados sobre el split de desarrollo de IndicPIIDetX; en dominios distintos puede ser necesario recalibrarlos. Desactivar los umbrales aumenta la exhaustividad a costa de más falsos positivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-indim-pii-extractor-32M
- Modelo base: https://huggingface.co/CobuildX-AI/InDIM-small
- Dataset IndicPIIDetX: https://huggingface.co/datasets/CobuildX-AI/IndicPIIDetX (DOI 10.57967/hf/11457)
- Dataset Ylemis India-PII: https://huggingface.co/datasets/Pranshurs/ylemis-india-pii-benchmark
- Dataset IndiaPII-Bench: https://huggingface.co/datasets/maskflow-ai/indiapii-bench
